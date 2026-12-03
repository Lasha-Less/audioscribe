"""Build and validate the app-only profile without acquiring or running external tools."""

import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ROLES = {"python_native", "tcl_tk", "pyinstaller", "microsoft_runtime", "inter", "agreement"}
RELEASE_REQUIREMENTS = {"application_licence", "clean_windows_runtime_and_fonts",
                        "release_functional_checks", "android_client_decision", "distribution_review"}
ROOTS = {"AudioScribe.exe", "_internal", "tools", "LICENSE", "README.txt", "TOOL-SETUP.md",
         "dependency-versions.txt", "licenses"}
DOCUMENTS = {"LICENSE": "LICENSE", "README.txt": "README.md",
             "TOOL-SETUP.md": "TOOL-SETUP.md", "tools/README.txt": "tools/README.txt"}


def digest(path):
    """Return the SHA-256 of a file without loading it all into memory."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def confined(root, relative):
    """Reject ambiguous inventory paths and links rather than following private inputs."""
    if not isinstance(relative, str) or "\\" in relative or ":" in relative:
        raise ValueError(f"Unsafe app-only input: {relative}")
    path = root / relative
    if Path(relative).is_absolute() or ".." in Path(relative).parts or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Unsafe app-only input: {relative}")
    if any(p.is_symlink() or p.is_junction() for p in (path, *path.parents)):
        raise ValueError(f"Linked app-only input: {relative}")
    return path


def verify_records(root, records):
    """Require unique indexed files with the reviewed byte hashes."""
    names = set()
    for item in records:
        name = item["path"]
        if name.casefold() in names:
            raise ValueError(f"Duplicate app-only record: {name}")
        names.add(name.casefold())
        path = confined(root, name)
        if not path.is_file() or digest(path) != item["sha256"]:
            raise ValueError(f"Missing or mismatched app-only file: {name}")


def inventory(root=ROOT):
    """Validate the adopted app licence and shipped-component reviews, excluding tool roles."""
    record = json.loads((root / "packaging/app-only-inventory.json").read_bytes())
    if record["profile"] != "app-only" or set(record["roles"]) != ROLES:
        raise ValueError("App-only inventory must cover every shipped component role")
    for role, review in record["roles"].items():
        if review.get("reviewed") is not True or not review.get("evidence") or not review.get("documents"):
            raise ValueError(f"Unreviewed app-only role: {role}")
        verify_records(root, review["evidence"])
        verify_records(root, review["documents"])
    licence = record.get("application_licence", {})
    if licence.get("path") != "LICENSE" or licence.get("spdx") != "MIT":
        raise ValueError("Missing AudioScribe MIT licence record")
    verify_records(root, [licence])
    approval = record.get("public_release_requirements", {}).get("application_licence", {})
    if approval.get("reviewed") is not True or not approval.get("evidence"):
        raise ValueError("Missing reviewed AudioScribe MIT licence decision")
    verify_records(root, approval["evidence"])
    verify_records(root, record["resources"])
    runpy.run_path(str(root / "packaging/component_resources.py"))["check_resources"](root / "audioscribe/resources")
    return record


def public_gate(record, root=ROOT):
    """Keep local builds distinct from reviewed public distribution and licence decisions."""
    requirements = record.get("public_release_requirements", {})
    if set(requirements) != RELEASE_REQUIREMENTS:
        raise ValueError("Incomplete app-only public-release checklist")
    pending = [name for name, review in requirements.items()
               if review.get("reviewed") is not True or not review.get("evidence")]
    if pending:
        raise ValueError("Public app-only release blocked: " + ", ".join(sorted(pending)))
    for review in requirements.values():
        verify_records(root, review["evidence"])
    candidate_hash = record.get("reviewed_candidate", {}).get("manifest", {}).get("sha256")
    if not candidate_hash or requirements["distribution_review"].get("candidate_manifest_sha256") != candidate_hash:
        raise ValueError("Distribution approval does not match the reviewed candidate manifest")


def check_archive_names(names, allowed, label):
    """Reject undeclared embedded members, including tools or private data."""
    if set(names) != set(allowed) or len(list(names)) != len(set(names)):
        raise ValueError(f"Unexpected {label} members; review the changed runtime inventory")


def validate_program(program, record, root=ROOT, *, archive_reader=None):
    """Check all folder files and executable/Python archive members before accepting output."""
    program = Path(program)
    if {p.name for p in program.iterdir()} != ROOTS:
        raise ValueError("Unexpected app-only program layout (possibly a stale build)")
    expected = {item["path"] for item in record["runtime_files"]}
    expected.update(item["package_path"] for item in record["resources"])
    expected.update({"AudioScribe.exe", "_internal/base_library.zip", "LICENSE", "README.txt", "TOOL-SETUP.md",
                     "tools/README.txt", "dependency-versions.txt"})
    # Notice copies share the canonical resources; never reuse an old dist licence tree.
    for item in record["resources"]:
        if item["path"].startswith("audioscribe/resources/notices/"):
            expected.add("licenses/" + item["path"].removeprefix("audioscribe/resources/notices/"))
    actual = set()
    directories = {parent.as_posix() for name in expected for parent in Path(name).parents if str(parent) != "."}
    for path in program.rglob("*"):
        relative = path.relative_to(program).as_posix()
        confined(program, relative)
        if path.is_file():
            actual.add(relative)
        elif relative not in directories:
            raise ValueError(f"Unexpected app-only directory: {relative}")
    if actual != expected:
        raise ValueError("Unexpected/missing app-only files: " + ", ".join(sorted(actual ^ expected)))
    verify_records(program, record["runtime_files"])
    verify_records(program, [record["application_licence"]])
    verify_records(program, [{"path": r["package_path"], "sha256": r["sha256"]} for r in record["resources"]])
    for item in record["resources"]:
        if item["path"].startswith("audioscribe/resources/notices/"):
            copy = program / "licenses" / item["path"].removeprefix("audioscribe/resources/notices/")
            if digest(copy) != item["sha256"]:
                raise ValueError(f"Changed staged notice: {copy.name}")
    for name, source in DOCUMENTS.items():
        if digest(program / name) != digest(root / source):
            raise ValueError(f"Stale app-only guide: {name}")
    if (program / "dependency-versions.txt").read_text(encoding="utf-8") != versions_text(record):
        raise ValueError("Stale app-only dependency record")
    policy = runpy.run_path(str(root / "packaging/app_only_candidate.py"))["excluded"]
    if any(policy(name.removeprefix("_internal/")) for name in actual):
        raise ValueError("Excluded UCRT/EPS resource entered output")
    with zipfile.ZipFile(program / "_internal/base_library.zip") as archive:
        check_archive_names(archive.namelist(), record["base_library_members"], "base_library.zip")
        if archive.testzip() is not None:
            raise ValueError("Corrupt Python base library")
    if archive_reader is None:
        from PyInstaller.archive.readers import CArchiveReader
        archive_reader = CArchiveReader
    executable = archive_reader(str(program / "AudioScribe.exe"))
    check_archive_names(executable.toc, record["executable_members"], "executable")
    python_archive = executable.open_embedded_archive("PYZ.pyz")
    check_archive_names(python_archive.toc, record["python_modules"], "PYZ")
    return [{"path": name, "bytes": (program / name).stat().st_size,
             "sha256": digest(program / name)} for name in sorted(actual)]


def versions_text(record):
    """Describe shipped versions separately from user-supplied, unbundled tools."""
    return ("AudioScribe profile: app-only; Windows 11 x64; local review, not release approval\n"
            "AudioScribe code: MIT (LICENSE); third-party licences and Microsoft conditions remain separate\n"
            "CPython 3.14.5; Tcl/Tk 8.6.15; PyInstaller 6.22.3; Inter 4.1\n"
            "VC runtime 14.42.34438.0 retained; 43 app-local UCRT/API-set files excluded\n"
            "External tools, their DLLs and source archives: NOT SHIPPED\n"
            "Previously tested external versions and provider links: TOOL-SETUP.md\n"
            "Microsoft agreement: " + record["agreement_sha256"] + "\n"
            "Original offline notices: licenses/ and F1 in the application\n")


def stage_documents(program, record, root=ROOT):
    """Copy approved guides byte for byte, naming the main plain-text guide README.txt."""
    verify_records(root, [record["application_licence"]])
    (program / "tools").mkdir()
    for name, source in DOCUMENTS.items():
        shutil.copyfile(root / source, program / name)
    shutil.copytree(root / "audioscribe/resources/notices", program / "licenses")
    inter = next(r for r in record["resources"] if r["path"] == "packaging/notices/upstream/Inter-OFL.txt")
    target = program / inter["package_path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / inter["path"], target)
    (program / "dependency-versions.txt").write_text(versions_text(record), encoding="utf-8")


def build(workspace, root=ROOT):
    """Run the existing tested spec in an entirely fresh, isolated workspace."""
    record = inventory(root)
    workspace = Path(workspace).resolve()
    if not workspace.is_relative_to(root / "packaging/vendor") or workspace == root / "packaging/vendor":
        raise ValueError("App-only workspace must be a new child of packaging/vendor")
    confined(root, workspace.relative_to(root).as_posix())
    workspace.mkdir(parents=True, exist_ok=False)
    for name in ("unrelated-cwd", "temporary", "build-local", "build-roaming"):
        (workspace / name).mkdir()
    env = os.environ.copy()
    for key in list(env):
        if key.upper().startswith(("PYTHON", "JAVA", "JDK", "AUDIOSCRIBE")) or key.upper() in (
                "VIRTUAL_ENV", "CLASSPATH", "TCL_LIBRARY", "TK_LIBRARY", "OPENSSL_CONF", "OPENSSL_MODULES"):
            env.pop(key, None)
    env.update({"PATH": str(Path(os.environ["SystemRoot"]) / "System32"),
                "LOCALAPPDATA": str(workspace / "build-local"), "APPDATA": str(workspace / "build-roaming"),
                "TEMP": str(workspace / "temporary"), "TMP": str(workspace / "temporary"),
                "PYTHONDONTWRITEBYTECODE": "1", "AUDIOSCRIBE_CANDIDATE_WORKSPACE": str(workspace)})
    command = [str(root / ".venv-build/Scripts/python.exe"), "-B", "-m", "PyInstaller", "--noconfirm",
               "--workpath", str(workspace / "build"), "--distpath", str(workspace / "output"),
               str(root / "packaging/AudioScribe-app-only.spec")]
    (workspace / "build-command.json").write_text(json.dumps({"profile": "app-only", "command": command,
        "cwd": str(workspace / "unrelated-cwd"), "environment": {k: env[k] for k in
        ("PATH", "LOCALAPPDATA", "APPDATA", "TEMP", "TMP")}}, indent=2) + "\n", encoding="utf-8")
    with (workspace / "build.log").open("wb") as log:
        subprocess.run(command, cwd=workspace / "unrelated-cwd", env=env, stdout=log,
                       stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW, check=True)
    program = workspace / "output/AudioScribe"
    stage_documents(program, record, root)
    files = validate_program(program, record, root)
    (workspace / "verified-files.json").write_text(json.dumps(files, indent=2) + "\n", encoding="utf-8")
    print(f"App-only local review build (not release-ready): {program}")
    return program


def verify_reviewed_candidate(workspace, record, root=ROOT, *, files=None):
    """Require the pinned reviewed manifest, original build receipt and program bytes.

    Building another folder does not update this pin or grant approval. A changed
    executable, Python library, document or receipt must be reviewed explicitly.
    """
    manifest = record.get("reviewed_candidate", {}).get("manifest")
    if not isinstance(manifest, dict) or set(manifest) != {"path", "sha256"}:
        raise ValueError("Missing reviewed candidate manifest")
    verify_records(root, [manifest])
    reviewed = json.loads(confined(root, manifest["path"]).read_bytes())
    if not isinstance(reviewed, list) or not reviewed:
        raise ValueError("Invalid reviewed candidate manifest")
    workspace = Path(workspace)
    receipt = workspace / "verified-files.json"
    if not receipt.is_file() or digest(receipt) != manifest["sha256"]:
        raise ValueError("Build receipt does not match the reviewed candidate manifest")
    program = workspace / "output/AudioScribe"
    current = files if files is not None else validate_program(program, record, root)
    if current != reviewed:
        raise ValueError("Program bytes differ from the reviewed candidate; approval is stale")
    verify_records(program, reviewed)
    return reviewed


def release(workspace, output, root=ROOT):
    """Permit a public ZIP only after scoped inventories and every release approval pass."""
    record = inventory(root)
    public_gate(record, root)
    program = Path(workspace) / "output/AudioScribe"
    files = validate_program(program, record, root)
    verify_reviewed_candidate(workspace, record, root, files=files)
    # The existing assembler supplies traversal/private-file checks and deterministic ZIP entries.
    common = runpy.run_path(str(root / "scripts/build_windows.py"))
    Path(output).parent.mkdir(parents=True, exist_ok=False)
    common["assemble_zip"](program, Path(output), package_roots=ROOTS)
    common["check_asset_size"](Path(output))

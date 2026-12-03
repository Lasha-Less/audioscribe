"""Validate packaging configuration or build an offline Windows candidate from approved inputs."""

import argparse
import ast
import hashlib
import html
from importlib import metadata
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import platform
import re
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
import zipfile


ROOT = Path(__file__).resolve().parents[1]
LICENSE_ROLES = {
    "python", "tcl_tk", "microsoft_runtime", "yt_dlp", "yt_dlp_third_party",
    "yt_dlp_corresponding_source", "ffmpeg", "ffmpeg_corresponding_source",
    "ffmpeg_build_recipe", "deno", "deno_third_party",
}
# Source inputs are copied unchanged; no collection or licence review happens here.
SOURCE_ROLES = {
    "ffmpeg_corresponding_source": ("ffmpeg", "sources"),
    "ffmpeg_build_recipe": ("ffmpeg", "build-recipes"),
    "yt_dlp_corresponding_source": ("yt-dlp", "sources"),
}
GITHUB_ASSET_LIMIT = 2 * 1024 ** 3  # GitHub requires each asset to be under 2 GiB.
PACKAGE_ROOTS = {"AudioScribe.exe", "_internal", "tools", "README.md", "dependency-versions.txt", "licenses"}
FONT_RESOURCES = {
    "audioscribe/resources/fonts/Inter-Regular.ttf": "_internal/audioscribe/resources/fonts/Inter-Regular.ttf",
    "audioscribe/resources/fonts/Inter-Bold.ttf": "_internal/audioscribe/resources/fonts/Inter-Bold.ttf",
    "packaging/notices/upstream/Inter-OFL.txt": "licenses/upstream/Inter-OFL.txt",
}


def sha256(path):
    """Hash a local input without loading a large archive into memory."""
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def valid_digest(value):
    """Reject missing, placeholder, and non-SHA256 digest values."""
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def input_path(directory, relative):
    """Confine declared inputs to their directory and reject traversal and symbolic links."""
    name = PurePosixPath(relative)
    if name.is_absolute() or PureWindowsPath(relative).drive or ".." in name.parts or "\\" in relative:
        raise ValueError(f"Unsafe input path: {relative}")
    candidate = directory / relative
    if not candidate.resolve().is_relative_to(directory.resolve()):
        raise ValueError(f"Input leaves its directory: {relative}")
    if any(part.is_symlink() for part in (candidate, *candidate.parents)):
        raise ValueError(f"Symbolic links are not packaging inputs: {relative}")
    return candidate


def check_configuration(root=ROOT):
    """Validate pins, required font bytes/licence, and syntax without installing or building."""
    manifest = json.loads((root / "packaging/dependencies.json").read_text(encoding="utf-8"))
    if manifest["python"]["version"] != "3.14.5" or manifest["target"] != "Windows 11 x64":
        raise ValueError("Unexpected Python or Windows packaging target")
    if {entry["name"] for entry in manifest["artifacts"]} != {"yt-dlp", "ffmpeg", "deno"}:
        raise ValueError("Expected exactly the three pinned tool artifacts")
    records = manifest["artifacts"] + manifest["build_packages"]
    for entry in records:
        if not valid_digest(entry["sha256"]) or not entry["url"].startswith("https://"):
            raise ValueError(f"Missing publisher digest or HTTPS source: {entry['name']}")
        input_path(root, entry["filename"])
    lock = (root / "packaging/requirements-build.txt").read_text(encoding="utf-8")
    expected = "".join(
        f"{entry['name']}=={entry['version']} --hash=sha256:{entry['sha256']}\n"
        for entry in manifest["build_packages"]
    )
    if lock != expected:
        raise ValueError("Build requirements do not match dependency records")
    for relative in ("packaging/gui_entry.py", "packaging/AudioScribe.spec"):
        ast.parse((root / relative).read_text(encoding="utf-8"), filename=relative)
    check_font_resources(manifest, root)
    return manifest


def check_font_resources(manifest, directory, *, packaged=False):
    """Require both pinned static faces and their licence in source or built output."""
    fonts = manifest.get("fonts", {})
    files = fonts.get("files", [])
    if (fonts.get("family") != "Inter" or len(files) != len(FONT_RESOURCES)
            or {entry["path"]: entry["package_path"] for entry in files} != FONT_RESOURCES):
        raise ValueError("Missing Inter Regular/Bold or licence inventory")
    for entry in files:
        relative = entry["package_path" if packaged else "path"]
        verify_input(input_path(directory, relative), entry["sha256"])


def check_build_host(manifest):
    """Require Windows 11 x64, the pinned CPython, and a clean pinned build environment."""
    if sys.platform != "win32" or struct.calcsize("P") != 8 or platform.machine().upper() != "AMD64":
        raise ValueError("Build with 64-bit Windows Python on Windows 11 x64")
    if sys.getwindowsversion().build < 22000:
        raise ValueError("Build on Windows 11 or newer")
    if platform.python_version() != manifest["python"]["version"] or platform.python_implementation() != "CPython":
        raise ValueError("Use the pinned CPython 3.14.5 interpreter")
    expected = {entry["name"]: entry["version"] for entry in manifest["build_packages"]}
    for name, version in expected.items():
        if metadata.version(name) != version:
            raise ValueError(f"Install the pinned build version: {name}=={version}")
    installed = {distribution.metadata["Name"].lower().replace("_", "-") for distribution in metadata.distributions()}
    if installed - set(expected) - {"pip"}:
        raise ValueError("Use a clean .venv-build with only requirements-build.txt installed")


def verify_input(path, digest):
    """Require an existing file whose bytes match its recorded SHA256."""
    if not valid_digest(digest) or not path.is_file() or sha256(path) != digest:
        raise ValueError(f"Missing input or SHA256 mismatch: {path.name}")


def check_pe64(path):
    """Reject wrong-architecture or non-PE tool files before executing them."""
    with path.open("rb") as source:
        header = source.read(64)
        if len(header) != 64 or header[:2] != b"MZ":
            raise ValueError(f"Not a Windows executable: {path.name}")
        source.seek(struct.unpack_from("<I", header, 60)[0])
        if source.read(6) != b"PE\x00\x00\x64\x86":
            raise ValueError(f"Not an x64 Windows executable: {path.name}")


def zip_members(archive):
    """Reject unsafe ZIP names, symbolic links, duplicate entries, and oversized contents."""
    entries = archive.infolist()
    if sum(entry.file_size for entry in entries) > 1024 ** 3:
        raise ValueError("Tool ZIP exceeds the expected unpacked size")
    names = set()
    for entry in entries:
        name = PurePosixPath(entry.filename)
        if name.is_absolute() or ".." in name.parts or "\\" in entry.filename or ":" in entry.filename:
            raise ValueError("Unsafe path in tool ZIP")
        if entry.filename.casefold() in names or (entry.external_attr >> 16) & 0o170000 == 0o120000:
            raise ValueError("Duplicate path or symbolic link in tool ZIP")
        names.add(entry.filename.casefold())
    return [entry for entry in entries if not entry.is_dir()]


def unique_member(entries, suffix):
    """Select one expected executable from an archive, failing on unexpected layouts."""
    matches = [entry for entry in entries if entry.filename == suffix or entry.filename.endswith("/" + suffix)]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one archive member: {suffix}")
    return matches[0]


def stage_tools(manifest, vendor, destination):
    """Verify supplied archives and stage only the four tools and FFmpeg's sibling DLLs."""
    for artifact in manifest["artifacts"]:
        verify_input(input_path(vendor, artifact["filename"]), artifact["sha256"])
    destination.mkdir()
    for artifact in manifest["artifacts"]:
        source = input_path(vendor, artifact["filename"])
        if artifact["format"] == "exe":
            shutil.copyfile(source, destination / "yt-dlp.exe")
            continue
        with zipfile.ZipFile(source) as archive:
            entries = zip_members(archive)
            if artifact["name"] == "deno":
                selected = [unique_member(entries, "deno.exe")]
            else:
                executable = unique_member(entries, "bin/ffmpeg.exe")
                probe = unique_member(entries, "bin/ffprobe.exe")
                parent = PurePosixPath(executable.filename).parent
                if PurePosixPath(probe.filename).parent != parent:
                    raise ValueError("FFmpeg and FFprobe must share a directory")
                selected = [executable, probe] + [
                    entry for entry in entries if PurePosixPath(entry.filename).parent == parent
                    and entry.filename.lower().endswith(".dll")
                ]
                if len(selected) == 2:
                    raise ValueError("The selected shared FFmpeg build must include its DLLs")
            for entry in selected:
                target = destination / PurePosixPath(entry.filename).name
                with archive.open(entry) as source_file, target.open("xb") as target_file:
                    shutil.copyfileobj(source_file, target_file)
    for tool in destination.iterdir():
        check_pe64(tool)


def validate_redistribution(vendor):
    """Validate every role independently of its eventual program/companion placement."""
    materials = vendor / "redistribution"
    records = json.loads((materials / "manifest.json").read_text(encoding="utf-8"))
    if set(records) != LICENSE_ROLES:
        raise ValueError("Redistribution inventory must cover every required role")
    unreviewed = [role for role, entry in records.items() if entry["reviewed"] is not True]
    if unreviewed:
        raise ValueError("Redistribution material has not been reviewed: " + ", ".join(sorted(unreviewed)))
    for role, entry in records.items():
        verify_input(input_path(materials, entry["path"]), entry["sha256"])
    return records


def stage_licenses(vendor, destination, root=ROOT):
    """Validate all roles, then stage program notices without source archives.

    Review flags still require completeness review; file placement does not
    waive any role or establish legal compliance from hashes alone.
    """
    records = validate_redistribution(vendor)
    materials = vendor / "redistribution"
    stage_reference_notices(destination, root)
    for role, entry in records.items():
        if role in SOURCE_ROLES:
            continue
        if PurePosixPath(entry["path"]).parts[0] == "sources":
            raise ValueError(f"Source material cannot be staged as a program notice: {role}")
        source = input_path(materials, entry["path"])
        target = destination / entry["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    return records


def check_asset_size(path):
    """Reject an individually oversized GitHub asset without splitting or omitting it."""
    size = path.stat().st_size
    if size >= GITHUB_ASSET_LIMIT:
        raise ValueError(f"Asset cannot fit GitHub's under-2-GiB limit: {path.name} ({size} bytes)")
    return size


def release_reference(release_id, repository_url):
    """Require a safe release identifier and explicit canonical GitHub repository."""
    if not isinstance(release_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", release_id):
        raise ValueError("Provide a release ID containing only letters, digits, dots, underscores and hyphens")
    if not isinstance(repository_url, str):
        raise ValueError("Provide --repository-url https://github.com/OWNER/REPOSITORY")
    parsed = urlsplit(repository_url)
    parts = parsed.path.strip("/").split("/")
    if (parsed.scheme != "https" or parsed.netloc != "github.com" or parsed.query or parsed.fragment
            or len(parts) != 2 or any(not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", p) for p in parts)):
        raise ValueError("Repository URL must be https://github.com/OWNER/REPOSITORY")
    repository = "https://github.com/" + "/".join(parts)
    return repository, f"{repository}/releases/tag/{release_id}"


def stage_companions(vendor, records, destination, release_id):
    """Copy each required source input to a tool-labelled, byte-identical companion."""
    destination.mkdir()
    companions = []
    for role, (tool, label) in sorted(SOURCE_ROLES.items()):
        entry = records[role]
        source = input_path(vendor / "redistribution", entry["path"])
        verify_input(source, entry["sha256"])
        suffix = next((s for s in (".tar.xz", ".tar.gz", ".tar.bz2") if source.name.lower().endswith(s)), source.suffix)
        if not re.fullmatch(r"(?:\.[A-Za-z0-9_-]+)+", suffix):
            raise ValueError(f"Unsupported companion filename: {source.name}")
        filename = f"AudioScribe-{release_id}-{tool}-{label}{suffix}"
        size = source.stat().st_size
        if size >= GITHUB_ASSET_LIMIT:
            raise ValueError(f"Asset cannot fit GitHub's under-2-GiB limit: {filename} ({size} bytes)")
        if PurePosixPath(filename).name != filename:
            raise ValueError("Unsafe companion filename")
        target = input_path(destination, filename)
        if target.exists():
            raise ValueError(f"Companion filename collision: {filename}")
        shutil.copyfile(source, target)
        verify_input(target, entry["sha256"])
        check_asset_size(target)
        companions.append({"tool": tool, "filename": filename, "bytes": size, "sha256": entry["sha256"],
            "components": [{"role": role, "input_path": entry["path"], "bytes": size, "sha256": entry["sha256"]}]})
    return companions


def validate_companions(records, directory, companions):
    """Require exact role coverage, recorded sizes/hashes and every matching companion."""
    covered, filenames = set(), set()
    for asset in companions:
        filename = asset["filename"]
        if PurePosixPath(filename).name != filename or filename.casefold() in filenames:
            raise ValueError("Unsafe or duplicate companion filename")
        filenames.add(filename.casefold())
        path = input_path(directory, filename)
        verify_input(path, asset["sha256"])
        if check_asset_size(path) != asset["bytes"]:
            raise ValueError(f"Companion size mismatch: {filename}")
        for component in asset["components"]:
            role = component["role"]
            if role not in SOURCE_ROLES or role in covered:
                raise ValueError("Unexpected or duplicate companion role")
            entry = records[role]
            if (component["input_path"] != entry["path"] or component["sha256"] != entry["sha256"]
                    or asset["sha256"] != entry["sha256"] or component["bytes"] != asset["bytes"]
                    or asset["tool"] != SOURCE_ROLES[role][0]):
                raise ValueError(f"Companion component mapping mismatch: {role}")
            covered.add(role)
    if covered != set(SOURCE_ROLES):
        raise ValueError("Missing required source companions")


def write_source_access(program, records, companions, release_id, repository_url, observed=None):
    """Generate matching-set directions and refresh only our FFmpeg source-location text."""
    repository, release_page = release_reference(release_id, repository_url)
    data = {"release_id": release_id, "repository": repository, "release_page": release_page,
        "program_archive": f"AudioScribe-{release_id}-windows-x64.zip",
        "publication_verification": "NOT PERFORMED; upload and publish the complete matching set together",
        "companions": companions,
        "observed_tool_versions": observed or {},
        "tool_files": {p.name: sha256(p) for p in sorted((program / "tools").iterdir()) if p.is_file()},
        "inventory": {role: {"input_path": e["path"], "input_sha256": e["sha256"],
            "delivery": "companion" if role in SOURCE_ROLES else "program", "program_path": None if role in SOURCE_ROLES else "licenses/" + e["path"]}
            for role, e in sorted(records.items())}}
    lines = [f"AudioScribe release {release_id}: matching dependency source assets", "",
        "Sources are not needed to run AudioScribe. The runnable ZIP excludes source archives.",
        f"Release page: {release_page}", "Publication/access verification: NOT PERFORMED for this local candidate.",
        "Publish all companions and the matching program ZIP together on that release page, at no additional source charge.",
        "Keep matching sources accessible while distributing the corresponding program, including older releases.",
        "GitHub's automatic repository snapshots are not substitutes for these reviewed dependency-source assets.", "",
        "Companions (grouped by tool):"]
    for asset in companions:
        asset["download_url"] = f"{repository}/releases/download/{release_id}/{asset['filename']}"
        lines.extend([f"{asset['tool']}: {asset['filename']}", f"  Bytes: {asset['bytes']}", f"  SHA256: {asset['sha256']}",
            f"  Download: {asset['download_url']}", "  Inventory roles: " + ", ".join(c["role"] for c in asset["components"])])
    lines.extend(["", "Extract the relevant source archive separately and follow its README, BUILDING instructions and source index.",
        "Historical in-program source locations inside unchanged archived materials are superseded by this release-specific document.",
        "For offline sharing, transfer the program ZIP and ALL matching companions together on the same USB drive or other medium.",
        "Keep these filenames, hashes, notices and directions with the set. The recipient need not extract sources to run the app.",
        "Source build, independent release verification and modified-library operation are not claimed by assembly.",
        "No additional restriction is imposed on permitted library modification or debugging."])
    notice = records["ffmpeg"]
    path = program / "licenses" / notice["path"]
    if path.suffix.lower() == ".html":
        original = path.read_bytes().decode("utf-8")
        marker = '<section id="our-explanation">'
        if marker in original:
            end = original.index("</section>", original.index(marker))
            prefix, suffix = original[:end], original[end:]
            paragraph = html.escape(f"For AudioScribe release {release_id}, obtain the matching FFmpeg source companions listed in licenses/SOURCE-ACCESS.txt from {release_page}. Source archives are separate assets, not inside the runnable ZIP. Filenames, byte sizes, SHA-256 hashes and component mappings are in source-access.json. Transfer the program and all companions together for offline sharing. Publication and source rebuild verification are not claimed by local assembly.")
            prefix, count = re.subn(r"<p><strong>source access:</strong>.*?</p>", "<p><strong>source access:</strong> " + paragraph + "</p>", prefix, count=1, flags=re.S)
            if count != 1:
                raise ValueError("Expected our FFmpeg source-access paragraph before rendering")
            path.write_bytes((prefix + suffix).encode("utf-8"))
    data["program_notices"] = {role: {"input_sha256": e["sha256"], "program_sha256": sha256(program / "licenses" / e["path"])}
        for role, e in records.items() if role not in SOURCE_ROLES}
    (program / "licenses/SOURCE-ACCESS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (program / "licenses/source-access.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def stage_reference_notices(destination, root=ROOT):
    """Copy available reference texts without claiming binary redistribution review is complete."""
    destination.mkdir()
    shutil.copyfile(root / "packaging/notices/THIRD-PARTY-NOTICES.txt", destination / "THIRD-PARTY-NOTICES.txt")
    notice_sources = json.loads((root / "packaging/notices/sources.json").read_text(encoding="utf-8"))
    for notice in notice_sources:
        source = input_path(root / "packaging/notices", notice["path"])
        if "sha256" in notice:
            verify_input(source, notice["sha256"])
        target = destination / notice["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    shutil.copyfile(root / "packaging/notices/sources.json", destination / "notice-sources.json")


def tool_versions(manifest, directory):
    """Run local version commands only after hashes and x64 headers have been checked."""
    expected = {entry["name"]: entry["version"] for entry in manifest["artifacts"]}
    expected["ffprobe"] = expected["ffmpeg"]
    observed = {}
    for name, version in expected.items():
        arguments = [str(directory / f"{name}.exe")]
        arguments.extend(["--ignore-config", "--version"] if name == "yt-dlp" else ["--version"] if name == "deno" else ["-version"])
        completed = subprocess.run(arguments, check=True, capture_output=True, text=True, encoding="utf-8", timeout=30)
        first_line = next(iter(completed.stdout.splitlines()), "")
        if version not in first_line:
            raise ValueError(f"Unexpected version reported by {name}")
        observed[name] = first_line
    return observed


def write_versions(manifest, directory, observed, licenses, source_access=None):
    """Record tool/font pins and hashes without claiming independent release testing."""
    if SOURCE_ROLES.keys() & licenses.keys() and source_access is None:
        raise ValueError("Reviewed source roles require matching companion directions")
    lines = [
        "AudioScribe Windows x64 local build", "Release verification: NOT PERFORMED",
        "Redistribution materials: complete inventory supplied" if licenses else "Redistribution materials: INCOMPLETE; do not redistribute this local build",
        f"Python: {platform.python_version()}",
    ]
    lines.extend([
        f"Python source: {manifest['python']['source']}",
        "Python installer SHA256: not recorded; interpreter version checked, provenance review required",
    ])
    identification = manifest["python"].get("installed_identification")
    if identification:
        lines.extend([
            f"Installed interpreter signature observation: {identification['authenticode_status']} ({identification['signer']})",
            f"Previously identified installed python.exe SHA256: {identification['python_exe_sha256']}",
            f"Previously identified installed python314.dll SHA256: {identification['python_dll_sha256']}",
            "Installed interpreter identification does not verify a downloaded installer.",
        ])
    for entry in manifest["build_packages"]:
        lines.append(f"Build dependency: {entry['name']}=={entry['version']}")
        lines.extend([f"Build dependency source: {entry['url']}", f"Publisher wheel SHA256: {entry['sha256']}"])
    for artifact in manifest["artifacts"]:
        lines.extend([
            f"Input: {artifact['name']} {artifact['version']}",
            f"Source: {artifact['url']}", f"Input SHA256 checked locally: {artifact['sha256']}",
        ])
    lines.append("yt-dlp-ejs: 0.8.0 (upstream-declared embedded version; functional testing pending)")
    for name, version in sorted(observed.items()):
        lines.append(f"Observed {name}: {version}")
    fonts = manifest["fonts"]
    lines.extend([
        f"Fonts: {fonts['family']} distribution {fonts['distribution_version']}; {fonts['internal_version']}",
        f"Font source: {fonts['source']}",
        "Font hashes: locally measured; no independent publisher checksum established",
    ])
    for entry in fonts["files"]:
        lines.append(f"Font resource SHA256: {entry['package_path']} {entry['sha256']}")
    for path in sorted((directory / "tools").iterdir()):
        lines.append(f"File SHA256: tools/{path.name} {sha256(path)}")
    if source_access:
        lines.extend([f"Release ID: {source_access['release_id']}", "Source directions: licenses/SOURCE-ACCESS.txt"])
    for role, entry in sorted(licenses.items()):
        if role in SOURCE_ROLES:
            asset = next(a for a in source_access["companions"] if any(c["role"] == role for c in a["components"]))
            lines.append(f"Redistribution source: {role} companion/{asset['filename']} {asset['sha256']}")
        else:
            lines.append(f"Redistribution input: {role} {entry['path']} {entry['sha256']}")
            lines.append(f"Program notice: licenses/{entry['path']} {sha256(directory / 'licenses' / entry['path'])}")
    (directory / "dependency-versions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def assemble_zip(directory, output, *, package_roots=PACKAGE_ROOTS):
    """Package only the agreed folder layout, rejecting personal files and existing outputs."""
    if {entry.name for entry in directory.iterdir()} != package_roots:
        raise ValueError("Unexpected program-folder layout")
    files = sorted(path for path in directory.rglob("*") if path.is_file())
    for path in directory.rglob("*"):
        relative = path.relative_to(directory)
        if (path.name.lower().endswith((".tar", ".tar.xz", ".tar.gz", ".tar.bz2", ".7z", ".crate"))
                or relative.parts[0] == "licenses" and ("sources" in relative.parts or path.suffix.lower() == ".zip")):
            raise ValueError("Source archives belong in companion assets, not the program ZIP")
        if path.is_symlink() or any(part in {".git", ".venv", ".venv-build", "downloads", "outputs", "__pycache__"} for part in relative.parts):
            raise ValueError("Personal or development files cannot enter the ZIP")
        if path.name.lower() == "settings.json" or path.name.lower().startswith("cookies") and path.suffix.lower() in {".txt", ".json"}:
            raise ValueError("Preferences and cookies cannot enter the ZIP")
        if path.suffix.lower() in {".mp3", ".mp4", ".mkv", ".webm", ".m4a", ".wav"}:
            raise ValueError("Downloaded media cannot enter the ZIP")
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            name = "AudioScribe/" + path.relative_to(directory).as_posix()
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            with path.open("rb") as source, archive.open(info, "w") as target:
                shutil.copyfileobj(source, target)


def build(manifest, root=ROOT):
    """Build a local executable folder from verified inputs without creating a release ZIP.

    Incomplete redistribution materials and an undecided application licence do
    not block local testing. The separate release_zip function retains that gate.
    """
    check_build_host(manifest)
    check_font_resources(manifest, root)
    output = root / "dist" / "AudioScribe-windows-x64.zip"
    if output.exists() or (root / "dist/AudioScribe").exists():
        raise ValueError("Move the existing dist candidate aside before building again")
    vendor = root / "packaging/vendor"
    workspace = root / "build"
    workspace.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="windows-", dir=workspace) as temporary:
        staging = Path(temporary)
        stage_tools(manifest, vendor, staging / "tools")
        stage_reference_notices(staging / "licenses", root)
        observed = tool_versions(manifest, staging / "tools")
        subprocess.run([
            sys.executable, "-m", "PyInstaller", "--noconfirm",
            "--distpath", str(staging / "dist"), "--workpath", str(workspace / "pyinstaller"),
            str(root / "packaging/AudioScribe.spec"),
        ], cwd=root, check=True)
        program = staging / "dist/AudioScribe"
        shutil.copytree(staging / "tools", program / "tools")
        shutil.copytree(staging / "licenses", program / "licenses")
        shutil.copyfile(root / "README.md", program / "README.md")
        check_font_resources(manifest, program, packaged=True)
        write_versions(manifest, program, observed, {})
        output.parent.mkdir(exist_ok=True)
        shutil.copytree(program, output.parent / "AudioScribe")
    print(f"Local executable built: {output.parent / 'AudioScribe/AudioScribe.exe'}. No release ZIP created.")


def release_zip(manifest, root=ROOT, *, release_id=None, repository_url=None):
    """Stage a complete matching release set atomically after every inventory role passes."""
    release_reference(release_id, repository_url)
    program = root / "dist/AudioScribe"
    output = root / "dist/releases" / release_id
    if not program.is_dir():
        raise ValueError("Build the local executable folder before assembling a release ZIP")
    if output.exists():
        raise ValueError("Release output already exists; existing assets are never overwritten")
    (root / "build").mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="release-", dir=root / "build") as temporary:
        staging = Path(temporary)
        licenses = stage_licenses(root / "packaging/vendor", staging / "licenses", root)
        assets = staging / "assets"
        companions = stage_companions(root / "packaging/vendor", licenses, assets, release_id)
        candidate = staging / "AudioScribe"
        # Only skip the old top-level licence tree, not embedded runtime licences.
        shutil.copytree(program, candidate, ignore=lambda directory, names: ["licenses"] if Path(directory) == program else [])
        shutil.copytree(staging / "licenses", candidate / "licenses")
        shutil.copyfile(root / "README.md", candidate / "README.md")
        source_names = {PurePosixPath(licenses[r]["path"]).name.casefold() for r in SOURCE_ROLES}
        source_names.update(a["filename"].casefold() for a in companions)
        if any(p.name.casefold() in source_names for p in candidate.rglob("*") if p.is_file()):
            raise ValueError("A stale source companion is present in the program tree")
        check_font_resources(manifest, candidate, packaged=True)
        observed = tool_versions(manifest, candidate / "tools")
        source_access = write_source_access(candidate, licenses, companions, release_id, repository_url, observed)
        write_versions(manifest, candidate, observed, licenses, source_access)
        program_zip = assets / source_access["program_archive"]
        assemble_zip(candidate, program_zip)
        program_record = {"filename": program_zip.name, "bytes": check_asset_size(program_zip), "sha256": sha256(program_zip)}
        # Recheck the exact companions after ZIP creation and before exposing any outputs.
        validate_companions(licenses, assets, companions)
        release_record = {"release_id": release_id, "program": program_record, "companions": companions,
            "release_page": source_access["release_page"], "publication_verification": "NOT PERFORMED",
            "source_completeness": "All declared inventory inputs reviewed and hash-checked; no new completeness claim from assembly"}
        (assets / "RELEASE-ASSETS.json").write_text(json.dumps(release_record, indent=2) + "\n", encoding="utf-8")
        lines = [f"{a['sha256']}  {a['filename']}" for a in [program_record, *companions]]
        (assets / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="ascii")
        for path in assets.iterdir():
            check_asset_size(path)
        output.parent.mkdir(parents=True, exist_ok=True)
        assets.rename(output)
    print(f"Candidate release set created: {output}; publish the matching set together. Independent release verification remains pending.")
    return output


def main():
    """Default to configuration checks; require --build to execute any packaging tools."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Validate configuration only; no binaries or build required")
    mode.add_argument("--build", action="store_true", help="Build a local executable folder only, using verified inputs")
    mode.add_argument("--release-zip", action="store_true", help="Assemble the local build only after redistribution review passes")
    parser.add_argument("--release-id", help="Version/tag for the matching program and companion assets")
    parser.add_argument("--repository-url", help="Canonical https://github.com/OWNER/REPOSITORY for source directions")
    parser.add_argument("--profile", choices=("full-bundle", "app-only"), default="full-bundle")
    parser.add_argument("--workspace", type=Path, help="Fresh app-only workspace under packaging/vendor")
    arguments = parser.parse_args()
    if arguments.profile == "app-only":
        import runpy
        profile = runpy.run_path(str(ROOT / "scripts/app_only_packaging.py"))
        # Tool artifact records/files are deliberately outside this profile's requirements.
        manifest = json.loads((ROOT / "packaging/dependencies.json").read_bytes())
        if manifest["python"]["version"] != "3.14.5" or manifest["target"] != "Windows 11 x64":
            raise ValueError("Unexpected app-only Python or Windows target")
        expected_lock = "".join(f"{e['name']}=={e['version']} --hash=sha256:{e['sha256']}\n"
                                for e in manifest["build_packages"])
        if (ROOT / "packaging/requirements-build.txt").read_text(encoding="utf-8") != expected_lock:
            raise ValueError("App-only build requirements differ from the pinned records")
        profile["inventory"]()
        check_font_resources(manifest, ROOT)
        if arguments.build:
            if arguments.workspace is None:
                parser.error("--profile app-only --build requires --workspace")
            check_build_host(manifest)
            profile["build"](arguments.workspace)
        elif arguments.release_zip:
            if arguments.workspace is None:
                parser.error("App-only release requires --workspace")
            release_reference(arguments.release_id, arguments.repository_url)
            output = ROOT / "dist/releases" / arguments.release_id / "AudioScribe-windows-x64-app-only.zip"
            # Approval gate runs before creating even an empty release output directory.
            profile["public_gate"](profile["inventory"]())
            profile["release"](arguments.workspace, output)
        else:
            print("App-only component inventory valid. Public release approvals remain separate; no tools required.")
        return
    manifest = check_configuration()
    if arguments.build:
        build(manifest)
    elif arguments.release_zip:
        release_zip(manifest, release_id=arguments.release_id, repository_url=arguments.repository_url)
    else:
        print("Packaging configuration valid. Tool binaries and redistribution inputs remain unverified until supplied and checked.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, metadata.PackageNotFoundError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Packaging stopped: {error}") from None

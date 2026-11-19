"""Validate packaging configuration or build an offline Windows candidate from approved inputs."""

import argparse
import ast
import hashlib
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
import zipfile


ROOT = Path(__file__).resolve().parents[1]
LICENSE_ROLES = {
    "python", "tcl_tk", "microsoft_runtime", "yt_dlp", "yt_dlp_third_party",
    "yt_dlp_corresponding_source", "ffmpeg", "ffmpeg_corresponding_source",
    "ffmpeg_build_recipe", "deno", "deno_third_party",
}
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


def stage_licenses(vendor, destination, root=ROOT):
    """Require reviewed, hash-checked notices and corresponding sources before ZIP assembly.

    Review completeness is a human responsibility; hash checks establish input
    integrity, not automatic legal compliance. No source archive is substituted
    for the exact FFmpeg build's complete dependency sources and build recipe.
    """
    materials = vendor / "redistribution"
    records = json.loads((materials / "manifest.json").read_text(encoding="utf-8"))
    if set(records) != LICENSE_ROLES:
        raise ValueError("Redistribution inventory must cover every required role")
    for role, entry in records.items():
        if entry["reviewed"] is not True:
            raise ValueError(f"Redistribution material has not been reviewed: {role}")
        verify_input(input_path(materials, entry["path"]), entry["sha256"])
    stage_reference_notices(destination, root)
    for entry in records.values():
        source = input_path(materials, entry["path"])
        target = destination / entry["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    return records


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


def write_versions(manifest, directory, observed, licenses):
    """Record tool/font pins and hashes without claiming independent release testing."""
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
    for role, entry in sorted(licenses.items()):
        lines.append(f"Redistribution: {role} licenses/{entry['path']} {entry['sha256']}")
    (directory / "dependency-versions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def assemble_zip(directory, output):
    """Package only the agreed folder layout, rejecting personal files and existing outputs."""
    if {entry.name for entry in directory.iterdir()} != PACKAGE_ROOTS:
        raise ValueError("Unexpected program-folder layout")
    files = sorted(path for path in directory.rglob("*") if path.is_file())
    for path in directory.rglob("*"):
        relative = path.relative_to(directory)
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


def release_zip(manifest, root=ROOT):
    """Assemble an existing local build only after the redistribution inventory passes checks."""
    program = root / "dist/AudioScribe"
    output = root / "dist/AudioScribe-windows-x64.zip"
    if not program.is_dir():
        raise ValueError("Build the local executable folder before assembling a release ZIP")
    if output.exists():
        raise ValueError("Move the existing ZIP aside before assembling another candidate")
    with TemporaryDirectory(prefix="release-", dir=root / "build") as temporary:
        staging = Path(temporary)
        licenses = stage_licenses(root / "packaging/vendor", staging / "licenses", root)
        candidate = staging / "AudioScribe"
        shutil.copytree(program, candidate)
        shutil.copytree(staging / "licenses", candidate / "licenses", dirs_exist_ok=True)
        check_font_resources(manifest, candidate, packaged=True)
        observed = tool_versions(manifest, candidate / "tools")
        write_versions(manifest, candidate, observed, licenses)
        assemble_zip(candidate, output)
        output.with_suffix(".zip.sha256").write_text(f"{sha256(output)}  {output.name}\n", encoding="ascii")
    print(f"Candidate ZIP created: {output.name}; independent release verification remains pending.")


def main():
    """Default to configuration checks; require --build to execute any packaging tools."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Validate configuration only; no binaries or build required")
    mode.add_argument("--build", action="store_true", help="Build a local executable folder only, using verified inputs")
    mode.add_argument("--release-zip", action="store_true", help="Assemble the local build only after redistribution review passes")
    arguments = parser.parse_args()
    manifest = check_configuration()
    if arguments.build:
        build(manifest)
    elif arguments.release_zip:
        release_zip(manifest)
    else:
        print("Packaging configuration valid. Tool binaries and redistribution inputs remain unverified until supplied and checked.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, metadata.PackageNotFoundError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Packaging stopped: {error}") from None

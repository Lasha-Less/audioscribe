"""Assemble a labelled private test from a fresh validated production app-only build."""

import argparse
import json
from pathlib import Path
import re
import shutil
import sys
import zipfile

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts import app_only_packaging as profile
from scripts import build_windows as common

ROOT = Path(__file__).resolve().parents[1]
INSTRUCTIONS = "TEST-INSTRUCTIONS.txt"


def verify_zip(archive_path, expected, extracted):
    """Check exact safe ZIP members, CRCs and hashes while extracting into a new folder."""
    extracted.mkdir(parents=True, exist_ok=False)
    names = {"AudioScribe/" + item["path"]: item for item in expected}
    with zipfile.ZipFile(archive_path) as archive:
        members = common.zip_members(archive)
        if {m.filename for m in members} != set(names) or archive.testzip() is not None:
            raise ValueError("Private-test ZIP contents or integrity differ from the validated manifest")
        for member in members:
            target = profile.confined(extracted, member.filename)
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, target.open("xb") as destination:
                shutil.copyfileobj(source, destination)
            item = names[member.filename]
            if target.stat().st_size != item["bytes"] or profile.digest(target) != item["sha256"]:
                raise ValueError(f"Private-test extracted hash mismatch: {member.filename}")
    return extracted / "AudioScribe"


def create(workspace, output, test_id, root=ROOT):
    """Copy only reviewed app files plus instructions; never modify public-release approvals."""
    if not re.fullmatch(r"[0-9]{8}(?:-[a-z0-9-]+)?", test_id):
        raise ValueError("Use a dated private-test identifier, for example 20261127")
    workspace, output = Path(workspace).resolve(), Path(output).resolve()
    if not workspace.is_relative_to(root / "packaging/vendor"):
        raise ValueError("Use a fresh production app-only workspace under packaging/vendor")
    if not output.is_relative_to(root / "dist/private-tests") or output == root / "dist/private-tests":
        raise ValueError("Private-test output must be a new child of dist/private-tests")
    profile.confined(root, workspace.relative_to(root).as_posix())
    profile.confined(root, output.relative_to(root).as_posix())
    if output.exists():
        raise FileExistsError("Preserve the existing private test; choose a fresh output directory")
    command = json.loads((workspace / "build-command.json").read_bytes())
    if command.get("profile") != "app-only":
        raise ValueError("Private tests require the production app-only build profile")
    record = profile.inventory(root)
    source = workspace / "output/AudioScribe"
    files = profile.validate_program(source, record, root)
    receipt = json.loads((workspace / "verified-files.json").read_bytes())
    if files != receipt:
        raise ValueError("Build receipt no longer matches the validated candidate")
    actual = {f.relative_to(source).as_posix() for f in source.rglob("*") if f.is_file()}
    if actual != {f["path"] for f in files}:
        raise ValueError("Unexpected source files; never package a user-populated test copy")
    profile.verify_records(source, files)
    instructions = profile.confined(root, "packaging/" + INSTRUCTIONS)
    if not instructions.is_file() or not instructions.read_text(encoding="utf-8").strip():
        raise ValueError("Missing private-test instructions")
    instruction_record = {"path": INSTRUCTIONS, "bytes": instructions.stat().st_size,
                          "sha256": profile.digest(instructions)}
    expected = [*files, instruction_record]
    output.mkdir(parents=True, exist_ok=False)
    program = output / "staging/AudioScribe"
    program.mkdir(parents=True)
    for item in files:
        original = profile.confined(source, item["path"])
        destination = profile.confined(program, item["path"])
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(original, destination)
    shutil.copyfile(instructions, program / INSTRUCTIONS)
    profile.verify_records(program, expected)
    archive = output / f"AudioScribe-windows-x64-private-test-{test_id}.zip"
    common.assemble_zip(program, archive, package_roots=profile.ROOTS | {INSTRUCTIONS})
    common.check_asset_size(archive)
    extracted = verify_zip(archive, expected, output / "verification/extracted")
    result = {"purpose": "PRIVATE TEST ONLY; not a public release or approval",
              "test_id": test_id, "zip": str(archive), "bytes": archive.stat().st_size,
              "sha256": profile.digest(archive), "files": len(expected),
              "unpacked_bytes": sum(f["bytes"] for f in expected),
              "source_workspace": str(workspace), "verified_extracted_program": str(extracted),
              "friend_windows_font_test": "PENDING", "local_launch": "NOT YET CHECKED",
              "public_release_ready": False,
              "pending_public_requirements": [name for name, entry in record["public_release_requirements"].items()
                                              if entry.get("reviewed") is not True or not entry.get("evidence")],
              "public_gate_changed": False, "tools_or_personal_records_included": False}
    (output / "PRIVATE-TEST-RECORD.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (output / "program-files.json").write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    (output / "SHA256SUMS.txt").write_text(f"{result['sha256']}  {archive.name}\n", encoding="ascii")
    return result


def main():
    """Require an explicit private-test invocation, separate from public ZIP assembly."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--test-id", required=True)
    args = parser.parse_args()
    print(json.dumps(create(args.workspace, args.output, args.test_id), indent=2))


if __name__ == "__main__":
    main()

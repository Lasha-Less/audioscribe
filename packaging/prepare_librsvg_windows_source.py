"""Create a separate, unapproved Windows-scoped librsvg source candidate offline.

Preserve the input archive; remove only four proven macOS-only vendor packages.
Use a labelled Cargo path patch rather than altering a registry replacement.
The existing lock stays unchanged pending a real pinned Cargo resolution check.
"""

import argparse
import copy
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import tarfile
import tomllib


REMOVED = {"objc_id": "0.1.1", "objc-foundation": "0.1.1", "block": "0.1.6", "malloc_buf": "0.0.6"}
PATCH_ROOT = "audioscribe-windows-patches/locale_config-0.3.0"


def digest(data):
    """Hash exact member bytes."""
    return hashlib.sha256(data).hexdigest()


def file_hash(path):
    """Hash an archive without modifying it."""
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def normalized(name):
    """Reject escaping archive names without extracting any member."""
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name:
        raise ValueError(f"Unsafe member: {name}")
    return path.as_posix()


def remove_macos_tables(data):
    """Remove only the original macOS Objective-C dependency tables."""
    text = data.decode("utf-8")
    headers = list(re.finditer(r"(?m)^\[([^\r\n]+)\][^\r\n]*(?:\r?\n|$)", text))
    spans = []
    for index, header in enumerate(headers):
        title = header.group(1)
        if "target_os" in title and "macos" in title and (title.endswith(".dependencies") or title.endswith(".dependencies.objc") or title.endswith(".dependencies.objc-foundation")):
            spans.append((header.start(), headers[index + 1].start() if index + 1 < len(headers) else len(text)))
    if not spans:
        raise ValueError("Expected macOS dependency declarations not found")
    for start, end in reversed(spans):
        text = text[:start] + text[end:]
    before = tomllib.loads(data.decode("utf-8"))
    after = tomllib.loads(text)
    expected = copy.deepcopy(before)
    assert set(expected["target"]['cfg(target_os = "macos")']["dependencies"]) == {"objc", "objc-foundation"}
    del expected["target"]['cfg(target_os = "macos")']
    if after != expected:
        raise ValueError("Patch changed more than the two macOS dependency declarations")
    return text.encode("utf-8")


def transform(source, output, record, expected_sha256):
    """Produce a deterministic new archive and an exhaustive member/change ledger."""
    source, output, record = Path(source), Path(output), Path(record)
    actual_sha = file_hash(source)
    if actual_sha != expected_sha256:
        raise ValueError("Input source archive does not match the recorded SHA-256")
    if output.resolve() == source.resolve() or output.exists() or record.exists():
        raise ValueError("Use fresh output/record paths; preserved files are never overwritten")
    removed_prefixes = {f"vendor/{name}-{version}": (name, version) for name, version in REMOVED.items()}
    changes, members, copies = [], [], []
    with tarfile.open(source, "r:xz") as incoming:
        originals = {normalized(m.name): m for m in incoming}
        if len(originals) != len(incoming.getmembers()):
            raise ValueError("Duplicate original member path")
        for prefix, identity in removed_prefixes.items():
            package = tomllib.loads(incoming.extractfile(originals[prefix + "/Cargo.toml"]).read().decode())["package"]
            if (package["name"], package["version"]) != identity:
                raise ValueError(f"Wrong removed package identity: {prefix}")
        root = originals["Cargo.toml"]
        root_before = incoming.extractfile(root).read()
        root_toml = tomllib.loads(root_before.decode())
        if "patch" in root_toml:
            raise ValueError("Unexpected pre-existing workspace patch; review required")
        anchor = 'exclude = ["afl-fuzz", "librsvg-rebind/gir"]'
        root_text = root_before.decode()
        if root_text.count(anchor) != 1:
            raise ValueError("Unexpected workspace exclusions")
        root_after = root_text.replace(anchor, anchor[:-1] + ', "' + PATCH_ROOT + '"]')
        root_after += '\n# AudioScribe Windows source candidate: changed 2026-11-25; not upstream.\n[patch.crates-io]\nlocale_config = { path = "' + PATCH_ROOT + '" }\n'
        tomllib.loads(root_after)
        patch_prefix = "vendor/locale_config-0.3.0/"
        for path, member in originals.items():
            if not path.startswith(patch_prefix) or path.endswith("/.cargo-checksum.json"):
                continue
            if member.issym() or member.islnk():
                raise ValueError("Unexpected locale_config link; review before copying")
            copied = copy.deepcopy(member)
            copied.name = "./" + PATCH_ROOT + "/" + path[len(patch_prefix):]
            data = incoming.extractfile(member).read() if member.isfile() else None
            if path.endswith(("/Cargo.toml", "/Cargo.toml.orig")):
                data = remove_macos_tables(data)
            copies.append((copied, data, path))

        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as stream, tarfile.open(fileobj=stream, mode="w:xz", preset=6, format=tarfile.PAX_FORMAT) as outgoing:
            for path, member in originals.items():
                omitted = next((prefix for prefix in removed_prefixes if path == prefix or path.startswith(prefix + "/")), None)
                data = incoming.extractfile(member).read() if member.isfile() else None
                row = {"path": path, "original_name": member.name, "type": member.type.decode("ascii"),
                    "bytes": member.size, "sha256": digest(data) if data is not None else None,
                    "link_target": member.linkname if member.issym() or member.islnk() else None}
                if omitted:
                    row.update({"action": "removed", "package": list(removed_prefixes[omitted]), "reason": "Proven macOS-only route; excluded from recorded Windows build"})
                    changes.append(row)
                    continue
                copied = copy.deepcopy(member)
                if path == "Cargo.toml":
                    original_hash = digest(data)
                    data = root_after.encode()
                    copied.size = len(data)
                    row.update({"action": "edited", "before_sha256": original_hash, "sha256": digest(data), "bytes": len(data),
                        "reason": "Explicit local locale_config path patch and workspace exclusion; registry vendor sources stay unmodified"})
                    changes.append(dict(row))
                else:
                    row["action"] = "unchanged"
                outgoing.addfile(copied, io.BytesIO(data) if data is not None else None)
                members.append(row)
            for member, data, origin in copies:
                member.size = len(data) if data is not None else 0
                outgoing.addfile(member, io.BytesIO(data) if data is not None else None)
                row = {"path": normalized(member.name), "action": "added_path_patch_copy", "copied_from": origin,
                    "bytes": member.size, "sha256": digest(data) if data is not None else None, "type": member.type.decode("ascii"),
                    "reason": "Local package copy; only Cargo.toml and Cargo.toml.orig omit macOS dependencies; Windows source and original notices unchanged"}
                changes.append(dict(row))
                members.append(row)
    result = {"input": {"path": str(source), "sha256": actual_sha},
        "output": {"path": str(output), "sha256": file_hash(output), "bytes": output.stat().st_size},
        "date": "2026-11-25", "status": "separate unapproved candidate; Cargo resolution not established",
        "removed_packages": REMOVED, "changes": changes, "members": members,
        "lockfile": "Original Cargo.lock bytes retained; source identity change may require explicit version-preserving Cargo reconciliation. Not regenerated or validated.",
        "checksums": "Original vendor sources and .cargo-checksum.json files remain unchanged for every retained crate. Modified locale_config is an explicit path patch, not a falsified registry source. Its path copy omits registry checksum metadata; original remains in vendor.",
        "version_changes": [], "implementation_source_changes": [], "release_flags_advanced": False}
    with record.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    if file_hash(source) != actual_sha:
        raise ValueError("Original source changed during transformation")
    return {"output": result["output"], "removed_members": sum(c["action"] == "removed" for c in changes),
            "edited_members": sum(c["action"] == "edited" for c in changes), "added_members": len(copies), "retained_members": len(members)}


def main():
    """Transform only the explicitly supplied verified source; never run a build."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("record", type=Path)
    parser.add_argument("--expected-sha256", required=True)
    args = parser.parse_args()
    print(json.dumps(transform(args.source, args.output, args.record, args.expected_sha256), indent=2))


if __name__ == "__main__":
    main()

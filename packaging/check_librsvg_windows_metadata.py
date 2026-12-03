"""Check the separate candidate using existing pinned Cargo, offline and locked.

Never install a toolchain, refresh registries, run build scripts or reconcile a
lock automatically. Missing tools and lock changes are explicit review blockers.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib


def check(source=None):
    """Probe tools and, when available, run only frozen Windows metadata/tree checks."""
    tools = {name: shutil.which(name) for name in ["cargo", "rustc", "docker", "wsl"]}
    result = {"tools": tools, "required_version": "1.99.1", "target": "x86_64-pc-windows-gnu",
        "package": "librsvg-c", "features": ["avif"], "build_log_line": 47649,
        "registry_access": "none; frozen/offline and isolated CARGO_HOME", "build_performed": False}
    if not tools["cargo"] or not tools["rustc"]:
        return dict(result, status="blocked_missing_tools", reason="cargo and/or rustc are not available on PATH; no toolchain was installed or downloaded")
    if source is None:
        return dict(result, status="blocked_source_workspace_required", reason="Supply an extracted separate candidate; never use the preserved source handoff")
    source = Path(source).resolve()
    for path in [source / ".cargo/config.toml", source / "Cargo.lock", source / "librsvg-c/Cargo.toml"]:
        if not path.is_file():
            raise ValueError(f"Missing candidate input: {path}")
    config = tomllib.loads((source / ".cargo/config.toml").read_text(encoding="utf-8"))
    if config != {"source": {"crates-io": {"replace-with": "vendored-sources"}, "vendored-sources": {"directory": "vendor"}}}:
        raise ValueError("Unexpected source configuration; review before running Cargo")
    lock_path = source / "Cargo.lock"
    original_lock = lock_path.read_bytes()
    result["lock_sha256_before"] = hashlib.sha256(original_lock).hexdigest()
    known = {(p["name"], p["version"]) for p in tomllib.loads(original_lock.decode())["package"]}
    with tempfile.TemporaryDirectory(prefix="audioscribe-cargo-metadata-") as cargo_home:
        env = dict(os.environ, CARGO_HOME=cargo_home, CARGO_NET_OFFLINE="true", RUSTUP_AUTO_INSTALL="0", RUSTUP_TOOLCHAIN="1.99.1")
        versions = {}
        for name in ["cargo", "rustc"]:
            completed = subprocess.run([tools[name], "--version"], cwd=source, env=env, capture_output=True, text=True, timeout=30, check=False)
            versions[name] = {"returncode": completed.returncode, "stdout": completed.stdout, "stderr": completed.stderr}
            if completed.returncode or not completed.stdout.startswith(name + " 1.99.1 "):
                return dict(result, status="blocked_pinned_toolchain", versions=versions)
        result["versions"] = versions
        commands = [[tools["cargo"], "metadata", "--format-version", "1", "--manifest-path", str(source / "librsvg-c/Cargo.toml"),
                     "--filter-platform", result["target"], "--features", "avif", "--frozen"],
                    [tools["cargo"], "tree", "--manifest-path", str(source / "Cargo.toml"), "-p", "librsvg-c",
                     "--target", result["target"], "--features", "avif", "--edges", "normal,build", "--frozen"]]
        result["commands"] = []
        for command in commands:
            completed = subprocess.run(command, cwd=source, env=env, capture_output=True, text=True, timeout=120, check=False)
            result["commands"].append({"argv": command, "returncode": completed.returncode, "stdout": completed.stdout, "stderr": completed.stderr})
            if lock_path.read_bytes() != original_lock:
                raise ValueError("Cargo unexpectedly changed the lock; do not accept the candidate")
            if completed.returncode:
                return dict(result, status="blocked_cargo_check", reason="Frozen check failed; no automatic unlocking, version updates or registry access permitted")
        metadata = json.loads(result["commands"][0]["stdout"])
        for package in metadata["packages"]:
            if package.get("source") and (package["name"], package["version"]) not in known:
                raise ValueError("Unapproved dependency version in metadata")
        by_id = {p["id"]: p for p in metadata["packages"]}
        removed = {"objc_id", "objc-foundation", "block", "malloc_buf"}
        if any(by_id[n["id"]]["name"] in removed for n in metadata["resolve"]["nodes"]):
            raise ValueError("An omitted package remains in the Windows resolved graph")
    return dict(result, status="metadata_checks_passed_not_a_rebuild", lock_unchanged=True)


def main():
    """Save probe/check evidence without changing release flags."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    result = check(args.source)
    with args.report.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "metadata_checks_passed_not_a_rebuild" else 2


if __name__ == "__main__":
    raise SystemExit(main())

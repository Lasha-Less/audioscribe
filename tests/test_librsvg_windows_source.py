"""Check the isolated source transformation without Cargo, downloads or builds."""

import importlib.util
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location("librsvg_windows_source", Path(__file__).resolve().parents[1] / "packaging/prepare_librsvg_windows_source.py")
PREPARE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREPARE)
CHECK_SPEC = importlib.util.spec_from_file_location("librsvg_metadata_check", Path(__file__).resolve().parents[1] / "packaging/check_librsvg_windows_metadata.py")
CHECK = importlib.util.module_from_spec(CHECK_SPEC)
CHECK_SPEC.loader.exec_module(CHECK)


class WindowsSourceCandidateTests(unittest.TestCase):
    """Exercise the real transformation against clearly synthetic input files."""

    def setUp(self):
        """Create a private synthetic source archive; no real preferences are used."""
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "original.tar.xz"
        self.output = self.root / "candidate.tar.xz"
        self.record = self.root / "changes.json"
        root = '[workspace]\nmembers = ["rsvg"]\nexclude = ["afl-fuzz", "librsvg-rebind/gir"]\n'
        locale = '''[package]
name = "locale_config"
version = "0.3.0"
[dependencies]
lazy_static = "1"
[target.'cfg(windows)'.dependencies]
winapi = { version = "0.3", features = ["winnls"] }
[target.'cfg(target_os = "macos")'.dependencies]
objc = "^0.2"
objc-foundation = "^0.1"
'''
        self.files = {"Cargo.toml": root.encode(), "Cargo.lock": b"original synthetic lock, not a resolved graph\n",
            ".cargo/config.toml": b'[source.crates-io]\nreplace-with = "vendored-sources"\n[source.vendored-sources]\ndirectory = "vendor"\n',
            "COPYING.LIB": b"synthetic permission fixture, not an upstream licence",
            "vendor/locale_config-0.3.0/Cargo.toml": locale.encode(),
            "vendor/locale_config-0.3.0/Cargo.toml.orig": locale.encode(),
            "vendor/locale_config-0.3.0/src/lib.rs": b"// unchanged synthetic Windows implementation\n",
            "vendor/locale_config-0.3.0/LICENSE": b"synthetic licence fixture, not permission text",
            "vendor/locale_config-0.3.0/.cargo-checksum.json": b'{"files":{},"package":"fixture"}',
            "vendor/windows-build-helper-1.0/src/lib.rs": b"synthetic helper retained\n"}
        for name, version in PREPARE.REMOVED.items():
            prefix = f"vendor/{name}-{version}"
            self.files[prefix + "/Cargo.toml"] = f'[package]\nname = "{name}"\nversion = "{version}"\n'.encode()
            self.files[prefix + "/src/lib.rs"] = b"synthetic excluded platform implementation\n"
        with tarfile.open(self.source, "w:xz") as archive:
            for path, data in self.files.items():
                member = tarfile.TarInfo("./" + path)
                member.size = len(data)
                archive.addfile(member, io.BytesIO(data))

    def transform(self):
        """Run the actual helper against the verified synthetic input."""
        return PREPARE.transform(self.source, self.output, self.record, PREPARE.file_hash(self.source))

    def test_excludes_only_four_packages_and_preserves_helpers(self):
        """Exclude exactly four package trees while retaining unrelated files."""
        self.transform()
        with tarfile.open(self.output) as archive:
            names = {PREPARE.normalized(m.name) for m in archive}
        for name, version in PREPARE.REMOVED.items():
            self.assertFalse(any(p.startswith(f"vendor/{name}-{version}/") for p in names))
        self.assertIn("vendor/windows-build-helper-1.0/src/lib.rs", names)

    def test_original_vendor_notices_config_lock_and_code_unchanged(self):
        """Retain registry checksums, notices, source code, lock and offline config."""
        self.transform()
        with tarfile.open(self.output) as archive:
            for path in ["Cargo.lock", ".cargo/config.toml", "COPYING.LIB", "vendor/locale_config-0.3.0/LICENSE",
                         "vendor/locale_config-0.3.0/.cargo-checksum.json", "vendor/locale_config-0.3.0/Cargo.toml"]:
                self.assertEqual(archive.extractfile("./" + path).read(), self.files[path])
            self.assertEqual(archive.extractfile("./" + PREPARE.PATCH_ROOT + "/src/lib.rs").read(), self.files["vendor/locale_config-0.3.0/src/lib.rs"])

    def test_path_patch_and_exhaustive_ledger(self):
        """Label the path override and enumerate every removal/edit/addition."""
        result = self.transform()
        record = json.loads(self.record.read_text())
        self.assertEqual(result["removed_members"], 8)
        self.assertEqual(result["edited_members"], 1)
        self.assertEqual(len(record["members"]), len(self.files) - 8 + result["added_members"])
        with tarfile.open(self.output) as archive:
            root = archive.extractfile("./Cargo.toml").read()
            self.assertIn(b"[patch.crates-io]", root)
            patched = archive.extractfile("./" + PREPARE.PATCH_ROOT + "/Cargo.toml").read()
            self.assertNotIn(b"macos", patched)
            self.assertIn(b"cfg(windows)", patched)

    def test_deterministic_and_preserves_original(self):
        """Repeat the transformation and compare complete output archive bytes."""
        original = self.source.read_bytes()
        self.transform()
        second = self.root / "second.tar.xz"
        PREPARE.transform(self.source, second, self.root / "second.json", PREPARE.file_hash(self.source))
        self.assertEqual(self.output.read_bytes(), second.read_bytes())
        self.assertEqual(self.source.read_bytes(), original)

    def test_rejects_wrong_input_hash(self):
        """Reject an unverified source before creating a candidate."""
        with self.assertRaises(ValueError):
            PREPARE.transform(self.source, self.output, self.record, "0" * 64)
        self.assertFalse(self.output.exists())

    def test_never_overwrites_existing_candidate(self):
        """Preserve any existing candidate instead of silently replacing it."""
        self.output.write_bytes(b"preserve")
        with self.assertRaises(ValueError):
            self.transform()
        self.assertEqual(self.output.read_bytes(), b"preserve")

    def test_rejects_unsafe_member_names(self):
        """Reject traversal and absolute archive paths without extraction."""
        for path in ["../escape", "/absolute", "C:/escape", "foo\\bar"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                PREPARE.normalized(path)


class FrozenMetadataGuardTests(unittest.TestCase):
    """Test guard behavior with mocked tools; not actual Cargo verification."""

    def setUp(self):
        """Create a synthetic isolated workspace for command guard tests."""
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / ".cargo").mkdir()
        (self.root / "librsvg-c").mkdir()
        (self.root / ".cargo/config.toml").write_text('[source.crates-io]\nreplace-with="vendored-sources"\n[source.vendored-sources]\ndirectory="vendor"\n')
        (self.root / "librsvg-c/Cargo.toml").write_text('[package]\nname="librsvg-c"\nversion="2.63.4"\n')
        (self.root / "Cargo.lock").write_text('version=4\n[[package]]\nname="librsvg-c"\nversion="2.63.4"\n')

    def test_missing_tools_never_run_or_install_anything(self):
        """Return a precise blocker without subprocess or tool installation."""
        with mock.patch.object(CHECK.shutil, "which", return_value=None), mock.patch.object(CHECK.subprocess, "run") as run:
            self.assertEqual(CHECK.check()["status"], "blocked_missing_tools")
            run.assert_not_called()

    def test_wrong_toolchain_blocks_metadata(self):
        """Require the recorded version and disable rustup auto-installation."""
        with mock.patch.object(CHECK.shutil, "which", return_value="synthetic-tool"), mock.patch.object(CHECK.subprocess, "run", return_value=mock.Mock(returncode=0, stdout="cargo 1.0.0 (synthetic)\n", stderr="")) as run:
            self.assertEqual(CHECK.check(self.root)["status"], "blocked_pinned_toolchain")
            self.assertEqual(run.call_count, 1)
            env = run.call_args.kwargs["env"]
            self.assertEqual(env["RUSTUP_AUTO_INSTALL"], "0")
            self.assertEqual(env["CARGO_NET_OFFLINE"], "true")
            self.assertEqual(env["RUSTUP_TOOLCHAIN"], "1.99.1")

    def test_frozen_failure_never_unlocks_or_updates(self):
        """Stop after a frozen lock error without trying alternate resolution."""
        outcomes = [mock.Mock(returncode=0, stdout="cargo 1.99.1 (synthetic)\n", stderr=""),
                    mock.Mock(returncode=0, stdout="rustc 1.99.1 (synthetic)\n", stderr=""),
                    mock.Mock(returncode=101, stdout="", stderr="synthetic lock needs update")]
        original = (self.root / "Cargo.lock").read_bytes()
        with mock.patch.object(CHECK.shutil, "which", return_value="synthetic-tool"), mock.patch.object(CHECK.subprocess, "run", side_effect=outcomes) as run:
            self.assertEqual(CHECK.check(self.root)["status"], "blocked_cargo_check")
            self.assertEqual(run.call_count, 3)
            command = run.call_args.args[0]
            self.assertIn("--frozen", command)
            self.assertIn("x86_64-pc-windows-gnu", command)
            self.assertNotIn("update", command)
        self.assertEqual((self.root / "Cargo.lock").read_bytes(), original)


if __name__ == "__main__":
    unittest.main()

"""Exercise private-test ZIP assembly using inert files and a mocked production boundary."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

from scripts import create_private_test_windows as private


class PrivateTestPackagingTests(unittest.TestCase):
    """Keep private ZIP validation independent of public release approval or real builds."""

    def setUp(self):
        """Create an isolated fake build with a complete folder layout and signed-off receipt."""
        temporary = TemporaryDirectory(prefix="AudioScribe private 音楽 ")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.workspace = self.root / "packaging/vendor/fresh"
        self.program = self.workspace / "output/AudioScribe"
        for name in ("AudioScribe.exe", "_internal/runtime.dll", "tools/README.txt", "LICENSE",
                     "README.txt", "TOOL-SETUP.md", "dependency-versions.txt", "licenses/original.txt"):
            path = self.program / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("inert fixture: " + name, encoding="utf-8")
        self.files = [{"path": p.relative_to(self.program).as_posix(), "bytes": p.stat().st_size,
                       "sha256": private.profile.digest(p)} for p in sorted(self.program.rglob("*")) if p.is_file()]
        (self.workspace / "build-command.json").write_text(json.dumps({"profile": "app-only"}))
        (self.workspace / "verified-files.json").write_text(json.dumps(self.files))
        (self.root / "packaging/TEST-INSTRUCTIONS.txt").write_text("Private test; install nothing.")
        self.output = self.root / "dist/private-tests/review"
        self.record = {"public_release_requirements": {"clean_windows_runtime_and_fonts": {"reviewed": False, "evidence": []}}}
        for target, value in (("inventory", self.record), ("validate_program", self.files)):
            mock = patch.object(private.profile, target, return_value=value)
            mock.start()
            self.addCleanup(mock.stop)

    def create(self):
        """Invoke the private wrapper, retaining real file, ZIP and extraction validation."""
        return private.create(self.workspace, self.output, "20261127", self.root)

    def test_complete_private_zip_hashes_and_public_gate_unchanged(self):
        """Ship one AudioScribe root, the instructions and exact validated bytes."""
        with patch.object(private.profile, "public_gate", side_effect=AssertionError("not a public release")):
            result = self.create()
        self.assertFalse(result["public_release_ready"])
        self.assertEqual(result["friend_windows_font_test"], "PENDING")
        self.assertEqual(result["pending_public_requirements"], ["clean_windows_runtime_and_fonts"])
        self.assertFalse(self.record["public_release_requirements"]["clean_windows_runtime_and_fonts"]["reviewed"])
        with zipfile.ZipFile(result["zip"]) as archive:
            self.assertIsNone(archive.testzip())
            self.assertTrue(all(n.startswith("AudioScribe/") for n in archive.namelist()))
            self.assertIn("AudioScribe/LICENSE", archive.namelist())
            self.assertIn("AudioScribe/TEST-INSTRUCTIONS.txt", archive.namelist())
        for item in self.files:
            path = Path(result["verified_extracted_program"]) / item["path"]
            self.assertEqual(private.profile.digest(path), item["sha256"])

    def test_user_populated_tools_or_private_data_cannot_be_added(self):
        """Even a stale validation result cannot copy unexpected files from a working install."""
        for name in ("tools/yt-dlp.exe", "component-terms.json", "settings.json", "tools/cookies.txt"):
            path = self.program / name
            path.write_bytes(b"must not ship")
            with self.assertRaisesRegex(ValueError, "Unexpected source files"):
                self.create()
            self.assertFalse(self.output.exists())
            path.unlink()

    def test_changed_build_receipt_or_file_blocks_before_assembly(self):
        """The ZIP must correspond to the current validated build, not stale reviewed hashes."""
        receipt = self.workspace / "verified-files.json"
        receipt.write_text("[]")
        with self.assertRaisesRegex(ValueError, "receipt"):
            self.create()
        receipt.write_text(json.dumps(self.files))
        (self.program / "LICENSE").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "mismatched"):
            self.create()
        self.assertFalse(self.output.exists())

    def test_existing_output_and_wrong_profile_are_rejected(self):
        """Never overwrite prior private tests or accept a full-bundle source."""
        (self.workspace / "build-command.json").write_text(json.dumps({"profile": "full-bundle"}))
        with self.assertRaisesRegex(ValueError, "production app-only"):
            self.create()
        (self.workspace / "build-command.json").write_text(json.dumps({"profile": "app-only"}))
        self.output.mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            self.create()

    def test_unsafe_zip_and_modified_member_are_rejected(self):
        """Integrity checks must reject traversal and a mismatched extracted file."""
        archive = self.root / "bad.zip"
        with zipfile.ZipFile(archive, "w") as stream:
            stream.writestr("AudioScribe/../settings.json", b"private")
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            private.verify_zip(archive, [], self.root / "unsafe-extract")
        archive = self.root / "changed.zip"
        with zipfile.ZipFile(archive, "w") as stream:
            stream.writestr("AudioScribe/LICENSE", b"changed")
        licence = next(item for item in self.files if item["path"] == "LICENSE")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            private.verify_zip(archive, [licence], self.root / "mismatch-extract")

    def test_output_scope_and_private_label_required(self):
        """Keep private artifacts separate from accepted builds and public release locations."""
        with self.assertRaisesRegex(ValueError, "dated private-test"):
            private.create(self.workspace, self.output, "release", self.root)
        with self.assertRaisesRegex(ValueError, "dist/private-tests"):
            private.create(self.workspace, self.root / "dist/AudioScribe", "20261127", self.root)


if __name__ == "__main__":
    unittest.main()

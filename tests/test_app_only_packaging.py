"""Test production app-only gates with small, inert files and archive fixtures."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import zipfile

from scripts import app_only_packaging as profile
from scripts import build_windows as builder


class AppOnlyPackagingTests(unittest.TestCase):
    """Reject stale or private inputs without launching tools or building binaries."""

    def setUp(self):
        """Create a Unicode fixture folder and minimal reviewed assembly."""
        temporary = TemporaryDirectory(prefix="app-only 音楽 ")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.workspace = self.root / "candidate"
        self.program = self.workspace / "output/AudioScribe"
        self.program.mkdir(parents=True)
        (self.root / "LICENSE").write_bytes(b"fixture app licence")
        for name, data in {"AudioScribe.exe": b"inert", "_internal/vcruntime140.dll": b"retained",
                           "audioscribe/resources/notices/original.txt": b"unchanged notice",
                           "README.md": b"current readme", "TOOL-SETUP.md": b"offline setup",
                           "tools/README.txt": b"publishers"}.items():
            target = self.root / name if name.startswith(("audioscribe/", "tools/")) or name.endswith(".md") else self.program / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        source = "audioscribe/resources/notices/original.txt"
        self.record = {"agreement_sha256": "a" * 64,
            "application_licence": {"path": "LICENSE", "spdx": "MIT", "sha256": profile.digest(self.root / "LICENSE")},
            "resources": [{"path": source, "sha256": profile.digest(self.root / source), "package_path": "_internal/" + source}],
            "runtime_files": [{"path": "_internal/vcruntime140.dll", "sha256": profile.digest(self.program / "_internal/vcruntime140.dll")}],
            "base_library_members": ["encodings.pyc"], "executable_members": ["gui_entry", "PYZ.pyz"],
            "python_modules": ["audioscribe.gui"]}
        (self.program / "_internal/audioscribe/resources/notices").mkdir(parents=True)
        (self.program / "_internal" / source).write_bytes((self.root / source).read_bytes())
        (self.program / "tools").mkdir()
        (self.program / "licenses").mkdir()
        for name, document_source in profile.DOCUMENTS.items():
            (self.program / name).write_bytes((self.root / document_source).read_bytes())
        (self.program / "licenses/original.txt").write_bytes((self.root / source).read_bytes())
        (self.program / "dependency-versions.txt").write_text(profile.versions_text(self.record), encoding="utf-8")
        with zipfile.ZipFile(self.program / "_internal/base_library.zip", "w") as archive:
            archive.writestr("encodings.pyc", b"inert bytecode")
        self.reader = Mock(return_value=SimpleNamespace(toc={"gui_entry": None, "PYZ.pyz": None},
            open_embedded_archive=lambda name: SimpleNamespace(toc={"audioscribe.gui": None})))
        (self.root / "packaging").mkdir()
        (self.root / "packaging/app_only_candidate.py").write_text("def excluded(name):\n    return False\n", encoding="utf-8")

    def validate(self):
        """Use the real folder gate and a non-executable embedded-archive reader."""
        return profile.validate_program(self.program, self.record, self.root, archive_reader=self.reader)

    def test_complete_folder_and_original_notice_bytes(self):
        """Accept the declared runtime, current guides and exact offline notice."""
        self.assertEqual(len(self.validate()), 10)

    def bind_reviewed_fixture(self):
        """Pin a small existing manifest/receipt without approving a real candidate."""
        files = self.validate()
        data = (json.dumps(files, indent=2) + "\n").encode("utf-8")
        manifest = self.root / "packaging/reviewed.json"
        manifest.write_bytes(data)
        (self.workspace / "verified-files.json").write_bytes(data)
        self.record["reviewed_candidate"] = {"manifest": {
            "path": "packaging/reviewed.json", "sha256": profile.digest(manifest)}}
        return files

    def approve_fixture(self):
        """Supply only temporary test approvals tied to this fixture's manifest."""
        self.record["public_release_requirements"] = {
            name: {"reviewed": True, "evidence": [self.record["application_licence"]]}
            for name in profile.RELEASE_REQUIREMENTS}
        self.record["public_release_requirements"]["distribution_review"]["candidate_manifest_sha256"] = (
            self.record["reviewed_candidate"]["manifest"]["sha256"])

    def test_reviewed_candidate_accepts_unchanged_bytes(self):
        """Accept the exact reviewed program and its original build receipt."""
        expected = self.bind_reviewed_fixture()
        self.assertEqual(profile.verify_reviewed_candidate(
            self.workspace, self.record, self.root, files=self.validate()), expected)
        self.approve_fixture()
        profile.public_gate(self.record, self.root)

    def test_reviewed_candidate_rejects_changed_program_bytes(self):
        """Same archive member names cannot conceal altered executable/library bytes."""
        self.bind_reviewed_fixture()
        for name in ("AudioScribe.exe", "_internal/base_library.zip"):
            with self.subTest(name=name):
                path = self.program / name
                original = path.read_bytes()
                if name.endswith(".zip"):
                    with zipfile.ZipFile(path, "w") as archive:
                        archive.writestr("encodings.pyc", b"different bytecode; same member name")
                else:
                    path.write_bytes(b"changed executable; same mocked archive names")
                current = self.validate()
                with self.assertRaisesRegex(ValueError, "approval is stale"):
                    profile.verify_reviewed_candidate(self.workspace, self.record, self.root, files=current)
                path.write_bytes(original)

    def test_refreshed_build_receipt_cannot_refresh_review(self):
        """Rebuilding or regenerating a receipt cannot silently replace the reviewed pin."""
        self.bind_reviewed_fixture()
        (self.program / "AudioScribe.exe").write_bytes(b"new build")
        current = self.validate()
        (self.workspace / "verified-files.json").write_bytes(json.dumps(current).encode("utf-8"))
        with self.assertRaisesRegex(ValueError, "Build receipt"):
            profile.verify_reviewed_candidate(self.workspace, self.record, self.root, files=current)

    def test_missing_or_changed_reviewed_manifest_is_rejected(self):
        """Do not infer a review from a missing pin or a modified manifest file."""
        with self.assertRaisesRegex(ValueError, "Missing reviewed"):
            profile.verify_reviewed_candidate(self.workspace, self.record, self.root)
        self.bind_reviewed_fixture()
        manifest = self.root / "packaging/reviewed.json"
        manifest.write_bytes(b"[]")
        with self.assertRaisesRegex(ValueError, "mismatched"):
            profile.verify_reviewed_candidate(self.workspace, self.record, self.root)

    def test_distribution_approval_is_candidate_specific(self):
        """An otherwise valid approval must name the same reviewed manifest digest."""
        self.bind_reviewed_fixture()
        self.approve_fixture()
        self.record["public_release_requirements"]["distribution_review"]["candidate_manifest_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "approval does not match"):
            profile.public_gate(self.record, self.root)

    def test_public_release_rejects_stale_bytes_before_assembly(self):
        """Exercise the real release boundary; no output is created after a changed EXE."""
        self.bind_reviewed_fixture()
        self.approve_fixture()
        (self.program / "AudioScribe.exe").write_bytes(b"unreviewed build")
        changed = self.validate()
        output = self.root / "public/AudioScribe.zip"
        with patch.object(profile, "inventory", return_value=self.record), \
                patch.object(profile, "validate_program", return_value=changed), \
                patch.object(profile.runpy, "run_path") as assembler:
            with self.assertRaisesRegex(ValueError, "approval is stale"):
                profile.release(self.workspace, output, self.root)
            assembler.assert_not_called()
        self.assertFalse(output.parent.exists())

    def test_missing_or_mismatched_required_notices(self):
        """Both embedded-resource and accompanying copies must match the reviewed notice."""
        for name in ("licenses/original.txt", "_internal/audioscribe/resources/notices/original.txt"):
            path = self.program / name
            with self.subTest(name=name):
                original = path.read_bytes()
                path.write_bytes(b"wrong")
                with self.assertRaises(ValueError):
                    self.validate()
                path.unlink()
                with self.assertRaises(ValueError):
                    self.validate()
                path.write_bytes(original)

    def test_stale_tool_source_private_and_runtime_contamination(self):
        """No old tool, source archive, cookie, consent or excluded runtime can re-enter."""
        for name in ("tools/yt-dlp.exe", "tools/ffmpeg.exe", "tools/ffprobe.exe", "tools/deno.exe",
                     "_internal/avcodec-62.dll", "_internal/ucrtbase.dll", "licenses/sources.zip",
                     "_internal/settings.json", "component-terms.json", "tools/cookies.txt",
                     "_internal/_tk_data/images/logo.eps", "_internal/_tk_data/images/pwrdLogo.eps",
                     "README.md"):
            with self.subTest(name=name):
                path = self.program / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"must not ship")
                with self.assertRaises(ValueError):
                    self.validate()
                path.unlink()

    def test_embedded_contamination(self):
        """Check executable, PYZ and base-library entries, not just visible folder names."""
        self.reader.return_value.toc["component-terms.json"] = None
        with self.assertRaisesRegex(ValueError, "executable"):
            self.validate()
        del self.reader.return_value.toc["component-terms.json"]
        self.reader.return_value.open_embedded_archive = lambda name: SimpleNamespace(toc={"audioscribe.gui": None, "yt_dlp": None})
        with self.assertRaisesRegex(ValueError, "PYZ"):
            self.validate()
        self.reader.return_value.open_embedded_archive = lambda name: SimpleNamespace(toc={"audioscribe.gui": None})
        with zipfile.ZipFile(self.program / "_internal/base_library.zip", "a") as archive:
            archive.writestr("cookies.txt", b"private")
        with self.assertRaisesRegex(ValueError, "base_library"):
            self.validate()

    def test_stale_guides_and_changed_runtime(self):
        """Current repository instructions and retained runtime bytes are mandatory."""
        for name in ("LICENSE", "README.txt", "TOOL-SETUP.md", "tools/README.txt", "_internal/vcruntime140.dll"):
            path = self.program / name
            original = path.read_bytes()
            path.write_bytes(b"stale")
            with self.assertRaises(ValueError):
                self.validate()
            path.write_bytes(original)

    def test_fresh_workspace_only(self):
        """Reject a previous output directory before any process or staging operation."""
        folder = self.root / "packaging/vendor/existing"
        folder.mkdir(parents=True)
        with patch.object(profile, "inventory", return_value={}), patch.object(profile.subprocess, "run") as run:
            with self.assertRaises(FileExistsError):
                profile.build(folder, self.root)
            run.assert_not_called()

    def test_public_gate_keeps_decisions_pending(self):
        """A reviewed local inventory cannot waive public release approvals."""
        record = {"public_release_requirements": {name: {"reviewed": False, "evidence": []}
                                                 for name in profile.RELEASE_REQUIREMENTS}}
        with self.assertRaisesRegex(ValueError, "application_licence"):
            profile.public_gate(record, self.root)
        record["public_release_requirements"].pop("application_licence")
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            profile.public_gate(record, self.root)

    def test_scoped_inventory_is_reviewed_and_hash_correct(self):
        """Validate actual existing app materials without requiring historical tool roles."""
        record = profile.inventory()
        self.assertEqual(set(record["roles"]), profile.ROLES)
        self.assertNotIn("ffmpeg", record["roles"])
        licence = record["application_licence"]
        self.assertEqual(licence["path"], "LICENSE")
        self.assertEqual(licence["spdx"], "MIT")
        self.assertEqual(licence["copyright"], "Copyright (c) 2026 Lasha Less")
        approval = record["public_release_requirements"]["application_licence"]
        self.assertTrue(approval["reviewed"])
        profile.verify_records(profile.ROOT, approval["evidence"])
        distribution = record["public_release_requirements"]["distribution_review"]
        self.assertTrue(distribution["reviewed"])
        self.assertEqual(distribution["candidate_manifest_sha256"],
                         record["reviewed_candidate"]["manifest"]["sha256"])
        profile.public_gate(record)

    def test_unreviewed_or_changed_inventory_role_blocks(self):
        """Do not accept a role merely because its notice file exists."""
        source = self.root / "notice.txt"
        source.write_bytes(b"original")
        item = {"path": "notice.txt", "sha256": profile.digest(source)}
        record = {"profile": "app-only", "roles": {name: {"reviewed": True, "evidence": [item], "documents": [item]}
                                                   for name in profile.ROLES}}
        record["roles"]["python_native"]["reviewed"] = False
        path = self.root / "packaging/app-only-inventory.json"
        path.write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unreviewed"):
            profile.inventory(self.root)
        record["roles"]["python_native"]["reviewed"] = True
        path.write_text(json.dumps(record), encoding="utf-8")
        source.write_bytes(b"wrong")
        with self.assertRaisesRegex(ValueError, "mismatched"):
            profile.inventory(self.root)
        source.write_bytes(b"original")
        decision = self.root / "decision.json"
        decision.write_bytes(b"reviewed decision")
        record["application_licence"] = self.record["application_licence"]
        record["public_release_requirements"] = {"application_licence": {
            "reviewed": True, "evidence": [{"path": "decision.json", "sha256": profile.digest(decision)}]}}
        path.write_text(json.dumps(record), encoding="utf-8")
        decision.write_bytes(b"changed decision")
        with self.assertRaisesRegex(ValueError, "decision.json"):
            profile.inventory(self.root)

    def test_legacy_gate_roles_unchanged(self):
        """The app-only scope does not remove any historical full-bundle requirement."""
        self.assertTrue({"yt_dlp_third_party", "deno_third_party", "ffmpeg_corresponding_source"} <= builder.LICENSE_ROLES)

    def test_fresh_document_staging_never_copies_tools_or_old_dist(self):
        """Use explicit guides and canonical notices even if other trees contain secrets."""
        inter = self.root / "packaging/notices/upstream/Inter-OFL.txt"
        inter.parent.mkdir(parents=True)
        inter.write_bytes(b"font permission")
        self.record["resources"].append({"path": "packaging/notices/upstream/Inter-OFL.txt",
            "package_path": "licenses/upstream/Inter-OFL.txt", "sha256": profile.digest(inter)})
        (self.root / "tools/ffmpeg.exe").write_bytes(b"external tool")
        (self.root / "tools/cookies.txt").write_bytes(b"private")
        stale = self.root / "dist/AudioScribe/licenses/sources.zip"
        stale.parent.mkdir(parents=True)
        stale.write_bytes(b"old source payload")
        fresh = self.root / "fresh"
        fresh.mkdir()
        profile.stage_documents(fresh, self.record, self.root)
        self.assertEqual({p.name for p in (fresh / "tools").iterdir()}, {"README.txt"})
        self.assertFalse((fresh / "licenses/sources.zip").exists())
        self.assertEqual((fresh / "licenses/original.txt").read_bytes(), b"unchanged notice")
        self.assertEqual((fresh / "README.txt").read_bytes(), b"current readme")
        self.assertFalse((fresh / "README.md").exists())
        self.assertEqual((fresh / "LICENSE").read_bytes(), (self.root / "LICENSE").read_bytes())

    def test_missing_application_licence_blocks_staging_and_output(self):
        """A selected licence is not complete if its actual source or packaged bytes are absent."""
        (self.program / "LICENSE").unlink()
        with self.assertRaisesRegex(ValueError, "layout"):
            self.validate()
        (self.root / "LICENSE").unlink()
        fresh = self.root / "unstaged"
        fresh.mkdir()
        with self.assertRaisesRegex(ValueError, "LICENSE"):
            profile.stage_documents(fresh, self.record, self.root)
        self.assertEqual(list(fresh.iterdir()), [])
        (self.root / "LICENSE").write_bytes(b"changed licence")
        with self.assertRaisesRegex(ValueError, "LICENSE"):
            profile.stage_documents(fresh, self.record, self.root)
        self.assertEqual(list(fresh.iterdir()), [])

    def test_app_only_dispatch_does_not_validate_or_execute_tool_artifacts(self):
        """A scoped configuration check works without touching the historical tool gate."""
        with patch("sys.argv", ["build_windows.py", "--profile", "app-only", "--check"]), \
                patch.object(builder, "check_configuration", side_effect=AssertionError("full-bundle only")), \
                patch.object(builder, "stage_tools", side_effect=AssertionError("tools forbidden")), \
                patch.object(builder, "tool_versions", side_effect=AssertionError("tools forbidden")), \
                patch.object(builder.subprocess, "run") as run:
            builder.main()
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()

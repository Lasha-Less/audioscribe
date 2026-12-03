"""Test offline packaging logic using inert fixtures, never real builds or tool execution."""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import runpy
import shutil
import struct
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import zipfile

from scripts import build_windows as builder


class PackagingTests(unittest.TestCase):
    """Exercise packaging safeguards and specification contracts in isolated temporary folders."""

    def setUp(self):
        """Create an isolated Unicode workspace with space-containing paths."""
        temporary = TemporaryDirectory(prefix="AudioScribe 音楽 ")
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)

    def pe64(self):
        """Return an inert minimal x64 PE header, not an executable program."""
        header = bytearray(64)
        header[:2] = b"MZ"
        struct.pack_into("<I", header, 60, 64)
        return bytes(header) + b"PE\x00\x00\x64\x86"

    def tool_fixtures(self):
        """Create three fake artifacts with real fixture hashes and extra files to exclude."""
        vendor = self.folder / "vendor"
        vendor.mkdir()
        executable = vendor / "yt-dlp.exe"
        executable.write_bytes(self.pe64())
        ffmpeg = vendor / "ffmpeg.zip"
        with zipfile.ZipFile(ffmpeg, "w") as archive:
            for name in ("ffmpeg.exe", "ffprobe.exe", "avcodec-62.dll"):
                archive.writestr("ffmpeg-build/bin/" + name, self.pe64())
            archive.writestr("ffmpeg-build/bin/ffplay.exe", b"exclude")
            archive.writestr("ffmpeg-build/personal.txt", b"exclude")
        deno = vendor / "deno.zip"
        with zipfile.ZipFile(deno, "w") as archive:
            archive.writestr("deno.exe", self.pe64())
            archive.writestr("unrelated.txt", b"exclude")
        manifest = {"artifacts": [
            {"name": name, "filename": path.name, "format": kind, "sha256": builder.sha256(path)}
            for name, path, kind in (("yt-dlp", executable, "exe"), ("ffmpeg", ffmpeg, "zip"), ("deno", deno, "zip"))
        ]}
        return manifest, vendor

    def package_fixture(self):
        """Create the exact agreed root structure without running PyInstaller."""
        package = self.folder / "AudioScribe"
        package.mkdir()
        for name in builder.PACKAGE_ROOTS:
            path = package / name
            if name in {"_internal", "tools", "licenses"}:
                path.mkdir()
            else:
                path.write_text("fixture", encoding="utf-8")
        (package / "tools/deno.exe").write_bytes(self.pe64())
        return package

    def font_fixtures(self, manifest, directory, *, packaged=False):
        """Copy the three pinned public font inputs into an isolated source/package fixture."""
        if "fonts" not in manifest:
            manifest["fonts"] = deepcopy(builder.check_configuration()["fonts"])
        for entry in manifest["fonts"]["files"]:
            target = directory / entry["package_path" if packaged else "path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(builder.ROOT / entry["path"], target)

    def test_configuration_and_default_check_do_not_build_or_download(self):
        """Configuration parsing works without installed build packages or local vendor binaries."""
        with patch.object(builder, "build", side_effect=AssertionError("Unexpected build")), \
                patch.object(builder.subprocess, "run", side_effect=AssertionError("Unexpected process")), \
                patch.object(builder.sys, "argv", ["build_windows.py", "--check"]), redirect_stdout(StringIO()) as output:
            builder.main()
        self.assertIn("configuration valid", output.getvalue())
        self.assertIn("unverified", output.getvalue())

    def test_gui_entry_preserves_cli_and_only_launches_desktop_main(self):
        """The separate entry point invokes GUI main without changing __main__.py."""
        with patch("audioscribe.gui.main") as gui_main:
            runpy.run_path(str(builder.ROOT / "packaging/gui_entry.py"), run_name="__main__")
        gui_main.assert_called_once_with()

    def test_spec_is_one_folder_windowed_without_project_data_copying(self):
        """Execute the spec against fake constructors to inspect arguments without PyInstaller."""
        analysis = SimpleNamespace(pure=[], scripts=[], binaries=[], datas=[])
        constructors = {name: Mock() for name in ("Analysis", "PYZ", "EXE", "COLLECT")}
        constructors["Analysis"].return_value = analysis
        scope = {"SPECPATH": str(builder.ROOT / "packaging"), **constructors}
        spec = builder.ROOT / "packaging/AudioScribe.spec"
        exec(compile(spec.read_text(encoding="utf-8"), str(spec), "exec"), scope)
        options = constructors["EXE"].call_args.kwargs
        self.assertFalse(options["console"])
        self.assertTrue(options["exclude_binaries"])
        self.assertFalse(options["upx"])
        self.assertEqual(options["contents_directory"], "_internal")
        self.assertEqual(constructors["Analysis"].call_args.kwargs["datas"], [
            (str(builder.ROOT / "audioscribe/resources/fonts/Inter-Regular.ttf"), "audioscribe/resources/fonts"),
            (str(builder.ROOT / "audioscribe/resources/fonts/Inter-Bold.ttf"), "audioscribe/resources/fonts"),
            (str(builder.ROOT / "audioscribe/resources/component-terms"), "audioscribe/resources/component-terms"),
            (str(builder.ROOT / "audioscribe/resources/notices"), "audioscribe/resources/notices"),
        ])
        self.assertEqual(constructors["COLLECT"].call_args.kwargs["name"], "AudioScribe")

    def test_tool_staging_verifies_archives_and_copies_only_allowlisted_files(self):
        """Stage four inert tool executables and all required sibling FFmpeg DLLs only."""
        manifest, vendor = self.tool_fixtures()
        original = deepcopy(manifest)
        destination = self.folder / "tools"
        builder.stage_tools(manifest, vendor, destination)
        self.assertEqual({path.name for path in destination.iterdir()}, {
            "yt-dlp.exe", "ffmpeg.exe", "ffprobe.exe", "deno.exe", "avcodec-62.dll",
        })
        self.assertEqual(manifest, original)

    def test_checksum_mismatch_stops_before_staging(self):
        """Wrong or absent bytes cannot become verified tool inputs."""
        manifest, vendor = self.tool_fixtures()
        (vendor / "yt-dlp.exe").write_bytes(b"tampered")
        destination = self.folder / "tools"
        with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
            builder.stage_tools(manifest, vendor, destination)
        self.assertFalse(destination.exists())

    def test_invalid_architecture_is_rejected(self):
        """A wrong-machine executable cannot proceed to the version-command stage."""
        path = self.folder / "tool.exe"
        for payload in (b"not executable", self.pe64()[:-2] + b"\x4c\x01"):
            with self.subTest(payload=payload):
                path.write_bytes(payload)
                with self.assertRaises(ValueError):
                    builder.check_pe64(path)

    def test_zip_traversal_and_duplicate_paths_are_rejected(self):
        """Archive member selection never trusts traversal, drive paths, or duplicate names."""
        for names in (("../deno.exe",), ("C:/deno.exe",), ("deno.exe", "DENO.EXE")):
            with self.subTest(names=names):
                path = self.folder / "unsafe.zip"
                with zipfile.ZipFile(path, "w") as archive:
                    for name in names:
                        archive.writestr(name, self.pe64())
                with zipfile.ZipFile(path) as archive:
                    with self.assertRaises(ValueError):
                        builder.zip_members(archive)
        entry = zipfile.ZipInfo("safe.exe")
        entry.filename = "bin\\deno.exe"
        archive = Mock()
        archive.infolist.return_value = [entry]
        with self.assertRaises(ValueError):
            builder.zip_members(archive)

    def test_ambiguous_executable_members_are_rejected(self):
        """Unexpected upstream archive layouts fail instead of choosing an arbitrary binary."""
        with self.assertRaisesRegex(ValueError, "exactly one"):
            builder.unique_member([zipfile.ZipInfo("first/deno.exe"), zipfile.ZipInfo("second/deno.exe")], "deno.exe")

    def test_declared_input_cannot_escape_vendor_directory(self):
        """Absolute, drive-relative, and parent paths cannot select personal source files."""
        for relative in ("../secret.txt", "/secret.txt", "C:/secret.txt", "C:secret.txt", "folder\\secret.txt"):
            with self.subTest(relative=relative):
                with self.assertRaises(ValueError):
                    builder.input_path(self.folder, relative)

    def test_incomplete_redistribution_template_blocks_assembly(self):
        """The repository licence template is intentionally not a reviewed binary inventory."""
        vendor = self.folder / "vendor"
        materials = vendor / "redistribution"
        materials.mkdir(parents=True)
        template = json.loads((builder.ROOT / "packaging/redistribution-template.json").read_text(encoding="utf-8"))
        (materials / "manifest.json").write_text(json.dumps(template), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not been reviewed"):
            builder.stage_licenses(vendor, self.folder / "licenses")

    def test_reviewed_materials_require_real_matching_hashes(self):
        """Approval flags alone cannot bypass missing source/notices checksums."""
        materials = self.folder / "vendor/redistribution"
        materials.mkdir(parents=True)
        records = {
            role: {"reviewed": True, "path": role + ".txt", "sha256": None}
            for role in builder.LICENSE_ROLES
        }
        (materials / "manifest.json").write_text(json.dumps(records), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
            builder.stage_licenses(materials.parent, self.folder / "licenses")

    def test_zip_has_agreed_top_folder_and_stable_member_timestamps(self):
        """Candidate ZIPs extract into AudioScribe and are never silently overwritten."""
        package = self.package_fixture()
        output = self.folder / "candidate.zip"
        builder.assemble_zip(package, output)
        with zipfile.ZipFile(output) as archive:
            self.assertTrue(all(name.startswith("AudioScribe/") for name in archive.namelist()))
            self.assertTrue(all(entry.date_time == (1980, 1, 1, 0, 0, 0) for entry in archive.infolist()))
        with self.assertRaises(FileExistsError):
            builder.assemble_zip(package, output)

    def test_reviewed_matching_materials_are_copied_with_upstream_notices(self):
        """Only the supplied inventory files and known upstream notices enter licenses/."""
        materials = self.folder / "vendor/redistribution"
        materials.mkdir(parents=True)
        records = {}
        for role in builder.LICENSE_ROLES:
            path = materials / (role + ".txt")
            path.write_text("reviewed test fixture", encoding="utf-8")
            records[role] = {"reviewed": True, "path": path.name, "sha256": builder.sha256(path)}
        (materials / "manifest.json").write_text(json.dumps(records), encoding="utf-8")
        (materials / "personal.txt").write_text("never copied", encoding="utf-8")
        destination = self.folder / "licenses"
        self.assertEqual(builder.stage_licenses(materials.parent, destination), records)
        for role in builder.SOURCE_ROLES:
            self.assertFalse((destination / records[role]["path"]).exists())
        self.assertFalse((destination / "personal.txt").exists())
        self.assertTrue((destination / "upstream/Python-LICENSE.txt").is_file())
        self.assertTrue((destination / "THIRD-PARTY-NOTICES.txt").is_file())
        self.assertEqual(builder.sha256(destination / "upstream/Inter-OFL.txt"),
                         builder.sha256(builder.ROOT / "packaging/notices/upstream/Inter-OFL.txt"))

    def test_font_and_licence_checks_reject_missing_or_modified_source_and_package_files(self):
        """A fontless, tampered or older local package cannot satisfy the font build checks."""
        manifest = builder.check_configuration()
        for packaged in (False, True):
            directory = self.folder / ("package" if packaged else "source")
            self.font_fixtures(manifest, directory, packaged=packaged)
            builder.check_font_resources(manifest, directory, packaged=packaged)
            for entry in manifest["fonts"]["files"]:
                target = directory / entry["package_path" if packaged else "path"]
                original = target.read_bytes()
                for contents in (None, b"modified"):
                    with self.subTest(packaged=packaged, path=target.name, missing=contents is None):
                        if contents is None:
                            target.unlink()
                        else:
                            target.write_bytes(contents)
                        with self.assertRaisesRegex(ValueError, "Missing input or SHA256 mismatch"):
                            builder.check_font_resources(manifest, directory, packaged=packaged)
                        target.write_bytes(original)

    def test_version_checks_and_records_do_not_claim_release_verification(self):
        """A future builder records observed tool versions and hashes, not independent testing."""
        manifest = builder.check_configuration()
        program = self.folder / "AudioScribe"
        directory = program / "tools"
        directory.mkdir(parents=True)
        for name in ("yt-dlp", "ffmpeg", "ffprobe", "deno"):
            (directory / (name + ".exe")).write_bytes(self.pe64())
        outputs = ["2026.10.26", "ffmpeg version n8.1.3-35-gf1acb0a266", "deno 2.9.8", "ffprobe version n8.1.3-35-gf1acb0a266"]
        with patch.object(builder.subprocess, "run", side_effect=[
            SimpleNamespace(stdout=text) for text in outputs
        ]):
            observed = builder.tool_versions(manifest, directory)
        builder.write_versions(manifest, program, observed, {})
        record = (program / "dependency-versions.txt").read_text(encoding="utf-8")
        self.assertIn("Release verification: NOT PERFORMED", record)
        self.assertIn("File SHA256: tools/ffprobe.exe", record)
        self.assertIn("https://github.com/yt-dlp/yt-dlp/releases/download/2026.10.26/yt-dlp.exe", record)
        self.assertIn("Inter distribution 4.1", record)
        self.assertIn("licenses/upstream/Inter-OFL.txt", record)

    def test_personal_files_and_unexpected_roots_are_excluded(self):
        """Reject settings, cookies, downloads, and development files before writing a ZIP."""
        package = self.package_fixture()
        output = self.folder / "candidate.zip"
        for relative in ("_internal/settings.json", "licenses/cookies.txt", "tools/media.mp4", "_internal/.venv/secret.txt", "personal.txt"):
            with self.subTest(relative=relative):
                path = package / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("private fixture", encoding="utf-8")
                with self.assertRaises(ValueError):
                    builder.assemble_zip(package, output)
                self.assertFalse(output.exists())
                path.unlink()

    def test_build_stops_on_missing_inputs_without_invoking_pyinstaller(self):
        """Even an explicit build request cannot reach subprocesses without verified artifacts."""
        manifest = builder.check_configuration()
        with patch.object(builder, "check_build_host"), \
                patch.object(builder.subprocess, "run", side_effect=AssertionError("Unexpected build")):
            with self.assertRaisesRegex(ValueError, "Missing input"):
                builder.build(manifest, root=self.folder)

    def test_local_build_does_not_require_release_materials_or_create_a_zip(self):
        """Local testing remains possible without bypassing the separate release gate."""
        manifest, vendor = self.tool_fixtures()
        self.font_fixtures(manifest, self.folder)
        vendor.rename(self.folder / "packaging/vendor")
        (self.folder / "README.md").write_text("fixture", encoding="utf-8")

        def fake_notices(destination, root):
            """Supply only a marker for reference notices in the inert build fixture."""
            destination.mkdir()
            (destination / "NOTICE.txt").write_text("local testing only", encoding="utf-8")
            (destination / "upstream").mkdir()
            shutil.copyfile(builder.ROOT / "packaging/notices/upstream/Inter-OFL.txt",
                            destination / "upstream/Inter-OFL.txt")

        def fake_pyinstaller(arguments, **options):
            """Create inert expected output instead of running an actual PyInstaller build."""
            program = Path(arguments[arguments.index("--distpath") + 1]) / "AudioScribe"
            program.mkdir(parents=True)
            (program / "AudioScribe.exe").write_bytes(self.pe64())
            (program / "_internal").mkdir()
            for entry in manifest["fonts"]["files"]:
                if not entry["package_path"].startswith("_internal/"):
                    continue
                target = program / entry["package_path"]
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(builder.ROOT / entry["path"], target)

        with patch.object(builder, "check_build_host"), \
                patch.object(builder, "stage_reference_notices", side_effect=fake_notices), \
                patch.object(builder, "tool_versions", return_value={}), \
                patch.object(builder, "write_versions"), \
                patch.object(builder, "stage_licenses", side_effect=AssertionError("Unexpected release gate in local build")), \
                patch.object(builder.subprocess, "run", side_effect=fake_pyinstaller), redirect_stdout(StringIO()):
            builder.build(manifest, root=self.folder)
        self.assertTrue((self.folder / "dist/AudioScribe/AudioScribe.exe").exists())
        self.assertFalse((self.folder / "dist/AudioScribe-windows-x64.zip").exists())

    def test_release_zip_remains_blocked_by_incomplete_materials(self):
        """A local executable does not authorize redistribution or bypass licence review."""
        (self.folder / "dist/AudioScribe").mkdir(parents=True)
        (self.folder / "build").mkdir()
        with patch.object(builder, "stage_licenses", side_effect=ValueError("Incomplete redistribution inventory")), \
                patch.object(builder, "assemble_zip", side_effect=AssertionError("Unexpected ZIP")):
            with self.assertRaisesRegex(ValueError, "Incomplete redistribution"):
                builder.release_zip({}, root=self.folder, release_id="test-1", repository_url="https://github.com/test/audioscribe")
        self.assertFalse((self.folder / "dist/AudioScribe-windows-x64.zip").exists())

    def release_fixture(self):
        """Prepare tiny reviewed inputs and an inert local build, never real release assets."""
        program = self.package_fixture()
        (self.folder / "dist").mkdir()
        program.rename(self.folder / "dist/AudioScribe")
        program = self.folder / "dist/AudioScribe"
        manifest = builder.check_configuration()
        self.font_fixtures(manifest, program, packaged=True)
        (self.folder / "README.md").write_text("CURRENT README fixture", encoding="utf-8")
        (program / "README.md").write_text("STALE README fixture", encoding="utf-8")
        notices = self.folder / "packaging/notices"
        shutil.copytree(builder.ROOT / "packaging/notices", notices)
        materials = self.folder / "packaging/vendor/redistribution"
        materials.mkdir(parents=True)
        records = {}
        for role in builder.LICENSE_ROLES:
            if role in builder.SOURCE_ROLES:
                relative = f"sources/{role}.tar.xz"
            elif role == "ffmpeg":
                relative = "ffmpeg/NOTICES.html"
            else:
                relative = role + ".txt"
            target = materials / relative
            target.parent.mkdir(exist_ok=True)
            payload = ("SYNTHETIC reviewed fixture " + role).encode()
            if role == "ffmpeg":
                payload = b'<section id="our-explanation"><p><strong>source access:</strong>OLD EMBEDDED LOCATION</p></section><p>UNCHANGED UPSTREAM</p><a href="data:application/octet-stream;base64,TUlU">fixture</a>'
            target.write_bytes(payload)
            records[role] = {"path": relative, "sha256": builder.sha256(target), "reviewed": True}
        (materials / "manifest.json").write_text(json.dumps(records), encoding="utf-8")
        return manifest, program, materials, records

    def run_release_fixture(self, manifest):
        """Exercise actual release assembly with version execution mocked for inert binaries."""
        with patch.object(builder, "tool_versions", return_value={"ffmpeg": "synthetic version"}), redirect_stdout(StringIO()):
            return builder.release_zip(manifest, root=self.folder, release_id="test-1", repository_url="https://github.com/test/audioscribe")

    def test_release_set_separates_sources_and_refreshes_stale_dist_data(self):
        """Rebuild licences/README, preserve source bytes and bind all companions to the ZIP."""
        manifest, program, materials, records = self.release_fixture()
        stale = program / "licenses/sources/stale-source.tar.xz"
        stale.parent.mkdir(parents=True)
        stale.write_bytes(b"stale source must not enter ZIP")
        (program / "licenses/old-notice.txt").write_text("STALE", encoding="utf-8")
        original_notice = (materials / records["ffmpeg"]["path"]).read_bytes()
        output = self.run_release_fixture(manifest)
        assets = json.loads((output / "RELEASE-ASSETS.json").read_text())
        self.assertEqual(len(assets["companions"]), len(builder.SOURCE_ROLES))
        builder.validate_companions(records, output, assets["companions"])
        self.assertTrue(stale.exists())  # Existing local build was not edited.
        with zipfile.ZipFile(output / assets["program"]["filename"]) as archive:
            names = archive.namelist()
            self.assertFalse(any("/licenses/sources/" in n or n.endswith(".tar.xz") for n in names))
            self.assertNotIn("AudioScribe/licenses/old-notice.txt", names)
            self.assertEqual(archive.read("AudioScribe/README.md"), b"CURRENT README fixture")
            data = json.loads(archive.read("AudioScribe/licenses/source-access.json"))
            self.assertEqual(data["release_id"], "test-1")
            self.assertEqual(data["observed_tool_versions"], {"ffmpeg": "synthetic version"})
            self.assertEqual(data["companions"], assets["companions"])
            directions = archive.read("AudioScribe/licenses/SOURCE-ACCESS.txt").decode()
            self.assertIn("ALL matching companions", directions)
            for asset in assets["companions"]:
                self.assertIn(asset["filename"], directions)
                self.assertIn(asset["sha256"], directions)
                self.assertEqual(builder.sha256(output / asset["filename"]), asset["sha256"])
            rendered = archive.read("AudioScribe/licenses/ffmpeg/NOTICES.html")
            self.assertNotIn(b"OLD EMBEDDED LOCATION", rendered)
            self.assertEqual(rendered.split(b"</section>", 1)[1], original_notice.split(b"</section>", 1)[1])
        self.assertEqual((materials / records["ffmpeg"]["path"]).read_bytes(), original_notice)

    def test_every_unreviewed_source_or_notice_role_still_blocks_release(self):
        """Routing sources externally never waives another tool's or runtime's review."""
        manifest, _, materials, records = self.release_fixture()
        for role in builder.LICENSE_ROLES:
            with self.subTest(role=role):
                records[role]["reviewed"] = False
                (materials / "manifest.json").write_text(json.dumps(records), encoding="utf-8")
                with patch.object(builder, "assemble_zip", side_effect=AssertionError("Unexpected ZIP")):
                    with self.assertRaisesRegex(ValueError, "not been reviewed"):
                        self.run_release_fixture(manifest)
                self.assertFalse((self.folder / "dist/releases/test-1").exists())
                records[role]["reviewed"] = True

    def test_missing_or_changed_companion_prevents_final_release_completion(self):
        """A companion lost or tampered after ZIP creation prevents atomic promotion."""
        manifest, _, _, _ = self.release_fixture()
        original_zip = builder.assemble_zip
        for missing in [True, False]:
            def tamper(directory, output):
                """Alter only a freshly staged tiny fixture companion."""
                original_zip(directory, output)
                companion = next(p for p in output.parent.iterdir() if p.name.endswith("ffmpeg-sources.tar.xz"))
                if missing:
                    companion.unlink()
                else:
                    companion.write_bytes(b"tampered fixture")
            with self.subTest(missing=missing), patch.object(builder, "assemble_zip", side_effect=tamper):
                with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
                    self.run_release_fixture(manifest)
            self.assertFalse((self.folder / "dist/releases/test-1").exists())

    def test_missing_or_changed_source_input_blocks_before_any_zip(self):
        """Missing/corrupted reviewed source inputs cannot produce a completed set."""
        manifest, _, materials, records = self.release_fixture()
        path = materials / records["ffmpeg_corresponding_source"]["path"]
        original = path.read_bytes()
        for missing in [False, True]:
            if missing:
                path.unlink()
            else:
                path.write_bytes(b"changed fixture")
            with self.subTest(missing=missing), patch.object(builder, "assemble_zip", side_effect=AssertionError("Unexpected ZIP")):
                with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
                    self.run_release_fixture(manifest)
            self.assertFalse((self.folder / "dist/releases/test-1").exists())
            path.write_bytes(original)

    def test_individually_oversized_source_is_named_and_blocks_release(self):
        """At-limit assets fail explicitly; no splitting or other asset is substituted."""
        manifest, _, materials, records = self.release_fixture()
        role = "ffmpeg_corresponding_source"
        path = materials / records[role]["path"]
        path.write_bytes(b"x" * 256)
        records[role]["sha256"] = builder.sha256(path)
        (materials / "manifest.json").write_text(json.dumps(records), encoding="utf-8")
        with patch.object(builder, "GITHUB_ASSET_LIMIT", 256):
            with self.assertRaisesRegex(ValueError, "ffmpeg-sources.tar.xz.*256 bytes"):
                self.run_release_fixture(manifest)
        self.assertFalse((self.folder / "dist/releases/test-1").exists())

    def test_oversized_program_zip_blocks_entire_set(self):
        """The same per-asset gate covers the program, not only the companions."""
        manifest, _, _, _ = self.release_fixture()
        with patch.object(builder, "GITHUB_ASSET_LIMIT", 1024):
            with self.assertRaisesRegex(ValueError, "windows-x64.zip"):
                self.run_release_fixture(manifest)
        self.assertFalse((self.folder / "dist/releases/test-1").exists())

    def test_program_zip_rejects_sources_even_if_added_after_fresh_staging(self):
        """The final ZIP validator independently rejects an unexpected source archive."""
        package = self.package_fixture()
        (package / "licenses/sneaky.tar.xz").write_bytes(b"fixture")
        with self.assertRaisesRegex(ValueError, "companion assets"):
            builder.assemble_zip(package, self.folder / "unexpected.zip")

    def test_release_reference_rejects_unsafe_or_unspecified_destinations(self):
        """No fabricated or traversal-based release references enter source directions."""
        for release_id, url in [(None, "https://github.com/test/app"), ("../test", "https://github.com/test/app"),
                                ("test-1", None), ("test-1", "https://user:secret@github.com/test/app")]:
            with self.subTest(release_id=release_id), self.assertRaises(ValueError):
                builder.release_reference(release_id, url)


if __name__ == "__main__":
    unittest.main()

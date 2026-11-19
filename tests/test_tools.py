"""Verify source/bundled dependency resolution without launching or downloading tools."""

from contextlib import ExitStack
import json
import os
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from audioscribe.core import jobs, tools
from audioscribe.core.config import Settings
from audioscribe.core.ingest import ingest
from audioscribe.core.metadata import extract_source_info
from audioscribe.core.models import VerificationStatus
from audioscribe.core.verify_audio import verify_media


class ToolResolutionTests(unittest.TestCase):
    """Exercise fake install folders rather than any real dependency installation."""

    def setUp(self):
        """Create isolated paths containing spaces and non-ASCII characters."""
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.program = self.folder / "AudioScribe 音楽 folder"
        self.program.mkdir()
        self.tool_dir = self.program / "tools"
        self.tool_dir.mkdir()
        self.bundle_executable = self.program / "AudioScribe.exe"
        self.source_executable = self.folder / "venv é" / "Scripts" / "python.exe"
        self.source_executable.parent.mkdir(parents=True)

    def make_tool(self, directory, name, *, bundled=False):
        """Create an inert test file; it is never executed as a real program."""
        suffix = ".exe" if bundled or os.name == "nt" else ""
        path = directory / f"{name}{suffix}"
        path.write_bytes(b"inert test fixture")
        path.chmod(0o755)
        return path

    def bundled_context(self):
        """Simulate PyInstaller metadata while making PATH lookup an assertion failure."""
        context = ExitStack()
        context.enter_context(patch.object(tools.sys, "frozen", True, create=True))
        context.enter_context(patch.object(tools.sys, "executable", str(self.bundle_executable)))
        context.enter_context(patch.object(tools.sys, "_MEIPASS", str(self.program / "_internal"), create=True))
        context.enter_context(patch.object(tools.shutil, "which", side_effect=AssertionError("Unexpected PATH fallback")))
        return context

    def source_context(self):
        """Simulate a source Python environment without inheriting developer executable paths."""
        context = ExitStack()
        context.enter_context(patch.object(tools.sys, "frozen", False, create=True))
        context.enter_context(patch.object(tools.sys, "executable", str(self.source_executable)))
        return context

    def test_packaged_resolution_uses_executable_sibling_not_cwd_or_internal(self):
        """All tools resolve beside AudioScribe.exe regardless of unrelated working directories."""
        expected = {
            name: self.make_tool(self.tool_dir, name, bundled=True) for name in tools.TOOL_NAMES
        }
        with self.bundled_context(), patch.object(Path, "cwd", return_value=self.folder / "unrelated"):
            for name, path in expected.items():
                with self.subTest(name=name):
                    self.assertEqual(tools.resolve_tool(name), str(path))

    def test_missing_bundled_tools_never_use_path_even_when_optional(self):
        """Missing helpers always identify the missing bundled file and fresh-ZIP recovery."""
        with self.bundled_context():
            for name in tools.TOOL_NAMES:
                with self.subTest(name=name):
                    with self.assertRaises(tools.ToolNotFoundError) as failure:
                        tools.resolve_tool(name, required=False)
                    self.assertIn(f"{name}.exe", str(failure.exception))
                    self.assertIn("fresh release ZIP", str(failure.exception))
                    self.assertIn(str(self.tool_dir), str(failure.exception))

    def test_source_environment_takes_priority_over_path(self):
        """A virtual environment remains usable without first activating its Scripts path."""
        with self.source_context(), patch.object(tools.shutil, "which") as path_lookup:
            for name in tools.TOOL_NAMES:
                expected = self.make_tool(self.source_executable.parent, name)
                self.assertEqual(tools.resolve_tool(name), str(expected))
            path_lookup.assert_not_called()

    def test_source_interpreter_scripts_subfolder_is_supported(self):
        """A regular Windows Python installation can expose scripts beneath its executable."""
        scripts = self.source_executable.parent / "Scripts"
        scripts.mkdir()
        expected = self.make_tool(scripts, "yt-dlp")
        with self.source_context(), patch.object(tools.shutil, "which") as path_lookup:
            self.assertEqual(tools.resolve_tool("yt-dlp"), str(expected))
            path_lookup.assert_not_called()

    def test_source_path_fallback_returns_absolute_unicode_paths(self):
        """PATH tools are preserved as single absolute arguments, including Unicode and spaces."""
        with self.source_context():
            for name in tools.TOOL_NAMES:
                expected = self.make_tool(self.program, name)
                with self.subTest(name=name), patch.object(tools.shutil, "which", return_value=str(expected)):
                    self.assertEqual(tools.resolve_tool(name), str(expected))

    def test_missing_source_required_and_optional_tools(self):
        """Required tools raise an actionable source error; optional helpers preserve old use."""
        with self.source_context(), patch.object(tools.shutil, "which", return_value=None):
            with self.assertRaisesRegex(tools.ToolNotFoundError, "active Python environment or PATH"):
                tools.resolve_tool("yt-dlp")
            self.assertIsNone(tools.resolve_tool("ffmpeg", required=False))
            self.assertIsNone(tools.resolve_tool("deno", required=False))
            self.make_tool(self.source_executable.parent, "yt-dlp")
            self.assertEqual(tools.yt_dlp_command(), [tools.resolve_tool("yt-dlp")])

    def test_packaged_prefix_checks_each_required_helper(self):
        """No yt-dlp stage can silently omit a missing FFmpeg, FFprobe, or Deno bundle file."""
        for missing in tools.TOOL_NAMES:
            with self.subTest(missing=missing):
                for existing in self.tool_dir.iterdir():
                    existing.unlink()
                for name in tools.TOOL_NAMES:
                    if name != missing:
                        self.make_tool(self.tool_dir, name, bundled=True)
                with self.bundled_context():
                    with self.assertRaisesRegex(tools.ToolNotFoundError, missing):
                        tools.yt_dlp_command()

    def test_source_prefix_forwards_available_ffmpeg_and_deno(self):
        """Source and bundled commands use the same explicit helper options when available."""
        with self.source_context(), patch.object(tools.shutil, "which", return_value=None):
            paths = {
                name: self.make_tool(self.source_executable.parent, name) for name in tools.TOOL_NAMES
            }
            command = tools.yt_dlp_command()
        self.assertEqual(command[0], str(paths["yt-dlp"]))
        self.assertEqual(command[command.index("--ffmpeg-location") + 1], str(paths["ffmpeg"]))
        self.assertEqual(command[command.index("--js-runtimes") + 1], f"deno:{paths['deno']}")

    def test_packaged_commands_forward_paths_through_all_stages(self):
        """Metadata, expansion, audio/video downloads, and verification share bundle resolution."""
        paths = {name: self.make_tool(self.tool_dir, name, bundled=True) for name in tools.TOOL_NAMES}
        media_path = self.folder / "Média 音楽 file.mp4"
        media_path.write_bytes(b"fake media")
        commands = []

        def completed(command, **options):
            """Capture argument arrays and provide metadata, playlist, media, or probe fixtures."""
            commands.append(command)
            if command[0] == str(paths["ffprobe"]):
                stdout = json.dumps({
                    "format": {"duration": "10"},
                    "streams": [{"codec_type": "audio"}, {"codec_type": "video", "width": 640, "height": 480}],
                })
            elif "--flat-playlist" in command:
                stdout = "first\nsecond\n"
            elif "--dump-single-json" in command:
                stdout = json.dumps({"title": "Example"})
            else:
                stdout = str(media_path)
            return CompletedProcess(command, 0, stdout=stdout, stderr="")

        with self.bundled_context(), patch.object(jobs.subprocess, "run", side_effect=completed):
            for media_type in ("audio", "video"):
                result = ingest(
                    ["https://www.youtube.com/playlist?list=example"], str(self.folder),
                    allow_playlist=True, media_type=media_type, settings=Settings(),
                )
                self.assertTrue(result["ok"], result)
        self.assertTrue(any(command[0] == str(paths["ffprobe"]) for command in commands))
        for command in commands:
            self.assertIsInstance(command, list)
            if command[0] == str(paths["ffprobe"]):
                self.assertEqual(command[-1], str(media_path))
            else:
                self.assertEqual(command[0], str(paths["yt-dlp"]))
                self.assertEqual(command[command.index("--ffmpeg-location") + 1], str(paths["ffmpeg"]))
                self.assertEqual(command[command.index("--js-runtimes") + 1], f"deno:{paths['deno']}")
                self.assertIn("--no-js-runtimes", command)

    def test_missing_bundle_helper_surfaces_in_metadata_playlist_and_item_errors(self):
        """Resolution errors retain stable workflow contracts, even with cookies enabled."""
        for name in ("yt-dlp", "ffmpeg", "ffprobe"):
            self.make_tool(self.tool_dir, name, bundled=True)
        with self.bundled_context(), patch.object(jobs.subprocess, "run") as run:
            with self.assertRaisesRegex(tools.ToolNotFoundError, "deno.exe"):
                extract_source_info("https://example.com/video", Settings())
            for url in (
                "https://www.youtube.com/playlist?list=example", "https://example.com/video",
            ):
                with self.subTest(url=url):
                    result = ingest(
                        [url], str(self.folder), allow_playlist=True,
                        settings=Settings(cookies_from_browser="firefox"),
                    )
                    self.assertFalse(result["ok"])
                    displayed = result["errors"] if not result["items"] else result["items"][0]["error"]["message"]
                    self.assertIn("deno.exe", str(displayed))
                    self.assertIn("fresh release ZIP", str(displayed))
                    if result["items"]:
                        self.assertEqual(result["items"][0]["error"]["code"], "INGEST_FAILED")
            run.assert_not_called()

    def test_missing_bundled_ffprobe_returns_structured_verification_failure(self):
        """Verification reports the missing bundled probe without invoking a PATH alternative."""
        media = self.folder / "media.mp3"
        media.write_bytes(b"fake media")
        with self.bundled_context(), patch.object(jobs.subprocess, "run") as run:
            result = verify_media(media)
        self.assertEqual(result.status, VerificationStatus.FAILED)
        self.assertIn("ffprobe.exe", result.errors[0])
        self.assertIn("fresh release ZIP", result.errors[0])
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()

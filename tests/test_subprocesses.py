"""Verify console suppression and unchanged tool output/error contracts without downloads."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from audioscribe.core import jobs, metadata, tools
from audioscribe.core.config import Settings
from audioscribe.core.models import VerificationStatus
from audioscribe.core.verify_audio import verify_media


class ToolSubprocessTests(unittest.TestCase):
    """Check the shared policy and each of its four application call sites."""

    def test_only_frozen_windows_launches_hide_console_windows(self):
        """Source CLI and other platforms do not receive Windows creation flags."""
        for platform, frozen, expected in (
            ("win32", True, {"creationflags": 0x08000000}),
            ("win32", False, {}), ("linux", True, {}), ("linux", False, {}),
        ):
            with self.subTest(platform=platform, frozen=frozen), \
                    patch.object(sys, "platform", platform), \
                    patch.object(sys, "frozen", frozen, create=True), \
                    patch.object(subprocess, "CREATE_NO_WINDOW", 0x08000000, create=True):
                self.assertEqual(tools.subprocess_options(), expected)

    def test_all_stages_keep_output_capture_and_use_the_shared_launch_policy(self):
        """Metadata, expansion, downloading, and verification share the same scoped flag."""
        with TemporaryDirectory() as folder:
            media = Path(folder) / "media.mp3"
            media.write_bytes(b"simulated media")
            for frozen in (False, True):
                with self.subTest(frozen=frozen), \
                        patch.object(sys, "platform", "win32"), \
                        patch.object(sys, "frozen", frozen, create=True), \
                        patch.object(subprocess, "CREATE_NO_WINDOW", 0x08000000, create=True), \
                        patch.object(metadata, "yt_dlp_command", return_value=["yt-dlp"]), \
                        patch.object(jobs, "yt_dlp_command", return_value=["yt-dlp"]), \
                        patch("audioscribe.core.verify_audio.resolve_tool", return_value="ffprobe"), \
                        patch.object(subprocess, "run") as run:
                    calls = []
                    run.return_value = subprocess.CompletedProcess([], 0, stdout='{"title": "Example"}', stderr="diagnostic")
                    self.assertEqual(metadata.extract_source_info("video", Settings()), {"title": "Example"})
                    calls.append(("metadata", run.call_args.kwargs))
                    run.return_value = subprocess.CompletedProcess([], 0, stdout="first\nsecond\n", stderr="diagnostic")
                    urls, error = jobs._expand_playlist_to_video_urls("playlist", Settings())
                    self.assertEqual(len(urls), 2)
                    self.assertIsNone(error)
                    calls.append(("playlist", run.call_args.kwargs))
                    result = subprocess.CompletedProcess([], 0, stdout="captured stdout", stderr="captured stderr")
                    run.return_value = result
                    self.assertIs(jobs._run_download(["yt-dlp"]), result)
                    calls.append(("download", run.call_args.kwargs))
                    run.return_value = subprocess.CompletedProcess([], 0, stdout=json.dumps({
                        "format": {"duration": "10", "bit_rate": "128000"},
                        "streams": [{"codec_type": "audio"}],
                    }), stderr="diagnostic")
                    self.assertEqual(verify_media(media).status, VerificationStatus.OK)
                    calls.append(("verification", run.call_args.kwargs))
                    for stage, options in calls:
                        with self.subTest(stage=stage):
                            self.assertTrue(options["capture_output"])
                            self.assertTrue(options["text"])
                            self.assertEqual(options["encoding"], "utf-8")
                            self.assertEqual(options["errors"], "replace")
                            self.assertEqual(options.get("check", False), stage != "verification")
                            if frozen:
                                self.assertEqual(options["creationflags"], 0x08000000)
                            else:
                                self.assertNotIn("creationflags", options)

    def test_packaged_tool_failures_preserve_captured_error_handling(self):
        """Console suppression does not swallow process errors or discard diagnostics."""
        failure = subprocess.CalledProcessError(1, ["yt-dlp"], output="stdout detail", stderr="stderr detail")
        with patch.object(sys, "platform", "win32"), \
                patch.object(sys, "frozen", True, create=True), \
                patch.object(subprocess, "CREATE_NO_WINDOW", 0x08000000, create=True), \
                patch.object(metadata, "yt_dlp_command", return_value=["yt-dlp"]), \
                patch.object(jobs, "yt_dlp_command", return_value=["yt-dlp"]), \
                patch.object(subprocess, "run", side_effect=failure) as run:
            for operation in (
                lambda: metadata.extract_source_info("video", Settings()),
                lambda: jobs._run_download(["yt-dlp"]),
            ):
                with self.assertRaises(subprocess.CalledProcessError) as raised:
                    operation()
                self.assertIs(raised.exception, failure)
                self.assertEqual(raised.exception.stdout, "stdout detail")
                self.assertEqual(raised.exception.stderr, "stderr detail")
            urls, error = jobs._expand_playlist_to_video_urls("playlist", Settings())
            self.assertEqual(urls, [])
            self.assertEqual(error["message"], "playlist expansion failed")
            self.assertIn("non-zero exit status 1", error["error"])
            run.side_effect = None
            run.return_value = subprocess.CompletedProcess(["ffprobe"], 1, stdout="", stderr="probe failure")
            with TemporaryDirectory() as folder, \
                    patch("audioscribe.core.verify_audio.resolve_tool", return_value="ffprobe"):
                media = Path(folder) / "media.mp3"
                media.write_bytes(b"simulated media")
                result = verify_media(media)
            self.assertEqual(result.status, VerificationStatus.FAILED)
            self.assertEqual(result.errors, ["probe failure"])

    @unittest.skipUnless(sys.platform == "win32", "Windows console creation flags")
    def test_real_windows_child_has_no_console_and_preserves_output_and_exit_errors(self):
        """Check the Win32 console handle with a harmless local Python child, without media URLs."""
        with patch.object(sys, "frozen", True, create=True):
            options = tools.subprocess_options()
        program = (
            "import ctypes,sys; ctypes.windll.kernel32.GetConsoleWindow.restype=ctypes.c_void_p; "
            "print(ctypes.windll.kernel32.GetConsoleWindow() or 0); "
            "print('captured stdout'); sys.stderr.write('captured stderr')"
        )
        completed = subprocess.run(
            [sys.executable, "-c", program], capture_output=True, text=True,
            encoding="utf-8", check=True, **options,
        )
        self.assertEqual(completed.stdout.splitlines(), ["0", "captured stdout"])
        self.assertEqual(completed.stderr, "captured stderr")
        with self.assertRaises(subprocess.CalledProcessError) as failure:
            subprocess.run(
                [sys.executable, "-c", program + "; sys.exit(3)"],
                capture_output=True, text=True, encoding="utf-8", check=True, **options,
            )
        self.assertEqual(failure.exception.returncode, 3)
        self.assertIn("captured stdout", failure.exception.stdout)
        self.assertEqual(failure.exception.stderr, "captured stderr")


if __name__ == "__main__":
    unittest.main()

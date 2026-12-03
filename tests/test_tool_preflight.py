"""Test app-only startup checks with inert tool fixtures, never downloads or real tools."""

from contextlib import contextmanager
import json
from pathlib import Path
from queue import Queue
import subprocess
import sys
from tempfile import TemporaryDirectory
import tkinter as tk
import unittest
from unittest.mock import Mock, patch

from audioscribe.core import tools
from audioscribe import gui
from scripts.build_app_only_candidate import stage_setup_guidance


class PreflightTests(unittest.TestCase):
    """Exercise aggregate failures and argument forwarding in isolated Unicode paths."""

    def setUp(self):
        """Create inert files in a separate space/non-ASCII program folder."""
        temporary = TemporaryDirectory(prefix="AudioScribe café 日本語 ")
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.exe = self.folder / "program folder/AudioScribe.exe"
        self.directory = self.exe.parent / "tools"
        self.directory.mkdir(parents=True)

    @contextmanager
    def packaged(self):
        """Simulate the frozen boundary without creating an actual process."""
        with patch.object(sys, "frozen", True, create=True), \
                patch.object(sys, "executable", str(self.exe)), \
                patch.object(tools, "subprocess_options", return_value={"creationflags": 0x08000000}):
            yield

    def populate(self, names=tools.TOOL_NAMES):
        """Supply nonexecutable fixtures; subprocess.run must always be mocked."""
        for name in names:
            (self.directory / f"{name}.exe").write_bytes(b"inert fixture")

    def test_all_missing_tools_are_reported_together_without_PATH(self):
        """Packaged preflight never borrows another installed tool or stops at the first miss."""
        with self.packaged(), patch.object(tools.shutil, "which") as which, \
                patch.object(tools.subprocess, "run") as run:
            failure = tools.preflight_tools()
        for name in tools.TOOL_NAMES:
            self.assertIn(name + ".exe", failure.summary)
        self.assertIn(str(self.directory), failure.message)
        self.assertIn("TOOL-SETUP.md", failure.message)
        self.assertIn("tools/README.txt", failure.message)
        self.assertIn("Download and extract", failure.message)
        self.assertNotIn("PATH", failure.message)
        self.assertNotIn("packaged mode", failure.message)
        which.assert_not_called()
        run.assert_not_called()

    def test_working_tools_use_safe_bounded_version_commands(self):
        """Space/Unicode paths stay one argument; probes use no URLs/config/cookie sources."""
        self.populate()
        with self.packaged(), patch.object(tools.subprocess, "run", return_value=Mock(returncode=0)) as run:
            self.assertIsNone(tools.preflight_tools())
        self.assertEqual(run.call_count, 4)
        for name, call in zip(tools.TOOL_NAMES, run.call_args_list):
            command = call.args[0]
            self.assertEqual(command[0], str(self.directory / (name + ".exe")))
            self.assertIsInstance(command, list)
            self.assertNotIn("shell", call.kwargs)
            self.assertEqual(call.kwargs["timeout"], 3)
            self.assertEqual(call.kwargs["creationflags"], 0x08000000)
            for stream in ("stdin", "stdout", "stderr"):
                self.assertEqual(call.kwargs[stream], subprocess.DEVNULL)
            if name == "yt-dlp":
                self.assertEqual(command[1:], ["--ignore-config", "--no-cookies", "--no-cookies-from-browser", "--version"])
            else:
                self.assertEqual(command[1:], ["--version"] if name == "deno" else ["-version"])

    def test_missing_failed_nonzero_and_timeout_are_aggregated(self):
        """Continue checking later tools after a failure and never surface raw diagnostics."""
        self.populate(("ffmpeg", "ffprobe", "deno"))
        failures = [OSError("secret cookie/password diagnostic"),
                    subprocess.CompletedProcess([], 1, stdout="secret cookie", stderr="secret password"),
                    subprocess.TimeoutExpired(["secret token"], 3, output="secret cookie")]
        with self.packaged(), patch.object(tools.subprocess, "run", side_effect=failures) as run:
            failure = tools.preflight_tools()
        self.assertEqual(run.call_count, 3)
        self.assertIn("Missing: yt-dlp.exe", failure.summary)
        self.assertIn("Could not start: ffmpeg.exe, ffprobe.exe", failure.summary)
        self.assertIn("Startup timed out: deno.exe", failure.summary)
        self.assertIn("ffprobe.exe and all DLL files from its bin folder", failure.message)
        self.assertNotIn("secret", failure.message)

    def test_nonzero_deno_does_not_get_a_FFmpeg_diagnosis(self):
        """A failed executable is not automatically a missing-FFmpeg-DLL failure."""
        self.populate()
        results = [Mock(returncode=0), Mock(returncode=0), Mock(returncode=0), Mock(returncode=1)]
        with self.packaged(), patch.object(tools.subprocess, "run", side_effect=results):
            failure = tools.preflight_tools()
        self.assertIn("Could not start: deno.exe", failure.summary)
        self.assertNotIn("one possible cause", failure.message)

    def test_source_preflight_is_a_noop_preserving_existing_resolution(self):
        """Do not introduce new mandatory helpers or tool execution for source CLI/GUI."""
        with patch.object(sys, "frozen", False, create=True), patch.object(tools, "resolve_tool") as resolve, \
                patch.object(tools.subprocess, "run") as run:
            self.assertIsNone(tools.preflight_tools())
        resolve.assert_not_called()
        run.assert_not_called()

    def test_existing_but_unlaunchable_tool_is_not_reported_as_a_missing_file(self):
        """FileNotFoundError at CreateProcess may concern a dependency, not the EXE itself."""
        self.populate()
        results = [Mock(returncode=0), FileNotFoundError("private diagnostic"), Mock(returncode=0), Mock(returncode=0)]
        with self.packaged(), patch.object(tools.subprocess, "run", side_effect=results):
            failure = tools.preflight_tools()
        self.assertNotIn("Missing:", failure.summary)
        self.assertIn("Could not start: ffmpeg.exe", failure.summary)
        self.assertNotIn("private diagnostic", failure.message)


class GuiPreflightTests(unittest.TestCase):
    """Keep the worker boundary and existing ingest contracts while preventing job startup."""

    def test_failed_preflight_never_calls_ingest_and_restores_GUI(self):
        """Send safe setup text through the existing queue before any job can be created."""
        window = gui.AudioScribeWindow.__new__(gui.AudioScribeWindow)
        window.messages = Queue()
        failure = tools.ToolSetupFailure("Missing: yt-dlp.exe, deno.exe.", "Complete setup instructions")
        with patch.object(gui, "preflight_tools", return_value=failure), patch.object(gui, "ingest") as ingest:
            window.run_download({"inputs": ["a URL"], "settings": Mock()})
        ingest.assert_not_called()
        tcl = tk.Tcl()
        for name in ("status", "progress_detail", "completed_count"):
            setattr(window, name, tk.StringVar(master=tcl))
        window.busy = True
        window.settings_button, window.download_button, window.media_selector = Mock(), Mock(), Mock()
        window.show_results, window._show_notice, window.root = Mock(), Mock(), Mock()
        window.check_download()
        self.assertFalse(window.busy)
        self.assertEqual(window.status.get(), "Tool setup required")
        self.assertEqual(window.completed_count.get(), "No items started")
        window.settings_button.configure.assert_called_once_with(state=tk.NORMAL)
        window.media_selector.set_enabled.assert_called_once_with(True)
        window.show_results.assert_called_once_with(failure.message)
        window._show_notice.assert_called_once_with("Tool setup required", failure.summary + "\n\nSee Results for setup steps.")

    def test_success_passes_existing_arguments_and_result_unchanged(self):
        """No preflight fields or cookie changes enter the ingest contract."""
        window = gui.AudioScribeWindow.__new__(gui.AudioScribeWindow)
        window.messages = Queue()
        options = {"inputs": ["a URL"], "output_dir": "chosen folder", "settings": Mock()}
        result = {"ok": False, "items": [{"ok": True}, {"ok": False}]}
        with patch.object(gui, "preflight_tools", return_value=None), patch.object(gui, "ingest", return_value=result) as ingest:
            window.run_download(options)
        ingest.assert_called_once_with(**options, on_event=window.queue_progress)
        kind, actual = window.messages.get_nowait()
        self.assertEqual(kind, "result")
        self.assertIs(actual, result)


class SetupDocumentStagingTests(unittest.TestCase):
    """Future local candidates stage setup instructions, never a developer's local tools."""

    def test_only_guidance_files_are_copied(self):
        """Explicit copying cannot accidentally turn user-supplied binaries into a bundled build."""
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "tools").mkdir()
            (root / "tools/README.txt").write_text("setup")
            (root / "tools/yt-dlp.exe").write_bytes(b"must not stage")
            (root / "tools/cookies.txt").write_bytes(b"must not stage")
            (root / "TOOL-SETUP.md").write_text("full guide")
            program = root / "program"
            program.mkdir()
            stage_setup_guidance(program, root=root)
            self.assertEqual([p.name for p in (program / "tools").iterdir()], ["README.txt"])
            self.assertEqual((program / "TOOL-SETUP.md").read_text(), "full guide")

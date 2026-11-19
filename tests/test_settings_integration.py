"""Exercise interface preferences and cookie forwarding without real settings or downloads."""

from dataclasses import replace
import json
import os
from pathlib import Path
from subprocess import CalledProcessError, CompletedProcess
from tempfile import TemporaryDirectory
import tkinter as tk
import unittest
from unittest.mock import Mock, patch

from typer.testing import CliRunner

from audioscribe.cli import app
from audioscribe.core import config, jobs
from audioscribe.core.ingest import ingest
from audioscribe.gui import AudioScribeWindow, SettingsWindow


class SettingsIntegrationTests(unittest.TestCase):
    """Use temporary settings and fake workers for GUI, CLI, and core integration."""

    def setUp(self):
        """Isolate all automatic preference reads/writes and legacy environment values."""
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        environment = patch.dict(os.environ, {
            "LOCALAPPDATA": str(self.folder), "AUDIOSCRIBE_COOKIES_FROM_BROWSER": "",
        })
        environment.start()
        self.addCleanup(environment.stop)
        self.saved = config.SavedSettings(output_dir=str(self.folder / "saved downloads"))
        self.cookies_file = self.folder / "cookies 音楽.txt"
        self.cookies_file.write_text("PRIVATE COOKIE DATA", encoding="utf-8")
        self.runner = CliRunner()

    def invoke_download(self, command="ingest", arguments=()):
        """Capture resolved core options without starting external work."""
        with patch("audioscribe.cli.core_ingest", return_value={"ok": True}) as downloader:
            result = self.runner.invoke(app, [command, "https://example.com/video", *arguments])
        return result, downloader

    def make_window(self):
        """Initialize real Tcl variables without building or opening a desktop window."""
        self.tcl = tk.Tcl()
        with patch.object(AudioScribeWindow, "_configure_window"), \
                patch.object(AudioScribeWindow, "_build_window"):
            window = AudioScribeWindow(self.tcl)
        window._show_notice = Mock()
        window.root = Mock()
        window.urls = Mock()
        window.urls.get.return_value = "https://example.com/video"
        window.download_button = Mock()
        window.settings_button = Mock()
        window.media_selector = Mock()
        window.progress_bar = Mock()
        window.show_results = Mock()
        return window

    def make_settings(self, window):
        """Create real draft variables with fake widgets, without opening any GUI."""
        window.root = self.tcl
        with patch("audioscribe.gui.tk.Toplevel"), patch.object(SettingsWindow, "_build_contents"):
            dialog = SettingsWindow(window)
        window.root = Mock()
        window.settings_window = dialog
        return dialog

    def test_cli_loads_saved_folder_and_cookie_selection_for_both_operations(self):
        """Audio and video commands resolve saved browser cookies identically."""
        config.save_settings(replace(self.saved, cookie_mode="browser", cookies_from_browser="firefox"))
        for command in ("ingest", "video"):
            with self.subTest(command=command):
                result, downloader = self.invoke_download(command, ["--allow-playlist"])
                self.assertEqual(result.exit_code, 0, result.output)
                options = downloader.call_args.kwargs
                self.assertEqual(options["output_dir"], self.saved.output_dir)
                self.assertTrue(options["allow_playlist"])
                self.assertEqual(options["settings"], config.Settings(cookies_from_browser="firefox"))
                if command == "video":
                    self.assertEqual(options["media_type"], "video")

    def test_cli_explicit_none_and_folder_override_saved_and_environment(self):
        """Invocation-only overrides disable cookies without replacing saved preferences."""
        config.save_settings(replace(self.saved, cookie_mode="browser", cookies_from_browser="firefox"))
        original = config.settings_path().read_bytes()
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "edge"}):
            result, downloader = self.invoke_download(arguments=[
                "--cookie-mode", "none", "--output-dir", "one-time folder",
            ])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(downloader.call_args.kwargs["settings"], config.Settings())
        self.assertEqual(downloader.call_args.kwargs["output_dir"], "one-time folder")
        self.assertEqual(config.settings_path().read_bytes(), original)

    def test_cli_explicit_browser_and_file_override_saved_selection(self):
        """Supplying a browser or file implies its mode and overrides saved cookies."""
        config.save_settings(replace(self.saved, cookie_mode="browser", cookies_from_browser="firefox"))
        for arguments, expected in (
            (["--cookies-from-browser", "edge"], config.Settings(cookies_from_browser="edge")),
            (["--cookies-file", str(self.cookies_file)], config.Settings(cookies_file=str(self.cookies_file))),
        ):
            with self.subTest(arguments=arguments):
                result, downloader = self.invoke_download(arguments=arguments)
                self.assertEqual(result.exit_code, 0, result.output)
                self.assertEqual(downloader.call_args.kwargs["settings"], expected)

    def test_legacy_environment_is_used_only_without_saved_cookie_choice(self):
        """Remembering a folder alone preserves environment support; remembered None wins."""
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "firefox:profile"}):
            for saved in (None, self.saved):
                with self.subTest(saved=saved):
                    if saved is not None:
                        config.save_settings(saved)
                    result, downloader = self.invoke_download()
                    self.assertEqual(result.exit_code, 0, result.output)
                    self.assertEqual(
                        downloader.call_args.kwargs["settings"],
                        config.Settings(cookies_from_browser="firefox:profile"),
                    )
            config.save_settings(replace(self.saved, cookie_configured=True))
            result, downloader = self.invoke_download()
            self.assertEqual(result.exit_code, 0, result.output)
            self.assertEqual(downloader.call_args.kwargs["settings"], config.Settings())

    def test_saved_cookie_choice_overrides_environment(self):
        """A saved file selection takes precedence over the legacy browser variable."""
        config.save_settings(replace(self.saved, cookie_mode="file", cookies_file=str(self.cookies_file)))
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "edge"}):
            result, downloader = self.invoke_download()
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(downloader.call_args.kwargs["settings"], config.Settings(cookies_file=str(self.cookies_file)))

    def test_cli_rejects_invalid_active_selections_before_core_work(self):
        """Missing arguments, conflicts, unsupported browsers, and missing files fail early."""
        for arguments in (
            ["--cookie-mode", "browser"], ["--cookie-mode", "file"],
            ["--cookies-from-browser", "unsupported"],
            ["--cookies-file", str(self.folder / "missing")],
            ["--cookie-mode", "none", "--cookies-from-browser", "firefox"],
            ["--cookies-from-browser", "firefox", "--cookies-file", str(self.cookies_file)],
            ["--cookie-mode", "invalid"],
        ):
            with self.subTest(arguments=arguments):
                result, downloader = self.invoke_download(arguments=arguments)
                self.assertEqual(result.exit_code, 2, result.output)
                downloader.assert_not_called()

    def test_inactive_missing_cookie_file_does_not_block_work(self):
        """Only the active cookie mode requires an accessible file."""
        config.save_settings(replace(
            self.saved, cookie_mode="browser", cookies_from_browser="firefox",
            cookies_file=str(self.folder / "missing"),
        ))
        for arguments in ([], ["--cookie-mode", "none"]):
            with self.subTest(arguments=arguments):
                result, downloader = self.invoke_download(arguments=arguments)
                self.assertEqual(result.exit_code, 0, result.output)
                downloader.assert_called_once()

    def test_unreadable_active_cookie_file_is_rejected_without_reading_contents(self):
        """Access validation opens the file but never reads or prints its data."""
        with patch.object(Path, "open", side_effect=PermissionError("denied")):
            with self.assertRaisesRegex(ValueError, "cannot be opened"):
                config.validate_cookie_settings(config.Settings(cookies_file=str(self.cookies_file)))

    def test_gui_loads_saved_values_without_opening_missing_cookie_file(self):
        """Startup loads preferences even when a previously selected file was removed."""
        config.save_settings(replace(
            self.saved, cookie_mode="file", cookies_file=str(self.folder / "missing"),
        ))
        window = self.make_window()
        self.assertEqual(window.output_dir.get(), self.saved.output_dir)
        self.assertEqual(window.cookie_mode.get(), "file")
        self.assertEqual(window.cookies_file.get(), str(self.folder / "missing"))
        window._show_notice.assert_not_called()

    def test_gui_browse_is_temporary_until_remember_as_default(self):
        """Browsing edits drafts; checked Apply remembers the folder for the next launch."""
        config.save_settings(self.saved)
        window = self.make_window()
        dialog = self.make_settings(window)
        selected = str(self.folder / "temporary downloads")
        with patch("audioscribe.gui.filedialog.askdirectory", return_value=selected):
            dialog.choose_folder()
        self.assertEqual(window.output_dir.get(), self.saved.output_dir)
        self.assertEqual(dialog.output_dir.get(), selected)
        self.assertEqual(config.load_saved_settings().output_dir, self.saved.output_dir)
        dialog.remember_folder.set(True)
        dialog.apply()
        self.assertEqual(config.load_saved_settings().output_dir, selected)
        self.assertEqual(self.make_window().output_dir.get(), selected)
        self.assertTrue(config.load_saved_settings().cookie_configured)

    def test_gui_remembers_explicit_none_despite_environment(self):
        """A saved None choice remains None across launches despite legacy cookies."""
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "firefox"}):
            window = self.make_window()
            self.assertEqual(window.cookie_mode.get(), "browser")
            dialog = self.make_settings(window)
            dialog.cookie_mode.set("none")
            dialog.apply()
            self.assertTrue(config.load_saved_settings().cookie_configured)
            self.assertEqual(self.make_window().cookie_mode.get(), "none")
            self.assertEqual(window._selected_cookies(), config.Settings())

    def test_gui_remembers_browser_and_external_file_without_changing_default_folder(self):
        """Explicit cookies survive restart, retaining only the external file path."""
        config.save_settings(self.saved)
        window = self.make_window()
        window.output_dir.set(str(self.folder / "one-time downloads"))
        dialog = self.make_settings(window)
        dialog.cookie_mode.set("browser")
        dialog.cookie_browser.set("firefox")
        dialog.apply()
        self.assertEqual(self.make_window().cookie_browser.get(), "firefox")
        dialog = self.make_settings(window)
        dialog.cookie_mode.set("file")
        with patch("audioscribe.gui.filedialog.askopenfilename", return_value=str(self.cookies_file)):
            dialog.choose_cookies_file()
        self.assertEqual(window.cookie_mode.get(), "browser")
        dialog.apply()
        saved = config.load_saved_settings()
        self.assertEqual(saved.cookie_mode, "file")
        self.assertEqual(saved.cookies_file, str(self.cookies_file))
        self.assertEqual(saved.output_dir, self.saved.output_dir)
        self.assertEqual(self.make_window().cookies_file.get(), str(self.cookies_file))
        self.assertNotIn("PRIVATE COOKIE DATA", config.settings_path().read_text(encoding="utf-8"))

    def test_gui_blocks_incomplete_active_selection_before_worker_starts(self):
        """Browser/file modes require a valid selection, but None ignores inactive paths."""
        window = self.make_window()
        for mode in ("browser", "file"):
            with self.subTest(mode=mode):
                window.cookie_mode.set(mode)
                with patch("audioscribe.gui.Thread") as worker:
                    window.start_download()
                worker.assert_not_called()
                self.assertEqual(window._show_notice.call_args.args[0], "Invalid cookie selection")
                self.assertFalse(window.busy)

    def test_gui_save_failure_shows_notice_and_keeps_current_choices_usable(self):
        """Failed Apply keeps previous active cookies and leaves the editable dialog open."""
        window = self.make_window()
        dialog = self.make_settings(window)
        dialog.cookie_mode.set("browser")
        dialog.cookie_browser.set("firefox")
        with patch("audioscribe.gui.save_settings", side_effect=PermissionError("denied")):
            dialog.apply()
            self.assertEqual(window._show_notice.call_args.args[0], "Settings not saved")
        dialog.window.destroy.assert_not_called()
        self.assertEqual(window.cookie_mode.get(), "none")
        with patch("audioscribe.gui.Thread") as worker:
            window.start_download()
        worker.return_value.start.assert_called_once()
        options = worker.call_args.kwargs["args"][0]
        self.assertEqual(options["settings"], config.Settings())
        self.assertTrue(window.busy)

    def test_gui_folder_save_failure_keeps_current_folder_and_old_default(self):
        """A failed save leaves active and persisted folders unchanged, retaining the draft."""
        config.save_settings(self.saved)
        window = self.make_window()
        chosen = str(self.folder / "chosen")
        dialog = self.make_settings(window)
        dialog.output_dir.set(chosen)
        with patch("audioscribe.gui.save_settings", side_effect=OSError("disk failure")):
            dialog.apply()
        self.assertEqual(window._show_notice.call_args.args[0], "Settings not saved")
        self.assertEqual(window.output_dir.get(), self.saved.output_dir)
        self.assertEqual(dialog.output_dir.get(), chosen)
        self.assertEqual(config.load_saved_settings().output_dir, self.saved.output_dir)

    def test_gui_forwards_none_and_video_playlist_options(self):
        """The worker receives a resolved snapshot alongside existing media/playlist options."""
        window = self.make_window()
        window.media_type.set("video")
        window.allow_playlist.set(True)
        window.cookies_file.set(str(self.folder / "missing"))
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "edge"}), \
                patch("audioscribe.gui.Thread") as worker:
            window.start_download()
        options = worker.call_args.kwargs["args"][0]
        self.assertEqual(options["settings"], config.Settings())
        self.assertEqual(options["media_type"], "video")
        self.assertTrue(options["allow_playlist"])
        self.assertFalse(config.settings_path().exists())

    def test_settings_cancel_escape_and_close_discard_all_drafts(self):
        """Every dismissal path leaves active settings and saved bytes unchanged."""
        config.save_settings(self.saved)
        original = config.settings_path().read_bytes()
        for action in ("cancel", "escape", "close"):
            with self.subTest(action=action):
                window = self.make_window()
                dialog = self.make_settings(window)
                self.assertIsNot(dialog.output_dir, window.output_dir)
                self.assertIsNot(dialog.cookie_mode, window.cookie_mode)
                dialog.output_dir.set(str(self.folder / "draft only"))
                dialog.cookie_mode.set("browser")
                dialog.cookie_browser.set("firefox")
                dialog.cookies_file.set(str(self.cookies_file))
                if action == "escape":
                    dialog.window.bind.call_args.args[1](Mock())
                elif action == "close":
                    dialog.window.protocol.call_args.args[1]()
                else:
                    dialog.cancel()
                self.assertEqual(window.output_dir.get(), self.saved.output_dir)
                self.assertEqual(window.cookie_mode.get(), "none")
                self.assertEqual(window.cookie_browser.get(), "")
                self.assertEqual(window.cookies_file.get(), "")
                self.assertEqual(window.saved_settings, self.saved)
                self.assertIsNone(window.settings_window)
                dialog.window.destroy.assert_called_once()
                self.assertEqual(config.settings_path().read_bytes(), original)

    def test_unchecked_apply_uses_session_folder_and_retains_saved_default(self):
        """Applying a one-time folder does not replace the folder used by the next launch."""
        config.save_settings(self.saved)
        window = self.make_window()
        dialog = self.make_settings(window)
        chosen = str(self.folder / "session folder")
        dialog.output_dir.set(chosen)
        dialog.remember_folder.set(False)
        dialog.apply()
        self.assertEqual(window.output_dir.get(), chosen)
        self.assertEqual(window.saved_settings.output_dir, self.saved.output_dir)
        self.assertEqual(config.load_saved_settings().output_dir, self.saved.output_dir)
        self.assertIsNone(window.settings_window)
        reopened = self.make_settings(window)
        self.assertFalse(reopened.remember_folder.get())
        reopened.cancel()
        restarted = self.make_window()
        self.assertEqual(restarted.output_dir.get(), self.saved.output_dir)
        self.assertTrue(self.make_settings(restarted).remember_folder.get())
        payload = json.loads(config.settings_path().read_text(encoding="utf-8"))
        self.assertNotIn("remember_folder", payload)

    def test_remember_checkbox_is_derived_from_folder_locations(self):
        """The checkbox reflects matching active/default paths, not a persisted flag."""
        config.save_settings(self.saved)
        window = self.make_window()
        for folder, expected in (
            (self.saved.output_dir, True),
            (self.saved.output_dir + "/.", True),
            (str(self.folder / "another folder"), False),
        ):
            with self.subTest(folder=folder):
                window.output_dir.set(folder)
                dialog = self.make_settings(window)
                self.assertEqual(dialog.remember_folder.get(), expected)
                dialog.cancel()

    def test_cookie_control_visibility_preserves_inactive_drafts_without_saving(self):
        """Mode changes only show/hide the appropriate controls without applying anything."""
        config.save_settings(self.saved)
        original = config.settings_path().read_bytes()
        window = self.make_window()
        dialog = self.make_settings(window)
        dialog.browser_controls = Mock()
        dialog.file_controls = Mock()
        dialog.cookie_browser.set("firefox")
        missing_file = str(self.folder / "not present.txt")
        dialog.cookies_file.set(missing_file)
        with patch("audioscribe.gui.save_settings", side_effect=AssertionError("Unexpected save")), \
                patch("audioscribe.gui.validate_cookie_settings", side_effect=AssertionError("Unexpected validation")):
            for mode in ("browser", "file", "none", "browser"):
                with self.subTest(mode=mode):
                    dialog.browser_controls.reset_mock()
                    dialog.file_controls.reset_mock()
                    dialog.cookie_mode.set(mode)
                    dialog._update_cookie_controls()
                    for controls, expected in ((dialog.browser_controls, "browser"), (dialog.file_controls, "file")):
                        if mode == expected:
                            controls.grid.assert_called_once()
                            controls.grid_remove.assert_not_called()
                        else:
                            controls.grid_remove.assert_called_once()
                            controls.grid.assert_not_called()
                    self.assertEqual(dialog.cookie_browser.get(), "firefox")
                    self.assertEqual(dialog.cookies_file.get(), missing_file)
        self.assertEqual(window.cookie_mode.get(), "none")
        self.assertEqual(config.settings_path().read_bytes(), original)

    def test_apply_validates_only_active_cookie_mode(self):
        """None and Browser apply successfully even with a missing inactive cookies file."""
        for mode in ("none", "browser"):
            with self.subTest(mode=mode):
                config.save_settings(self.saved)
                window = self.make_window()
                dialog = self.make_settings(window)
                dialog.cookie_mode.set(mode)
                dialog.cookie_browser.set("firefox")
                missing_file = str(self.folder / "missing.txt")
                dialog.cookies_file.set(missing_file)
                dialog.apply()
                window._show_notice.assert_not_called()
                dialog.window.destroy.assert_called_once()
                self.assertEqual(window.cookie_mode.get(), mode)
                self.assertEqual(window.cookie_browser.get(), "firefox")
                self.assertEqual(window.cookies_file.get(), missing_file)
                self.assertEqual(config.load_saved_settings().cookies_file, missing_file)

    def test_apply_none_preserves_inactive_legacy_browser_profile(self):
        """An explicit None choice disables cookies without discarding the displayed profile."""
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "firefox:profile"}):
            window = self.make_window()
            dialog = self.make_settings(window)
            dialog.cookie_mode.set("none")
            dialog.apply()
            self.assertEqual(window._selected_cookies(), config.Settings())
            self.assertEqual(config.load_saved_settings().cookies_from_browser, "firefox:profile")
            self.assertEqual(self.make_window().cookie_mode.get(), "none")

    def test_invalid_settings_apply_does_not_save_or_change_active_values(self):
        """Invalid folders and incomplete active cookie choices leave the dialog open."""
        config.save_settings(self.saved)
        original = config.settings_path().read_bytes()
        for folder, mode, browser, cookies_file in (
            ("  ", "none", "", ""),
            (str(self.cookies_file), "none", "", ""),
            (self.saved.output_dir, "browser", "", ""),
            (self.saved.output_dir, "file", "", str(self.folder / "missing.txt")),
        ):
            with self.subTest(folder=folder, mode=mode):
                window = self.make_window()
                dialog = self.make_settings(window)
                dialog.output_dir.set(folder)
                dialog.cookie_mode.set(mode)
                dialog.cookie_browser.set(browser)
                dialog.cookies_file.set(cookies_file)
                with patch("audioscribe.gui.save_settings") as save:
                    dialog.apply()
                save.assert_not_called()
                self.assertEqual(window._show_notice.call_args.args[0], "Invalid settings")
                self.assertEqual(window.output_dir.get(), self.saved.output_dir)
                self.assertEqual(window.cookie_mode.get(), "none")
                self.assertEqual(window.saved_settings, self.saved)
                dialog.window.destroy.assert_not_called()
                self.assertEqual(config.settings_path().read_bytes(), original)

    def test_settings_reopening_focuses_existing_window_and_busy_open_is_ignored(self):
        """The application creates a single Settings dialog and never opens it during work."""
        window = self.make_window()
        with patch("audioscribe.gui.SettingsWindow") as constructor:
            window.open_settings()
            existing = constructor.return_value
            existing.window.winfo_exists.return_value = True
            window.open_settings()
            constructor.assert_called_once_with(window)
            existing.focus.assert_called_once()
            window.busy = True
            window.open_settings()
            existing.focus.assert_called_once()
            constructor.assert_called_once()

    def test_download_disables_settings_and_never_saves_preferences(self):
        """Download uses only applied settings; completion restores Settings access."""
        window = self.make_window()
        with patch("audioscribe.gui.save_settings", side_effect=AssertionError("Unexpected save")), \
                patch("audioscribe.gui.Thread"):
            window.start_download()
            window.settings_button.configure.assert_called_with(state=tk.DISABLED)
            self.assertTrue(window.busy)
            window.messages.put(("result", {"ok": True, "items": []}))
            window.check_download()
        window.settings_button.configure.assert_called_with(state=tk.NORMAL)
        self.assertFalse(window.busy)
        self.assertFalse(config.settings_path().exists())

    def test_core_calls_ignore_saved_preferences_and_respect_explicit_none(self):
        """Direct core use retains environment fallback without loading desktop preferences."""
        config.save_settings(replace(self.saved, cookie_mode="file", cookies_file=str(self.cookies_file)))
        fake_result = {"ok": False, "message": "simulated", "verification": {"status": "failed"}}
        with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": "edge"}), \
                patch.object(config, "load_saved_settings", side_effect=AssertionError("Unexpected preferences read")), \
                patch.object(jobs, "_process_one_url", return_value=fake_result) as processor:
            ingest(["https://example.com/video"], str(self.folder / "core output"))
            self.assertEqual(processor.call_args.kwargs["settings"], config.Settings(cookies_from_browser="edge"))
            ingest(["https://example.com/video"], str(self.folder / "core output"), settings=config.Settings())
            self.assertEqual(processor.call_args.kwargs["settings"], config.Settings())

    def test_cookie_tool_failures_do_not_expose_raw_cookie_data(self):
        """Malformed cookie-file lines in tool errors never reach public result details."""
        settings = config.Settings(cookies_file=str(self.cookies_file))
        for failure in (
            CalledProcessError(1, ["yt-dlp"], output="PRIVATE COOKIE DATA", stderr="PRIVATE COOKIE DATA"),
            RuntimeError("PRIVATE COOKIE DATA"),
        ):
            with self.subTest(failure=type(failure).__name__):
                with patch.object(jobs.subprocess, "run", side_effect=failure):
                    result = ingest(
                        ["https://example.com/video"], str(self.folder), settings=settings,
                    )
                    urls, debug = jobs._expand_playlist_to_video_urls(
                        "https://www.youtube.com/playlist?list=example", settings,
                    )
                self.assertFalse(result["ok"])
                self.assertEqual(urls, [])
                self.assertNotIn("PRIVATE COOKIE DATA", json.dumps(result))
                self.assertNotIn("PRIVATE COOKIE DATA", json.dumps(debug))

    def test_cookies_are_forwarded_through_all_stages_for_all_four_operations(self):
        """Real workflow assembly uses identical cookie flags for metadata, expansion, and media."""
        for media_type in ("audio", "video"):
            for playlist in (False, True):
                for settings in (
                    config.Settings(), config.Settings(cookies_from_browser="firefox"),
                    config.Settings(cookies_file=str(self.cookies_file)),
                ):
                    with self.subTest(media_type=media_type, playlist=playlist, settings=settings):
                        commands = []
                        destination = self.folder / ("example.mp3" if media_type == "audio" else "example.mp4")

                        def subprocess_result(command, **options):
                            """Simulate tool output and local media without network access."""
                            commands.append(command)
                            if "--flat-playlist" in command:
                                stdout = "first\nsecond\n"
                            elif "--dump-single-json" in command:
                                stdout = json.dumps({"title": "Example"})
                            else:
                                destination.write_bytes(b"simulated media")
                                stdout = str(destination)
                            return CompletedProcess(command, 0, stdout=stdout, stderr="")

                        url = "https://www.youtube.com/playlist?list=example" if playlist else "https://www.youtube.com/watch?v=first"
                        with patch.object(jobs.subprocess, "run", side_effect=subprocess_result), \
                                patch.object(jobs, "_run_and_normalize_verification", return_value={"status": "ok"}):
                            result = ingest(
                                [url], str(self.folder), allow_playlist=True,
                                media_type=media_type, settings=settings,
                            )
                        self.assertTrue(result["ok"], result)
                        self.assertEqual(len(result["items"]), 2 if playlist else 1)
                        self.assertEqual(sum("--flat-playlist" in command for command in commands), int(playlist))
                        self.assertTrue(any("--dump-single-json" in command for command in commands))
                        for command in commands:
                            self.assertIn("--ignore-config", command)
                            self.assertIn("--no-cookies", command)
                            self.assertIn("--no-cookies-from-browser", command)
                            self.assertEqual("--cookies-from-browser" in command, bool(settings.cookies_from_browser))
                            self.assertEqual("--cookies" in command, bool(settings.cookies_file))
                            if settings.cookies_from_browser:
                                self.assertEqual(command[command.index("--cookies-from-browser") + 1], "firefox")
                            if settings.cookies_file:
                                self.assertEqual(command[command.index("--cookies") + 1], str(self.cookies_file))
                                self.assertNotIn("youtube:player_client=android", command)


if __name__ == "__main__":
    unittest.main()

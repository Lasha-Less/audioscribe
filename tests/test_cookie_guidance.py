"""Verify focused cookie guidance without accessing real browsers, cookies, or networks."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from subprocess import CalledProcessError, CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from audioscribe.core import jobs
from audioscribe.core.config import Settings
from audioscribe.core.cookie_guidance import (
    BROWSER_GUIDANCE, INVALID_GUIDANCE, cookie_failure_guidance,
)
from audioscribe.core.ingest import ingest
from audioscribe.storage.memory_job_store import InMemoryJobStore
from audioscribe.gui import AudioScribeWindow


class CookieGuidanceTests(unittest.TestCase):
    """Recognize specific diagnostics while leaving unrelated failures unclassified."""

    def test_recognizes_browser_access_extraction_and_decryption_failures(self):
        """Known browser database and decryption messages produce fixed browser advice."""
        for diagnostic in (
            "ERROR: Could not copy Chrome cookie database.",
            "ERROR: could not find firefox cookies database in private/path",
            "ERROR: Failed to decrypt with DPAPI.",
            "ERROR: failed to decrypt cookie (AES-GCM) because the MAC check failed",
            "ERROR: Unable to extract browser cookies",
            "ERROR: cookie database is locked",
            "ERROR: Permission denied: Chrome Cookies",
        ):
            with self.subTest(diagnostic=diagnostic):
                advice = cookie_failure_guidance(Settings(cookies_from_browser="edge"), stderr=diagnostic)
                self.assertEqual(advice, BROWSER_GUIDANCE)
                self.assertIn("Firefox", advice)
                self.assertIn("may not work", advice)

    def test_recognizes_invalid_expired_and_malformed_cookies(self):
        """Explicit invalid-cookie evidence produces refresh/source advice for either mode."""
        for settings in (Settings(cookies_from_browser="firefox"), Settings(cookies_file="external.txt")):
            for diagnostic in (
                "ERROR: The provided YouTube account cookies are no longer valid.",
                "ERROR: Cookies have expired or been rotated.",
                "ERROR: Invalid authentication cookies",
                "ERROR: cookies file must be Netscape formatted, not JSON.",
                "ERROR: 'private.txt' does not look like a Netscape format cookies file",
                "ERROR: invalid Netscape format cookies file 'private.txt': 'SECRET'",
                "ERROR: cookies file is malformed",
                "WARNING: skipping cookie file entry due to invalid length 4: SECRET",
            ):
                with self.subTest(settings=settings, diagnostic=diagnostic):
                    self.assertEqual(cookie_failure_guidance(settings, stderr=diagnostic), INVALID_GUIDANCE)

    def test_unrelated_failures_do_not_get_cookie_guidance(self):
        """Network, unavailable content, tool, conversion, and generic auth errors stay distinct."""
        for settings in (Settings(cookies_from_browser="firefox"), Settings(cookies_file="external.txt")):
            for diagnostic in (
                "ERROR: HTTP Error 403: Forbidden",
                "ERROR: HTTP Error 401: Unauthorized",
                "ERROR: Unable to download webpage: connection timed out",
                "ERROR: Temporary failure in name resolution",
                "ERROR: Video unavailable. This video is private.",
                "ERROR: Sign in to confirm you're not a bot. Use --cookies-from-browser or --cookies.",
                "ERROR: ffmpeg not found. Please install it.",
                "ERROR: Postprocessing: audio conversion failed",
                "ERROR: Unable to extract video title",
                "ERROR: Permission denied: output.mp3",
                "ERROR: yt-dlp: unrecognized arguments: --invalid-option",
            ):
                with self.subTest(settings=settings, diagnostic=diagnostic):
                    self.assertIsNone(cookie_failure_guidance(settings, stderr=diagnostic))

    def test_cookie_warning_does_not_relabel_unrelated_terminal_error(self):
        """Incidental cookie warnings do not change the diagnosis of later conversion failures."""
        diagnostic = "WARNING: failed to decrypt cookie\nERROR: Postprocessing: conversion failed"
        self.assertIsNone(cookie_failure_guidance(Settings(cookies_from_browser="edge"), stderr=diagnostic))

    def test_no_cookie_mode_does_not_suggest_browser_changes(self):
        """Cookie-related text cannot activate guidance when no cookie source is selected."""
        self.assertIsNone(cookie_failure_guidance(Settings(), stderr="ERROR: Cookies have expired"))

    def test_browser_diagnosis_requires_browser_mode(self):
        """A file selection is not diagnosed as browser extraction failure."""
        self.assertIsNone(cookie_failure_guidance(
            Settings(cookies_file="external.txt"), stderr="ERROR: Failed to decrypt with DPAPI",
        ))

    def test_complete_diagnostics_are_classified_before_suppression(self):
        """Evidence outside the former 400-character tail still produces only safe advice."""
        failure = CalledProcessError(
            1, ["yt-dlp"], output=b"PRIVATE_COOKIE_VALUE",
            stderr=b"ERROR: Failed to decrypt with DPAPI\n" + b"PRIVATE_COOKIE_VALUE\n" * 100,
        )
        debug = jobs._tool_debug(Settings(cookies_from_browser="edge"), error=failure)
        self.assertEqual(debug["guidance"], BROWSER_GUIDANCE)
        self.assertNotIn("PRIVATE_COOKIE_VALUE", json.dumps(debug))

    def test_command_paths_are_not_treated_as_diagnostics(self):
        """A command argument containing cookie-like words is not evidence of cookie failure."""
        failure = CalledProcessError(1, ["yt-dlp", "--cookies", "expired cookies.txt"])
        self.assertIsNone(cookie_failure_guidance(Settings(cookies_file="external.txt"), error=failure))


class CookieGuidanceWorkflowTests(unittest.TestCase):
    """Verify safe guidance reaches existing results, warnings, events, and storage."""

    def setUp(self):
        """Use a temporary output folder and explicit settings, never user preferences."""
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.settings = Settings(cookies_from_browser="edge")
        self.store = InMemoryJobStore()
        self.events = []
        self.commands = []

    def run_workflow(self, stage, diagnostic, *, media_type="audio", urls=None, successful_warning=False):
        """Simulate one diagnostic stage while exercising real command assembly and contracts."""
        destination = self.folder / ("media.mp4" if media_type == "video" else "media.mp3")

        def simulate(command, **options):
            """Return fake tool output or raise a failure with captured private diagnostics."""
            self.commands.append(command)
            current_stage = (
                "playlist" if "--flat-playlist" in command
                else "metadata" if "--dump-single-json" in command else "download"
            )
            selected_stage = current_stage == stage
            if selected_stage and not successful_warning:
                raise CalledProcessError(1, command, output="PRIVATE_COOKIE_VALUE", stderr=diagnostic)
            if current_stage == "metadata":
                stdout = json.dumps({"title": "Example"})
            elif current_stage == "playlist":
                stdout = "first\nsecond\n"
            else:
                destination.write_bytes(b"simulated media")
                stdout = str(destination)
            return CompletedProcess(command, 0, stdout=stdout, stderr=diagnostic if selected_stage else "")

        inputs = urls or [
            "https://www.youtube.com/playlist?list=example" if stage == "playlist"
            else "https://www.youtube.com/watch?v=example",
        ]
        output = StringIO()
        with patch.object(jobs.subprocess, "run", side_effect=simulate), \
                patch.object(jobs, "_run_and_normalize_verification", side_effect=lambda *args, **options: {
                    "status": "ok", "warnings": [], "errors": [],
                }), redirect_stdout(output), redirect_stderr(output), self.assertNoLogs():
            result = ingest(
                inputs, str(self.folder), media_type=media_type, settings=self.settings,
                allow_playlist=True, store=self.store, on_event=self.events.append,
            )
        self.assertNotIn("PRIVATE_COOKIE_VALUE", json.dumps(result))
        self.assertNotIn("PRIVATE_COOKIE_VALUE", json.dumps(self.events))
        self.assertNotIn("PRIVATE_COOKIE_VALUE", output.getvalue())
        for item in self.store.list_items(result["job_id"]):
            self.assertNotIn("PRIVATE_COOKIE_VALUE", str(item))
        return result

    def test_browser_guidance_reaches_all_three_stages(self):
        """Metadata retains nonfatal warnings; playlist/download failures expose safe advice."""
        for media_type in ("audio", "video"):
            for stage in ("metadata", "playlist", "download"):
                with self.subTest(media_type=media_type, stage=stage):
                    result = self.run_workflow(
                        stage, "ERROR: Failed to decrypt with DPAPI\nPRIVATE_COOKIE_VALUE",
                        media_type=media_type,
                    )
                    self.assertIn(BROWSER_GUIDANCE, json.dumps(result))
                    if stage == "metadata":
                        self.assertTrue(result["ok"])
                        self.assertEqual(result["items"][0]["status"], "warning")
                        self.assertIn(BROWSER_GUIDANCE, result["items"][0]["warnings"][0])
                    elif stage == "playlist":
                        self.assertFalse(result["ok"])
                        self.assertEqual(result["items"], [])
                        self.assertIn(BROWSER_GUIDANCE, result["errors"][0])
                    else:
                        self.assertFalse(result["ok"])
                        error = result["items"][0]["error"]
                        self.assertEqual(error["code"], "INGEST_FAILED")
                        self.assertEqual(error["message"], BROWSER_GUIDANCE)

    def test_invalid_cookie_guidance_reaches_all_stages_for_both_sources(self):
        """Explicit invalid-cookie evidence behaves consistently for browser and file cookies."""
        cookies_file = self.folder / "cookies.txt"
        cookies_file.write_text("fake data", encoding="utf-8")
        for settings in (self.settings, Settings(cookies_file=str(cookies_file))):
            self.settings = settings
            for stage in ("metadata", "playlist", "download"):
                with self.subTest(settings=settings, stage=stage):
                    result = self.run_workflow(
                        stage, "ERROR: The provided YouTube account cookies are no longer valid\nPRIVATE_COOKIE_VALUE",
                    )
                    self.assertIn(INVALID_GUIDANCE, json.dumps(result))

    def test_unrelated_failures_remain_unclassified_at_all_stages(self):
        """Cookie-enabled workflows do not mislabel other tool failures as browser problems."""
        for stage in ("metadata", "playlist", "download"):
            for diagnostic in (
                "ERROR: connection timed out", "ERROR: Video unavailable",
                "ERROR: ffmpeg not found", "ERROR: Postprocessing: conversion failed",
            ):
                with self.subTest(stage=stage, diagnostic=diagnostic):
                    result = self.run_workflow(stage, diagnostic)
                    self.assertNotIn(BROWSER_GUIDANCE, json.dumps(result))
                    self.assertNotIn(INVALID_GUIDANCE, json.dumps(result))
                    self.assertEqual(result["ok"], stage == "metadata")

    def test_successful_metadata_and_download_cookie_warnings_are_safe(self):
        """A tool's expired-cookie warning does not turn successful media into a failed item."""
        for stage in ("metadata", "download"):
            with self.subTest(stage=stage):
                result = self.run_workflow(
                    stage, "WARNING: Cookies have expired\nPRIVATE_COOKIE_VALUE", successful_warning=True,
                )
                self.assertTrue(result["ok"])
                self.assertEqual(result["items"][0]["status"], "warning")
                self.assertIn(INVALID_GUIDANCE, json.dumps(result["items"][0]["warnings"]))

    def test_cookie_warning_does_not_relabel_conversion_failure_in_workflow(self):
        """Mixed diagnostics retain the download failure without browser advice."""
        result = self.run_workflow(
            "download", "WARNING: failed to decrypt cookie\nERROR: Postprocessing: conversion failed",
        )
        self.assertFalse(result["ok"])
        self.assertEqual(result["items"][0]["error"]["message"], "yt-dlp failed")
        self.assertNotIn(BROWSER_GUIDANCE, json.dumps(result))

    def test_partial_failure_contract_and_progress_are_preserved(self):
        """One cookie failure leaves the other item successful, with unchanged counters/events."""
        destination = self.folder / "success.mp3"
        destination.write_bytes(b"fake media")
        failure = CalledProcessError(
            1, ["yt-dlp"], stderr="ERROR: Could not copy Chrome cookie database. PRIVATE_COOKIE_VALUE",
        )
        with patch.object(jobs, "extract_source_info", return_value={"title": "Example"}), \
                patch.object(jobs, "_run_download", side_effect=[
                    failure, CompletedProcess(["yt-dlp"], 0, stdout=str(destination), stderr=""),
                ]), patch.object(jobs, "_run_and_normalize_verification", return_value={"status": "ok"}):
            result = ingest(
                ["https://example.com/first", "https://example.com/second"], str(self.folder),
                settings=self.settings, store=self.store, on_event=self.events.append,
            )
        self.assertFalse(result["ok"])
        self.assertEqual([item["ok"] for item in result["items"]], [False, True])
        self.assertEqual(result["items"][0]["error"]["code"], "INGEST_FAILED")
        self.assertIsNone(result["items"][1]["error"])
        job = self.store.get_job(result["job_id"])
        self.assertEqual((job.total, job.succeeded, job.failed), (2, 1, 1))
        terminal_events = [event for event in self.events if event.get("item_index") and event["stage"] in ("finished", "failed")]
        self.assertEqual([event["completed_items"] for event in terminal_events], [1, 2])
        self.assertNotIn("PRIVATE_COOKIE_VALUE", json.dumps(result))

    def displayed_result(self, result):
        """Capture the actual results formatter without opening a GUI or reading preferences."""
        window = AudioScribeWindow.__new__(AudioScribeWindow)
        window.total_items = 0
        window.status = Mock()
        window.progress_detail = Mock()
        window.completed_count = Mock()
        window.show_results = Mock()
        window.display_result(result)
        return window.show_results.call_args.args[0]

    def test_matching_metadata_and_download_failures_display_guidance_once(self):
        """Both cookie categories keep the download error and distinct metadata warnings."""
        for diagnostic, guidance in (
            ("ERROR: Cookies have expired", INVALID_GUIDANCE),
            ("ERROR: Failed to decrypt with DPAPI", BROWSER_GUIDANCE),
        ):
            with self.subTest(guidance=guidance):
                failure = CalledProcessError(1, ["yt-dlp"], stderr=diagnostic)

                def metadata_failure(url, settings, *, on_warning):
                    """Retain a separate warning before reporting the shared cookie failure."""
                    on_warning("Distinct metadata warning")
                    raise failure

                with patch.object(jobs, "extract_source_info", side_effect=metadata_failure), \
                        patch.object(jobs, "_run_download", side_effect=failure):
                    result = ingest(["https://example.com/video"], str(self.folder), settings=self.settings)
                item = result["items"][0]
                self.assertEqual(item["error"]["code"], "INGEST_FAILED")
                self.assertEqual(item["error"]["message"], guidance)
                self.assertEqual(item["warnings"], ["Distinct metadata warning"])
                displayed = self.displayed_result(result)
                self.assertEqual(displayed.count(guidance), 1)
                self.assertIn("Distinct metadata warning", displayed)

    def test_matching_successful_stage_warnings_display_guidance_once(self):
        """Successful downloads keep one advisory plus unrelated metadata/quality warnings."""
        destination = self.folder / "success.mp3"
        destination.write_bytes(b"fake media")
        for diagnostic, guidance in (
            ("WARNING: Cookies have expired", INVALID_GUIDANCE),
            ("WARNING: failed to decrypt cookie", BROWSER_GUIDANCE),
        ):
            with self.subTest(guidance=guidance):
                def metadata_warning(url, settings, *, on_warning):
                    """Simulate metadata guidance and a distinct warning before media succeeds."""
                    on_warning(f"Metadata lookup: {guidance}")
                    on_warning("Distinct metadata warning")
                    return {"title": "Example"}

                with patch.object(jobs, "extract_source_info", side_effect=metadata_warning), \
                        patch.object(jobs, "_run_download", return_value=CompletedProcess(
                            ["yt-dlp"], 0, stdout=str(destination), stderr=diagnostic,
                        )), patch.object(jobs, "_run_and_normalize_verification", side_effect=lambda *args, **options: {
                            "status": "warning", "warnings": ["Low bitrate"], "errors": [],
                        }):
                    result = ingest(["https://example.com/video"], str(self.folder), settings=self.settings)
                self.assertTrue(result["ok"])
                item = result["items"][0]
                self.assertIsNone(item["error"])
                self.assertEqual(item["warnings"], [
                    "Low bitrate", f"Metadata lookup: {guidance}", "Distinct metadata warning",
                ])
                displayed = self.displayed_result(result)
                self.assertEqual(displayed.count(guidance), 1)
                self.assertIn("Low bitrate", displayed)
                self.assertIn("Distinct metadata warning", displayed)

    def test_distinct_metadata_and_download_cookie_problems_are_preserved(self):
        """An expired-cookie error does not suppress a different metadata browser-access warning."""
        with patch.object(jobs, "extract_source_info", side_effect=CalledProcessError(
            1, ["yt-dlp"], stderr="ERROR: Failed to decrypt with DPAPI",
        )), patch.object(jobs, "_run_download", side_effect=CalledProcessError(
            1, ["yt-dlp"], stderr="ERROR: Cookies have expired",
        )):
            result = ingest(["https://example.com/video"], str(self.folder), settings=self.settings)
        self.assertEqual(result["items"][0]["warnings"], [f"Metadata lookup: {BROWSER_GUIDANCE}"])
        displayed = self.displayed_result(result)
        self.assertEqual(displayed.count(BROWSER_GUIDANCE), 1)
        self.assertEqual(displayed.count(INVALID_GUIDANCE), 1)

    def test_guidance_deduplication_is_scoped_to_each_item(self):
        """The same guidance is still shown for each separately failed item."""
        failure = CalledProcessError(1, ["yt-dlp"], stderr="ERROR: Cookies have expired")
        with patch.object(jobs, "extract_source_info", side_effect=failure), \
                patch.object(jobs, "_run_download", side_effect=failure):
            result = ingest(
                ["https://example.com/first", "https://example.com/second"],
                str(self.folder), settings=self.settings,
            )
        self.assertEqual(len(result["items"]), 2)
        self.assertEqual(self.displayed_result(result).count(INVALID_GUIDANCE), 2)


if __name__ == "__main__":
    unittest.main()

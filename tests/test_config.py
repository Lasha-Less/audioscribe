"""Verify saved preferences without touching the user's settings or cookie data."""

import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from audioscribe.core import config


class SavedSettingsTests(unittest.TestCase):
    """Exercise persistence, independent field recovery, and reported save failures."""

    def setUp(self):
        """Use an isolated preferences directory and predictable default folder."""
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.path = self.folder / "preferences" / "settings.json"
        self.downloads = self.folder / "Downloads" / "AudioScribe"
        default_patch = patch.object(config, "default_download_folder", return_value=self.downloads)
        default_patch.start()
        self.addCleanup(default_patch.stop)

    def write_settings(self, data):
        """Write a JSON fixture into the isolated preferences directory."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(data), encoding="utf-8")

    def test_missing_file_returns_defaults_without_creating_files(self):
        """Loading absent preferences has no filesystem side effects."""
        settings = config.load_saved_settings(self.path)
        self.assertEqual(settings.output_dir, str(self.downloads))
        self.assertIsNone(settings.cookie_mode)
        self.assertIsNone(settings.cookies_from_browser)
        self.assertIsNone(settings.cookies_file)
        self.assertFalse(self.path.parent.exists())

    def test_browser_and_file_selections_round_trip_as_utf8(self):
        """Persist paths and selections without reading or copying cookie contents."""
        cookie_path = self.folder / "private cookies.txt"
        cookie_path.write_text("SECRET COOKIE CONTENT", encoding="utf-8")
        for mode in (None, "browser", "file"):
            with self.subTest(mode=mode):
                settings = config.SavedSettings(
                    output_dir=str(self.folder / "Média 音楽"),
                    cookie_mode=mode,
                    cookies_from_browser="firefox",
                    cookies_file=str(cookie_path),
                )
                with patch.object(Path, "read_text", side_effect=AssertionError("Unexpected read")):
                    config.save_settings(settings, self.path)
                self.assertEqual(config.load_saved_settings(self.path), settings)
                content = self.path.read_text(encoding="utf-8")
                self.assertIn("Média 音楽", content)
                self.assertNotIn("SECRET COOKIE CONTENT", content)
                self.assertEqual(set(json.loads(content)), {
                    "output_dir", "cookie_mode", "cookies_from_browser", "cookies_file", "cookie_configured",
                })
        self.assertEqual(cookie_path.read_text(encoding="utf-8"), "SECRET COOKIE CONTENT")

    def test_invalid_documents_are_not_overwritten(self):
        """Malformed JSON, invalid UTF-8, and non-object JSON leave original bytes intact."""
        self.path.parent.mkdir()
        for content in (b"{broken", b"\xff", b"null", b"[]", b'"text"', b"42"):
            with self.subTest(content=content):
                self.path.write_bytes(content)
                self.assertEqual(config.load_saved_settings(self.path), config.SavedSettings())
                self.assertEqual(self.path.read_bytes(), content)

    def test_invalid_fields_recover_independently(self):
        """A damaged field does not discard other usable preferences."""
        self.write_settings({
            "output_dir": str(self.folder / "chosen folder"),
            "cookie_mode": "browser",
            "cookies_from_browser": ["firefox"],
            "cookies_file": 42,
            "unknown": "ignored",
        })
        settings = config.load_saved_settings(self.path)
        self.assertEqual(settings.output_dir, str(self.folder / "chosen folder"))
        self.assertIsNone(settings.cookie_mode)
        self.assertIsNone(settings.cookies_from_browser)
        self.assertIsNone(settings.cookies_file)

    def test_invalid_paths_and_cookie_modes_use_safe_defaults(self):
        """Reject relative, blank, NUL-containing, and incorrectly typed values."""
        for value in ("", "  ", "relative", "bad\x00path", 9, False, [], {}):
            with self.subTest(value=value):
                self.write_settings({
                    "output_dir": value, "cookies_file": value,
                    "cookie_mode": value, "cookies_from_browser": value,
                })
                self.assertEqual(config.load_saved_settings(self.path), config.SavedSettings())

    def test_missing_selection_disables_cookie_mode(self):
        """Incomplete selections cannot inadvertently enable cookies."""
        for mode in ("browser", "file"):
            with self.subTest(mode=mode):
                self.write_settings({"cookie_mode": mode})
                self.assertIsNone(config.load_saved_settings(self.path).cookie_mode)

    def test_unreadable_file_returns_defaults(self):
        """Access errors while reading do not prevent startup."""
        with patch.object(Path, "read_text", side_effect=PermissionError("denied")):
            self.assertEqual(config.load_saved_settings(self.path), config.SavedSettings())

    def test_invalid_save_is_reported_without_writing(self):
        """Caller mistakes are rejected instead of silently changing preferences."""
        with self.assertRaises(ValueError):
            config.save_settings(config.SavedSettings(output_dir="relative"), self.path)
        self.assertFalse(self.path.parent.exists())

    def test_parent_creation_failure_is_reported(self):
        """The caller receives filesystem failures for a future themed notice."""
        with patch.object(Path, "mkdir", side_effect=PermissionError("denied")):
            with self.assertRaises(PermissionError):
                config.save_settings(config.SavedSettings(), self.path)

    def test_failed_replace_preserves_old_file_and_removes_temporary_file(self):
        """An atomic replacement failure leaves existing settings intact."""
        self.write_settings({"output_dir": str(self.downloads)})
        original = self.path.read_bytes()
        with patch.object(config.os, "replace", side_effect=PermissionError("locked")):
            with self.assertRaises(PermissionError):
                config.save_settings(config.SavedSettings(), self.path)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_failed_write_preserves_old_file_and_removes_temporary_file(self):
        """An interrupted write cannot replace the previous settings file."""
        self.write_settings({"cookie_mode": None})
        original = self.path.read_bytes()
        with patch.object(config.os, "fsync", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                config.save_settings(config.SavedSettings(), self.path)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_default_path_uses_local_app_data(self):
        """Normal loading and saving use the approved per-user settings location."""
        with patch.dict(os.environ, {"LOCALAPPDATA": str(self.folder)}):
            self.assertEqual(config.settings_path(), self.folder / "AudioScribe" / "settings.json")
            config.save_settings(config.SavedSettings())
            self.assertEqual(config.load_saved_settings(), config.SavedSettings())

    def test_settings_path_falls_back_when_local_app_data_is_unavailable(self):
        """Missing or relative environment paths never select the working directory."""
        for value in ("", "relative"):
            with self.subTest(value=value):
                with patch.dict(os.environ, {"LOCALAPPDATA": value}), \
                        patch.object(Path, "home", return_value=self.folder):
                    self.assertEqual(
                        config.settings_path(), self.folder / "AppData" / "Local" / "AudioScribe" / "settings.json",
                    )

    def test_runtime_settings_remain_environment_only(self):
        """Saved browser selection does not change existing download configuration."""
        config.save_settings(config.SavedSettings(
            cookie_mode="browser", cookies_from_browser="firefox",
        ), self.path)
        for value, expected in (("", None), ("  edge  ", "edge")):
            with self.subTest(value=value):
                with patch.dict(os.environ, {"AUDIOSCRIBE_COOKIES_FROM_BROWSER": value}), \
                        patch.object(config, "load_saved_settings", side_effect=AssertionError("Unexpected load")):
                    self.assertEqual(config.get_settings().cookies_from_browser, expected)


class DownloadFolderTests(unittest.TestCase):
    """Verify redirected Downloads and safe fallback without creating directories."""

    @unittest.skipUnless(os.name == "nt", "Windows known folders")
    def test_redirected_windows_downloads_folder(self):
        """Prefer the actual Windows known folder over a hardcoded home location."""
        redirected = Path("D:/Redirected Downloads/音楽")
        with patch.object(config, "_windows_downloads_folder", return_value=redirected):
            self.assertEqual(config.default_download_folder(), redirected / "AudioScribe")

    def test_downloads_fallback(self):
        """A failed Windows lookup or another OS uses the user's home Downloads."""
        with patch.object(config, "_windows_downloads_folder", side_effect=OSError("unavailable")):
            self.assertEqual(
                config.default_download_folder(), Path.home() / "Downloads" / "AudioScribe",
            )


if __name__ == "__main__":
    unittest.main()

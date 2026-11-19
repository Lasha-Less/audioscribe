"""Check private font registration and startup ordering without changing installed fonts."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from audioscribe import fonts, gui


class PrivateFontTests(unittest.TestCase):
    """Exercise module-relative paths and Win32 success/failure with inert local fixtures."""

    def setUp(self):
        """Create Unicode, space-containing resource paths and two harmless font fixtures."""
        temporary = TemporaryDirectory(prefix="Inter 音楽 ")
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.paths = tuple(self.directory / name for name in ("Inter-Regular.ttf", "Inter-Bold.ttf"))
        for path in self.paths:
            path.write_bytes(b"inert fixture; never passed to a real native API")
        self.api = Mock()
        self.api.AddFontResourceExW.return_value = 1

    def test_source_and_packaged_paths_are_module_relative(self):
        """Resolve both layouts without consulting the working directory or executable path."""
        for layout in ("source", "program/_internal"):
            module = self.directory / layout / "audioscribe/fonts.py"
            with self.subTest(layout=layout), patch.object(fonts, "__file__", str(module)):
                self.assertEqual(fonts.bundled_font_paths(), tuple(
                    module.parent / "resources/fonts" / name for name in ("Inter-Regular.ttf", "Inter-Bold.ttf")
                ))

    def test_windows_registers_both_faces_privately_with_unicode_paths(self):
        """Use FR_PRIVATE alone so Tk can enumerate both process-local font faces."""
        with patch.object(fonts.sys, "platform", "win32"), \
                patch.object(fonts, "bundled_font_paths", return_value=self.paths), \
                patch.object(fonts.ctypes, "WinDLL", return_value=self.api, create=True):
            self.assertTrue(fonts.register_private_fonts())
        self.assertEqual(self.api.AddFontResourceExW.call_args_list,
                         [((str(path), 0x10, None),) for path in self.paths])
        self.api.RemoveFontResourceExW.assert_not_called()

    def test_missing_resources_and_unsupported_platform_keep_fallbacks(self):
        """Avoid native calls entirely when the platform or either resource is missing."""
        self.paths[1].unlink()
        for platform in ("win32", "linux"):
            with self.subTest(platform=platform), patch.object(fonts.sys, "platform", platform), \
                    patch.object(fonts, "bundled_font_paths", return_value=self.paths), \
                    patch.object(fonts.ctypes, "WinDLL", create=True) as dll:
                self.assertFalse(fonts.register_private_fonts())
                dll.assert_not_called()

    def test_native_failure_rolls_back_partial_registration(self):
        """A failing second face removes the first before the GUI chooses a fallback."""
        for failure in (0, OSError("native font error")):
            with self.subTest(failure=type(failure).__name__):
                self.api.reset_mock()
                self.api.AddFontResourceExW.side_effect = [1, failure]
                with patch.object(fonts.sys, "platform", "win32"), \
                        patch.object(fonts, "bundled_font_paths", return_value=self.paths), \
                        patch.object(fonts.ctypes, "WinDLL", return_value=self.api, create=True):
                    self.assertFalse(fonts.register_private_fonts())
                self.api.RemoveFontResourceExW.assert_called_once_with(str(self.paths[0]), 0x10, None)

    def test_missing_native_library_is_nonfatal(self):
        """Unsupported native APIs leave the existing installed/system font chooser usable."""
        with patch.object(fonts.sys, "platform", "win32"), \
                patch.object(fonts, "bundled_font_paths", return_value=self.paths), \
                patch.object(fonts.ctypes, "WinDLL", side_effect=OSError, create=True):
            self.assertFalse(fonts.register_private_fonts())

    def test_gui_registers_before_creating_tk_even_when_loading_fails(self):
        """Both native outcomes preserve startup and register before Tk enumerates families."""
        for success in (True, False):
            events = []
            with self.subTest(success=success), \
                    patch.object(gui, "register_private_fonts", side_effect=lambda: events.append("fonts") or success), \
                    patch.object(gui.tk, "Tk", side_effect=lambda: events.append("tk") or Mock()), \
                    patch.object(gui, "AudioScribeWindow"):
                gui.main()
            self.assertEqual(events, ["fonts", "tk"])

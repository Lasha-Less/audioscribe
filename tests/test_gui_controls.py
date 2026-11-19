"""Verify native caption options and portable fallbacks without changing system settings."""

import ctypes
import unittest
from unittest.mock import Mock, patch

from audioscribe.gui_controls import desktop_work_area, tint_title_bar


class NativeCaptionTests(unittest.TestCase):
    """Check documented attribute identifiers, color byte order and failure handling."""

    def test_caption_uses_palette_colors_with_pointer_sized_window_handle(self):
        """Forward RGB as Windows COLORREF without substituting a custom title bar."""
        user32, dwmapi, window = Mock(), Mock(), Mock()
        user32.GetAncestor.return_value = 0x123456789
        dwmapi.DwmSetWindowAttribute.return_value = 0
        with patch("audioscribe.gui_controls.sys.platform", "win32"), \
                patch("audioscribe.gui_controls.ctypes.WinDLL", side_effect=[user32, dwmapi], create=True):
            self.assertTrue(tint_title_bar(window, "#2d3143", "#e8e5ff"))
        calls = dwmapi.DwmSetWindowAttribute.call_args_list
        self.assertEqual([call.args[1] for call in calls], [35, 36])
        self.assertEqual([call.args[2]._obj.value for call in calls], [0x43312d, 0xffe5e8])
        self.assertEqual(calls[0].args[0], 0x123456789)
        self.assertEqual(user32.GetAncestor.restype, ctypes.wintypes.HWND)

    def test_unsupported_caption_and_other_platforms_are_safe(self):
        """Unavailable libraries and rejected attributes must not prevent GUI launch."""
        with patch("audioscribe.gui_controls.sys.platform", "linux"):
            self.assertFalse(tint_title_bar(Mock(), "#000000", "#ffffff"))
        with patch("audioscribe.gui_controls.sys.platform", "win32"), \
                patch("audioscribe.gui_controls.ctypes.WinDLL", side_effect=OSError, create=True):
            self.assertFalse(tint_title_bar(Mock(), "#000000", "#ffffff"))
        api = Mock()
        api.DwmSetWindowAttribute.return_value = -1
        with patch("audioscribe.gui_controls.sys.platform", "win32"), \
                patch("audioscribe.gui_controls.ctypes.WinDLL", return_value=api, create=True):
            self.assertFalse(tint_title_bar(Mock(), "#000000", "#ffffff"))

    def test_work_area_falls_back_to_screen_when_native_api_is_missing(self):
        """An unavailable native monitor API leaves portable geometry available."""
        window = Mock()
        window.winfo_screenwidth.return_value = 1280
        window.winfo_screenheight.return_value = 720
        with patch("audioscribe.gui_controls.sys.platform", "win32"), \
                patch("audioscribe.gui_controls.ctypes.WinDLL", side_effect=OSError, create=True):
            self.assertEqual(desktop_work_area(window), (0, 0, 1280, 720))

"""Exercise real Tk text menus with a fake clipboard and no visible windows."""

import tkinter as tk
from tkinter import ttk
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from audioscribe.gui import COLORS, SHADES
from audioscribe.gui_controls import TextContextMenu


class TextMenuTests(unittest.TestCase):
    """Preserve selections and widget states while offering only available actions."""

    def setUp(self):
        """Use hidden widgets and replace clipboard calls before any menu operation."""
        self.root = tk.Tk()
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        self.clipboard = ""

    def widget(self, kind=tk.Text, *, read_only=False):
        """Create an actual Entry/Text whose clipboard is isolated from the user's."""
        widget = kind(self.root)
        if isinstance(widget, tk.Text):
            widget.insert("1.0", "keep this text")
            widget.tag_add("sel", "1.0", "1.4")
        else:
            widget.insert(0, "keep this text")
            widget.selection_range(0, 4)
        for name, effect in (("clipboard_get", lambda: self.clipboard),
                             ("clipboard_clear", lambda: setattr(self, "clipboard", "")),
                             ("clipboard_append", lambda text: setattr(self, "clipboard", self.clipboard + text))):
            patched = patch.object(widget, name, side_effect=effect)
            patched.start()
            self.addCleanup(patched.stop)
        menu = TextContextMenu(widget, read_only=read_only, colors=COLORS, background=SHADES["input"])
        if read_only:
            widget.configure(state="disabled")
        return widget, menu

    def content(self, widget):
        """Read a widget's entire content without enabling edits."""
        return widget.get("1.0", "end-1c") if isinstance(widget, tk.Text) else widget.get()

    def test_editable_copy_cut_paste_and_select_all(self):
        """Perform actual edits through menu commands for both supported widget kinds."""
        for kind in (tk.Text, ttk.Entry):
            with self.subTest(kind=kind):
                widget, menu = self.widget(kind)
                self.assertEqual(menu.actions, ("Cut", "Copy", "Paste", "Select all"))
                menu.refresh()
                menu.menu.invoke(1)
                self.assertEqual(self.clipboard, "keep")
                self.assertEqual(menu.selection(), "keep")
                menu.menu.invoke(0)
                self.assertEqual(self.content(widget), " this text")
                menu.perform("Select all")
                self.clipboard = "replacement"
                menu.perform("Paste")
                self.assertEqual(self.content(widget), "replacement")
                self.assertEqual(str(widget.cget("state")), "normal")

    def test_read_only_content_has_only_copy_and_select_all(self):
        """Disabled document text remains selectable/copyable and cannot be edited."""
        widget, menu = self.widget(read_only=True)
        self.assertEqual(menu.actions, ("Copy", "Select all"))
        self.clipboard = "replacement"
        menu.perform("Cut")
        menu.perform("Paste")
        self.assertEqual(self.content(widget), "keep this text")
        menu.perform("Select all")
        menu.perform("Copy")
        self.assertEqual(self.clipboard, "keep this text")
        self.assertEqual(str(widget.cget("state")), "disabled")
        widget.configure(state="normal")
        menu.perform("Paste")
        self.assertEqual(self.content(widget), "keep this text")

    def test_right_click_preserves_selection_cursor_focus_and_modal_grab(self):
        """Posting outside the selected text must not retarget or erase it."""
        for kind in (tk.Text, ttk.Entry):
            with self.subTest(kind=kind):
                widget, menu = self.widget(kind)
                cursor = widget.index("insert")
                focus = self.root.focus_get()
                previous = Mock()
                previous.winfo_exists.return_value = True
                with patch.object(widget, "grab_current", return_value=previous), \
                        patch.object(menu.menu, "tk_popup") as popup, \
                        patch.object(menu.menu, "grab_release") as release:
                    result = menu.popup(SimpleNamespace(x_root=200, y_root=250))
                self.assertEqual(result, "break")
                popup.assert_called_once_with(200, 250)
                release.assert_called_once()
                previous.grab_set.assert_called_once()
                self.assertEqual(menu.selection(), "keep")
                self.assertEqual(widget.index("insert"), cursor)
                self.assertEqual(self.root.focus_get(), focus)
                self.assertTrue(widget.bind("<Button-3>"))
                with patch.object(menu.menu, "tk_popup") as popup, patch.object(menu.menu, "grab_release"):
                    widget.event_generate("<Button-3>", rootx=200, rooty=250)
                    popup.assert_called_once_with(200, 250)
                self.assertEqual(menu.selection(), "keep")
                menu.perform("Copy")
                self.assertEqual(self.clipboard, "keep")

    def test_missing_selection_empty_text_and_unavailable_clipboard(self):
        """Menu state follows availability and failed clipboard reads never raise."""
        for kind in (tk.Text, ttk.Entry):
            with self.subTest(kind=kind):
                widget, menu = self.widget(kind)
                if kind is tk.Text:
                    widget.tag_remove("sel", "1.0", "end")
                else:
                    widget.selection_clear()
                with patch.object(widget, "clipboard_get", side_effect=tk.TclError("unavailable")):
                    menu.refresh()
                    self.assertEqual([menu.menu.entrycget(i, "state") for i in range(4)],
                                     ["disabled", "disabled", "disabled", "normal"])
                    menu.perform("Paste")
                self.assertEqual(self.content(widget), "keep this text")
                if kind is tk.Text:
                    widget.delete("1.0", "end")
                else:
                    widget.delete(0, "end")
                menu.refresh()
                self.assertEqual(menu.menu.entrycget(3, "state"), "disabled")

    def test_disabled_and_readonly_entry_states_block_edits_even_after_menu_opens(self):
        """Check live ttk state bits as well as configured state; never enable to copy."""
        self.clipboard = "new"
        for kind, state in ((ttk.Entry, "disabled"), (ttk.Entry, "readonly"), (tk.Text, "disabled")):
            widget, menu = self.widget(kind)
            menu.refresh()
            if kind is tk.Text:
                widget.configure(state=state)
            else:
                widget.state((state,))
            menu.perform("Cut")
            menu.perform("Paste")
            menu.refresh()
            self.assertEqual(menu.menu.entrycget(0, "state"), "disabled")
            self.assertEqual(menu.menu.entrycget(2, "state"), "disabled")
            menu.perform("Copy")
            self.assertEqual(self.clipboard, "keep")
            if kind is tk.Text:
                self.assertEqual(widget.cget("state"), state)
            else:
                self.assertTrue(widget.instate((state,)))
            self.assertEqual(self.content(widget), "keep this text")

    def test_failed_clipboard_write_and_disappearing_paste_do_not_delete_selection(self):
        """Losing clipboard access between availability and invocation must not destroy text."""
        widget, menu = self.widget()
        with patch.object(widget, "clipboard_append", side_effect=tk.TclError("busy")):
            menu.perform("Cut")
        self.assertEqual(self.content(widget), "keep this text")
        self.assertEqual(menu.selection(), "keep")
        with patch.object(widget, "clipboard_get", side_effect=["new text", tk.TclError("gone")]):
            menu.perform("Paste")
        self.assertEqual(self.content(widget), "keep this text")
        self.assertEqual(menu.selection(), "keep")

    def test_existing_keyboard_bindings_remain_unchanged(self):
        """Attaching a context menu must not override widget shortcuts or class actions."""
        widget = tk.Text(self.root)
        widget.bind("<Control-a>", lambda event: "break")
        own = widget.bind("<Control-a>")
        class_copy = widget.bind_class("Text", "<<Copy>>")
        TextContextMenu(widget, colors=COLORS, background=SHADES["input"])
        self.assertEqual(widget.bind("<Control-a>"), own)
        self.assertEqual(widget.bind_class("Text", "<<Copy>>"), class_copy)


if __name__ == "__main__":
    unittest.main()

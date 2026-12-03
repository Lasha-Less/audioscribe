"""Exercise real Tk Settings widgets and callbacks with isolated preferences and hidden windows."""

from dataclasses import replace
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import tkinter as tk
from tkinter import font as tkfont, ttk
import unittest
from unittest.mock import patch

from audioscribe.core import config
from audioscribe.gui import AudioScribeWindow, COLORS, SettingsWindow, _choose_body_font
from audioscribe.gui_controls import desktop_work_area, native_frame_size


class RealSettingsDialogTests(unittest.TestCase):
    """Keep real dialog construction and button wiring; replace only the native folder picker."""

    def setUp(self):
        """Use hidden Tk windows and temporary LOCALAPPDATA, never the user's preferences."""
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        environment = patch.dict(os.environ, {
            "LOCALAPPDATA": str(self.folder), "AUDIOSCRIBE_COOKIES_FROM_BROWSER": "",
        })
        environment.start()
        self.addCleanup(environment.stop)
        self.saved = config.SavedSettings(output_dir=str(self.folder / "saved default"))
        config.save_settings(self.saved)
        self.roots = []
        self.addCleanup(self.close_roots)
        original_toplevel = tk.Toplevel

        def hidden_toplevel(*args, **options):
            """Keep actual Tk widgets while preventing a test dialog from appearing on screen."""
            window = original_toplevel(*args, **options)
            window.withdraw()
            return window

        toplevel_patch = patch("audioscribe.gui.tk.Toplevel", side_effect=hidden_toplevel)
        toplevel_patch.start()
        self.addCleanup(toplevel_patch.stop)
        focus_patch = patch.object(SettingsWindow, "focus")
        focus_patch.start()
        self.addCleanup(focus_patch.stop)

    def close_roots(self):
        """Release each test interpreter and any remaining hidden child windows."""
        for root in self.roots:
            try:
                root.destroy()
            except tk.TclError:
                pass

    def application(self):
        """Construct the actual application with all styles and widgets, but keep it hidden."""
        root = tk.Tk()
        root.withdraw()
        self.roots.append(root)
        return AudioScribeWindow(root)

    def test_text_menus_are_wired_to_main_and_settings_fields_only(self):
        """Real widgets share the menu helper without replacing the browser selector."""
        app = self.application()
        self.assertFalse(app.urls._text_context_menu.read_only)
        self.assertTrue(app.results._text_context_menu.read_only)
        dialog = SettingsWindow(app)
        for entry in (dialog.folder_entry, dialog.cookies_file_entry):
            self.assertFalse(entry._text_context_menu.read_only)
            self.assertEqual(entry._text_context_menu.actions, ("Cut", "Copy", "Paste", "Select all"))
        selector = next(w for w in self.widgets(dialog.window) if isinstance(w, ttk.Combobox))
        self.assertFalse(hasattr(selector, "_text_context_menu"))
        dialog.cancel()

    def widgets(self, parent):
        """Enumerate the constructed widget tree in visible-layout construction order."""
        result = []
        for child in parent.winfo_children():
            result.append(child)
            result.extend(self.widgets(child))
        return result

    def button(self, dialog, label):
        """Select a real button by its displayed label, including the first folder Browse."""
        return next(widget for widget in self.widgets(dialog.window)
                    if isinstance(widget, ttk.Button) and widget.cget("text") == label)

    def set_remember(self, dialog, checked):
        """Toggle the actual checkbox instead of directly changing a test-only variable."""
        checkbox = next(widget for widget in self.widgets(dialog.window)
                        if isinstance(widget, ttk.Checkbutton))
        self.assertEqual(str(checkbox.cget("variable")), str(dialog.remember_folder))
        if dialog.remember_folder.get() != checked:
            checkbox.invoke()
        self.assertEqual(dialog.remember_folder.get(), checked)

    def browse(self, dialog, selected):
        """Invoke the actual Browse command and inspect the actual folder entry binding."""
        entry = next(widget for widget in self.widgets(dialog.window) if isinstance(widget, ttk.Entry))
        self.assertEqual(str(entry.cget("textvariable")), str(dialog.output_dir))
        self.assertNotEqual(str(entry.cget("textvariable")), str(dialog.owner.output_dir))
        with patch("audioscribe.gui.filedialog.askdirectory", return_value=selected) as picker:
            self.button(dialog, "Browse…").invoke()
        picker.assert_called_once_with(parent=dialog.window, title="Choose download folder")
        self.assertEqual(entry.get(), selected)

    def dismiss(self, dialog, action):
        """Exercise the real Cancel button or registered Escape/window-manager callback."""
        if action == "cancel":
            self.button(dialog, "Cancel").invoke()
        elif action == "close":
            command = dialog.window.protocol("WM_DELETE_WINDOW")
            dialog.window.tk.call(command)
        else:
            binding = dialog.window.bind("<Escape>")
            command = re.search(r"\[([^\s]+)", binding).group(1)
            dialog.window.tk.call(command)

    def test_real_browse_and_dismiss_never_change_active_or_saved_folder(self):
        """Reproduce Browse then Cancel/Escape/close for both checkbox states and reopen."""
        app = self.application()
        original = config.settings_path().read_bytes()
        for checked in (True, False):
            for action in ("cancel", "escape", "close"):
                with self.subTest(checked=checked, action=action):
                    app.settings_button.invoke()
                    dialog = app.settings_window
                    self.set_remember(dialog, checked)
                    self.browse(dialog, str(self.folder / "cancelled folder"))
                    self.assertEqual(app.output_dir.get(), self.saved.output_dir)
                    self.assertEqual(app.saved_settings, self.saved)
                    self.dismiss(dialog, action)
                    self.assertEqual(config.settings_path().read_bytes(), original)
                    app.settings_button.invoke()
                    reopened = app.settings_window
                    self.assertEqual(reopened.output_dir.get(), self.saved.output_dir)
                    self.assertTrue(reopened.remember_folder.get())
                    self.dismiss(reopened, "cancel")

    def test_unchecked_browse_apply_and_cookie_apply_keep_disk_default_across_processes(self):
        """A real unchecked Apply and subsequent cookie Apply cannot persist the session folder."""
        app = self.application()
        session_folder = str(self.folder / "session only")
        app.settings_button.invoke()
        dialog = app.settings_window
        self.browse(dialog, session_folder)
        self.set_remember(dialog, False)
        self.button(dialog, "Apply").invoke()
        self.assertEqual(app.output_dir.get(), session_folder)
        self.assertEqual(config.load_saved_settings().output_dir, self.saved.output_dir)
        app.settings_button.invoke()
        reopened = app.settings_window
        self.assertFalse(reopened.remember_folder.get())
        for widget in self.widgets(reopened.window):
            if isinstance(widget, ttk.Radiobutton) and widget.cget("text") == "Browser":
                widget.invoke()
        browser = next(widget for widget in self.widgets(reopened.window) if isinstance(widget, ttk.Combobox))
        browser.set("firefox")
        self.button(reopened, "Apply").invoke()
        self.assertEqual(config.load_saved_settings().output_dir, self.saved.output_dir)
        self.assertEqual(config.load_saved_settings().cookies_from_browser, "firefox")
        app.close_window()
        self.roots.remove(app.root)
        code = (
            "import tkinter as tk,json; from audioscribe.gui import AudioScribeWindow; "
            "root=tk.Tk(); root.withdraw(); app=AudioScribeWindow(root); "
            "print(json.dumps({'active':app.output_dir.get(),'saved':app.saved_settings.output_dir})); root.destroy()"
        )
        restarted = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, check=True, timeout=30,
        )
        self.assertEqual(json.loads(restarted.stdout), {"active": self.saved.output_dir, "saved": self.saved.output_dir})
        fresh = self.application()
        fresh.settings_button.invoke()
        self.assertEqual(fresh.settings_window.output_dir.get(), self.saved.output_dir)
        self.assertTrue(fresh.settings_window.remember_folder.get())

    def test_checked_real_apply_persists_new_default(self):
        """Checked Apply writes the browsed folder and a fresh application restores it."""
        app = self.application()
        chosen = str(self.folder / "remembered folder")
        app.settings_button.invoke()
        dialog = app.settings_window
        self.browse(dialog, chosen)
        self.set_remember(dialog, True)
        self.button(dialog, "Apply").invoke()
        self.assertEqual(config.load_saved_settings().output_dir, chosen)
        self.assertEqual(app.saved_settings, replace(self.saved, output_dir=chosen, cookie_configured=True))
        self.assertEqual(self.application().output_dir.get(), chosen)

    def test_main_layout_fits_progress_and_keeps_results_height_limit(self):
        """Check startup Results and progress visibility, native screen fit and the divider cap."""
        app = self.application()
        app.root.update_idletasks()
        app.root.deiconify()
        app.root.update()
        left, top, right, bottom = desktop_work_area(app.root)
        frame_width, frame_height = native_frame_size(app.root)
        self.assertGreaterEqual(app.root.winfo_x(), left)
        self.assertGreaterEqual(app.root.winfo_y(), top)
        self.assertLessEqual(app.root.winfo_x() + app.root.winfo_width() + frame_width, right)
        self.assertLessEqual(app.root.winfo_y() + app.root.winfo_height() + frame_height, bottom)
        self.assertFalse(app.page_scrollbar.winfo_ismapped())
        self.assertEqual(app.viewport.yview(), (0.0, 1.0))
        for widget in self.widgets(app.page):
            if isinstance(widget, (ttk.Label, ttk.Progressbar)):
                self.assertLessEqual(widget.winfo_rooty() + widget.winfo_height(),
                                     app.viewport.winfo_rooty() + app.viewport.winfo_height())
        self.assertLessEqual(app.root.winfo_height(), app.root.maxsize()[1])
        self.assertGreaterEqual(app.results_panel.winfo_height(), app._results_minimum_height())
        self.assertGreaterEqual(app.results_heading.winfo_rooty(), app.results_panel.winfo_rooty())
        self.assertLessEqual(app.results_heading.winfo_rooty() + app.results_heading.winfo_height(),
                             app.results.winfo_rooty())
        app.show_results("First result\nSecond result\nThird result")
        app.root.update_idletasks()
        line = app.results.dlineinfo("3.0")
        self.assertIsNotNone(line)
        self.assertLessEqual(line[1] + line[3], app.results.winfo_height())
        for tag in ("success", "failure"):
            self.assertEqual(app.results.tag_cget(tag, "font"), "")
        app._results_fraction = 0.99
        app._resize_results()
        app.root.update_idletasks()
        self.assertLessEqual(app.results_panel.winfo_height(), app.split_frame.winfo_height() // 2)
        app.root.geometry("440x420")
        app.root.update()
        self.assertTrue(app.page_scrollbar.winfo_ismapped())
        self.assertGreater(app.results.winfo_height(), 1)
        self.assertTrue(app.urls.cget("yscrollcommand"))
        self.assertTrue(app.results.cget("yscrollcommand"))

    def test_body_fonts_and_gear_do_not_depend_on_font_glyphs(self):
        """Use the chosen body family in both dialogs and retain a real gear image."""
        app = self.application()
        self.assertEqual(app.body_font[0], _choose_body_font(app.root))
        self.assertEqual(tkfont.Font(root=app.root, font=app.urls.cget("font")).actual("family"),
                         app.body_font[0])
        self.assertEqual(app.settings_button.cget("text"), "")
        self.assertTrue(app.settings_button.cget("image"))
        self.assertEqual(app.settings_tooltip.text, "Settings")
        self.assertTrue(app.settings_button.bind("<Return>"))
        app.settings_button.invoke()
        dialog = app.settings_window
        self.assertFalse(hasattr(dialog, "gear"))
        for widget in self.widgets(dialog.window):
            if isinstance(widget, ttk.Entry):
                self.assertEqual(tkfont.Font(root=app.root, font=widget.cget("font")).actual("family"),
                                 app.body_font[0])

    def test_selector_pointer_keyboard_focus_and_download_busy_state(self):
        """Exercise real pointer/key bindings and worker completion without downloads."""
        app = self.application()
        app.root.update_idletasks()
        app.root.geometry("+10000+10000")
        app.root.deiconify()
        app.root.update()
        selector = app.media_selector
        for item in selector.find_all():
            if selector.type(item) == "text":
                left, top, right, bottom = selector.bbox(item)
                self.assertGreaterEqual(left, 0)
                self.assertGreaterEqual(top, 0)
                self.assertLessEqual(right, selector.winfo_width())
                self.assertLessEqual(bottom, selector.winfo_height())
        selector.event_generate("<Button-1>", x=round(selector.winfo_width() * 0.75),
                                y=selector.winfo_height() // 2)
        self.assertEqual(app.media_type.get(), "video")
        self.assertIn(COLORS["primary"], [selector.itemcget(item, "fill")
                                        for item in selector.find_all()])
        selector.focus_force()
        app.root.update()
        selector.event_generate("<Left>")
        self.assertEqual(app.media_type.get(), "audio")
        selector.event_generate("<space>")
        self.assertEqual(app.media_type.get(), "video")
        selector.event_generate("<Home>")
        self.assertEqual(app.media_type.get(), "audio")
        selector.event_generate("<End>")
        self.assertEqual(app.media_type.get(), "video")
        selector.event_generate("<Return>")
        self.assertEqual(app.media_type.get(), "audio")
        selector.event_generate("<Right>")
        self.assertEqual(app.media_type.get(), "video")
        app.media_type.set("audio")
        self.assertIn(COLORS["accent"], [selector.itemcget(item, "fill")
                                       for item in selector.find_all()])
        app.media_type.set("video")
        self.assertTrue(any(selector.itemcget(item, "outline") == COLORS["accent"]
                            for item in selector.find_all() if selector.type(item) == "polygon"))
        app.urls.insert("1.0", "https://example.com/video")
        with patch("audioscribe.gui.Thread"):
            app.start_download()
        self.assertEqual(str(selector.cget("state")), tk.DISABLED)
        selector.event_generate("<Left>")
        selector.event_generate("<Button-1>", x=10, y=20)
        self.assertEqual(app.media_type.get(), "video")
        app.messages.put(("error", "test failure"))
        app.check_download()
        self.assertEqual(str(selector.cget("state")), tk.NORMAL)

    def test_resolved_typography_and_settings_alignment(self):
        """Check real widget fonts, supporting styles and Settings bounds in every cookie mode."""
        app = self.application()
        family = _choose_body_font(app.root)
        app.settings_button.invoke()
        dialog = app.settings_window
        style = ttk.Style(app.root)
        expectations = {
            "Title.TLabel": (26, "bold"), "SettingsTitle.TLabel": (20, "bold"),
            "Section.TLabel": (11, "bold"), "Status.TLabel": (14, "bold"),
            "DialogTitle.TLabel": (16, "bold"), "DialogText.TLabel": (12, "normal"),
            "TLabel": (12, "normal"), "Detail.TLabel": (11, "normal"),
            "TButton": (11, "bold"), "Download.TButton": (12, "bold"),
        }
        for name, (size, weight) in expectations.items():
            actual = tkfont.Font(root=app.root, font=style.lookup(name, "font")).actual()
            self.assertEqual((actual["family"], actual["size"], actual["weight"]),
                             (family, size, weight), name)
        for parent in (app.page, app.results_panel, dialog.window):
            for widget in self.widgets(parent):
                if isinstance(widget, tk.Text) or isinstance(widget, ttk.Entry):
                    actual = tkfont.Font(root=app.root, font=widget.cget("font")).actual()
                    self.assertEqual((actual["family"], actual["weight"]), (family, "normal"))
        for spec, weight in ((app.settings_tooltip.font, "normal"), (app.media_selector.font, "bold")):
            actual = tkfont.Font(root=app.root, font=spec).actual()
            self.assertEqual((actual["family"], actual["weight"]), (family, weight))
        self.assertEqual(style.lookup("Title.TLabel", "foreground"), COLORS["accent"])
        self.assertEqual(style.lookup("SettingsTitle.TLabel", "foreground"), COLORS["secondary"])
        gear_pixels = {app.gear.get(x, y) for x in range(app.gear.width())
                       for y in range(app.gear.height()) if not app.gear.transparency_get(x, y)}
        self.assertEqual(gear_pixels, {(172, 171, 181)})
        dialog.window.geometry("+10000+10000")
        app.root.geometry("+10000+10000")
        app.root.deiconify()
        dialog.window.deiconify()
        for mode in ("none", "browser", "file"):
            dialog.cookie_mode.set(mode)
            dialog._update_cookie_controls()
            app.root.update()
            labels = {widget.cget("text"): widget for widget in self.widgets(dialog.window)
                      if isinstance(widget, ttk.Label)}
            for widget in self.widgets(dialog.window):
                if isinstance(widget, ttk.Button) and widget.cget("text") == "Browse…" and widget.winfo_ismapped():
                    entry = next(child for child in widget.master.winfo_children()
                                 if isinstance(child, ttk.Entry))
                    self.assertEqual(widget.winfo_height(), entry.winfo_height())
            cancel, apply = self.button(dialog, "Cancel"), self.button(dialog, "Apply")
            self.assertEqual((cancel.winfo_width(), cancel.winfo_height()),
                             (apply.winfo_width(), apply.winfo_height()))
            self.assertEqual(style.layout(cancel.cget("style")), style.layout(apply.cget("style")))
            for option in ("borderwidth", "relief", "padding", "font"):
                self.assertEqual(style.lookup(cancel.cget("style"), option),
                                 style.lookup(apply.cget("style"), option))
            self.assertEqual(labels["Settings"].winfo_rootx(), labels["Download folder"].winfo_rootx())
            for widget in self.widgets(dialog.window):
                if not widget.winfo_ismapped():
                    continue
                self.assertLessEqual(widget.winfo_rootx() + widget.winfo_width(),
                                     dialog.window.winfo_rootx() + dialog.window.winfo_width())
                self.assertLessEqual(widget.winfo_rooty() + widget.winfo_height(),
                                     dialog.window.winfo_rooty() + dialog.window.winfo_height())
                if isinstance(widget, (ttk.Label, ttk.Button, ttk.Radiobutton, ttk.Checkbutton)):
                    self.assertLessEqual(widget.winfo_reqwidth(), widget.winfo_width())


if __name__ == "__main__":
    unittest.main()

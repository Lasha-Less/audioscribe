"""Draw font-independent desktop controls and optionally tint native Windows captions."""

import ctypes
from ctypes import wintypes
import math
import sys
import tkinter as tk
from tkinter import font as tkfont


class TextContextMenu:
    """Offer safe text actions without moving the cursor or clearing a right-click selection."""

    def __init__(self, widget, *, colors, background, read_only=False, font=None):
        """Attach a themed menu to a Text or Entry; leave class/key bindings unchanged."""
        self.widget = widget
        self.read_only = read_only
        self.is_text = isinstance(widget, tk.Text)
        self.menu = tk.Menu(widget, tearoff=False, font=font or widget.cget("font"),
                            background=background, foreground=colors["text"],
                            activebackground=colors["accent"], activeforeground=colors["background"],
                            disabledforeground=colors["secondary"])
        self.actions = ("Copy", "Select all") if read_only else ("Cut", "Copy", "Paste", "Select all")
        for action in self.actions:
            self.menu.add_command(label=action, command=lambda name=action: self.perform(name))
        widget.bind("<Button-3>", self.popup, add="+")
        widget._text_context_menu = self

    def selection(self):
        """Read this widget's selection without accessing another widget or PRIMARY owner."""
        try:
            if self.is_text:
                return self.widget.get("sel.first", "sel.last")
            return self.widget.get()[self.widget.index("sel.first"):self.widget.index("sel.last")]
        except tk.TclError:
            return ""

    def clipboard(self):
        """Return available textual clipboard content, treating inaccessible data as empty."""
        try:
            return self.widget.clipboard_get()
        except tk.TclError:
            return ""

    def states(self):
        """Recheck content, selection, clipboard and live disabled/readonly state."""
        widget = self.widget
        editable = not self.read_only and str(widget.cget("state")) == "normal"
        if hasattr(widget, "instate"):
            editable = editable and not widget.instate(("disabled",)) and not widget.instate(("readonly",))
        content = widget.get("1.0", "end-1c") if self.is_text else widget.get()
        selected = bool(self.selection())
        return {"Cut": editable and selected, "Copy": selected,
                "Paste": editable and bool(self.clipboard()), "Select all": bool(content)}

    def refresh(self):
        """Disable unavailable menu entries immediately before showing the menu."""
        states = self.states()
        for index, action in enumerate(self.actions):
            self.menu.entryconfigure(index, state="normal" if states[action] else "disabled")

    def perform(self, action):
        """Apply an available action without ever enabling a readonly or disabled widget."""
        widget = self.widget
        if action not in self.actions or not self.states()[action]:
            return
        try:
            if action in ("Cut", "Copy"):
                selected = self.selection()
                widget.clipboard_clear()
                widget.clipboard_append(selected)
                if action == "Cut":
                    widget.delete("sel.first", "sel.last")
            elif action == "Paste":
                content = self.clipboard()
                if not content:
                    return
                if self.selection():
                    if self.is_text:
                        widget.mark_set("insert", "sel.first")
                    else:
                        widget.icursor("sel.first")
                    widget.delete("sel.first", "sel.last")
                widget.insert("insert", content)
            elif self.is_text:
                widget.tag_add("sel", "1.0", "end-1c")
            else:
                widget.selection_range(0, "end")
        except tk.TclError:
            # A clipboard owner or widget state may change while the menu is open.
            return

    def popup(self, event):
        """Post at the pointer without changing selection, focus or a dialog's modal grab."""
        previous_grab = self.widget.grab_current()
        self.refresh()
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu.grab_release()
            if previous_grab is not None and previous_grab.winfo_exists():
                previous_grab.grab_set()
        return "break"


def native_frame_size(window):
    """Measure native borders and caption so client geometry fits the monitor work area."""
    if sys.platform == "win32":
        try:
            user32 = ctypes.WinDLL("user32")
            user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
            user32.GetAncestor.restype = wintypes.HWND
            for name in ("GetWindowRect", "GetClientRect"):
                function = getattr(user32, name)
                function.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
                function.restype = wintypes.BOOL
            hwnd = user32.GetAncestor(window.winfo_id(), 2)
            outer, client = wintypes.RECT(), wintypes.RECT()
            if user32.GetWindowRect(hwnd, ctypes.byref(outer)) and user32.GetClientRect(hwnd, ctypes.byref(client)):
                return (max(0, outer.right - outer.left - client.right + client.left),
                        max(0, outer.bottom - outer.top - client.bottom + client.top))
        except (AttributeError, OSError, tk.TclError):
            pass
    return (16, 64)


def desktop_work_area(window):
    """Read the current monitor's usable rectangle, with a portable screen fallback."""
    fallback = (0, 0, window.winfo_screenwidth(), window.winfo_screenheight())
    if sys.platform != "win32":
        return fallback
    try:
        class MonitorInfo(ctypes.Structure):
            """Match the native MONITORINFO layout, including its work rectangle."""

            _fields_ = [("size", wintypes.DWORD), ("monitor", wintypes.RECT),
                        ("work", wintypes.RECT), ("flags", wintypes.DWORD)]

        user32 = ctypes.WinDLL("user32")
        user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
        user32.MonitorFromWindow.restype = wintypes.HANDLE
        user32.GetMonitorInfoW.argtypes = [wintypes.HANDLE, ctypes.POINTER(MonitorInfo)]
        user32.GetMonitorInfoW.restype = wintypes.BOOL
        monitor = user32.MonitorFromWindow(window.winfo_id(), 2)
        info = MonitorInfo()
        info.size = ctypes.sizeof(info)
        if user32.GetMonitorInfoW(monitor, ctypes.byref(info)):
            return (info.work.left, info.work.top, info.work.right, info.work.bottom)
    except (AttributeError, OSError, tk.TclError):
        pass
    return fallback


def tint_title_bar(window, background, foreground):
    """Request Windows 11 caption colors, returning False when the OS cannot apply them."""
    if sys.platform != "win32":
        return False
    try:
        user32 = ctypes.WinDLL("user32")
        user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
        user32.GetAncestor.restype = wintypes.HWND
        hwnd = user32.GetAncestor(window.winfo_id(), 2)
        dwm = ctypes.WinDLL("dwmapi").DwmSetWindowAttribute
        dwm.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
        dwm.restype = ctypes.c_long
        results = []
        for attribute, color in ((35, background), (36, foreground)):
            rgb = [int(color[index:index + 2], 16) for index in (1, 3, 5)]
            value = wintypes.DWORD(rgb[0] | rgb[1] << 8 | rgb[2] << 16)
            results.append(dwm(hwnd, attribute, ctypes.byref(value), ctypes.sizeof(value)) == 0)
        return all(results)
    except (AttributeError, OSError, tk.TclError):
        return False


def gear_image(master, color, size=26):
    """Rasterize an eight-tooth gear with a transparent hub using Tk alone."""
    image = tk.PhotoImage(master=master, width=size, height=size)
    center = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            dx, dy = x - center, y - center
            radius = math.hypot(dx, dy)
            angle = math.atan2(dy, dx)
            outer = size * (0.46 if math.cos(angle * 8) > 0 else 0.36)
            if size * 0.17 <= radius <= outer:
                image.put(color, (x, y))
    return image


class Tooltip:
    """Show a short themed description on pointer hover or keyboard focus."""

    def __init__(self, widget, text, *, background, foreground, font):
        """Attach delayed presentation and cancel it when the widget loses interaction."""
        self.widget, self.text = widget, text
        self.background, self.foreground, self.font = background, foreground, font
        self.pending = None
        self.window = None
        for event in ("<Enter>", "<FocusIn>"):
            widget.bind(event, self.schedule, add="+")
        for event in ("<Leave>", "<FocusOut>", "<ButtonPress>", "<Destroy>"):
            widget.bind(event, self.hide, add="+")

    def schedule(self, event=None):
        """Restart the delay without creating duplicate tooltip windows."""
        self.hide()
        self.pending = self.widget.after(500, self.show)

    def show(self):
        """Place the description below an enabled button without taking focus."""
        self.pending = None
        if self.widget.instate(["disabled"]):
            return
        self.window = tk.Toplevel(self.widget)
        self.window.overrideredirect(True)
        tk.Label(self.window, text=self.text, background=self.background,
                 foreground=self.foreground, font=self.font, padx=8, pady=4).pack()
        self.window.geometry(f"+{self.widget.winfo_rootx()}+"
                             f"{self.widget.winfo_rooty() + self.widget.winfo_height() + 4}")

    def hide(self, event=None):
        """Cancel scheduled work and destroy the description on exit or destruction."""
        if self.pending is not None:
            self.widget.after_cancel(self.pending)
            self.pending = None
        if self.window is not None:
            self.window.destroy()
            self.window = None


class MediaSelector(tk.Canvas):
    """Provide a focusable, rounded two-position selector tied to a Tk StringVar."""

    def __init__(self, parent, variable, *, colors, shades, font):
        """Draw both choices and bind pointer, arrows, Home/End, Space and Return."""
        metrics = tkfont.Font(root=parent, font=font)
        ratio = abs(metrics.actual("size")) / 12
        self.control_width = max(round(220 * ratio), 2 * (max(metrics.measure("Audio"), metrics.measure("Video")) + 16))
        self.control_height = max(round(42 * ratio), metrics.metrics("linespace") + 8)
        self.inset = max(3, round(5 * ratio))
        super().__init__(parent, width=self.control_width, height=self.control_height, background=colors["background"],
                         highlightthickness=0, takefocus=True, cursor="hand2")
        self.variable, self.colors, self.shades, self.font = variable, colors, shades, font
        self.trace = variable.trace_add("write", self._redraw)
        self.bind("<Configure>", self._redraw)
        self.bind("<FocusIn>", self._redraw)
        self.bind("<FocusOut>", self._redraw)
        self.bind("<Button-1>", self._click)
        for key, value in (("Left", "audio"), ("Right", "video"),
                           ("Home", "audio"), ("End", "video")):
            self.bind(f"<{key}>", lambda event, choice=value: self.select(choice))
        for key in ("space", "Return"):
            self.bind(f"<{key}>", self._toggle)
        self.bind("<Destroy>", self._dispose)
        self._redraw()

    def _pill(self, x1, y1, x2, y2, *, fill, outline="", width=1):
        """Draw a capsule with circular ends at the supplied bounds."""
        radius = (y2 - y1) / 2
        return self.create_polygon(
            x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
            x2, y2, x2 - radius, y2, x1 + radius, y2, x1, y2,
            x1, y1 + radius, x1, y1, smooth=True, splinesteps=24,
            fill=fill, outline=outline, width=width,
        )

    def _redraw(self, *args):
        """Reflect current selection, focus and disabled state without changing the variable."""
        self.delete("all")
        width = max(self.control_width, self.winfo_width())
        height = self.control_height
        disabled = str(self.cget("state")) == tk.DISABLED
        focused = self.focus_get() == self
        self._pill(2, 2, width - 2, height - 2, fill=self.shades["input"],
                   outline=self.colors["accent"] if focused else self.shades["border"],
                   width=2 if focused else 1)
        video = self.variable.get() == "video"
        left = width / 2 if video else self.inset
        right = width - self.inset if video else width / 2
        color = self.colors["primary" if video else "accent"]
        self._pill(left, self.inset, right, height - self.inset,
                   fill=self.shades["primary_disabled"] if disabled else color)
        for index, text in enumerate(("Audio", "Video")):
            selected = (index == 1) == video
            self.create_text(width * (0.25 + index * 0.5), height / 2, text=text,
                             font=self.font, fill=self.colors[
                                 "background" if selected else "secondary" if disabled else "text"])

    def select(self, choice):
        """Update the bound choice only while interaction is enabled."""
        if str(self.cget("state")) != tk.DISABLED:
            self.variable.set(choice)
        return "break"

    def _click(self, event):
        """Focus and select the clicked half, unless work has disabled the control."""
        if str(self.cget("state")) != tk.DISABLED:
            self.focus_set()
            self.select("audio" if event.x < self.winfo_width() / 2 else "video")
        return "break"

    def _toggle(self, event=None):
        """Toggle through the same state path used by pointer and arrow input."""
        return self.select("audio" if self.variable.get() == "video" else "video")

    def set_enabled(self, enabled):
        """Change disabled appearance, keyboard traversal and interaction together."""
        self.configure(state=tk.NORMAL if enabled else tk.DISABLED, takefocus=enabled)
        self._redraw()

    def _dispose(self, event):
        """Remove the variable observer when this selector is destroyed."""
        if event.widget == self:
            self.variable.trace_remove("write", self.trace)

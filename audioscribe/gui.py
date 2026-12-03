"""Present themed desktop controls and resolve preferences before starting downloads."""

from dataclasses import replace
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
import tkinter as tk
from tkinter import filedialog, font as tkfont, ttk

from audioscribe.fonts import register_private_fonts

from audioscribe.gui_controls import (
    MediaSelector, TextContextMenu, Tooltip, desktop_work_area, gear_image, native_frame_size, tint_title_bar,
)

from audioscribe.core.ingest import ingest
from audioscribe.core.tools import preflight_tools
from audioscribe.core.config import (
    BROWSERS, load_saved_settings, resolve_cookie_settings, save_settings,
    validate_cookie_settings,
)


# Edit these five values to change the application's color theme.
COLORS = {
    "text": "#e8e5ff",
    "background": "#2d3143",
    "primary": "#d9d6dc",
    "secondary": "#acabb5",
    "accent": "#b3d9ff",
}


def _blend_color(first, second, amount):
    """Derive surface and interaction shades from the five theme colors."""
    channels = []
    for offset in (1, 3, 5):
        first_channel = int(first[offset:offset + 2], 16)
        second_channel = int(second[offset:offset + 2], 16)
        channel = round(first_channel + (second_channel - first_channel) * amount)
        channels.append(f"{channel:02x}")
    return "#" + "".join(channels)


SHADES = {
    "panel": _blend_color(COLORS["background"], COLORS["text"], 0.07),
    "input": _blend_color(COLORS["background"], "#000000", 0.12),
    "border": _blend_color(COLORS["background"], COLORS["secondary"], 0.45),
    "primary_hover": _blend_color(COLORS["primary"], COLORS["accent"], 0.25),
    "primary_disabled": _blend_color(COLORS["background"], COLORS["primary"], 0.5),
    "secondary_hover": _blend_color(COLORS["secondary"], COLORS["primary"], 0.3),
}


def _choose_body_font(root):
    """Prefer Inter, then readable regular-weight alternatives and the system default."""
    available = {family.casefold(): family for family in tkfont.families(root)}
    for candidate in ("Inter", "Segoe UI", "Trebuchet MS"):
        if candidate.casefold() in available:
            return available[candidate.casefold()]
    return tkfont.nametofont("TkDefaultFont", root=root).actual("family")


def _selected_cookie_settings(saved, mode, browser, cookies_file):
    """Resolve an explicit interface choice and validate only its active cookie source."""
    settings = resolve_cookie_settings(
        saved, cookie_mode=mode,
        cookies_from_browser=browser if mode == "browser" else None,
        cookies_file=cookies_file.strip() if mode == "file" else None,
    )
    validate_cookie_settings(settings, mode=mode)
    return settings


def _same_folder(first, second):
    """Compare folder locations without requiring either directory to exist."""
    try:
        return Path(first).expanduser().resolve() == Path(second).expanduser().resolve()
    except (OSError, ValueError):
        return False


class AudioScribeWindow:
    """Run the desktop interface while keeping download work on a background thread."""

    def __init__(self, root: tk.Tk):
        """Load preferences and build the window without validating inactive cookie files."""
        self.root = root
        self.messages = Queue()
        self.busy = False
        self.media_type = tk.StringVar(master=root, value="audio")
        self.allow_playlist = tk.BooleanVar(master=root, value=False)
        self.saved_settings = load_saved_settings()
        cookies = resolve_cookie_settings(self.saved_settings)
        self.output_dir = tk.StringVar(master=root, value=self.saved_settings.output_dir)
        self.cookie_mode = tk.StringVar(master=root, value=(
            "browser" if cookies.cookies_from_browser else "file" if cookies.cookies_file else "none"
        ))
        self.cookie_browser = tk.StringVar(
            master=root, value=cookies.cookies_from_browser or self.saved_settings.cookies_from_browser or "",
        )
        self.cookies_file = tk.StringVar(
            master=root, value=cookies.cookies_file or self.saved_settings.cookies_file or "",
        )
        self.settings_window = None
        self.status = tk.StringVar(master=root, value="Ready to download")
        self.progress_detail = tk.StringVar(master=root, value="Add your links to get started.")
        self.completed_count = tk.StringVar(master=root, value="No items processed yet")
        self.total_items = 0
        self._options_wrapped = False
        self._results_fraction = 0.25
        self._configure_window()
        self._build_window()

    def _configure_window(self):
        """Choose readable fonts and constrain the initial window to the desktop work area."""
        self.root.title("AudioScribe")
        self.root.geometry("540x640")
        self.root.minsize(440, 420)
        self.root.configure(background=COLORS["background"])
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        family = _choose_body_font(self.root)
        self.body_font = (family, 12, "normal")
        self.small_font = (family, 11, "normal")
        self.option_font = (family, 9, "bold")
        self.settings_option_font = (family, 9, "normal")
        self.results_font = (family, 10, "normal")
        self.path_font = (family, 10, "normal")
        self.heading_family = family
        self._configure_styles()
        self.root.bind("<Map>", lambda event: self._tint_caption(event, self.root), add="+")

    def _tint_caption(self, event, window):
        """Tint only the mapped top-level window, leaving native controls intact."""
        if event.widget == window:
            tint_title_bar(window, SHADES["input"], COLORS["text"])

    def _fit_initial_window(self):
        """Reserve measured Results content and native frame space within the work area."""
        self.root.update_idletasks()
        left, top, right, bottom = desktop_work_area(self.root)
        frame_width, frame_height = native_frame_size(self.root)
        max_width = max(1, right - left - frame_width - 32)
        available = max(1, bottom - top - frame_height - 32)
        width = min(540, max_width)
        results_minimum = self._results_minimum_height()
        controls_minimum = self.page.winfo_reqheight()
        height = min(available, max(640, controls_minimum + results_minimum + 10))
        results_height = max(results_minimum, round(height * 0.25))
        if controls_minimum + results_minimum + 10 <= height:
            results_height = min(results_height, height - controls_minimum - 10)
        self._results_fraction = min(0.5, results_height / height)
        self.root.minsize(min(440, width), min(420, height))
        self.root.maxsize(max_width, available)
        self.root.geometry(f"{width}x{height}+{left + 16}+{top + 16}")

    def _configure_styles(self):
        """Apply the existing palette to controls, including browser selection."""
        style = ttk.Style(self.root)
        # Clam supports custom widget colors on Windows.
        style.theme_use("clam")
        style.configure("TFrame", background=COLORS["background"])
        style.configure("Card.TFrame", background=SHADES["panel"])
        style.configure("TLabel", background=COLORS["background"],
                        foreground=COLORS["text"], font=self.body_font)
        style.configure("Title.TLabel", foreground=COLORS["accent"],
                        font=(self.heading_family, 26, "bold"))
        style.configure("SettingsTitle.TLabel", foreground=COLORS["secondary"],
                        font=(self.heading_family, 20, "bold"))
        style.configure("Muted.TLabel", foreground=COLORS["secondary"], font=self.small_font)
        style.configure("Section.TLabel", foreground=COLORS["text"],
                        font=(self.heading_family, 11, "bold"))
        style.configure("Status.TLabel", background=SHADES["panel"],
                        foreground=COLORS["accent"], font=(self.heading_family, 14, "bold"))
        style.configure("Detail.TLabel", background=SHADES["panel"],
                        foreground=COLORS["secondary"], font=self.small_font)
        style.configure("DialogTitle.TLabel", background=SHADES["panel"],
                        foreground=COLORS["accent"], font=(self.heading_family, 16, "bold"))
        style.configure("DialogText.TLabel", background=SHADES["panel"],
                        foreground=COLORS["text"], font=self.body_font)
        style.configure("TEntry", fieldbackground=SHADES["input"],
                        font=self.body_font,
                        foreground=COLORS["text"], insertcolor=COLORS["text"],
                        bordercolor=SHADES["border"], lightcolor=SHADES["border"],
                        darkcolor=SHADES["border"], padding=6,
                        selectbackground=COLORS["accent"],
                        selectforeground=COLORS["background"])
        style.configure("TButton", background=COLORS["secondary"], foreground=COLORS["background"],
                        padding=(12, 6), font=(self.heading_family, 11, "bold"),
                        bordercolor=SHADES["border"], lightcolor=SHADES["border"],
                        darkcolor=SHADES["border"])
        style.map("TButton", background=[("active", SHADES["secondary_hover"])])
        style.configure("Compact.TButton", padding=(6, 6), width=0)
        style.configure("Browse.TButton", padding=(6, 0), width=0)
        style.configure("SettingsAction.TButton", padding=(6, 6), width=0,
                        font=(self.heading_family, 11, "bold"), borderwidth=1, relief="raised")
        style.configure("Apply.SettingsAction.TButton", background=COLORS["primary"])
        style.map("Apply.SettingsAction.TButton",
                  background=[("disabled", SHADES["primary_disabled"]),
                              ("active", SHADES["primary_hover"])])
        style.configure("Gear.TButton", background=COLORS["background"], padding=6,
                        borderwidth=0, focusthickness=2, focuscolor=COLORS["accent"])
        style.map("Gear.TButton", background=[("active", SHADES["panel"])])
        style.configure("TCombobox", fieldbackground=SHADES["input"],
                        foreground=COLORS["text"], background=COLORS["secondary"],
                        arrowcolor=COLORS["background"], padding=6)
        style.map("TCombobox", fieldbackground=[("readonly", SHADES["input"])],
                  foreground=[("readonly", COLORS["text"])],
                  selectbackground=[("readonly", SHADES["input"])],
                  selectforeground=[("readonly", COLORS["text"])])
        self.root.option_add("*TCombobox*Listbox.background", SHADES["input"])
        self.root.option_add("*TCombobox*Listbox.foreground", COLORS["text"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", COLORS["accent"])
        self.root.option_add("*TCombobox*Listbox.selectForeground", COLORS["background"])
        self.root.option_add("*TCombobox*Listbox.font", self.small_font)
        style.configure("Download.TButton", background=COLORS["primary"],
                        foreground=COLORS["background"], font=(self.heading_family, 12, "bold"),
                        padding=(12, 8), borderwidth=0)
        style.map("Download.TButton",
                  background=[("disabled", SHADES["primary_disabled"]),
                              ("active", SHADES["primary_hover"])],
                  foreground=[("disabled", COLORS["background"]),
                              ("active", COLORS["background"])])
        style.configure("Compact.Download.TButton", padding=(6, 8), width=0)
        for widget_style in ("TRadiobutton", "TCheckbutton"):
            style.configure(widget_style, background=COLORS["background"],
                            foreground=COLORS["text"], font=self.body_font,
                            indicatorbackground=SHADES["input"],
                            indicatorforeground=COLORS["background"])
            style.map(widget_style,
                      background=[("active", COLORS["background"])],
                      indicatorbackground=[("selected", COLORS["accent"]),
                                           ("!selected", SHADES["input"])])
        style.configure("Items.Horizontal.TProgressbar", troughcolor=SHADES["input"],
                        background=COLORS["accent"], bordercolor=SHADES["input"],
                        lightcolor=COLORS["accent"], darkcolor=COLORS["accent"],
                        borderwidth=0, thickness=8)
        style.configure("Playlist.TCheckbutton", font=self.option_font)
        style.configure("Settings.TCheckbutton", font=self.settings_option_font)
        style.configure("Settings.TRadiobutton", font=self.settings_option_font)
        style.configure("Vertical.TScrollbar", background=SHADES["border"],
                        troughcolor=SHADES["input"], arrowcolor=COLORS["secondary"],
                        bordercolor=SHADES["input"], lightcolor=SHADES["border"],
                        darkcolor=SHADES["border"])
        style.map("Vertical.TScrollbar", background=[("active", COLORS["secondary"])])

    def _text_box(self, parent, *, height, state=tk.NORMAL, font=None):
        """Build a scrolling text area with an optional independent text font."""
        frame = ttk.Frame(parent)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        # A themed scrollbar avoids the native white scrollbar on Windows.
        text = tk.Text(
            frame, width=1, height=height, wrap=tk.WORD, state=state,
            font=font or self.body_font, background=SHADES["input"],
            foreground=COLORS["text"], insertbackground=COLORS["text"],
            selectbackground=COLORS["accent"], selectforeground=COLORS["background"],
            relief=tk.FLAT, borderwidth=0, highlightthickness=1,
            highlightbackground=SHADES["border"],
            highlightcolor=COLORS["accent"], padx=8, pady=6,
        )
        TextContextMenu(text, read_only=state == tk.DISABLED, font=self.body_font,
                        colors=COLORS, background=SHADES["input"])
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=text.yview)
        text.configure(yscrollcommand=scrollbar.set)
        text.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        return frame, text

    def _build_window(self):
        """Arrange the compact desktop controls with overflow only when space is limited."""
        self.split_frame = ttk.Frame(self.root)
        self.split_frame.grid(row=0, column=0, sticky="nsew")
        self.split_frame.columnconfigure(0, weight=1)
        controls = ttk.Frame(self.split_frame)
        self.controls_panel = controls
        controls.columnconfigure(0, weight=1)
        controls.rowconfigure(0, weight=1)
        self.viewport = tk.Canvas(
            controls, background=COLORS["background"], highlightthickness=0,
            width=1, height=1,
        )
        self.viewport.grid(row=0, column=0, sticky="nsew")
        self.page_scrollbar = ttk.Scrollbar(
            controls, orient=tk.VERTICAL, command=self.viewport.yview)
        self.viewport.configure(yscrollcommand=self.page_scrollbar.set)
        self.page = ttk.Frame(self.viewport, padding=16)
        self.page_window = self.viewport.create_window((0, 0), window=self.page, anchor="nw")
        self.page.columnconfigure(0, weight=1)
        self.page.rowconfigure(3, weight=1)
        frame = self.page

        heading = ttk.Frame(frame)
        heading.grid(row=0, column=0, sticky="ew")
        heading.columnconfigure(0, weight=1)
        ttk.Label(heading, text="AudioScribe", style="Title.TLabel").grid(
            row=0, column=0, sticky="w")
        self.gear = gear_image(self.root, COLORS["secondary"])
        self.settings_button = ttk.Button(
            heading, image=self.gear, style="Gear.TButton", command=self.open_settings, takefocus=True)
        self.settings_button.grid(row=0, column=1, sticky="e", padx=(8, 0))
        self.settings_button.bind("<Return>", lambda event: self.settings_button.invoke())
        self.settings_tooltip = Tooltip(
            self.settings_button, "Settings", background=SHADES["panel"],
            foreground=COLORS["text"], font=self.small_font)
        ttk.Label(frame, text="YouTube URLs", style="Section.TLabel").grid(
            row=2, column=0, sticky="w", pady=(12, 5))
        urls_frame, self.urls = self._text_box(frame, height=3)
        urls_frame.grid(row=3, column=0, sticky="nsew")
        self._build_options(frame)
        self.download_button = ttk.Button(
            frame, text="Download", style="Download.TButton", command=self.start_download)
        self.download_button.grid(row=8, column=0, sticky="ew", pady=10)
        self._build_progress_card(frame)
        self._build_results_section()
        self.split_frame.bind("<Configure>", self._resize_results)
        self.viewport.bind("<Configure>", self._resize_viewport)
        self.page.bind("<Configure>", self._resize_page)
        self.root.bind("<MouseWheel>", self._scroll_page)
        self.root.bind("<Button-4>", self._scroll_page)
        self.root.bind("<Button-5>", self._scroll_page)
        self._fit_initial_window()

    def _build_results_section(self):
        """Keep Results independently resizable with a measured useful initial text area."""
        divider = tk.Frame(
            self.split_frame, height=10, background=COLORS["background"],
            cursor="sb_v_double_arrow",
        )
        self.results_divider = divider
        divider.pack_propagate(False)
        grip = tk.Frame(divider, width=48, height=3,
                        background=COLORS["secondary"], cursor="sb_v_double_arrow")
        grip.pack(expand=True)
        for widget in (divider, grip):
            widget.bind("<ButtonPress-1>", self._start_results_drag)
            widget.bind("<B1-Motion>", self._drag_results)

        self.results_panel = ttk.Frame(self.split_frame, padding=(16, 0, 16, 16))
        # The divider sets this panel's height instead of its text requesting it.
        self.results_panel.grid_propagate(False)
        self.results_panel.columnconfigure(0, weight=1)
        self.results_panel.rowconfigure(1, weight=1)
        self.results_heading = ttk.Label(self.results_panel, text="Results", style="Section.TLabel")
        self.results_heading.grid(row=0, column=0, sticky="w", pady=(0, 5))
        results_frame, self.results = self._text_box(
            self.results_panel, height=3, state=tk.DISABLED, font=self.results_font)
        self.results_content = results_frame
        results_frame.grid(row=1, column=0, sticky="nsew")
        self.results.tag_configure("success", foreground=COLORS["text"])
        self.results.tag_configure("failure", foreground=COLORS["accent"])
        self.show_results("Your download results will appear here.")

    def _results_minimum_height(self):
        """Reserve the complete heading, padding and three requested lines of Results."""
        return self.results_heading.winfo_reqheight() + 5 + self.results_content.winfo_reqheight() + 16

    def _start_results_drag(self, event):
        self._results_drag_y = event.y_root
        self._results_drag_height = self.results_panel.winfo_height()

    def _drag_results(self, event):
        """Resize Results within its measured minimum and the existing half-window limit."""
        available = self.split_frame.winfo_height()
        if available <= 1:
            return
        requested = self._results_drag_height + self._results_drag_y - event.y_root
        minimum = min(self._results_minimum_height(), available // 2)
        height = max(minimum, min(available // 2, requested))
        self._results_fraction = height / available
        self._resize_results()

    def _resize_results(self, event=None):
        """Allocate both panes while keeping Results between its useful minimum and half-height."""
        available = self.split_frame.winfo_height()
        if available <= 1:
            return
        minimum = min(self._results_minimum_height(), available // 2)
        height = max(minimum, min(available // 2,
                                 round(available * self._results_fraction)))
        divider_height = 10
        divider_y = available - height - divider_height
        self.controls_panel.place(x=0, y=0, relwidth=1, height=divider_y)
        self.results_divider.place(x=0, y=divider_y, relwidth=1, height=divider_height)
        self.results_panel.place(x=0, y=available - height, relwidth=1, height=height)

    def _resize_viewport(self, event):
        self.viewport.itemconfigure(self.page_window, width=event.width)
        self.root.after_idle(self._update_page_height)

    def _resize_page(self, event):
        """Re-evaluate overflow after control geometry or wrapped text changes."""
        self.root.after_idle(self._update_page_height)

    def _update_page_height(self):
        requested = self.page.winfo_reqheight()
        available = self.viewport.winfo_height()
        height = max(requested, available)
        self.viewport.itemconfigure(self.page_window, height=height)
        self.viewport.configure(scrollregion=(0, 0, self.viewport.winfo_width(), height))
        # High display scaling can need more space than a compact window provides.
        if requested > available:
            self.page_scrollbar.grid(row=0, column=1, sticky="ns")
        else:
            self.page_scrollbar.grid_remove()
            self.viewport.yview_moveto(0)

    def _scroll_page(self, event):
        # Text fields keep their own scrolling; the outer page scrolls elsewhere.
        if (event.widget in (self.urls, self.results) or
                str(event.widget).startswith(str(self.results_panel))):
            return
        if self.viewport.yview() == (0.0, 1.0):
            return
        if event.num == 4:
            steps = -1
        elif event.num == 5:
            steps = 1
        else:
            steps = -1 if event.delta > 0 else 1
        self.viewport.yview_scroll(steps, "units")
        return "break"

    def _build_options(self, frame):
        """Place the shared-state segmented selector beside playlist permission."""
        options = ttk.Frame(frame)
        options.grid(row=4, column=0, sticky="ew", pady=10)
        self.media_selector = MediaSelector(
            options, self.media_type, colors=COLORS, shades=SHADES, font=self.option_font)
        self.media_selector.grid(row=0, column=0, sticky="w")
        self.playlist_option = ttk.Checkbutton(
            options, text="Allow playlists", variable=self.allow_playlist, style="Playlist.TCheckbutton")
        self.playlist_option.grid(row=0, column=1, sticky="w", padx=(20, 0))
        options.bind("<Configure>", self._layout_options)

    def _layout_options(self, event):
        """Wrap playlist permission beneath the selector only when width requires it."""
        required = sum(widget.winfo_reqwidth() for widget in (
            self.media_selector, self.playlist_option)) + 20
        wrapped = event.width < required
        if wrapped == self._options_wrapped:
            return
        self._options_wrapped = wrapped
        self.playlist_option.grid_configure(
            row=1 if wrapped else 0, column=0 if wrapped else 1,
            columnspan=2 if wrapped else 1,
            padx=0 if wrapped else (20, 0), pady=(6, 0) if wrapped else 0,
        )

    def open_settings(self):
        """Open one draft-settings dialog, or focus it again, unless a download is active."""
        if self.busy:
            return
        if self.settings_window is not None and self.settings_window.window.winfo_exists():
            self.settings_window.focus()
            return
        self.settings_window = SettingsWindow(self)

    def _selected_cookies(self):
        """Validate the explicit current selection without consulting environment overrides."""
        return _selected_cookie_settings(
            self.saved_settings, self.cookie_mode.get(),
            self.cookie_browser.get(), self.cookies_file.get(),
        )

    def _save_preferences(self, preferences, *, parent=None):
        """Save before updating active preferences; report failures without applying changes."""
        try:
            save_settings(preferences)
        except (OSError, ValueError):
            self._show_notice(
                "Settings not saved",
                "Your preferences could not be saved. Previous settings are still active. "
                "Please try Apply again or cancel your changes.",
                parent=parent,
            )
            return False
        self.saved_settings = preferences
        return True

    def _build_progress_card(self, frame):
        """Build the unchanged item-count progress presentation below preferences."""
        card = ttk.Frame(frame, padding=12, style="Card.TFrame")
        card.grid(row=9, column=0, sticky="ew")
        card.columnconfigure(0, weight=1)
        ttk.Label(card, textvariable=self.status, style="Status.TLabel").grid(
            row=0, column=0, sticky="w")
        detail = ttk.Label(card, textvariable=self.progress_detail, style="Detail.TLabel")
        detail.grid(row=1, column=0, sticky="ew", pady=(3, 8))
        card.bind("<Configure>", lambda event: detail.configure(
            wraplength=max(150, event.width - 24)))
        self.progress_bar = ttk.Progressbar(
            card, style="Items.Horizontal.TProgressbar", mode="determinate",
            maximum=1, value=0)
        self.progress_bar.grid(row=2, column=0, sticky="ew")
        ttk.Label(card, textvariable=self.completed_count, style="Detail.TLabel").grid(
            row=3, column=0, sticky="w", pady=(6, 0))

    def _show_notice(self, title, message, *, parent=None):
        """Show an existing themed notice and restore a Settings dialog's modal grab."""
        parent = parent if parent is not None else self.root
        previous_grab = parent.grab_current()
        dialog = tk.Toplevel(parent, background=SHADES["panel"])
        dialog.withdraw()
        dialog.title(title)
        dialog.transient(parent)
        dialog.resizable(False, False)
        width = min(400, max(280, parent.winfo_width() - 48))
        body = ttk.Frame(dialog, padding=20, style="Card.TFrame")
        body.pack(fill=tk.BOTH, expand=True)
        body.columnconfigure(1, weight=1)
        icon = tk.Canvas(body, width=48, height=52,
                         background=SHADES["panel"], highlightthickness=0)
        icon.create_polygon(
            4, 47, 24, 5, 44, 47,
            outline=COLORS["accent"],
            fill=SHADES["panel"],
            width=2,
        )
        icon.create_line(
            24, 21, 24, 32,
            fill=COLORS["accent"],
            width=3,
        )
        icon.create_oval(
            23, 38, 25, 40,
            fill=COLORS["accent"],
            outline=COLORS["accent"],
        )
        icon.grid(row=0, column=0, rowspan=2, sticky="n", padx=(0, 14))
        ttk.Label(body, text=title, style="DialogTitle.TLabel",
                  wraplength=width - 104).grid(row=0, column=1, sticky="w")
        ttk.Label(body, text=message, style="DialogText.TLabel",
                  wraplength=width - 104).grid(row=1, column=1, sticky="w", pady=(12, 20))
        button = ttk.Button(body, text="OK", style="Download.TButton", command=dialog.destroy)
        button.grid(row=2, column=0, columnspan=2, sticky="ew")
        dialog.bind("<Return>", lambda event: dialog.destroy())
        dialog.bind("<Escape>", lambda event: dialog.destroy())
        dialog.protocol("WM_DELETE_WINDOW", dialog.destroy)
        dialog.update_idletasks()
        x = max(0, parent.winfo_rootx() + (parent.winfo_width() - width) // 2)
        y = max(0, parent.winfo_rooty() +
                (parent.winfo_height() - dialog.winfo_reqheight()) // 2)
        dialog.geometry(f"{width}x{dialog.winfo_reqheight()}+{x}+{y}")
        previous_focus = parent.focus_get()
        dialog.deiconify()
        dialog.wait_visibility()
        dialog.grab_set()
        button.focus_set()
        parent.wait_window(dialog)
        if previous_grab is not None and previous_grab.winfo_exists():
            previous_grab.grab_set()
        if previous_focus is not None and previous_focus.winfo_exists():
            previous_focus.focus_set()

    def show_results(self, text):
        self.results.configure(state=tk.NORMAL)
        self.results.delete("1.0", tk.END)
        self.results.insert(tk.END, text)
        self.results.configure(state=tk.DISABLED)

    def append_result(self, text, *, succeeded):
        self.results.configure(state=tk.NORMAL)
        self.results.insert(tk.END, text + "\n", "success" if succeeded else "failure")
        self.results.see(tk.END)
        self.results.configure(state=tk.DISABLED)

    def start_download(self):
        """Validate active cookies and launch work with an immutable settings snapshot."""
        if self.busy:
            return
        urls = [line.strip() for line in self.urls.get("1.0", tk.END).splitlines()
                if line.strip()]
        output_dir = self.output_dir.get().strip()
        if not urls:
            self._show_notice("Missing URLs", "Enter at least one URL.")
            return
        if not output_dir:
            self._show_notice("Missing folder", "Choose an output folder.")
            return
        try:
            settings = self._selected_cookies()
        except ValueError as error:
            self._show_notice("Invalid cookie selection", str(error))
            return
        options = {
            "inputs": urls,
            "output_dir": output_dir,
            "allow_playlist": self.allow_playlist.get(),
            "media_type": self.media_type.get(),
            "settings": settings,
        }
        self.busy = True
        self.settings_button.configure(state=tk.DISABLED)
        self.media_selector.set_enabled(False)
        self.total_items = 0
        self.download_button.configure(state=tk.DISABLED, text="Downloading…")
        self.status.set("Preparing downloads…")
        self.progress_detail.set("Reading links and playlists. This may take a moment.")
        self.completed_count.set("Waiting for item count…")
        self.progress_bar.configure(maximum=1, value=0)
        self.show_results(f"Saving to: {output_dir}\n\n")
        Thread(target=self.run_download, args=(options,), daemon=True).start()
        self.root.after(100, self.check_download)

    def queue_progress(self, event):
        # The worker sends snapshots; only the main thread updates widgets.
        self.messages.put(("progress", dict(event)))

    def run_download(self, options):
        """Preflight packaged tools on the worker before ingest can create a download job."""
        try:
            failure = preflight_tools()
            if failure is not None:
                self.messages.put(("tool_setup", failure))
                return
            result = ingest(**options, on_event=self.queue_progress)
        except Exception as exc:
            self.messages.put(("error", str(exc)))
        else:
            self.messages.put(("result", result))

    def check_download(self):
        # Bound each batch so a large queue cannot starve window input.
        for _ in range(100):
            try:
                kind, payload = self.messages.get_nowait()
            except Empty:
                break
            if kind == "progress":
                self.display_progress(payload)
                continue
            self.busy = False
            self.settings_button.configure(state=tk.NORMAL)
            self.media_selector.set_enabled(True)
            self.download_button.configure(state=tk.NORMAL, text="Download")
            if kind == "tool_setup":
                self.status.set("Tool setup required")
                self.progress_detail.set("No download started. See Results for setup instructions.")
                self.completed_count.set("No items started")
                self.show_results(payload.message)
                self._show_notice("Tool setup required", payload.summary + "\n\nSee Results for setup steps.")
            elif kind == "error":
                self.status.set("Failed")
                self.progress_detail.set("Download stopped. See the error below.")
                self.show_results(f"Download failed:\n{payload}")
            else:
                self.display_result(payload)
            return
        if self.busy:
            self.root.after(100, self.check_download)

    def display_progress(self, event):
        # Job-level starting/finished events have no item counters.
        total = event.get("total_items")
        index = event.get("item_index")
        if not total or not index:
            return
        completed = event.get("completed_items", 0)
        self.total_items = total
        self.progress_bar.configure(maximum=total, value=completed)
        self.completed_count.set(f"Processed {completed} of {total} items")
        stage = event.get("stage")
        if stage == "downloading":
            self.status.set(f"Downloading {index} of {total}")
            self.progress_detail.set(event.get("title") or event.get("url") or "Processing item…")
        elif stage in {"finished", "failed"}:
            succeeded = stage == "finished"
            title = event.get("title") or event.get("url") or "Unknown item"
            self.append_result(f"{'OK' if succeeded else 'FAILED'}: {title}", succeeded=succeeded)

    def display_result(self, result):
        if result.get("requires_confirmation"):
            self.status.set("Playlist permission required")
            self.progress_detail.set("Enable 'Allow playlists' to continue.")
            self.completed_count.set("No items downloaded")
            self.show_results(
                "This request includes a playlist.\n\n"
                "To download it, tick 'Allow playlists' and click Download again."
            )
            return

        items = result.get("items") or []
        succeeded = sum(bool(item.get("ok")) for item in items)
        failed = len(items) - succeeded

        if self.total_items:
            self.progress_bar.configure(maximum=self.total_items, value=len(items))
        self.completed_count.set(f"Successful: {succeeded}  |  Failed: {failed}")
        self.progress_detail.set("Finished. See the results below.")

        if result.get("ok"):
            self.status.set("Completed")
        elif succeeded:
            self.status.set("Completed with errors")
        else:
            self.status.set("Failed")

        lines = [
            result.get("message") or "Download finished.",
            f"Successful: {succeeded} | Failed: {failed}",
            "",
        ]

        for item in items:
            title = item.get("title") or item.get("url") or "Unknown item"
            label = "OK" if item.get("ok") else "FAILED"
            lines.append(f"{label}: {title}")

            if item.get("file_path"):
                lines.append(f"Saved to: {item['file_path']}")

            if item.get("error"):
                lines.append(
                    f"Error: {item['error'].get('message', 'Download failed')}"
                )

            for warning in item.get("warnings") or []:
                lines.append(f"Warning: {warning}")

            lines.append("")

        for error in result.get("errors") or []:
            lines.append(f"Error: {error}")

        for warning in result.get("warnings") or []:
            lines.append(f"Warning: {warning}")

        self.show_results("\n".join(lines))

    def close_window(self):
        if self.busy:
            self._show_notice(
                "Download in progress",
                "Please wait until the download finishes before closing.",
            )
            return

        self.root.destroy()


class SettingsWindow:
    """Edit isolated folder/cookie drafts and commit them only through successful Apply."""

    def __init__(self, owner):
        """Copy active values and derive the checkbox without changing saved preferences."""
        self.owner = owner
        self.window = tk.Toplevel(owner.root, background=COLORS["background"])
        self.window.title("Settings")
        self.window.transient(owner.root)
        self.window.minsize(460, 1)
        self.window.resizable(True, False)
        self.window.bind("<Map>", lambda event: owner._tint_caption(event, self.window), add="+")
        self.output_dir = tk.StringVar(master=owner.root, value=owner.output_dir.get())
        self.cookie_mode = tk.StringVar(master=owner.root, value=owner.cookie_mode.get())
        self.cookie_browser = tk.StringVar(master=owner.root, value=owner.cookie_browser.get())
        self.cookies_file = tk.StringVar(master=owner.root, value=owner.cookies_file.get())
        self.remember_folder = tk.BooleanVar(
            master=owner.root, value=_same_folder(owner.output_dir.get(), owner.saved_settings.output_dir),
        )
        self.window.protocol("WM_DELETE_WINDOW", self.cancel)
        self.window.bind("<Escape>", self.cancel)
        self._build_contents()
        self.window.grab_set()
        self.focus()

    def _build_contents(self):
        """Align the compact Settings title with the existing folder and cookie controls."""
        frame = ttk.Frame(self.window, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text="Settings", style="SettingsTitle.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 14))
        ttk.Label(frame, text="Download folder", style="Section.TLabel").grid(
            row=1, column=0, sticky="w", pady=(0, 5))
        folder = ttk.Frame(frame)
        folder.grid(row=2, column=0, sticky="ew")
        folder.columnconfigure(0, weight=1)
        self.folder_entry = ttk.Entry(folder, textvariable=self.output_dir, width=1, font=self.owner.path_font)
        TextContextMenu(self.folder_entry, font=self.owner.body_font, colors=COLORS, background=SHADES["input"])
        self.folder_entry.grid(
            row=0, column=0, sticky="ew")
        ttk.Button(folder, text="Browse…", style="Browse.TButton", width=0,
                   command=self.choose_folder).grid(row=0, column=1, padx=(8, 0), sticky="ns")
        ttk.Checkbutton(frame, text="Remember as default", variable=self.remember_folder,
                        style="Settings.TCheckbutton").grid(
            row=3, column=0, sticky="w", pady=(6, 12))
        ttk.Label(frame, text="Cookies", style="Section.TLabel").grid(row=4, column=0, sticky="w")
        modes = ttk.Frame(frame)
        modes.grid(row=5, column=0, sticky="w", pady=5)
        for column, (label, value) in enumerate((
            ("None", "none"), ("Browser", "browser"), ("Cookies file", "file"),
        )):
            ttk.Radiobutton(
                modes, text=label, value=value, variable=self.cookie_mode,
                command=self._update_cookie_controls, style="Settings.TRadiobutton",
            ).grid(row=0, column=column, sticky="w", padx=(0, 12))
        self.browser_controls = ttk.Frame(frame)
        self.browser_controls.grid(row=6, column=0, sticky="ew")
        self.browser_controls.columnconfigure(0, weight=1)
        ttk.Combobox(
            self.browser_controls, textvariable=self.cookie_browser, values=BROWSERS,
            state="readonly", font=self.owner.small_font,
        ).grid(row=0, column=0, sticky="ew")
        self.file_controls = ttk.Frame(frame)
        self.file_controls.grid(row=7, column=0, sticky="ew")
        self.file_controls.columnconfigure(0, weight=1)
        self.cookies_file_entry = ttk.Entry(self.file_controls, textvariable=self.cookies_file, width=1, font=self.owner.path_font)
        TextContextMenu(self.cookies_file_entry, font=self.owner.body_font, colors=COLORS, background=SHADES["input"])
        self.cookies_file_entry.grid(
            row=0, column=0, sticky="ew")
        ttk.Button(self.file_controls, text="Browse…", style="Browse.TButton", width=0,
                   command=self.choose_cookies_file).grid(
            row=0, column=1, padx=(8, 0), sticky="ns")
        actions = ttk.Frame(frame)
        actions.grid(row=8, column=0, sticky="e", pady=(16, 0))
        actions.columnconfigure(0, weight=1, uniform="settings_actions")
        actions.columnconfigure(1, minsize=8)
        actions.columnconfigure(2, weight=1, uniform="settings_actions")
        ttk.Button(actions, text="Cancel", style="SettingsAction.TButton", width=0,
                   command=self.cancel).grid(row=0, column=0, sticky="nsew")
        ttk.Button(actions, text="Apply", style="Apply.SettingsAction.TButton", width=0,
                   command=self.apply).grid(row=0, column=2, sticky="nsew")
        self._update_cookie_controls()

    def focus(self):
        """Focus the existing dialog instead of opening a duplicate."""
        self.window.deiconify()
        self.window.lift()
        self.window.focus_set()

    def _update_cookie_controls(self):
        """Change visibility only, retaining all inactive draft selections."""
        for controls, mode in ((self.browser_controls, "browser"), (self.file_controls, "file")):
            if self.cookie_mode.get() == mode:
                controls.grid()
            else:
                controls.grid_remove()

    def choose_folder(self):
        """Browse into the draft folder without applying or saving it."""
        selected = filedialog.askdirectory(parent=self.window, title="Choose download folder")
        if selected:
            self.output_dir.set(selected)

    def choose_cookies_file(self):
        """Remember only the selected external path in the draft; never read cookie contents."""
        selected = filedialog.askopenfilename(parent=self.window, title="Choose cookies file")
        if selected:
            self.cookies_file.set(selected)

    def apply(self):
        """Validate, save atomically, update active values, and close only on success."""
        if self.owner.busy:
            return
        try:
            folder = self.output_dir.get().strip()
            if not folder:
                raise ValueError("Choose an output folder.")
            folder_path = Path(folder).expanduser().resolve()
            if folder_path.exists() and not folder_path.is_dir():
                raise ValueError("The output folder must be a directory.")
            settings = _selected_cookie_settings(
                self.owner.saved_settings, self.cookie_mode.get(),
                self.cookie_browser.get(), self.cookies_file.get(),
            )
            preferences = replace(
                self.owner.saved_settings,
                output_dir=str(folder_path) if self.remember_folder.get() else self.owner.saved_settings.output_dir,
                cookie_mode=None if self.cookie_mode.get() == "none" else self.cookie_mode.get(),
                cookie_configured=True,
            )
            browser = self.cookie_browser.get()
            browser_name = browser.split(":", 1)[0].split("+", 1)[0]
            if not browser or browser_name in BROWSERS or settings.cookies_from_browser is not None:
                preferences = replace(preferences, cookies_from_browser=browser or None)
            cookies_file = self.cookies_file.get().strip()
            if not cookies_file:
                preferences = replace(preferences, cookies_file=None)
            elif "\x00" not in cookies_file:
                try:
                    preferences = replace(preferences, cookies_file=str(Path(cookies_file).expanduser().resolve()))
                except (OSError, ValueError):
                    if self.cookie_mode.get() == "file":
                        raise
        except (OSError, ValueError) as error:
            self.owner._show_notice("Invalid settings", str(error), parent=self.window)
            return
        if not self.owner._save_preferences(preferences, parent=self.window):
            return
        self.owner.output_dir.set(str(folder_path))
        self.owner.cookie_mode.set(self.cookie_mode.get())
        self.owner.cookie_browser.set(browser)
        self.owner.cookies_file.set(preferences.cookies_file or "")
        self.cancel()

    def cancel(self, event=None):
        """Discard unapplied drafts for Cancel, Escape, and the window close control."""
        if self.window.grab_current() == self.window:
            self.window.grab_release()
        self.window.destroy()
        if self.owner.settings_window is self:
            self.owner.settings_window = None
        self.owner.root.focus_set()
        return "break"


def main():
    """Register private fonts before Tk caches font families, then open the desktop UI."""
    register_private_fonts()
    root = tk.Tk()
    AudioScribeWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()

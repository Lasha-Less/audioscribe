"""Gate packaged Windows startup on explicit agreement and provide offline notices."""

import sys
import tkinter as tk
from tkinter import ttk

from audioscribe import component_terms as terms
from audioscribe import gui
from audioscribe.gui_controls import TextContextMenu, desktop_work_area, native_frame_size, tint_title_bar


TITLE = "Microsoft component conditions"
INTRODUCTION = (
    "AudioScribe includes Microsoft runtime components.\n"
    "Please review the conditions below. They concern Microsoft’s code only."
)
ATTRIBUTION = (
    "These terms were prepared for AudioScribe and apply only to the "
    "included Microsoft components. They are not an agreement issued "
    "by Microsoft."
)
NOTICES_INTRODUCTION = (
    "AudioScribe includes components made by others. Their original "
    "licences and copyright notices are available below."
)


def notice_label(path):
    """Use a readable component/document title while preserving original resource paths."""
    import json

    directory = terms.resource_directory() / "notices"
    relative = path.relative_to(directory).as_posix()
    try:
        labels = json.loads((directory / "labels.json").read_bytes())
        label = labels.get(relative)
        if isinstance(label, str) and label.strip():
            return label
    except (OSError, UnicodeError, ValueError):
        pass
    return " - ".join(part.replace("_", " ").replace("-", " ")
                      for part in path.relative_to(directory).with_suffix("").parts)


def configure_window(window, title, *, width=800, height=680):
    """Apply the approved fonts/palette and fit a resizable dialog inside the work area."""
    window.title(title)
    window.configure(background=gui.COLORS["background"])
    family = gui._choose_body_font(window)
    style = ttk.Style(window)
    style.theme_use("clam")
    style.configure("Terms.TFrame", background=gui.COLORS["background"])
    style.configure("Terms.TLabel", background=gui.COLORS["background"],
                    foreground=gui.COLORS["text"], font=(family, 12, "normal"))
    style.configure("TermsTitle.TLabel", background=gui.COLORS["background"],
                    foreground=gui.COLORS["accent"], font=(family, 16, "bold"))
    style.configure("Terms.TButton", background=gui.COLORS["secondary"],
                    foreground=gui.COLORS["background"], font=(family, 11, "bold"), padding=(8, 7))
    style.map("Terms.TButton", background=[("active", gui.SHADES["secondary_hover"])])
    style.configure("Agree.Terms.TButton", background=gui.COLORS["primary"])
    style.map("Agree.Terms.TButton", background=[("active", gui.SHADES["primary_hover"])])
    style.configure("Terms.Vertical.TScrollbar", background=gui.SHADES["border"],
                    troughcolor=gui.SHADES["input"], arrowcolor=gui.COLORS["secondary"])
    style.configure("Terms.TCombobox", fieldbackground=gui.SHADES["input"],
                    foreground=gui.COLORS["text"], background=gui.COLORS["secondary"],
                    arrowcolor=gui.COLORS["background"], padding=6)
    style.map("Terms.TCombobox", fieldbackground=[("readonly", gui.SHADES["input"])],
              foreground=[("readonly", gui.COLORS["text"])],
              selectbackground=[("readonly", gui.SHADES["input"])],
              selectforeground=[("readonly", gui.COLORS["text"])])
    window.option_add("*TCombobox*Listbox.font", (family, 11, "normal"))
    window.option_add("*TCombobox*Listbox.background", gui.SHADES["input"])
    window.option_add("*TCombobox*Listbox.foreground", gui.COLORS["text"])
    window.update_idletasks()
    left, top, right, bottom = desktop_work_area(window)
    frame_width, frame_height = native_frame_size(window)
    maximum_width = max(1, right - left - frame_width - 32)
    maximum_height = max(1, bottom - top - frame_height - 32)
    width, height = min(width, maximum_width), min(height, maximum_height)
    window.minsize(min(460, width), min(350, height))
    window.geometry(f"{width}x{height}+{left + 16}+{top + 16}")
    window.bind("<Map>", lambda event: tint_title_bar(window, gui.SHADES["input"], gui.COLORS["text"])
                if event.widget == window else None, add="+")
    return family


def text_area(parent, family):
    """Create a read-only selectable text area with working copy and scrolling controls."""
    frame = ttk.Frame(parent, style="Terms.TFrame")
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(0, weight=1)
    text = tk.Text(frame, wrap="word", width=1, height=12, font=(family, 12, "normal"),
                   background=gui.SHADES["input"], foreground=gui.COLORS["text"],
                   selectbackground=gui.COLORS["accent"], selectforeground=gui.COLORS["background"],
                   relief="flat", borderwidth=0, padx=12, pady=10,
                   highlightthickness=1, highlightbackground=gui.SHADES["border"],
                   highlightcolor=gui.COLORS["accent"], state="disabled")
    TextContextMenu(text, read_only=True, colors=gui.COLORS, background=gui.SHADES["input"])
    text.grid(row=0, column=0, sticky="nsew")
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=text.yview, style="Terms.Vertical.TScrollbar")
    scrollbar.grid(row=0, column=1, sticky="ns")
    text.configure(yscrollcommand=scrollbar.set)

    def select_all(event):
        """Allow selecting the full notice without enabling edits."""
        text.tag_add("sel", "1.0", "end-1c")
        return "break"

    text.bind("<Control-a>", select_all)
    return frame, text


def replace_text(widget, content):
    """Replace displayed content while keeping the text selectable but noneditable."""
    widget.configure(state="normal")
    widget.delete("1.0", "end")
    widget.insert("1.0", content)
    widget.configure(state="disabled")
    widget.yview_moveto(0)


class OriginalNotices:
    """Read bundled original documents offline without accepting any agreement."""

    def __init__(self, owner):
        """Build a local-only document chooser and readable notice viewer."""
        self.window = tk.Toplevel(owner)
        self.window._notice_reader = self
        self.previous_grab = owner.grab_current()
        family = configure_window(self.window, "Third-party licences")
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(3, weight=1)
        self.files = terms.original_notice_files()
        names = [notice_label(p) for p in self.files]
        ttk.Label(self.window, text="Third-party licences", style="TermsTitle.TLabel").grid(
            row=0, column=0, sticky="w", padx=20, pady=(16, 8))
        self.introduction = ttk.Label(self.window, text=NOTICES_INTRODUCTION,
                                      style="Terms.TLabel", wraplength=740)
        self.introduction.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 10))
        self.chooser = ttk.Combobox(self.window, values=names, state="readonly", style="Terms.TCombobox",
                                    font=(family, 11, "normal"))
        self.chooser.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 10))
        frame, self.text = text_area(self.window, family)
        frame.grid(row=3, column=0, sticky="nsew", padx=20)
        ttk.Button(self.window, text="Close", command=self.close, style="Terms.TButton").grid(
            row=4, column=0, sticky="e", padx=20, pady=14)
        self.window.bind("<Configure>", self.resize, add="+")
        self.window.bind("<Escape>", self.close)
        self.window.protocol("WM_DELETE_WINDOW", self.close)
        self.chooser.bind("<<ComboboxSelected>>", self.load_notice)
        if names:
            self.chooser.current(0)
        self.load_notice()
        if self.previous_grab is not None:
            self.window.wait_visibility()
            self.window.grab_set()

    def resize(self, event=None):
        """Keep the viewer introduction readable when its window is resized."""
        if event is None or event.widget == self.window:
            self.introduction.configure(wraplength=max(100, self.window.winfo_width() - 48))

    def close(self, event=None):
        """Close the reader and restore a Settings dialog's pre-existing modal grab."""
        self.window.destroy()
        if self.previous_grab is not None and self.previous_grab.winfo_exists():
            self.previous_grab.grab_set()
        return "break"

    def load_notice(self, event=None):
        """Read only a packaged document selected from the previously enumerated paths."""
        index = self.chooser.current()
        try:
            content = self.files[index].read_bytes().decode("utf-8") if index >= 0 else "Original notices are unavailable."
        except (OSError, UnicodeError):
            content = "This original notice could not be read. Keep the complete program folder together."
        replace_text(self.text, content)


def open_original_notices(owner):
    """Focus one offline reader per owner; viewing never reads or writes acceptance."""
    active = owner.grab_current()
    if active is not None:
        owner = active
    reader = getattr(owner, "_notice_reader", None)
    if reader is not None:
        owner.lift()
        return reader
    viewer = getattr(owner, "_original_notices", None)
    if viewer is None or not viewer.window.winfo_exists():
        viewer = OriginalNotices(owner)
        owner._original_notices = viewer
    viewer.window.lift()
    viewer.window.focus_set()
    return viewer


class AgreementWindow:
    """Obtain explicit consent, closing successfully only after the digest is saved."""

    def __init__(self, owner, contents):
        """Display the adopted resource without loading preferences or creating download jobs."""
        self.accepted = False
        self.digest = terms.agreement_digest(contents)
        self.window = tk.Toplevel(owner)
        family = configure_window(self.window, TITLE)
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(3, weight=1)
        ttk.Label(self.window, text=TITLE, style="TermsTitle.TLabel").grid(
            row=0, column=0, sticky="w", padx=20, pady=(16, 8))
        self.introduction = ttk.Label(self.window, text=INTRODUCTION, style="Terms.TLabel", wraplength=740)
        self.introduction.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 8))
        self.attribution = ttk.Label(self.window, text=ATTRIBUTION,
                                     style="Terms.TLabel", wraplength=740)
        self.attribution.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 10))
        frame, self.text = text_area(self.window, family)
        frame.grid(row=3, column=0, sticky="nsew", padx=20)
        replace_text(self.text, contents.decode("utf-8"))
        self.message = ttk.Label(self.window, text="Third-party licences remain available later with F1.",
                                 style="Terms.TLabel", wraplength=740)
        self.message.grid(row=4, column=0, sticky="ew", padx=20, pady=(10, 0))
        self.actions = ttk.Frame(self.window, style="Terms.TFrame")
        self.actions.grid(row=5, column=0, sticky="ew", padx=20, pady=14)
        self.actions.columnconfigure(0, weight=1)
        self.notices_button = ttk.Button(self.actions, text="Third-party licences", style="Terms.TButton",
                                         command=lambda: open_original_notices(self.window))
        self.exit_button = ttk.Button(self.actions, text="Exit", style="Terms.TButton", command=self.decline)
        self.agree_button = ttk.Button(self.actions, text="Agree and continue", style="Agree.Terms.TButton", command=self.agree)
        self.window.bind("<Configure>", self.resize, add="+")
        self.window.bind("<Escape>", self.decline)
        self.window.protocol("WM_DELETE_WINDOW", self.decline)
        self.resize()
        # No Return binding or default acceptance; focus text, never the agree action.
        self.text.focus_set()

    def resize(self, event=None):
        """Keep explanations wrapped and actions reachable at narrow window widths."""
        if event is not None and event.widget != self.window:
            return
        width = self.window.winfo_width()
        for label in (self.introduction, self.attribution, self.message):
            label.configure(wraplength=max(100, width - 48))
        for button in (self.notices_button, self.exit_button, self.agree_button):
            button.grid_forget()
        if width < 650:
            self.notices_button.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 8))
            self.exit_button.grid(row=1, column=1, padx=(8, 0))
            self.agree_button.grid(row=1, column=2, padx=(8, 0))
        else:
            self.notices_button.grid(row=0, column=0, sticky="w")
            self.exit_button.grid(row=0, column=1, padx=(8, 0))
            self.agree_button.grid(row=0, column=2, padx=(8, 0))

    def agree(self):
        """Persist explicit consent or keep the screen open with an accurate themed error."""
        try:
            terms.save_acceptance(self.digest)
        except OSError:
            self.message.configure(text="Your acceptance was not saved. Please try again or choose Exit.")
            return
        self.accepted = True
        self.window.destroy()

    def decline(self, event=None):
        """Exit, Escape and window close leave acceptance false and start no application."""
        self.window.destroy()
        return "break"


def main():
    """Leave source startup unchanged; gate only the frozen Windows desktop entry point."""
    if not getattr(sys, "frozen", False) or sys.platform != "win32":
        gui.main()
        return
    gui.register_private_fonts()
    root = tk.Tk()
    root.withdraw()
    try:
        contents = terms.agreement_bytes()
        contents.decode("utf-8")
    except (OSError, UnicodeError):
        # No consent may be inferred when the packaged agreement cannot be read.
        family = configure_window(root, TITLE, width=600, height=240)
        ttk.Label(root, text="The component conditions are missing or unreadable.\n"
                  "Keep the complete program folder together and obtain a fresh copy.",
                  style="Terms.TLabel", wraplength=540).pack(padx=20, pady=20)
        ttk.Button(root, text="Exit", command=root.destroy, style="Terms.TButton").pack(pady=10)
        root.deiconify()
        root.mainloop()
        return
    if not terms.has_accepted(terms.agreement_digest(contents)):
        screen = AgreementWindow(root, contents)
        root.wait_window(screen.window)
        if not screen.accepted:
            root.destroy()
            return
    gui.AudioScribeWindow(root)
    root.bind_all("<F1>", lambda event: open_original_notices(root))
    root.deiconify()
    root.mainloop()

"""Load application-owned Inter fonts privately on Windows before Tk initializes."""

import ctypes
from pathlib import Path
import sys


FR_PRIVATE = 0x10


def bundled_font_paths() -> tuple[Path, Path]:
    """Locate static fonts beside this module in source or a PyInstaller bundle."""
    directory = Path(__file__).resolve().parent / "resources" / "fonts"
    return directory / "Inter-Regular.ttf", directory / "Inter-Bold.ttf"


def register_private_fonts() -> bool:
    """Register both Inter faces for this process, retaining fallbacks on any failure.

    FR_PRIVATE keeps the fonts enumerable inside this process without installing
    them system-wide. Windows removes them on process exit. Roll back a partial
    registration so a missing face does not leave an incomplete private family.
    """
    if sys.platform != "win32":
        return False
    loaded = []
    try:
        paths = bundled_font_paths()
        if not all(path.is_file() for path in paths):
            return False
        gdi32 = ctypes.WinDLL("gdi32")
        add = gdi32.AddFontResourceExW
        remove = gdi32.RemoveFontResourceExW
        for function in (add, remove):
            function.argtypes = [ctypes.c_wchar_p, ctypes.c_uint, ctypes.c_void_p]
            function.restype = ctypes.c_int
        for path in paths:
            if not add(str(path), FR_PRIVATE, None):
                raise OSError("Private font registration failed")
            loaded.append(path)
        return True
    except (AttributeError, OSError):
        for path in reversed(loaded):
            try:
                remove(str(path), FR_PRIVATE, None)
            except (AttributeError, OSError):
                pass
        return False

"""Persist preferences and resolve explicit cookie choices at interface boundaries."""

from __future__ import annotations

import ctypes
from ctypes import wintypes
from dataclasses import asdict, dataclass, field
import json
import os
from pathlib import Path
import tempfile
from typing import Optional
from uuid import UUID


BROWSERS = (
    "brave", "chrome", "chromium", "edge", "firefox", "opera", "safari", "vivaldi", "whale",
)


@dataclass(frozen=True)
class Settings:
    """Resolved runtime cookies; an empty instance explicitly disables all cookies."""

    cookies_from_browser: Optional[str] = None
    cookies_file: Optional[str] = None


def get_settings() -> Settings:
    """
    Minimal config loader.

    For now we only support an env var override to keep things simple:
      AUDIOSCRIBE_COOKIES_FROM_BROWSER=firefox

    If not set, auth cookies are not used.
    """
    v = os.getenv("AUDIOSCRIBE_COOKIES_FROM_BROWSER")
    v = v.strip() if v else None
    return Settings(cookies_from_browser=v or None)


def _windows_downloads_folder() -> Path:
    """Read the current user's Downloads known folder and free the Windows buffer."""
    shell = ctypes.WinDLL("shell32")
    allocator = ctypes.WinDLL("ole32")
    folder_id = (ctypes.c_ubyte * 16).from_buffer_copy(
        UUID("374DE290-123F-4565-9164-39C4925E467B").bytes_le
    )
    get_folder = shell.SHGetKnownFolderPath
    get_folder.argtypes = [
        ctypes.c_void_p, wintypes.DWORD, wintypes.HANDLE,
        ctypes.POINTER(ctypes.c_void_p),
    ]
    get_folder.restype = ctypes.c_long
    allocator.CoTaskMemFree.argtypes = [ctypes.c_void_p]
    allocator.CoTaskMemFree.restype = None
    buffer = ctypes.c_void_p()
    try:
        result = get_folder(ctypes.byref(folder_id), 0, None, ctypes.byref(buffer))
        if result != 0 or not buffer.value:
            raise OSError("Windows Downloads folder is unavailable")
        return Path(ctypes.wstring_at(buffer))
    finally:
        allocator.CoTaskMemFree(buffer)


def default_download_folder() -> Path:
    """Return Downloads/AudioScribe, honoring Windows folder redirection when available."""
    if os.name == "nt":
        try:
            return _windows_downloads_folder() / "AudioScribe"
        except OSError:
            pass
    return Path.home() / "Downloads" / "AudioScribe"


def settings_path() -> Path:
    """Locate preferences outside the program folder without creating any files."""
    local_app_data = os.environ.get("LOCALAPPDATA")
    base = (
        Path(local_app_data) if _valid_path(local_app_data)
        else Path.home() / "AppData" / "Local"
    )
    return base / "AudioScribe" / "settings.json"


@dataclass(frozen=True)
class SavedSettings:
    """Desktop preferences; cookie fields contain only a selection and external path.

    cookie_mode is None, 'browser', or 'file'. cookie_configured distinguishes
    a remembered None choice from having no saved cookie preference at all.
    """

    output_dir: str = field(default_factory=lambda: str(default_download_folder()))
    cookie_mode: str | None = None
    cookies_from_browser: str | None = None
    cookies_file: str | None = None
    cookie_configured: bool = False


def _valid_path(value: object) -> bool:
    """Accept nonempty absolute paths without requiring them to exist yet."""
    return (
        isinstance(value, str) and bool(value.strip())
        and "\x00" not in value and Path(value).is_absolute()
    )


def _validated_settings(data: dict) -> SavedSettings:
    """Recover valid fields independently, disabling incomplete cookie selections."""
    output_dir = data.get("output_dir")
    browser = data.get("cookies_from_browser")
    if not _supported_browser(browser):
        browser = None
    cookies_file = data.get("cookies_file")
    if not _valid_path(cookies_file):
        cookies_file = None
    mode = data.get("cookie_mode")
    if not isinstance(mode, str) or mode not in ("browser", "file"):
        mode = None
    if (mode == "browser" and browser is None) or (mode == "file" and cookies_file is None):
        mode = None
    return SavedSettings(
        output_dir=output_dir if _valid_path(output_dir) else str(default_download_folder()),
        cookie_mode=mode,
        cookies_from_browser=browser,
        cookies_file=cookies_file,
        cookie_configured=data.get("cookie_configured") is True,
    )


def load_saved_settings(path: Path | None = None) -> SavedSettings:
    """Read UTF-8 preferences, falling back safely without writing or repairing files.

    Missing, unreadable, malformed, or non-object JSON yields defaults. Invalid
    individual fields fall back independently; unknown fields are ignored.
    """
    target = Path(path) if path is not None else settings_path()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError, RecursionError):
        return SavedSettings()
    return _validated_settings(data) if isinstance(data, dict) else SavedSettings()


def save_settings(settings: SavedSettings, path: Path | None = None) -> None:
    """Atomically replace UTF-8 preferences, creating the parent folder if necessary.

    Raise ValueError for invalid preferences and propagate filesystem errors so
    the caller can notify the user. Only preference fields are serialized; the
    external cookies file is never opened. Failed writes leave the old file intact.
    """
    data = asdict(settings)
    if _validated_settings(data) != settings:
        raise ValueError("Invalid AudioScribe settings")
    target = Path(path) if path is not None else settings_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=target.parent,
            prefix=".settings-", suffix=".tmp", delete=False,
        ) as temporary:
            temporary_path = Path(temporary.name)
            json.dump(data, temporary, ensure_ascii=False, indent=2)
            temporary.write("\n")
            temporary.flush()
            os.fsync(temporary.fileno())
        os.replace(temporary_path, target)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def _supported_browser(browser: object) -> bool:
    """Accept yt-dlp browser names and its existing profile/keyring syntax."""
    return isinstance(browser, str) and browser.split(":", 1)[0].split("+", 1)[0] in BROWSERS


def resolve_cookie_settings(
    saved: SavedSettings,
    *,
    cookie_mode: str | None = None,
    cookies_from_browser: str | None = None,
    cookies_file: str | None = None,
) -> Settings:
    """Resolve explicit choices, then saved choices, then the legacy environment.

    An omitted mode inherits preferences. The explicit string 'none' disables
    cookies. Browser/file arguments imply their mode; conflicting arguments raise
    ValueError. Validate the returned active selection before starting work.
    """
    if cookie_mode not in (None, "none", "browser", "file"):
        raise ValueError("Cookie mode must be none, browser, or file.")
    if cookies_from_browser is not None and cookies_file is not None:
        raise ValueError("Choose either browser cookies or a cookies file, not both.")
    implied_mode = (
        "browser" if cookies_from_browser is not None
        else "file" if cookies_file is not None else None
    )
    if cookie_mode is not None and implied_mode is not None and cookie_mode != implied_mode:
        raise ValueError("Cookie mode conflicts with the supplied browser or file.")
    mode = cookie_mode or implied_mode
    if mode is None:
        if not saved.cookie_configured and saved.cookie_mode is None:
            return get_settings()
        mode = saved.cookie_mode
    if mode == "browser":
        return Settings(cookies_from_browser=(
            cookies_from_browser if cookies_from_browser is not None else saved.cookies_from_browser
        ))
    if mode == "file":
        return Settings(cookies_file=cookies_file if cookies_file is not None else saved.cookies_file)
    return Settings()


def validate_cookie_settings(settings: Settings, *, mode: str | None = None) -> None:
    """Reject an incomplete active selection before work, without reading cookie data.

    The optional mode lets interfaces detect a missing browser/file argument.
    Only the active file must exist and be readable; inactive paths are ignored.
    """
    browser = settings.cookies_from_browser
    cookies_file = getattr(settings, "cookies_file", None)
    if browser is not None and cookies_file is not None:
        raise ValueError("Choose either browser cookies or a cookies file, not both.")
    if mode == "browser" or browser is not None:
        if not _supported_browser(browser):
            raise ValueError("Choose a supported browser for cookies.")
    if mode == "file" or cookies_file is not None:
        if not isinstance(cookies_file, str) or not cookies_file.strip() or "\x00" in cookies_file:
            raise ValueError("Choose a readable cookies file.")
        try:
            with Path(cookies_file).open("rb"):
                pass
        except OSError as error:
            raise ValueError("The cookies file cannot be opened. Choose a readable file.") from error


def cookie_arguments(settings: Settings) -> list[str]:
    """Build consistent yt-dlp cookie flags, excluding implicit user configuration."""
    arguments = ["--ignore-config", "--no-cookies", "--no-cookies-from-browser"]
    if settings.cookies_from_browser:
        arguments.extend(["--cookies-from-browser", settings.cookies_from_browser])
    elif getattr(settings, "cookies_file", None):
        arguments.extend(["--cookies", settings.cookies_file])
    return arguments

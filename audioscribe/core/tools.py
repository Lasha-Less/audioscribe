"""Locate bundled Windows tools or source-development executables without changing PATH."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


TOOL_NAMES = ("yt-dlp", "ffmpeg", "ffprobe", "deno")


class ToolNotFoundError(FileNotFoundError):
    """Report a missing dependency using safe, actionable installation guidance."""


def subprocess_options() -> dict:
    """Prevent console windows for tools launched by the packaged Windows GUI.

    Leave source/CLI and non-Windows launches unchanged. Callers retain their
    existing output pipes, decoding, and error-handling options.
    """
    if sys.platform == "win32" and getattr(sys, "frozen", False):
        return {"creationflags": subprocess.CREATE_NO_WINDOW}
    return {}


def resolve_tool(name: str, *, required: bool = True) -> str | None:
    """Return an absolute tool path; frozen apps never search development paths.

    Bundled Windows executables must exist in tools/ beside sys.executable, not
    inside PyInstaller's _internal folder. Source mode checks the active Python
    environment before PATH. Missing optional source tools return None; required
    tools raise ToolNotFoundError. No tool is executed or downloaded here.
    """
    if name not in TOOL_NAMES:
        raise ValueError(f"Unsupported AudioScribe tool: {name}")
    executable_dir = Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False):
        candidate = executable_dir / "tools" / f"{name}.exe"
        if candidate.is_file():
            return str(candidate)
        raise ToolNotFoundError(
            f"AudioScribe is missing the bundled tool {name}.exe in {candidate.parent}. "
            "Extract a fresh release ZIP and keep the complete program folder together."
        )
    filename = f"{name}.exe" if os.name == "nt" else name
    for directory in (executable_dir, executable_dir / "Scripts"):
        candidate = directory / filename
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    located = shutil.which(name)
    if located:
        return str(Path(located).resolve())
    if required:
        raise ToolNotFoundError(
            f"{name} was not found in the active Python environment or PATH. "
            f"Make {name} available to your source-development environment and retry."
        )
    return None


def yt_dlp_command() -> list[str]:
    """Build the shared downloader prefix with explicit FFmpeg/Deno locations.

    A packaged release requires all four tools before any yt-dlp stage starts.
    Source mode leaves unavailable optional helpers to yt-dlp's normal handling.
    Argument lists preserve spaces and Unicode paths without shell quoting.
    """
    downloader = resolve_tool("yt-dlp")
    packaged = bool(getattr(sys, "frozen", False))
    ffmpeg = resolve_tool("ffmpeg", required=packaged)
    resolve_tool("ffprobe", required=packaged)
    deno = resolve_tool("deno", required=packaged)
    command = [downloader]
    if ffmpeg:
        command.extend(["--ffmpeg-location", ffmpeg])
    if deno:
        command.extend(["--no-js-runtimes", "--js-runtimes", f"deno:{deno}"])
    return command

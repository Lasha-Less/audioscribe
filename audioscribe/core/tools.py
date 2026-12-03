"""Resolve external tools and preflight packaged setup without changing PATH."""

from dataclasses import dataclass
import os
from pathlib import Path
import shutil
import subprocess
import sys


TOOL_NAMES = ("yt-dlp", "ffmpeg", "ffprobe", "deno")
STARTUP_TIMEOUT = 3


def tools_directory() -> Path:
    """Locate the packaged tools folder beside the executable, never relative to cwd."""
    return Path(sys.executable).resolve().parent / "tools"


@dataclass(frozen=True)
class ToolSetupFailure:
    """Carry a short notice and complete safe setup guidance to the GUI thread."""

    summary: str
    message: str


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

    User-supplied Windows executables must exist in tools/ beside sys.executable, not
    inside PyInstaller's _internal folder. Source mode checks the active Python
    environment before PATH. Missing optional source tools return None; required
    tools raise ToolNotFoundError. No tool is executed or downloaded here.
    """
    if name not in TOOL_NAMES:
        raise ValueError(f"Unsupported AudioScribe tool: {name}")
    executable_dir = Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False):
        candidate = tools_directory() / f"{name}.exe"
        if candidate.is_file():
            return str(candidate)
        raise ToolNotFoundError(
            f"{name}.exe is missing from AudioScribe's tools folder: {candidate.parent}. "
            "Obtain external tools from their publishers and place them in this folder. "
            "See TOOL-SETUP.md or tools/README.txt."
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


def preflight_tools() -> ToolSetupFailure | None:
    """Check every packaged tool before ingest; source resolution behavior is unchanged.

    Run only local version commands, without URLs, cookies, stdin or user config.
    Each child has a three-second startup timeout and the existing console policy.
    Discard tool output and exception details so sensitive diagnostics cannot enter
    the setup report. Return all failures together; never download or create jobs.
    """
    if not getattr(sys, "frozen", False):
        return None
    missing, failed, timed_out = [], [], []
    for name in TOOL_NAMES:
        try:
            executable = resolve_tool(name)
        except ToolNotFoundError:
            missing.append(name)
            continue
        except OSError:
            failed.append(name)
            continue
        arguments = (
            ["--ignore-config", "--no-cookies", "--no-cookies-from-browser", "--version"]
            if name == "yt-dlp" else ["--version"] if name == "deno" else ["-version"]
        )
        try:
            result = subprocess.run(
                [executable, *arguments], stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                timeout=STARTUP_TIMEOUT, check=False, **subprocess_options(),
            )
        except subprocess.TimeoutExpired:
            timed_out.append(name)
        except OSError:
            failed.append(name)
        else:
            if result.returncode != 0:
                failed.append(name)
    if not (missing or failed or timed_out):
        return None
    lines = []
    for label, names in (("Missing", missing), ("Could not start", failed), ("Startup timed out", timed_out)):
        if names:
            lines.append(f"{label}: " + ", ".join(f"{name}.exe" for name in names) + ".")
    summary = "\n".join(lines)
    instructions = [summary, f"Tools folder: {tools_directory()}",
                    "AudioScribe needs four external programs: yt-dlp, FFmpeg, FFprobe and Deno.",
                    "Download and extract the tools using the links in the setup guide "
                    "included with AudioScribe. Copy yt-dlp.exe, ffmpeg.exe, ffprobe.exe "
                    "and deno.exe into the tools folder shown above.",
                    "From the FFmpeg download recommended in our guide, copy ffmpeg.exe, "
                    "ffprobe.exe and all DLL files from its bin folder into AudioScribe’s "
                    "tools folder.",
                    "Full instructions are included in AudioScribe’s TOOL-SETUP.md file "
                    "and tools/README.txt."]
    return ToolSetupFailure(summary, "\n\n".join(instructions))


def yt_dlp_command() -> list[str]:
    """Build the shared downloader prefix with explicit FFmpeg/Deno locations.

    Packaged mode requires all four user-supplied tools before any yt-dlp stage starts.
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

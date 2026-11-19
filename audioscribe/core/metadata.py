"""Extract source metadata using the same cookie choice as the download workflow."""

from pathlib import Path
import subprocess
import json
from typing import Callable
from audioscribe.core.config import cookie_arguments
from audioscribe.core.cookie_guidance import cookie_failure_guidance
from audioscribe.core.tools import subprocess_options, yt_dlp_command


def extract_source_info(url: str, settings, *, on_warning: Callable[[str], None] | None = None) -> dict:
    """Return metadata and optionally report safe cookie guidance from tool warnings.

    Subprocess failures propagate for the workflow to classify before suppressing
    raw diagnostics. The optional callback receives fixed text, never tool output.
    All tool locations come from the shared source/bundle resolver.
    """
    cmd = [
        *yt_dlp_command(),
        "--dump-single-json",
        "--skip-download",
        *cookie_arguments(settings),
        url,
    ]

    completed = subprocess.run(
        cmd,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        **subprocess_options(),
    )
    guidance = cookie_failure_guidance(settings, stderr=completed.stderr)
    if guidance and on_warning is not None:
        on_warning(f"Metadata lookup: {guidance}")
    return json.loads(completed.stdout)


def normalize_source_metadata(info: dict, source_url: str, mp3_path: str | None = None) -> dict:
    """
    Normalize metadata from yt-dlp info dict into our internal format.
    """

    title = (
        info.get("track")
        or info.get("title")
    )

    channel = (
        info.get("channel")
        or info.get("uploader")
        or info.get("creator")
    )

    duration = info.get("duration")

    source_id = info.get("id")

    # Fallback: derive title from filename if needed
    if not title and mp3_path:
        title = Path(mp3_path).stem

    if not title:
        title = "unknown title"

    if not channel:
        channel = "unknown channel"

    return {
        "title": title,
        "channel": channel,
        "duration_seconds": duration,
        "source_url": source_url,
        "source_id": source_id,
    }

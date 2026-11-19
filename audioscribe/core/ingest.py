"""Expose the shared ingest workflow and stable interface result contract."""

from __future__ import annotations
from audioscribe.core import jobs as core_jobs

from dataclasses import asdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional
from datetime import datetime, timezone
from audioscribe.storage.memory_job_store import InMemoryJobStore
from audioscribe.storage.job_store import JobStore
from audioscribe.core.config import Settings, validate_cookie_settings
import re


EventCallback = Callable[[Dict[str, Any]], None]


def _emit(on_event: Optional[EventCallback], event: Dict[str, Any]) -> None:
    if on_event is not None:
        on_event(event)


def _split_inputs(inputs: List[str]) -> List[str]:
    """
    UI will likely pass raw lines. Normalize by trimming and dropping empties.
    """
    out: List[str] = []
    for s in inputs:
        s2 = (s or "").strip()
        if s2:
            out.append(s2)
    return out


def _sanitize_filename(name: str) -> str:
    # Windows-illegal: \ / : * ? " < > |
    name = (name or "").strip()
    name = re.sub(r'[\\/:*?"<>|]+', "_", name)
    name = re.sub(r"\s+", " ", name).strip()
    return name

def _ensure_mp3_ext(name: str) -> str:
    return name if name.lower().endswith(".mp3") else name + ".mp3"


def ingest(
    inputs: List[str],
    output_dir: str,
    allow_playlist: bool = False,
    save_as: Optional[str] = None,
    on_event: Optional[EventCallback] = None,
    store: Optional[JobStore] = None,
    *,
    media_type: str = "audio",
    settings: Settings | None = None,
) -> Dict[str, Any]:
    """
    Core/UI contract entry point.

    - Accepts user inputs (urls or playlist url)
    - Creates a job in a store (in-memory for now)
    - Runs download+verify sequentially (existing jobs pipeline)
    - Emits progress events (coarse-grained for now)
    - Returns stable JSON keys
    - Accepts resolved cookie settings; never loads saved interface preferences
    """
    if media_type not in {"audio", "video"}:
        raise ValueError(f"Unsupported media type: {media_type}")
    if settings is not None:
        validate_cookie_settings(settings)
    urls = _split_inputs(inputs)
#    _ = str(Path(output_dir).expanduser().resolve())  # reserved for later (UI uses it)

    if store is None:
        store = InMemoryJobStore()

    # Create job + items (our seam; later can be SQLite)
    job_id = store.create_job(urls)

    # Base response skeleton (stable keys)
    if not urls:
        store.update_job(
            job_id,
            {
                "status": "failed",
                "finished_at": datetime.now(timezone.utc),
            },
        )
        return {
            "ok": False,
            "message": "no urls provided",
            "job_id": job_id,
            "items": [],
        }

    # save_as rule: only allowed when exactly 1 user-provided url is given
    warnings_top: List[str] = []
    if save_as and len(urls) != 1:
        warnings_top.append("save_as ignored: only allowed for single-url ingest")
        save_as = None

    store.update_job(
        job_id,
        {
            "status": "running",
            "started_at": datetime.now(timezone.utc),
        },
    )

    _emit(
        on_event,
        {
            "type": "progress",
            "job_id": job_id,
            "url": None,
            "stage": "starting",
            "percent": 0,
            "message": "Starting ingest...",
        },
    )

    # Process the job already created in this store.
    job_summary = core_jobs.process_job(
        job_id,
        allow_playlist=allow_playlist,
        store=store,
        output_dir=output_dir,
        media_type=media_type,
        on_event=on_event,
        settings=settings,
    )
    src_items = job_summary.get("items") or []

    # Use the overall result calculated by the processing pipeline.
    all_ok = bool(job_summary.get("ok"))
    requires_confirmation = bool(job_summary.get("requires_confirmation"))

    response: Dict[str, Any] = {
        "ok": all_ok,
        "message": (
            job_summary.get("message")
            if requires_confirmation or not src_items
            else ("ingest completed" if all_ok else "ingest completed with errors")
        ),
        "job_id": job_id,
        "items": [],
        "errors": job_summary.get("errors") or [],
    }

    if requires_confirmation:
        store.update_job(
            job_id,
            {
                "status": "awaiting_confirmation",
                "finished_at": None,
            },
        )
        response.update(
            {
                "input_urls_count": job_summary.get("input_urls_count"),
                "expanded_urls_count": job_summary.get("expanded_urls_count"),
                "requires_confirmation": True,
                "next_command": job_summary.get("next_command"),
                "errors": job_summary.get("errors") or [],
            }
        )

        if warnings_top:
            response["warnings"] = warnings_top

        _emit(
            on_event,
            {
                "type": "progress",
                "job_id": job_id,
                "url": None,
                "stage": "awaiting_confirmation",
                "percent": None,
                "message": "Playlist confirmation required.",
            },
        )
        return response


    if warnings_top:
        response["warnings"] = warnings_top

    for it in src_items:
        url = it.get("url")
        verification = it.get("verification") or {}
        v_status = verification.get("status")  # "ok" | "warning" | "failed"
        v_warnings = verification.get("warnings") or []

        item_ok = bool(it.get("ok"))

        if item_ok:
            status = "warning" if v_status == "warning" else "done"
        else:
            status = "failed"

        item_result = {
            "ok": item_ok,
            "url": url,
            "status": status,
            "stage": "finished" if item_ok else "failed",
                        "media_type": media_type,
            "file_path": it.get("file_path") or it.get("mp3_path"),
            "mp3_path": it.get("mp3_path") if media_type == "audio" else None,
            "title": it.get("title"),
            "channel": it.get("channel"),
            "duration_seconds": it.get("duration_seconds"),
            "metadata": it.get("metadata"),
            "warnings": v_warnings,
            "error": None
            if item_ok
            else {
                "code": "INGEST_FAILED",
                "message": it.get("message") or "failed",
                "details": it.get("debug"),
            },
        }
        response["items"].append(item_result)

    # Apply save_as rename to one successfully processed item.
    if save_as and len(response["items"]) == 1:
        item0 = response["items"][0]
        old_path = item0.get("file_path")

        if item0["ok"] and old_path:
            old = Path(old_path)
            safe_name = _sanitize_filename(save_as)

            # Keep the actual downloaded file extension.
            if not safe_name.lower().endswith(old.suffix.lower()):
                safe_name += old.suffix

            new = old.with_name(safe_name)

            if new != old:
                if new.exists():
                    stem = new.stem
                    suffix = new.suffix
                    i = 1
                    while True:
                        candidate = new.with_name(f"{stem} ({i}){suffix}")
                        if not candidate.exists():
                            new = candidate
                            break
                        i += 1

                try:
                    old.rename(new)
                except Exception as e:
                    item0.setdefault("warnings", []).append(
                        f"Could not rename file: {e}"
                    )
                else:
                    item0["file_path"] = str(new)
                    item0["mp3_path"] = (
                        str(new) if media_type == "audio" else None
                    )

                    item_id = src_items[0].get("item_id")
                    if item_id:
                        store.update_item(
                            job_id,
                            item_id,
                            {
                                "file_path": item0["file_path"],
                                "mp3_path": item0["mp3_path"],
                            },
                        )

    _emit(
        on_event,
        {
            "type": "progress",
            "job_id": job_id,
            "url": None,
            "stage": "finished" if all_ok else "failed",
            "percent": 100 if all_ok else None,
            "message": "Ingest finished." if all_ok else "Ingest finished with errors.",
        },
    )

    # Keep our seam store consistent at a coarse level (optional, but nice)
    store.update_job(
        job_id,
        {
            "status": "done" if all_ok else "failed",
            "succeeded": sum(1 for it in src_items if bool(it.get("ok"))),
            "failed": sum(1 for it in src_items if not bool(it.get("ok"))),
            "finished_at": datetime.now(timezone.utc),
        },
    )

    return response

"""Recognize specific cookie diagnostics and return fixed, non-sensitive guidance."""

import re
from subprocess import CalledProcessError

from audioscribe.core.config import Settings


BROWSER_GUIDANCE = (
    "AudioScribe could not access or decrypt the selected browser's cookies. "
    "Try another browser in the Cookies controls. Firefox is one option, "
    "but it may not work in every case."
)
INVALID_GUIDANCE = (
    "The selected cookies appear invalid or expired. Refresh your YouTube sign-in "
    "in the browser, then retry with fresh browser cookies or a newly exported "
    "Netscape cookies file, or choose another cookie source. "
    "Never enter your Google password in AudioScribe."
)


def unique_cookie_warnings(warnings: list[str], *, error_message: str | None = None) -> list[str]:
    """Keep each cookie advisory once per item, preferring its download error message.

    Ignore the metadata stage prefix when comparing known guidance. Preserve all
    other warning text and order; different cookie problems remain distinct.
    """
    seen = {error_message} if error_message in (BROWSER_GUIDANCE, INVALID_GUIDANCE) else set()
    result = []
    for warning in warnings:
        guidance = warning.removeprefix("Metadata lookup: ")
        if guidance in (BROWSER_GUIDANCE, INVALID_GUIDANCE):
            if guidance in seen:
                continue
            seen.add(guidance)
        result.append(warning)
    return result


def _diagnostic_text(value: object) -> str:
    """Decode captured diagnostics internally without exposing them in returned guidance."""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value) if value is not None else ""


def cookie_failure_guidance(
    settings: Settings, *, error: Exception | None = None, stdout="", stderr="",
) -> str | None:
    """Return fixed advice only when active cookies and specific diagnostics agree.

    Inspect complete captured output before callers suppress sensitive details.
    Prefer explicit ERROR lines over incidental warnings so a conversion/network
    failure is not relabeled because an earlier cookie warning was also printed.
    Generic authentication requests, HTTP errors, and unavailable videos are not
    evidence that the selected cookies failed. No captured text is returned.
    """
    browser = settings.cookies_from_browser
    if not browser and not getattr(settings, "cookies_file", None):
        return None
    diagnostics = [stdout, stderr]
    if error is not None:
        diagnostics.extend([getattr(error, "stdout", ""), getattr(error, "stderr", "")])
        if not isinstance(error, CalledProcessError):
            diagnostics.append(str(error))
    lines = "\n".join(_diagnostic_text(value) for value in diagnostics).lower().splitlines()
    error_lines = [line for line in lines if re.search(r"\berror:", line)]
    candidates = error_lines or lines
    invalid_patterns = (
        r"\bcookies? (?:are |is |have |has |were |may be )?(?:invalid|expired|no longer valid|no longer be valid)",
        r"\b(?:invalid|expired|rotated) (?:youtube |account |authentication )?cookies?\b",
        r"\bcookies? (?:have |has |were |are |been )*(?:rotated|invalidated)\b",
        r"\bcookies? file must be netscape formatted\b",
        r"\bcookies? file (?:is |appears to be )?(?:invalid|malformed|expired)\b",
        r"\bdoes not look like a netscape format cookies file\b",
        r"\binvalid netscape format cookies file\b",
        r"\bskipping cookie file entry due to\b",
    )
    browser_patterns = (
        r"\b(?:failed|unable) to (?:decrypt|extract|access|read|load) (?:\w+ ){0,3}cookies?\b",
        r"\bfailed to decrypt with dpapi\b",
        r"\b(?:could not|cannot|unable to|failed to) (?:copy|open|read|access|find) (?:\w+ ){0,3}cookies? database\b",
        r"\bcookies? database (?:is |was )?(?:locked|inaccessible)\b",
        r"\bpermission denied[^\n]*\bcookies?\b",
    )
    for line in candidates:
        if any(re.search(pattern, line) for pattern in invalid_patterns):
            return INVALID_GUIDANCE
        if browser and any(re.search(pattern, line) for pattern in browser_patterns):
            return BROWSER_GUIDANCE
    return None

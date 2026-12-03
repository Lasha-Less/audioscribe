"""Locate the adopted agreement/notices and persist separate per-user acceptance."""

import hashlib
import json
import os
from pathlib import Path
import tempfile

from audioscribe.core.config import settings_path


def resource_directory() -> Path:
    """Resolve application resources beside this module, independent of working directory."""
    return Path(__file__).resolve().parent / "resources"


def agreement_bytes() -> bytes:
    """Read the one canonical UTF-8 agreement used for display and distribution."""
    return (resource_directory() / "component-terms/microsoft-components.txt").read_bytes()


def agreement_digest(contents: bytes) -> str:
    """Identify the exact accepted resource bytes, including text and line endings."""
    return hashlib.sha256(contents).hexdigest()


def acceptance_path() -> Path:
    """Locate the acceptance record beside, but never inside, user preferences."""
    return settings_path().with_name("component-terms.json")


def has_accepted(digest: str, path: Path | None = None) -> bool:
    """Treat missing, unreadable, invalid or outdated acceptance as unaccepted; never write."""
    target = Path(path) if path is not None else acceptance_path()
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError, RecursionError):
        return False
    return isinstance(data, dict) and data == {"agreement_sha256": digest}


def save_acceptance(digest: str, path: Path | None = None) -> None:
    """Atomically save only a valid agreement digest, propagating persistence failures."""
    if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
        raise ValueError("Invalid agreement digest")
    target = Path(path) if path is not None else acceptance_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=target.parent,
                                         prefix=".component-terms-", suffix=".tmp", delete=False) as stream:
            temporary_path = Path(stream.name)
            json.dump({"agreement_sha256": digest}, stream)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_path, target)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def original_notice_files() -> list[Path]:
    """List the locally bundled readable notices without opening any external browser."""
    directory = resource_directory() / "notices"
    return sorted((p for p in directory.rglob("*")
                   if p.is_file() and p.suffix.lower() in (".txt", ".md", ".rst")),
                  key=lambda p: (p.name != "README.txt", p.relative_to(directory).as_posix()))

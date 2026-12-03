"""Validate the canonical agreement and unchanged original notices before assembly."""

import hashlib
import json
from pathlib import Path


def check_resources(resources):
    """Require adopted UTF-8 text and every indexed original notice with matching hashes."""
    resources = Path(resources)
    agreement = resources / "component-terms/microsoft-components.txt"
    adoption = json.loads((resources / "component-terms/adoption.json").read_bytes())
    raw = agreement.read_bytes()
    if not raw.decode("utf-8").strip() or hashlib.sha256(raw).hexdigest() != adoption["agreement_sha256"]:
        raise ValueError("Canonical component agreement is missing or changed without an adoption record")
    records = json.loads((resources / "notices/provenance.json").read_bytes())["original_documents"]
    if len(records) != 31 or not (resources / "notices/README.txt").is_file():
        raise ValueError("Incomplete original-notice inventory")
    for record in records:
        path = resources / "notices" / record["path"]
        if not path.resolve().is_relative_to((resources / "notices").resolve()):
            raise ValueError("Notice path leaves resources")
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
            raise ValueError(f"Missing or changed original notice: {record['path']}")
    if any(p.name in ("settings.json", "component-terms.json") for p in resources.rglob("*")):
        raise ValueError("Personal settings or acceptance must not enter application resources")
    return adoption["agreement_sha256"]

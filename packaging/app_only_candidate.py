"""Apply the bounded resource policy for the disposable Windows GUI candidate."""

import json
from pathlib import Path

EPS_PATHS = frozenset({"_tk_data/images/logo.eps", "_tk_data/images/pwrdlogo.eps"})


def ucrt_names():
    """Read the exact previously tested 43-name UCRT policy; retain VC runtimes."""
    names = frozenset(json.loads(Path(__file__).with_name("app-only-ucrt-exclusions.json").read_text()))
    if len(names) != 43 or "ucrtbase.dll" not in names or any(
        n != "ucrtbase.dll" and not n.startswith(("api-ms-win-core-", "api-ms-win-crt-"))
        for n in names
    ):
        raise ValueError("Unexpected candidate UCRT exclusion list")
    return names


def excluded(destination):
    """Match only the two exact Tk destinations or a pinned UCRT basename."""
    name = str(destination).replace("\\", "/").casefold()
    return name in EPS_PATHS or name.rsplit("/", 1)[-1] in ucrt_names()


def filter_analysis(analysis):
    """Filter PyInstaller tables before assembly and return the complete audit."""
    audit = {}
    for field in ("binaries", "datas"):
        before = list(getattr(analysis, field))
        removed = [row for row in before if excluded(row[0])]
        retained = [row for row in before if not excluded(row[0])]
        setattr(analysis, field, retained)
        audit[field] = {"before": before, "removed": removed, "retained": retained}
    return audit

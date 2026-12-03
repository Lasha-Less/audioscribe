"""Build a disposable instrumented GUI candidate, never the accepted output."""

import json
import os
from pathlib import Path
import runpy

project_root = Path(SPECPATH).parent
workspace = Path(os.environ["AUDIOSCRIBE_CANDIDATE_WORKSPACE"]).resolve()
assert workspace.is_relative_to(project_root / "packaging/vendor")
policy = runpy.run_path(str(project_root / "packaging/app_only_candidate.py"))
analysis = Analysis(
    [str(workspace / "probe_entry.py")],
    pathex=[str(project_root)],
    binaries=[],
    datas=[
        (str(project_root / "audioscribe/resources/fonts/Inter-Regular.ttf"), "audioscribe/resources/fonts"),
        (str(project_root / "audioscribe/resources/fonts/Inter-Bold.ttf"), "audioscribe/resources/fonts"),
        (str(project_root / "packaging/notices/app-only"), "licenses/app-only"),
    ],
    hiddenimports=[],
    excludes=["audioscribe.cli", "typer", "yt_dlp", "tests", "unittest", "pip", "setuptools"],
)
audit = policy["filter_analysis"](analysis)
(workspace / "assembly-audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
python_archive = PYZ(analysis.pure)
executable = EXE(
    python_archive, analysis.scripts, [], exclude_binaries=True,
    name="AudioScribe", console=False, debug=False, strip=False, upx=False,
    contents_directory="_internal",
)
collection = COLLECT(executable, analysis.binaries, analysis.datas, name="AudioScribe", strip=False, upx=False)

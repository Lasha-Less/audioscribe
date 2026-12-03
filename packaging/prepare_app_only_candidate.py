"""Prepare fresh isolated EPS/UCRT candidate checks using the preserved GUI probe."""

import json
import hashlib
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
OLD = ROOT / "packaging/vendor/gui-ucrt-experiment-20261126"
HERE = ROOT / "packaging/vendor/gui-eps-ucrt-candidate-20261126"


def main():
    """Create new probe/runner copies; never overwrite a prior probe or accepted build."""
    HERE.mkdir(exist_ok=True)
    assert not (HERE / "probe_entry.py").exists(), "Preserve existing candidate evidence"
    if not (HERE / "preservation.json").exists():
        def digest(path):
            """Hash preserved inputs without exposing their contents."""
            with path.open("rb") as stream:
                return hashlib.file_digest(stream, "sha256").hexdigest()

        folders = ("dist/AudioScribe", "packaging/vendor/gui-ucrt-experiment-20261126", "packaging/notices/app-only")
        snapshot = {name: {p.relative_to(ROOT).as_posix(): digest(p)
                          for p in (ROOT / name).rglob("*") if p.is_file()} for name in folders}
        path = Path(os.environ["LOCALAPPDATA"]) / "AudioScribe/settings.json"
        snapshot["preferences"] = {"path": str(path), "exists": path.exists(),
                                   "sha256": digest(path) if path.exists() else None}
        snapshot["original_spec"] = digest(ROOT / "packaging/AudioScribe.spec")
        snapshot["gate"] = digest(ROOT / "packaging/vendor/redistribution/manifest.json")
        (HERE / "preservation.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    baseline = json.loads((HERE / "preservation.json").read_bytes())
    (HERE / "baseline.json").write_text(json.dumps({"real_settings": baseline["preferences"]}, indent=2) + "\n")
    for name in ("unrelated-cwd", "temporary", "isolated-roaming"):
        (HERE / name).mkdir()
    probe = (OLD / "probe_entry.py").read_text(encoding="utf-8")
    # Reuse the passed real Settings/native probe, closing automatically after checks.
    old = "if RUN not in ('first','review'):app.root.after(400,app.root.destroy)"
    assert probe.count(old) == 1
    probe = probe.replace(old, "app.root.after(400,app.root.destroy)")
    probe = probe.replace("RESULT['awaiting_visual_review']=RUN in ('first','review')",
                          "RESULT['awaiting_visual_review']=False")
    marker = "        settings_checks(app)"
    assert probe.count(marker) == 1
    probe = probe.replace(marker, '''        from tkinter import Canvas, PhotoImage
        tkdata = Path(sys._MEIPASS) / '_tk_data'
        check('both EPS logos absent at runtime', not (tkdata/'images/logo.eps').exists() and not (tkdata/'images/pwrdLogo.eps').exists())
        canvas = Canvas(app.root, width=64, height=64)
        canvas.create_rectangle(2, 2, 30, 30)
        canvas.create_text(20, 40, text='Tk')
        check('Tk canvas PostScript works without logo EPS', '%!PS-Adobe' in canvas.postscript())
        canvas.destroy()
        image = PhotoImage(master=app.root, file=str(tkdata/'images/logo64.gif'))
        check('retained Tk GIF resource loads', image.width() > 0)
        check('Tk icon resources available', (tkdata/'icons.tcl').is_file())
''' + marker)
    (HERE / "probe_entry.py").write_text(probe, encoding="utf-8")
    runner = (OLD / "run.py").read_text(encoding="utf-8")
    runner = runner.replace("env=os.environ.copy()", "env=os.environ.copy()\n    env['AUDIOSCRIBE_CANDIDATE_WORKSPACE']=str(HERE)")
    runner = runner.replace("str(HERE/'AudioScribe-UCRT.spec')", "str(ROOT/'packaging/AudioScribe-app-only-candidate.spec')")
    (HERE / "run.py").write_text(runner, encoding="utf-8")
    shutil.copyfile(ROOT / "packaging/app-only-ucrt-exclusions.json", HERE / "excluded-43.json")
    print("Prepared fresh candidate; use run.py build-reviewed, review, restart")


if __name__ == "__main__":
    main()

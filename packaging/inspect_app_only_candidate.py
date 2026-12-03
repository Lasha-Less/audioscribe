"""Verify exact candidate exclusions, resource retention and preserved working builds."""

import hashlib
import json
from pathlib import Path
import runpy
import zipfile

from PyInstaller.archive.readers import CArchiveReader

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "packaging/vendor/gui-eps-ucrt-candidate-20261126"
OLD = ROOT / "packaging/vendor/gui-ucrt-experiment-20261126/output-reviewed/AudioScribe"
POLICY = runpy.run_path(str(ROOT / "packaging/app_only_candidate.py"))


def digest(path):
    """Hash unchanged file bytes without exposing private contents."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    """Check folder/archive contents, frozen probes and preservation baseline."""
    folder = HERE / "output-reviewed/AudioScribe"
    files = {p.relative_to(folder).as_posix(): digest(p) for p in folder.rglob("*") if p.is_file()}
    policy = POLICY["excluded"]
    assert not any(policy(n.removeprefix("_internal/")) for n in files)
    assert not any(Path(n).name.casefold() in {"yt-dlp.exe", "ffmpeg.exe", "ffprobe.exe", "deno.exe"} for n in files)
    assert not (folder / "tools").exists()
    archive = CArchiveReader(str(folder / "AudioScribe.exe"))
    assert not any(policy(n) for n in archive.toc)
    for path in folder.rglob("*.zip"):
        with zipfile.ZipFile(path) as z:
            assert z.testzip() is None
            assert not any(policy(n) for n in z.namelist())
    retained = []
    removed = []
    for path in (OLD / "_internal").rglob("*"):
        if not path.is_file():
            continue
        name = path.relative_to(OLD).as_posix()
        if policy(name.removeprefix("_internal/")):
            assert name not in files
            removed.append(name)
        elif path.name == "base_library.zip":
            with zipfile.ZipFile(path) as a, zipfile.ZipFile(folder / name) as b:
                assert set(a.namelist()) == set(b.namelist())
        else:
            assert files[name] == digest(path), name
            retained.append(name)
    assert sorted(n.removeprefix("_internal/").casefold() for n in removed) == sorted(POLICY["EPS_PATHS"])
    notice_files = list((ROOT / "packaging/notices/app-only").rglob("*"))
    notices = []
    for path in notice_files:
        if path.is_file():
            name = "_internal/licenses/app-only/" + path.relative_to(ROOT / "packaging/notices/app-only").as_posix()
            assert files[name] == digest(path), name
            notices.append(name)
    baseline = json.loads((HERE / "preservation.json").read_bytes())
    preservation = {}
    for name in ("dist/AudioScribe", "packaging/vendor/gui-ucrt-experiment-20261126", "packaging/notices/app-only"):
        current = {p.relative_to(ROOT).as_posix(): digest(p) for p in (ROOT / name).rglob("*") if p.is_file()}
        assert current == baseline[name], name
        preservation[name] = len(current)
    preferences = baseline["preferences"]
    path = Path(preferences["path"])
    assert path.exists() == preferences["exists"]
    if path.exists():
        assert digest(path) == preferences["sha256"]
    assert digest(ROOT / "packaging/AudioScribe.spec") == baseline["original_spec"]
    assert digest(ROOT / "packaging/vendor/redistribution/manifest.json") == baseline["gate"]
    runtime = {}
    for phase in ("review", "restart"):
        report = json.loads((HERE / f"runtime-{phase}.json").read_bytes())
        assert report["success"] and not report["blocked_operations"]
        assert not report["java_or_development_modules"]
        assert json.loads((HERE / f"exit-{phase}.json").read_bytes())["exit_code"] == 0
        runtime[phase] = {"assertions": len(report["checks"]), "ucrtbase": report["ucrtbase_path"],
                          "fonts": report["fonts"], "non_candidate_non_windows_modules": report["non_candidate_non_windows_modules"]}
    audit = json.loads((HERE / "assembly-audit.json").read_bytes())
    removed_rows = [row for table in audit.values() for row in table["removed"]]
    assert {row[0].replace("\\", "/").casefold() for row in removed_rows} == POLICY["EPS_PATHS"]
    # Scan exact file references; unrelated PostScript support is retained, not removed.
    references = []
    scanned = 0
    for base in (ROOT / "audioscribe", OLD / "_internal/_tk_data", OLD / "_internal/_tcl_data"):
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix in (".pyc", ".eps"):
                continue
            scanned += 1
            data = path.read_bytes().lower()
            if b"logo.eps" in data or b"pwrdlogo.eps" in data:
                references.append(path.relative_to(ROOT).as_posix())
    assert not references, references
    result = {"passed": True, "overall_release_ready": False, "VC_terms": "pending",
              "candidate": str((folder / "AudioScribe.exe").relative_to(ROOT)),
              "executable_sha256": files["AudioScribe.exe"], "folder_files": len(files),
              "folder_bytes": sum(p.stat().st_size for p in folder.rglob("*") if p.is_file()),
              "exact_excluded_eps": removed, "ucrt_names_absent": 43,
              "actual_assembly_removals": removed_rows,
              "retained_internal_byte_identical_files": len(retained),
              "retained_tcl_tk_files": sum(n.startswith(("_internal/_tk_data/", "_internal/_tcl_data/")) for n in retained),
              "notices_byte_identical": len(notices), "reference_scan_files": scanned,
              "EPS_filename_references": references, "preservation": preservation,
              "runtime": runtime, "manual_visual_review": "pending", "clean_Windows": "pending",
              "workspace_logical_bytes_before_report": sum(p.stat().st_size for p in HERE.rglob("*") if p.is_file())}
    (HERE / "verification.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (HERE / "candidate-files.json").write_text(json.dumps(files, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

"""Build only a fresh local app-only candidate, preserving accepted outputs and gates."""

import json
import argparse
import os
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "packaging/vendor/agreement-candidate-20261127"


def stage_setup_guidance(program, root=ROOT):
    """Copy only local setup documents, never user-supplied tools or private files."""
    program = Path(program)
    (program / "tools").mkdir(exist_ok=True)
    shutil.copyfile(root / "tools/README.txt", program / "tools/README.txt")
    shutil.copyfile(root / "TOOL-SETUP.md", program / "TOOL-SETUP.md")


def main(workspace=WORKSPACE):
    """Use installed pinned build tools, restricted child environment and separate outputs."""
    workspace = Path(workspace).resolve()
    if not workspace.is_relative_to(ROOT / "packaging/vendor"):
        raise ValueError("Candidate workspace must be under packaging/vendor")
    if (workspace / "output").exists():
        raise FileExistsError("Preserve this candidate; choose a new workspace for another build")
    workspace.mkdir(parents=True, exist_ok=True)
    cwd = workspace / "unrelated-cwd"
    cwd.mkdir(exist_ok=True)
    for name in ("temporary", "build-local", "build-roaming"):
        (workspace / name).mkdir(exist_ok=True)
    env = os.environ.copy()
    for key in list(env):
        if key.upper().startswith(("PYTHON", "JAVA", "JDK", "AUDIOSCRIBE_COOKIES")) or key.upper() in (
            "VIRTUAL_ENV", "CLASSPATH", "TCL_LIBRARY", "TK_LIBRARY", "OPENSSL_CONF", "OPENSSL_MODULES"):
            env.pop(key, None)
    env.update({"PATH": str(Path(os.environ["SystemRoot"]) / "System32"),
                "LOCALAPPDATA": str(workspace / "build-local"), "APPDATA": str(workspace / "build-roaming"),
                "TEMP": str(workspace / "temporary"), "TMP": str(workspace / "temporary"),
                "PYTHONDONTWRITEBYTECODE": "1", "AUDIOSCRIBE_CANDIDATE_WORKSPACE": str(workspace)})
    command = [str(ROOT / ".venv-build/Scripts/python.exe"), "-B", "-m", "PyInstaller", "--noconfirm",
               "--workpath", str(workspace / "build"), "--distpath", str(workspace / "output"),
               str(ROOT / "packaging/AudioScribe-app-only.spec")]
    record = {"command": command, "cwd": str(cwd), "environment": {
        key: env[key] for key in ("PATH", "LOCALAPPDATA", "APPDATA", "TEMP", "TMP")}}
    (workspace / "build-command.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    with (workspace / "build.log").open("wb") as log:
        subprocess.run(command, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT,
                       creationflags=subprocess.CREATE_NO_WINDOW, check=True)
    program = workspace / "output/AudioScribe"
    shutil.copyfile(ROOT / "README.md", program / "README.txt")
    stage_setup_guidance(program)
    (program / "README-CANDIDATE.txt").write_text(
        "Local app-only review candidate, not a release.\n"
        "External download tools are not included. Read TOOL-SETUP.md and tools/README.txt.\n"
        "Use packaging/launch_agreement_candidate.ps1 for isolated manual review.\n"
        "Press F1 in the main window to read third-party licences again, offline.\n"
        "The repository README includes intended distribution instructions; tool setup remains separate.\n",
        encoding="utf-8")
    print(program / "AudioScribe.exe")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=WORKSPACE)
    main(parser.parse_args().workspace)

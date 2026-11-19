"""Build a Windows GUI folder; tools and redistribution materials are staged separately."""

from pathlib import Path

project_root = Path(SPECPATH).parent
analysis = Analysis(
    [str(project_root / "packaging" / "gui_entry.py")],
    pathex=[str(project_root)],
    binaries=[],
    datas=[
        (str(project_root / "audioscribe/resources/fonts/Inter-Regular.ttf"), "audioscribe/resources/fonts"),
        (str(project_root / "audioscribe/resources/fonts/Inter-Bold.ttf"), "audioscribe/resources/fonts"),
    ],
    hiddenimports=[],
    excludes=["audioscribe.cli", "typer", "yt_dlp", "tests", "unittest", "pip", "setuptools"],
)
python_archive = PYZ(analysis.pure)
executable = EXE(
    python_archive,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="AudioScribe",
    console=False,
    debug=False,
    strip=False,
    upx=False,
    contents_directory="_internal",
)
collection = COLLECT(
    executable, analysis.binaries, analysis.datas,
    name="AudioScribe", strip=False, upx=False,
)

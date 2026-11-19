# Windows packaging (increments 5A and 5B)

Target: Windows 11 x64. Increment 5B produced and launch-checked a local build at
`dist/AudioScribe/AudioScribe.exe`. No release ZIP was created; independent release
verification and root README completion remain outstanding. See `BUILD-5B.md`
for measured results and limitations. The build script itself never downloads
or installs dependencies; 5B acquisition and isolated installation were authorized
separately. The development environment remains unchanged.

## Selected inputs

`dependencies.json` records exact URLs, publisher SHA256 digests, and provenance.
Those digests were rechecked against GitHub release/PyPI metadata on 2026-11-16.
The three tool artifacts and seven build wheels were downloaded and SHA256-checked
before use. Python's installer checksum remains explicitly unknown: no installer
was downloaded. The existing CPython 3.14.5 executable and core DLL have valid
Python Software Foundation Authenticode signatures; their hashes were recorded.
This identifies the installed interpreter, not a downloaded installer.

- CPython 3.14.5, standard Windows AMD64 installer with Tcl/Tk.
- PyInstaller 6.22.3; its metadata supports Python >=3.8,<3.16, including 3.14.
- Build-only dependencies are pinned, including transitive dependencies, in
  `requirements-build.txt`, with the chosen wheel's publisher-reported hash.
- yt-dlp 2026.10.26, official Windows x64 `yt-dlp.exe`. The upstream versioned
  pyproject requires yt-dlp-ejs 0.8.0; official standalone binaries embed EJS.
- Deno 2.9.8, `deno-x86_64-pc-windows-msvc.zip`, not denort. This exceeds the
  documented EJS minimum Deno 2.3.0. Compatibility still requires live testing.
- FFmpeg and FFprobe n8.1.3-35-gf1acb0a266, dated build
  `autobuild-2026-11-12-15-40`, Windows x64 LGPL shared 8.1 variant.
  This intentionally pins a full build identifier rather than a mutable latest
  URL. Shared DLLs are copied beside ffmpeg.exe and ffprobe.exe. Dated upstream
  assets may eventually disappear; preserve approved inputs when acquired.

Source CLI/development dependencies are separately pinned in
`requirements-source.txt`; the current development environment is not upgraded.
The GUI build environment does not need Typer or the Python yt-dlp package: the
GUI uses the standard library and launches the separately supplied standalone tool.

## Android-client review (decision outstanding)

The existing no-cookie command forces `youtube:player_client=android`.
The selected yt-dlp source has its own default, authenticated, and JavaScript-less
client sets, with Android appearing as a special fallback, not the general
default. With bundled Deno/EJS available, prefer allowing yt-dlp to select clients
rather than retaining this historical workaround indefinitely.

PROPOSAL: remove the forced Android override in a separately reviewed behavior
change, then verify single/playlist audio and video with no cookies and explicit
cookies. The override is deliberately unchanged in 5A. Client behavior is a
release-verification decision, not something a successful local build proves.

Reviewed references:
- https://github.com/yt-dlp/yt-dlp/blob/2026.10.26/yt_dlp/extractor/youtube/_video.py
- https://github.com/yt-dlp/yt-dlp/blob/2026.10.26/pyproject.toml
- https://github.com/yt-dlp/yt-dlp/wiki/EJS
- https://pyinstaller.org/en/stable/spec-files.html
- https://pyinstaller.org/en/stable/runtime-information.html

## Offline inputs and redistribution gate

Place the three tool artifacts, using their exact manifest filenames, into
`packaging/vendor/`. This directory is ignored by Git. The build checks every
artifact hash before extracting selected files, checks Windows x64 PE headers,
and checks local tool version output before running PyInstaller. It never
executes an unverified archive member, falls back to PATH, or downloads EJS.

Copy `redistribution-template.json` to
`packaging/vendor/redistribution/manifest.json`. Collect each declared material
under that directory. Replace each null SHA256 with the measured file checksum
and set reviewed=true only after checking it belongs to the exact distributed
build and satisfies its redistribution requirements. The template is incomplete
by design and is rejected by the builder. First-party texts and yt-dlp's full
third-party notice bundle are already included under `notices/upstream/`.

Required remaining material includes:
- Actual Python/Tcl/Tk/Microsoft runtime notices from the chosen installation.
- Complete corresponding sources/build scripts for the standalone GPLv3+
  yt-dlp executable and its embedded components; its source tarball alone must
  not be assumed sufficient.
- FFmpeg's exact build configuration and complete corresponding sources and
  notices for FFmpeg and all included libraries, not merely the build repo.
- Deno's complete embedded-dependency notices from its versioned sources.
  Deno 2.9.8 rejects `--license`; that earlier preparation assumption was wrong.

The release-candidate ZIP includes the reviewed source archives under `licenses/sources/`.
Archive inspection and hash checks do not establish legal completeness; the
review remains necessary. Choose AudioScribe's own public-release licence before
public distribution. No licence is selected implicitly by this preparation.

## Local build and separate release assembly

The following isolated setup and local build were performed in 5B. Reuse only
after verifying pinned inputs, and do not recreate an existing build environment:

```powershell
py -3.14 -c "import platform; print(platform.python_version(), platform.machine())"
py -3.14 -m venv .venv-build
.\.venv-build\Scripts\python.exe -m pip install --no-index --find-links packaging\vendor\wheels --only-binary=:all: --require-hashes -r packaging\requirements-build.txt
.\.venv-build\Scripts\python.exe scripts\build_windows.py --check
.\.venv-build\Scripts\python.exe scripts\build_windows.py --build
```

The first command must report 3.14.5 and AMD64. The builder enforces these values,
Windows 11, and exact installed build-package versions. It rejects extra packages
other than pip; use a fresh build environment. `--check` is safe to run now: it
only reads configuration and parses source/spec syntax, with no PyInstaller import.

`--build` outputs only `dist/AudioScribe/`, for local testing. It includes reference
licences and a conspicuous incomplete-redistribution marker in the version record;
it does not require choosing AudioScribe's public licence or completing release
materials. Local-build success cannot bypass the release-assembly gate.

After completing and reviewing the redistribution inventory, a separate command
can assemble the ZIP: `python scripts/build_windows.py --release-zip`. It is
currently blocked and must not be bypassed. It writes
`dist/AudioScribe-windows-x64.zip` and its SHA256 sidecar only after the gate passes.
Existing candidates are never overwritten. Move an existing candidate
aside explicitly before rerunning. ZIP member order/timestamps are stable; this
does not claim byte-identical PyInstaller builds across machines.

```text
AudioScribe/
  AudioScribe.exe
  _internal/
  tools/                 # four executables and required FFmpeg DLLs
  README.md              # current README; completion is a later release gate
  dependency-versions.txt
  licenses/              # notices, reviewed inventory files and source archives
```

The spec analyzes only the GUI entry point and excludes CLI/developer packages.
Assembly copies only generated PyInstaller files, explicitly selected tool files,
the README, generated dependency records, and reviewed licence materials. It never
copies the project tree, virtual environment, user profile, or Downloads folder.
Additional checks reject settings/cookie files, media, symlinks, and development
directories in the assembled program folder. Build/vendor/dist files stay out of Git.

## Separate release gates

SL09 source-app visual review (including layout/resizing) and five manual behavior
checks passed: single audio, single video, playlist progress/counts, mixed-URL
partial success, and Settings disabled/restored while downloading. This does not
verify the rebuilt executable on an independent Windows installation.

The user also confirmed that the Inter-bundled local executable passed manual
appearance review and single audio/video downloads. See BUILD-INTER.md. This
machine has Inter installed; clean-Windows verification without installed Inter,
and the broader independent package/release checks, remain explicitly pending.

Complete README, resolve the Android-client decision, finish
redistribution/licensing, and verify a clean
Windows machine without development tools in PATH. Exercise the four operations,
progress/partial failures, Unicode/spaced paths, persistence and program-folder
replacement. Record manual results separately from automated tests. A candidate
build is never labeled independently release verified by this script.

## Bundled Inter fonts

The package must include the unchanged Inter 4.1 static `Inter-Regular.ttf` and
`Inter-Bold.ttf` from the developer's verified local release archive. Their internal
version is `4.001;git-9221beed3`. Source resources live in
`audioscribe/resources/fonts/`; the spec explicitly places both in
`_internal/audioscribe/resources/fonts/`. `packaging/dependencies.json` records the
official release URL and locally measured archive/font/licence hashes. No
independent publisher checksum is claimed.

Repository attributes disable newline conversion for upstream licence texts and
font binaries, preserving recorded hashes across Windows checkouts. Whitespace
checks exclude only the unchanged upstream notices, which retain their original
trailing spaces; project-authored files remain checked normally.

The complete copyright notice and SIL OFL 1.1 text are staged through the existing
notice inventory into `licenses/upstream/Inter-OFL.txt`. `--check` and `--build`
require matching source fonts and licence; local build output and release assembly
also require matching packaged copies. An old fontless build cannot satisfy these
checks. `dependency-versions.txt` includes font version/source/hash records.

`audioscribe.fonts` resolves resources relative to its module, independent of the
working directory. GUI startup calls Windows `AddFontResourceExW` with FR_PRIVATE
before creating Tk. Registration affects only this process, requires no font
installation or registry writes, and ends when the process exits. Do not use
FR_NOT_ENUM: Tk's font selection needs enumeration. Failed or partial registration
keeps startup usable through Inter/Segoe UI/Trebuchet/system fallbacks; partial
registration is rolled back.

Fontless-machine verification remains a separate requirement. On clean Windows 11
Sandbox/VM, establish that Inter is absent before launch, inspect the actual
packaged UI and regular/bold Font.actual() in a packaged test harness, and confirm
another process still cannot see Inter afterward. Source tests, packaged file
hashes, or successful registration on a machine with Inter installed do not prove
that scenario. Do not uninstall the developer's fonts to simulate it.

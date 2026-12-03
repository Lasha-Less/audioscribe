# Windows packaging (increments 5A and 5B)

Current route: **app-only Windows package with user-supplied external tools**.
AudioScribe own code is MIT (root LICENSE; Copyright (c) 2026 Lasha Less,
explicitly user-confirmed). Licence selection and app-only LICENSE inclusion/hash
checks are complete. Owner approval of the exact 20261203-rc1 artifact and pinned
manifest is now recorded in release-approval-20261203-rc1.json. Third-party
licences and Microsoft-component conditions are unchanged. Git integration and
publication have not occurred; no new build is authorized by recording approval.
See [TOOL-SETUP.md](../TOOL-SETUP.md), `tools/README.txt` and
[APP-ONLY-COMPLETION.md](APP-ONLY-COMPLETION.md). The packaged GUI worker now
preflights all four tools before calling ingest, with safe aggregated guidance.
Source CLI/GUI resolution and existing download arguments/contracts are unchanged.
The explicit production `--profile app-only` now builds a fresh local review
candidate and enforces a scoped inventory plus separate public-release approvals.
See [APP-ONLY-BUILD.md](APP-ONLY-BUILD.md) for the exact commands and output layout.
It copies current documentation and original notices, never local external tools.

The user manually accepted the agreement-refinement candidate: wording,
appearance, window behavior, scrolling, buttons, licence selector and complete
document reading passed. Preserve this UI. [BUILD-AGREEMENT.md](BUILD-AGREEMENT.md)
retains the exact unchanged candidate/build evidence. A separate Windows 11
private-ZIP test is now recorded from the user's report: startup/acceptance,
initial missing-tool guidance and all four download operations/output playback
passed, with Python never installed and Inter absent from Windows Fonts. Exact
private Inter resolution was not measured; no screenshots/logs were supplied.
The system is not described as pristine; PATH/other development tools, cookies,
URLs and playlist counts are not inferred. See APP-ONLY-BUILD.md for details and
the unidentified repeated Windows warning deferred by the user. Private-font
measurement is deferred, non-blocking follow-up under the user's
appearance-acceptance decision; it is not measured or passed. Remaining final-
package checks and public-release review stay open. The historical full-bundle
gate remains unchanged;
no inventory role is waived and no completed collection review is reopened.

For the separately authorized **private friend-test ZIP**, use the production
app-only build followed by `scripts/create_private_test_windows.py`, as recorded
in APP-ONLY-BUILD.md. The dated ZIP is under `dist/private-tests/20261127/`, not
the public release directory. It contains TEST-INSTRUCTIONS.txt and installs
nothing; the first friend test intentionally has no external tools or media
downloads. Private assembly retains shipped-component/inclusion/hash checks and
does not clear or weaken the public release gate. Local startup/integrity checks
passed. The subsequent independent user report is recorded in APP-ONLY-BUILD.md
with the private ZIP's size/hash; the original build-time records remain unchanged.
Private-font measurement is deferred until after other work and is not a release
blocker; other final-release requirements remain pending.

## Historical full-bundle preparation (preserved)

**Approved B/D cleanup completed:** the five reviewed expanded-handoff bulk
directories, `packaging/vendor/runtime` and `packaging/vendor/yt-dlp.exe` are now
absent. See APP-ONLY-BUILD.md for exact paths, counts, hashes and retained-copy
evidence. Both original Deno/FFmpeg acquisition ZIPs remain present and unchanged,
as do the completed source archive, original cache and original notices outside
those targets. The handoff parents now contain metadata/instructions, not live
complete source trees. Restore missing source contents into a fresh workspace
from the retained archives/member map before historical validators or repacking;
do not overwrite original manifests/findings based on a pruned tree.
The historical full-bundle `--build` still requires all three pinned acquisition
inputs at their recorded vendor paths: restore standalone yt-dlp.exe from either
protected working tool folder and verify its recorded hash first. Its two ZIP
inputs are retained; no reacquisition is needed for them. Executable copies alone
do not preserve acquisition ZIPs. The current app-only profile requires none of
the removed B/D inputs. No workflow, release gate or review requirement changed.

The following earlier notes describe that work at their recorded dates, not
current app-only requirements or a request to redo completed FFmpeg reviews.

Latest redistribution evidence: [REDISTRIBUTION-REVIEW.md](REDISTRIBUTION-REVIEW.md)
and `redistribution-materials.json` record the 2026-11-20 collection, hashes,
exact-build comparisons and remaining gaps. The user-supplied FFmpeg source-cache
ZIP is now hash-verified and inspected; see [FFMPEG-MATERIALS.md](FFMPEG-MATERIALS.md)
and `ffmpeg-materials.json`. The eleven confirmed missing source packages are now
verified locally; exact Rust resolution and final source/notice reviews
remain outstanding; partial materials do not pass the ZIP gate.

Target: Windows 11 x64. Increment 5B produced and launch-checked a local build at
`dist/AudioScribe/AudioScribe.exe`. No release ZIP was created; independent release
verification and inclusion of the updated root README remain outstanding. See `BUILD-5B.md`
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

## Android-client review (retained for this release)

On 2026-12-03 the user explicitly decided to keep the current yt-dlp
configuration, including the Android-client override, unchanged for this release.
No further release decision or retest is required for this unchanged behavior.
See release-verification-20261203.json. The proposal below is historical and is
not an outstanding release requirement or authorization to change behavior.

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

The release set separates program notices from reviewed source inputs. Every
inventory role is still required to be reviewed, present and hash-correct;
source placement does not weaken that gate. The runnable ZIP contains fresh
`licenses/`, `licenses/SOURCE-ACCESS.txt`, and `licenses/source-access.json`.
Source inputs are copied unchanged to separate companions grouped by tool.
Completed FFmpeg source collection/review is not reopened by this placement change.
Archive inspection and hash checks do not establish legal completeness; the
review remains necessary. AudioScribe's own MIT licence has now been selected
explicitly by the user; other full-bundle requirements remain historical and
are not cleared by that choice.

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
can assemble a matching release set. It remains blocked by incomplete roles and
must not be bypassed. Supply the actual release tag/ID and repository URL:

```powershell
.\.venv-build\Scripts\python.exe scripts\build_windows.py --release-zip --release-id VERSION --repository-url https://github.com/OWNER/REPOSITORY
```

`VERSION` and `OWNER/REPOSITORY` are parameters, not a published release. Assembly
creates `dist/releases/VERSION/` only after checking the complete matching set.
It copies all source assets unchanged, regenerates the program licence tree
without reusing stale `dist/AudioScribe/licenses`, and refreshes the repository
README. It does not rebuild the executable or publish anything.

With current inventory paths the planned output is:

```text
dist/releases/VERSION/
  AudioScribe-VERSION-windows-x64.zip
  AudioScribe-VERSION-ffmpeg-sources.tar.xz
  AudioScribe-VERSION-ffmpeg-build-recipes.tar.gz
  AudioScribe-VERSION-yt-dlp-sources.tar.xz
  RELEASE-ASSETS.json
  SHA256SUMS.txt
```

The two small metadata files can accompany the published assets; they do not
replace any companion. Deno currently declares notice roles, not a source role:
its incomplete notice review still blocks the entire set. Any future required
role must be explicitly added to the inventory/routing and reviewed; unknown
roles are rejected. Existing yt-dlp source/notice and runtime review requirements
remain unchanged. No other collection is completed by these scripts.

The FFmpeg archive is never repacked or combined: its reviewed SHA-256 remains
`5c14dd7ae04f7ece3beb5dcf1a3cac9889260cca815fefc8deea8bd7eaf9c591`.
Its separately recorded build-recipe input is a small additional FFmpeg asset,
making every declared source role explicit without changing the completed archive.

Each companion records role/component mappings, bytes and hashes in the program's
`licenses/source-access.json`; human-readable SOURCE-ACCESS.txt gives the matching
release ID, filenames and release-specific links. Actual bundled tool hashes and
observed versions are recorded too. dependency-versions.txt points to companions,
not nonexistent embedded sources. Only our FFmpeg HTML source-access paragraph
is rendered for the release; all upstream content and original inventory bytes
are preserved, and the program copy's new hash is recorded separately.

Each asset, including the program ZIP, must be strictly smaller than **2 GiB**
(2,147,483,648 bytes), as required by
[GitHub](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).
An oversized asset is named with its measured size and stops completion. No
splitting, automatic hosting substitution or source omission occurs. Outputs
remain temporary until every companion passes a final existence/size/hash/role
check; the completed assets directory is then renamed into place atomically.

Upload the complete matching set to one draft release, verify names/hashes, then
publish together. Verify public access after publication and keep matching source
assets available for corresponding historical binaries. GitHub's automatic source
code snapshots are not substitutes for the dependency companions. Assembly only
generates the proposed URLs; publication/access verification remains NOT PERFORMED.
For offline sharing, transfer the program ZIP and **all** matching companions on
the same USB/other medium with the notices and directions. Users can run the ZIP
without extracting sources. This uses the source-access provisions of GPLv3 6(d)
and LGPL-2.1 4 for online delivery, and accompanying-source delivery for offline
copies; applicable notices/modification/debugging rights remain unchanged.

Historical in-program locations inside the unchanged FFmpeg source archive are
superseded by the current release-specific SOURCE-ACCESS.txt. The source inputs,
source index, permissions and completed FFmpeg review remain preserved.
Existing candidates are never overwritten. Move an existing candidate
aside explicitly before rerunning. ZIP member order/timestamps are stable; this
does not claim byte-identical PyInstaller builds across machines.

```text
AudioScribe/
  AudioScribe.exe
  _internal/
  tools/                 # four executables and required FFmpeg DLLs
  README.md              # include the updated repository README in the final build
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

Include the updated README in the final build, resolve the Android-client decision, finish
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

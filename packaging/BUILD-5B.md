# Local Windows build record — increment 5B

Date: 2026-11-16. Branch: feature/package-windows. No release was published.
The application source, Android override, palette, and layout were not changed.

## Downloaded inputs

All three runtime artifacts and seven build wheels in `dependencies.json` were
rechecked against their official versioned GitHub release/PyPI metadata. Every
source URL and publisher-reported SHA256 matched. Downloaded bytes were then
SHA256-checked before execution or installation. There were no hash discrepancies.

Runtime inputs:
- yt-dlp 2026.10.26, official Windows x64 executable.
- FFmpeg/FFprobe n8.1.3-35-gf1acb0a266, dated Windows x64 LGPL shared build.
- Deno 2.9.8, official x86_64-pc-windows-msvc archive.

The pinned build wheels were installed offline with --no-index and
--require-hashes into the newly created `.venv-build`. `pip check` passed.
The existing `.venv` was not used for package installation or upgraded.
Inputs, source archives, build environment and outputs remain ignored by Git.

## Interpreter identification

Build interpreter: CPython 3.14.5, AMD64, 64-bit, Windows build 26200.
Base installation: the already-installed standard Python 3.14 installation.
Get-AuthenticodeSignature reported Valid for both python.exe and python314.dll,
signed by the Python Software Foundation. SHA256 values are recorded under
`python.installed_identification` in `dependencies.json`.

No Python installer was downloaded, installed, or verified. Identifying and
checking signatures on the installed files does not prove a downloaded
installer's identity or reproduce the complete installation history.

## Actual build and tool checks

PyInstaller 6.22.3 with hooks-contrib 2026.10 completed successfully using the
pinned isolated environment. Local executable:

`dist/AudioScribe/AudioScribe.exe`

The one-folder output includes `_internal`, all four tools, and these seven
FFmpeg runtime DLLs:

- avcodec-62.dll
- avdevice-62.dll
- avfilter-11.dll
- avformat-62.dll
- avutil-60.dll
- swresample-6.dll
- swscale-9.dll

The script's existing shared-DLL collection handled the real distribution without
dropping required DLLs. All four tools started and reported their pinned versions.
The shared source/bundle resolver was also exercised against the built tools from
an unrelated working directory with PATH limited to Windows system directories.

An offline yt-dlp verbose startup reported yt_dlp_ejs-0.8.0 and deno-2.9.8.
PyInstaller archive inspection found the EJS solver scripts and Deno provider.
Deno's own offline eval command succeeded. No media URL was supplied: yt-dlp's
expected "provide at least one URL" exit was distinguished from tool failure.
This checks bundled startup/configuration, not live YouTube challenge solving.

The built application exposed an AudioScribe window and closed normally through
its Close control. No downloads were started and no preference controls were
changed. The saved-preferences checksum matched before and after launch.
Window discovery and accessibility identified the built executable, but the
computer-use screenshot capture showed the wrong surface; full visual review
is therefore still outstanding. No screenshot is treated as visual validation.

## Redistribution materials and ZIP gate

Collected under ignored `packaging/vendor/redistribution`:
- Installed Python's complete LICENSE.txt, including its Microsoft runtime notice.
- Tcl/Tk 8.6.15 notices, matched to the installed runtime versions.
- yt-dlp source/GPL and third-party notices; Deno's versioned MIT licence.
- FFmpeg's licence from the verified binary archive and observed -buildconf output.
- Official yt-dlp 2026.10.26 source tarball, matching its publisher SHA256.
- Exact FFmpeg source commit f1acb0a2666c78d92688f4c3d2803a132f5590f6.
- Dated FFmpeg build-recipe source archive and Deno v2.9.8 source archive.

The latter three source archives have locally computed hashes and versioned
HTTPS/commit provenance, not independently published matching hashes. This
distinction is recorded in `dependencies.json`. None is labeled a complete
corresponding-source bundle for all embedded/transitive dependencies.

One 5A assumption was corrected: the actual Deno 2.9.8 executable rejects
--license. The Deno repository archive does not itself supply the complete
Rust/V8 dependency notices. No nonexistent licence command is treated as evidence.

The inventory records collected-file hashes but leaves review flags false and
incomplete roles explicitly missing. In particular, complete corresponding
sources for FFmpeg's enabled external libraries and yt-dlp.exe's embedded
components, plus Deno's complete embedded-dependency notices, remain unresolved.
Runtime notices also require final redistribution review. AudioScribe's own
public-release licence is a separate user decision, not a local-build prerequisite.

`--build` now creates only a local executable folder. `--release-zip` keeps the
redistribution gate. The real release-assembly attempt stopped at an unreviewed
inventory entry before any ZIP was written. No release ZIP exists.

## Outstanding at the end of 5B

- Complete and review binary-specific notices and corresponding-source materials.
- User decision on AudioScribe's public-release licence.
- README completion and the separately reviewed Android-client decision.
- Smaller-window scrolling/layout review and reliable visual inspection were
  subsequently completed for the source GUI in SL09 (see follow-up below).
- Independent Windows verification without development tooling: all four live
  operations, progress and partial failures, Unicode/spaced paths, persistence,
  and program-folder replacement. Local startup is not that verification.

## SL09 follow-up — 2026-11-19

The user completed the source-app visual review and five manual behavior checks:
single audio, single video, playlist progress/processed counts, mixed valid/invalid
URLs with partial success, and Settings disabled during downloads/restored afterward.
The required font-bundling follow-up adds static Inter Regular/Bold and the official
OFL licence, with private Windows startup loading. Consult PACKAGING.md for resource
layout and the remaining clean-machine font verification. These later source GUI
results do not retroactively verify this older 5B executable or certify a release.

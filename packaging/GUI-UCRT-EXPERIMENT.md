# Disposable GUI-only system-UCRT experiment

2026-11-26. **Local functional experiment passed after correcting one probe
assertion.** This is not clean-Windows verification, a release build, or resolution
of VC runtime redistribution conditions. No accepted build was replaced.

## Candidate and scope

The retained passing candidate is:

```text
packaging/vendor/gui-ucrt-experiment-20261126/
  output-reviewed/AudioScribe/AudioScribe.exe
```

The original `packaging/AudioScribe.spec`, application source, existing
`dist/AudioScribe/` and unrelated work remain unchanged. The experiment uses the
existing CPython 3.14.5 AMD64 interpreter and PyInstaller 6.22.3 in `.venv-build`.
No download, installation, permanent PATH change, media operation or release
assembly occurred. FFmpeg, yt-dlp and Deno materials were not investigated or
changed; no external downloader tools are in either experimental output.

A separate spec was derived from the original GUI spec. It uses a temporary
instrumented entry point which calls the actual `audioscribe.gui.main()` and
records its real font loader and window instance. The application modules are
not edited. The probe observes actual Tk Settings widgets, invokes their actions
against synthetic preferences, and exercises native libraries in the frozen
process. This instrumentation is not proposed for production packaging.

## Build-time exclusion and inspection

`excluded-43.json` pins the exact 43 case-insensitive basenames already identified:
`ucrtbase.dll`, 29 core API-set files and 13 CRT API-set files. Both analysis
binary and data tables are filtered before `EXE`/`COLLECT` assembly. The policy
does not exclude the VC runtime, arbitrary API-set names or other components.

The build process PATH contained only `C:\Windows\System32`; Java/Python override
environment variables were cleared for the child process. The build ran from
the experiment's unrelated working directory. **PyInstaller collected none of
the 43 files under that environment, so the explicit filter removed zero entries.**
Do not describe this as removing 43 observed entries or attribute the result to
the filter alone. A focused fixture executes the actual generated policy loop
with all 43 names in mixed case, retains both VC runtime names and an unrelated
API-set name, and passes.

Inspection of the passing candidate established:

- All 43 files absent from the 953-file output folder, executable archive and
  embedded base-library ZIP member names; ZIP CRC also passed.
- All other accepted `_internal` paths retained; **951** non-base-library files
  match the accepted build hashes. Both VC DLLs and Inter resources match.
- `base_library.zip` remains present and valid. Both archives have the same 155
  member names, but the archive bytes differ; no cause is inferred from that alone.
- No `tools/` directory or yt-dlp/FFmpeg/FFprobe/Deno executable is included.
- Passing candidate executable SHA-256:
  `093cfde14311f1a6e0c7d1e47be67a2365be564db0d4a8e6541b4260668b2523`.

No files were deleted from an existing executable or output. The first build and
its initial probe source/results remain alongside the corrected candidate.

## Actual frozen-runtime results

The corrected main process passed **31 assertions**, and a separate restart
passed **19 assertions**. These are probe checks, not counts from the project's
unit-test suite, which was not rerun for this isolated experiment.

The GUI starts and Settings opens/reuses its actual dialog. Checks cover Browse
draft isolation, Cancel, conditional cookie-control visibility, remembered Apply,
session-only Apply, ignoring an inactive missing cookie path with None, checkbox
initialization, and refusing/restoring Settings while busy. Restart restores the
saved default rather than the session-only folder. All saved paths and preferences
are synthetic and under the experiment directory; no browser profiles or cookie
contents are accessed. The probe forbids child processes, networking and access
to the real settings file, and recorded no prohibited attempts.

The original private font loader returns success before Tk creation. Font files
resolve inside the candidate and match their hashes. Tk resolves:

| Text | Family | Size | Weight |
| --- | --- | ---: | --- |
| Body | Inter | 12 pt | normal |
| AudioScribe heading | Inter | 26 pt | bold |
| Settings heading | Inter | 20 pt | bold |

Inter is installed on this host. Registration success and correct resolution do
not prove operation on a host without installed Inter.

Native checks pass for bzip2, liblzma, zlib and Zstandard compression round trips;
mpdecimal arithmetic; OpenSSL hashing and TLS-context creation; a ctypes/libffi
callback; Unicode normalization; Tcl/Tk startup; and import of all retained native
extension modules identified by the runtime review. No network TLS exchange or
download is claimed. Observed versions include OpenSSL 3.0.20, mpdecimal 4.0.0,
Zstandard 1.5.7 and Python's zlib runtime `1.3.1.zlib-ng`. The separately packaged
`zlib1.dll` also loads from the candidate; this does not identify it as the same
implementation as Python's built-in zlib module.

Both successful processes load:

```text
C:\Windows\System32\ucrtbase.dll
```

Python, both VC runtime DLLs, Tcl/Tk, OpenSSL, libffi and `zlib1.dll` load from the
candidate `_internal` directory. No loaded module comes from Java, the installed
Python directory, a virtual environment or the source/development directories.
API-set contracts need not appear as separate physical loaded DLLs.

## Initial probe failure and visual-check limitation

The first process passed its GUI/native/system-UCRT checks, then failed an overly
broad probe assertion requiring every DLL to be under Windows or the candidate.
It observed:

```text
C:\ProgramData\A-Volute\A-Volute.Nahimic\Modules\Scheduled\x64\AudioDevProps2.dll
```

The existing module has a valid SteelSeries France SASU signature. Its load
mechanism is not established by this experiment. It is not included in the
candidate. The corrected assertion checks the requested Java/development paths
and continues to record this additional local module explicitly. It does not
silently label every outside DLL acceptable. The initial failure, original probe
and first candidate are preserved; neither application code nor the exclusion
list was changed to address it.

Computer use identified the candidate's actual window/process, but state capture
timed out at the tool's application-approval step. **No successful screenshot or
manual visual inspection is claimed.** The review process remained open for that
attempt and closed via the probe's bounded safety timer. The restart run closed
automatically after its checks. Both corrected processes exited with code 0;
the initial failed probe exited with code 1.

## Reproducible commands and retained evidence

From the project root, the relevant commands are below. `prepare.py` snapshots
the accepted build and real-settings hash and deliberately refuses to replace an
existing baseline. For a fresh repetition, copy the retained experiment scripts
to a fresh sibling experiment folder and adjust the path below; do not overwrite
the accepted output or delete this evidence merely to rerun it.

```powershell
$probeRoot = 'packaging/vendor/gui-ucrt-experiment-20261126'
.\.venv\Scripts\python.exe -B "$probeRoot/prepare.py"
.\.venv\Scripts\python.exe -B "$probeRoot/run.py" build-reviewed
.\.venv-build\Scripts\python.exe -B "$probeRoot/inspect_candidate.py"
.\.venv\Scripts\python.exe -B "$probeRoot/run.py" review
.\.venv\Scripts\python.exe -B "$probeRoot/run.py" restart
.\.venv-build\Scripts\python.exe -B "$probeRoot/verify_experiment.py"
```

The generated command records preserve the absolute interpreter/executable,
PyInstaller spec/work/dist paths, unrelated working directory and process-local
environment overrides. They do not dump the inherited environment or secrets.
Runtime JSON records contain module paths, synthetic checks and actual font/native
results. `gui-ucrt-experiment.json` indexes the measured inputs/results and limits;
`disk-usage.json` records the whole disposable directory's logical and allocated
file bytes, including both candidates and build workspaces. Nothing was cleaned up.

## Conclusion and remaining work

The supported technical direction is **a GUI-only build relying on Windows 11's
system UCRT**, without shipping the identified 43 copies. This local experiment
supports that direction without needing a custom yt-dlp build or external tools.
It does not authorize distribution of VC runtime files, finalize native notices,
change app-only release policy, prove clean-Windows/font operation, or advance
any redistribution review flag. The original build remains the working candidate.

The smallest next step is the bounded app-owned native/Tcl/Tk/PyInstaller notice
coverage review already planned, using these actual module paths/versions. Keep
the VC downstream-terms decision explicit and schedule independent Windows 11
verification before accepting a production packaging change.

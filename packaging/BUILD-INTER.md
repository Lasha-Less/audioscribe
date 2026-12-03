# Inter-bundled local rebuild — 2026-11-19

## Independent appearance follow-up — user report recorded 2026-12-01

For `AudioScribe-windows-x64-private-test-20261127.zip` (12,719,145 bytes;
SHA-256 `6c63f9775c861a9e6b506b349e58e2d531d005a638a63d8de509f962e3bd3247`
in the existing local private-ZIP record), the user reports a separate Windows 11
laptop where Python had never been installed and Inter was absent from Windows
Settings > Fonts. The agreement appeared, the accepted main window looked normal,
and reopening skipped the agreement. Record startup and normal appearance as
**passed at user-report scope**. This is distinct from the original developer-
machine probe below.

Exact resolved font families, regular/bold weights and private Inter registration
were not measured; a fallback font is not ruled out. No screenshots or diagnostic
logs were supplied. Therefore the appearance-without-installed-Inter observation
is complete. By the user's 2026-12-01 decision, exact private-font measurement is
deferred non-blocking follow-up after other work, not a passed measurement. Do not
call the machine pristine or infer other software/PATH contents. The reported
security warning is unidentified and its investigation was deferred by the user.
See APP-ONLY-BUILD.md for the full independent download report and remaining tasks.
Original font bytes, hashes, notices, build output and historical evidence below
are unchanged; no new tests or build were run for this record.

Branch: feature/package-windows. No commit, release ZIP or publication was made.

## Inputs and implementation

The unchanged static Regular/Bold TTFs and complete licence were copied from the
verified local Inter 4.1 distribution. They match the archive and installed copies.
Internal font version: `4.001;git-9221beed3`. Sources and locally measured SHA-256
values are recorded in dependencies.json; no independent publisher checksum is
claimed. The font copyright/SIL OFL text is included under
`licenses/upstream/Inter-OFL.txt` through the existing notice-staging mechanism.

The spec explicitly includes both files under
`_internal/audioscribe/resources/fonts/`. Configuration and build checks require
matching source fonts/licence, and build/release checks reject missing or modified
packaged copies. Font version/source/hash records appear in dependency-versions.txt.

GUI startup registers both faces using AddFontResourceExW/FR_PRIVATE before creating
Tk. Paths are relative to the module, not the working directory. Failed/partial
registration preserves existing fallbacks and attempts to undo a partial load.
There is no system-wide font installation or registry modification.

## Automated and build results

- Focused font tests: 6 passed. Packaging tests: 19 passed.
- Full existing suite with the development virtual environment: 139 passed,
  no failures, errors or skips. git diff --check passed.
- Existing isolated build interpreter: CPython 3.14.5, AMD64, 64-bit.
- `.\.venv-build\Scripts\python.exe scripts\build_windows.py --check` passed.
- PyInstaller 6.22.3/hooks-contrib 2026.10 completed the local `--build` successfully.
- Executable: `dist/AudioScribe/AudioScribe.exe`.
- Both packaged TTFs and the complete licence match their recorded hashes.
- Archive inspection confirms audioscribe.fonts is included.
- A local probe executed that archived loader against the packaged TTFs while
  running from C:\Windows. Registration succeeded and Tk resolved Inter normal/bold
  at 12 pt. The probe used the build interpreter, not the executable's GUI runtime.
- User preferences and installed Inter files retain their SHA-256 hashes. All 15
  recorded media files retain their sizes and modification timestamps.

The previous program folder was preserved at
`dist/AudioScribe-before-inter-20261119-060150/` at the time of this build.
That obsolete snapshot was subsequently removed in the user-approved A/C cleanup
on 2026-11-27; the original working `dist/AudioScribe` remains protected. See
APP-ONLY-BUILD.md for the removal record. The development environment was
not changed and no dependencies were installed/downloaded in this increment.

## Manual verification and remaining gates

SL09 source-GUI visual review and the five manual behavior checks have already
passed, as recorded in PACKAGING.md. The user subsequently confirmed that the
rebuilt `dist/AudioScribe/AudioScribe.exe` passed manual appearance review and
single audio and single video downloads. These are local packaged-app results
reported by the user, separate from the automated checks above.

This machine already has Inter installed. Neither inclusion hashes nor the local
registration probe prove operation without installed Inter. WindowsSandbox.exe
was unavailable and no clean Windows VM was used. Clean Windows 11 verification,
including regular/bold resolution in the packaged runtime and normal app startup,
was pending at that original build. The independent user-reported startup and
appearance follow-up above now supersedes that part. The user accepts the
appearance for release purposes; measured regular/bold resolution/private loading
is deferred, non-blocking follow-up after other work. No diagnostics are requested.
Do not uninstall the user's
fonts to simulate this check.

Release ZIP assembly remains gated by the existing redistribution materials.
MIT selection and README/LICENSE inclusion in the private ZIP are complete.
The Android-client decision, remaining final-package settings/update/path checks
and final public-distribution review remain separate. Private-font measurement is
deferred and non-blocking, not a requirement for release. The reported four
independent download/playback passes are recorded above and in
APP-ONLY-BUILD.md; they do not complete every release requirement.

# Disposable app-only EPS/UCRT candidate

2026-11-26. **The optional-resource question is closed for this candidate.**
This is a local instrumented functional build, not a release or an accepted
replacement for `dist/AudioScribe`. Overall release readiness remains false and
VC runtime redistribution terms remain pending.

## Evidence and exact change

The original installed Tk 8.6.15 resources are copied by PyInstaller into
`_internal/_tk_data/images/logo.eps` and
`_internal/_tk_data/images/pwrdLogo.eps`. They are standalone printable logo
artwork, alongside GIF alternatives and the upstream logo-use README. No exact
filename reference occurs in the scanned AudioScribe source or shipped Tcl/Tk
resource files (942 files scanned, excluding EPS artwork and bytecode). This
absence alone is not proof of all possible runtime behavior. The new frozen
checks also verify actual GUI/Settings startup, retained GIF loading and Tk
canvas PostScript output without these logos. Other PostScript support,
including `mkpsenc.tcl`, remains unchanged. No AudioScribe functionality uses
the optional EPS artwork. Explicit user code that asks for these exact artwork
paths would, of course, no longer find them.

`app_only_candidate.py` filters both Analysis tables **before** EXE/COLLECT.
The only new exclusions are these exact normalized destination paths; another
folder's `logo.eps`, unrelated EPS files and all other Tk data remain eligible.
The separate candidate spec also applies the unchanged pinned 43-name UCRT
policy from the successful earlier experiment. Both VC DLLs remain included.
The real assembly audit shows exactly two removals, both EPS resources. As in
the previous restricted-PATH build, none of the 43 UCRT files was collected in
the first place. Fixtures test filtering all 43 names; the actual build is not
misrepresented as having removed 43 observed entries.

The original spec, upstream resources, prior experiment, accepted build and
original notices remain byte-identical. The earlier notice interpretation for
Adobe procsets is not decided or rewritten; these two resources simply are not
distributed in this candidate. Original notice-review statements describe the
earlier build, not proof that these resources are included here.

## Candidate and checks

```text
packaging/vendor/gui-eps-ucrt-candidate-20261126/
  output-reviewed/AudioScribe/AudioScribe.exe
```

- Executable SHA-256:
  `ad2c986caf94786568fa6ac871dc7b5b62c1b34267dea9b43b5fa4e374b0ffce`.
- 983 output files; 28,159,877 bytes. No external downloader tools or `tools/`.
- Both EPS files and all 43 UCRT/API-set names absent from the output folder,
  executable archive and embedded ZIP member names; ZIP CRC checks pass.
- 949 retained internal files match the previous successful candidate hashes,
  including 919 Tcl/Tk resource files, fonts, VC and other native DLLs.
  `base_library.zip` retains the same member names and passes CRC checks;
  archive-byte reproducibility is not asserted.
- All 32 reviewed notice/explanation files are included unchanged under
  `_internal/licenses/app-only/`. Their original upstream texts are intact.
  The explanatory README is the preserved historical notice-review text;
  read it with this candidate's explicit exclusion record.
- Frozen main run: **35 assertions passed**; restart: **23 passed**. Actual
  Settings Browse/Cancel/Apply, session-only persistence, cookie control
  visibility/None, busy state, private font loading and native-module checks
  pass with synthetic preferences. Canvas PostScript and retained GIF work.
- Both runs load `C:\Windows\System32\ucrtbase.dll`. No Java/development DLL
  is loaded. The same local SteelSeries/Nahimic module is observed outside
  the Windows/candidate directories; it is recorded, not shipped or explained
  away. This host is not a clean test machine.
- Private registration succeeds. Inter resolves to body 12 pt regular,
  main heading 26 pt bold and Settings heading 20 pt bold. Inter is installed
  on this host: operation without installed Inter remains unverified.
- 78 focused unit tests pass: 27 existing packaging tests plus 51 candidate,
  Settings integration/dialog, GUI controls and GUI progress tests. No failures
  or skips. A full-suite rerun was not required/performed for this bounded task.
- Preservation hashes match all 1,019 accepted-build files, all 1,978 prior
  experiment files, all 32 notice files, real preferences, original spec and
  unchanged legacy release manifest. No media or browser profiles were used.

`app-only-resource-candidate.json` indexes measured evidence. Detailed files,
commands, process-local environment, logs, audit, inventories and runtime
reports remain under the ignored workspace above. No release assembly occurs.

## Reproduction

The preparation deliberately refuses to overwrite its existing probe. Do not
delete evidence merely to rerun. A future repetition needs a new workspace
constant in preparation/inspection (and the generated runner's corresponding
location); the previous workspace and accepted output remain preserved.
Using the existing workspace for the recorded first run:

```powershell
.\.venv\Scripts\python.exe -B packaging/prepare_app_only_candidate.py
.\.venv\Scripts\python.exe -B packaging/vendor/gui-eps-ucrt-candidate-20261126/run.py build-reviewed
.\.venv\Scripts\python.exe -B packaging/vendor/gui-eps-ucrt-candidate-20261126/run.py review
.\.venv\Scripts\python.exe -B packaging/vendor/gui-eps-ucrt-candidate-20261126/run.py restart
.\.venv-build\Scripts\python.exe -B packaging/inspect_app_only_candidate.py
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -p test_app_only_candidate.py -v
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -p test_packaging.py -v
```

The reused probe is derived from the preserved earlier probe: only automatic
close behavior and four resource checks are added. The generated runner uses
absolute executables, PATH restricted to System32, an unrelated working
directory, isolated LOCALAPPDATA/APPDATA/TEMP, and cleared inherited Python/Java
overrides. Its audit hook rejects network/subprocess/personal-settings/browser
profile access. No blocked attempts occurred. No downloads or installs occurred.

## Remaining app-owned runtime work

1. **VC-TERMS:** assess permission/downstream conditions for the actual retained
   Python-supplied VC 14.42.34438.0 runtime copies. EPS/UCRT technical checks do
   not settle this separate permission question.
2. Integrate the reviewed app-only policy/notices into a future production
   build and release gate. This candidate has a test probe entry point and is
   not the release profile. Keep all required conditions enforced; do not mark
   old external-tool inventory roles complete by omission.
3. Independently verify Windows 11 operation without installed Inter or
   development runtimes/tools, plus final runtime/native-resource checks.
   Manual visual review of this new candidate is also pending.

Python/native, ordinary Tcl/Tk, Tango and PyInstaller notice coverage remains
supported at its recorded scope. The precise EPS exclusion removes that
candidate's source of permission-scope uncertainty; it does not choose an
AudioScribe licence, authorize VC redistribution, certify legal compliance or
advance overall readiness. External-tool user setup, application licensing and
final release verification remain separate project tasks.

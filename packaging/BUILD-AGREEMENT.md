# Adopted Microsoft-component screen: app-only candidate

**Current licence status:** AudioScribe own code is MIT, with the user-confirmed
declaration `Copyright (c) 2026 Lasha Less`. Root LICENSE is required, copied
unchanged and hash-checked by the app-only profile. Licence selection and its
implementation are complete; this does not mark other release checks complete.
Third-party licences, original notices, Microsoft-component conditions and
acceptance behavior are unchanged. Earlier licence-pending statements below
describe historical stages and are superseded by this decision. Previous builds
are preserved; none was rebuilt or patched to add LICENSE in this increment.

## User manual acceptance recorded (2026-11-27)

The user accepted `agreement-refinement-20261127`: wording, appearance, window
behavior, scrolling, buttons, licence selector and full-document reading passed.
The previous pending follow-up below is fulfilled. Preserve this UI and the
byte-identical adopted agreement. This user review is local evidence, not
clean-Windows/private-Inter verification or release clearance.

The next source increment adds external-tool setup/preflight only. No new
candidate is built in that increment; the existing candidate is preserved and
does not contain that later code. Historical build/check results below remain
unchanged and must not be represented as a test of the new preflight binary.


## Latest refinement and manual-review status (2026-11-27)

The user completed the first candidate's window-behavior, scrolling and button
checks successfully. This is user-reported local manual evidence, not independent
Windows/font verification. The following agreed wording and notice-viewer
refinements are delivered and await a brief follow-up review:

- Agreement explanation: "These terms were prepared for AudioScribe and apply
  only to the included Microsoft components. They are not an agreement issued
  by Microsoft."
- The action and notice-reader title are **Third-party licences**.
- Reader introduction: "AudioScribe includes components made by others. Their
  original licences and copyright notices are available below."
- All 32 readable resources have component/document labels rather than raw
  resource paths. Selecting a document loads its entire original local text,
  including full licence conditions and final paragraphs. Existing original
  licence-header extracts are labelled as notices, not misrepresented as full
  source files; the complete licence documents they reference remain selectable.
- A real-widget regression iterates all choices through the bound combobox
  callback and compares displayed text with each complete original document.
  Reading and selection do not modify a saved acceptance record.

The adopted agreement, including **US $5**, is byte-identical. Its digest remains
`ce091c10493bef78040bc8e46e69ffee0856e6e80ab5e2b33f9f0806265b2959`.
No consent migration was performed; the existing digest checks still govern
acceptance. Preferences, source startup, main/Settings UI, fonts and palette are
unchanged. All 31 original documents and every original resource file from the
first candidate remain byte-identical; only display-label metadata was added.

**Current separate candidate:**

```text
packaging/vendor/agreement-refinement-20261127/output/AudioScribe/AudioScribe.exe
```

SHA-256: `da770b1695b3bde72452f8558af13b06657ffb5ab5422b663dcdd5a272cef0c4`.
989 output files; 28,187,110 bytes. All prior candidates and accepted build are
preserved. External tools remain excluded, both VC DLLs remain, and the two EPS
and 43 UCRT/API-set exclusions are retained. No acceptance record is packaged.

**Checks:** 179 full-suite tests passed, no failures/errors/skips, including
19 agreement/notice checks. Four isolated real-executable startup cases
(missing/current/outdated/invalid acceptance) passed and exited normally without
changing their temporary preferences/acceptance on close. The current acceptance
fixture was seeded only to check bypass, not claimed as an automated frozen
button click. Static resource/exclusion/CRC and preservation checks pass.
These functional checks do not substitute for the pending wording/viewer review.

Exact command for a fresh isolated follow-up review, from the project root:

```powershell
.\packaging\launch_agreement_candidate.ps1 -CandidateName agreement-refinement-20261127 -ReviewProfile wording-review-1
```

The profile is under this new candidate workspace, not the real LOCALAPPDATA.
Check the explanation, introduction and readable selector; read several complete
licences including their final paragraphs; confirm the normal accept/exit/F1
behavior. Use another ReviewProfile name for another fresh recipient. The
launcher defaults to this latest candidate; use
`-CandidateName agreement-candidate-20261127` to reopen the preserved first
candidate. No download tests are needed in this tool-free review.

Rebuild command used (existing tools, no installation):

```powershell
.\.venv\Scripts\python.exe -B scripts/build_app_only_candidate.py --workspace packaging/vendor/agreement-refinement-20261127
```

The builder now accepts a bounded project-local workspace parameter and still
refuses an existing output. Choose a new workspace for any later build. Evidence
and logs are retained under the new workspace; `agreement-implementation.json`
indexes the latest revision. The remainder of this document records the original
implementation/candidate; its original manual-pending statements are superseded
by the user results and limited follow-up scope above. Release, application-
licence and independent Windows/Inter requirements remain unchanged. No licensing
research was reopened, and no legal-sufficiency guarantee is made.


The user adopted the supplied agreement as a project decision. It is
AudioScribe's wording, based on the reviewed Visual Studio Community 2022
sections 4, 7, 10, 13 and 14 and Python's Windows notice. It is not
Microsoft-issued terms, legal certification or overall release clearance.
Earlier draft-only/clarification plans are historical, not a request for
another research or compiler-inspection pass.

## Delivered implementation

`audioscribe/resources/component-terms/microsoft-components.txt` is the **one
canonical agreement**. The UI displays those exact UTF-8 bytes; both PyInstaller
specifications include that resource. `adoption.json` records its digest and
decision basis without duplicating its text. SHA-256:
`ce091c10493bef78040bc8e46e69ffee0856e6e80ab5e2b33f9f0806265b2959`.

`component_terms.py` manages the resource and separate atomic acceptance record.
`component_terms_ui.py` gates only frozen Windows GUI startup. Source GUI and
source CLI startup remain unchanged. The normal GUI is constructed only after
an exact current digest is already accepted, or the user explicitly invokes
**Agree and continue** and persistence succeeds. There is no default acceptance
or Return-to-agree binding. **Exit**, Escape and window close start no jobs and
write no acceptance. A save failure leaves the screen open with a themed error;
it does not falsely report successful persistence.

The record contains only `agreement_sha256`, at
`%LOCALAPPDATA%\AudioScribe\component-terms.json`. It is separate from settings
and cookie preferences, uses flush/fsync plus atomic replacement, and is not
packaged. Missing, unreadable, malformed, wrong-shaped or outdated records show
the screen again. Merely reading a notice never accepts. If the agreement is
missing/unreadable, the incomplete package offers an exit rather than starting
the main window or inferring consent.

**Read original notices** opens a local themed reader. **F1** opens it on later
packaged launches, including from Settings; closing the reader restores an
existing modal grab. The resource collection includes all 30 previously
reviewed original documents/header extracts plus the unchanged standalone
Python Windows notice. A current notice index supplies the existing required
credits, including Tango, without copying stale EPS-review explanations.
`resources/notices/provenance.json` records origins/hashes; source and packaged
resource checks require the originals unchanged. No Microsoft restriction is
applied to unrelated component licences; AudioScribe's own code is now MIT; see the root LICENSE.

The new screen uses the existing exact palette/derived shades, Inter-first
12 pt regular body and 11 pt bold actions, a 16 pt bold heading, native title-bar
tint fallback, selectable/copyable read-only text and vertical scrolling. It
fits the desktop work area, remains resizable and wraps actions on narrower
windows. The approved main/Settings layout is unchanged. **Manual visual
acceptance of the new screen/reader remains pending.**

## Separate actual-entry candidate

```text
packaging/vendor/agreement-candidate-20261127/output/AudioScribe/AudioScribe.exe
```

The directory suffix is the unique workspace name. The candidate uses the real
`packaging/gui_entry.py`, not a test probe entry. It was built with existing
CPython 3.14.5 AMD64/PyInstaller 6.22.3 in `.venv-build`. No tools/dependencies
were installed or downloaded. The build runner uses a restricted child PATH,
isolated build LOCALAPPDATA/APPDATA/TEMP and separate work/output directories.

- EXE SHA-256: `4cf3bb7b36758176690e4b2c18446ac5d0d9b94b3f65a58908926c9a6f6e3cff`.
- Output: 988 files, 28,183,462 bytes (about 26.9 MiB).
- No downloader tools or supporting external-tool DLLs included.
- All 43 pinned UCRT/API-set files and both exact optional EPS paths absent
  from the output/archive inspection. Actual assembly filter removed the two
  EPS entries; restricted PATH already prevented collection of the 43.
- Both VC DLLs remain. 944 native/font/Tcl/Tk files match the previous candidate.
- Canonical agreement and every original notice match their source bytes;
  adoption/notice checks pass. No preaccepted record is in the program folder.
- Current repository README is copied afresh; `README-CANDIDATE.txt` explains
  this local app-only review. External-tool setup/release README completion
  remains a separate increment; no download operation is claimed here.

The accepted `dist/AudioScribe` and both previous candidates are untouched.
Preservation checks cover 1,019 accepted-build files, 1,978 earlier-experiment
files, 1,022 previous-candidate files, all old notice files, the real preferences
and any real acceptance record. The existing release manifest/gate is unchanged.

## Automated verification

- **177 tests passed**, zero failures/errors/skips, using
  `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`.
- Includes **17 focused agreement tests**: separate atomic persistence,
  changed digests, invalid/unreadable records, failed writes, real Tk
  agree/exit/WM-close/Escape wiring, notice-view isolation, missing canonical
  resource handling, packaged/source startup boundaries and resource inclusion.
- Existing 27 packaging checks and all GUI/Settings/progress checks pass.
- Four actual EXE launches used synthetic acceptance/preferences with System32-
  only PATH and unrelated cwd: missing/current/outdated/invalid acceptance.
  The correct agreement or main title appeared in each case. Each process
  closed normally with exit code 0 and left its temporary preferences/record
  unchanged on close. The current-digest bypass fixture was explicitly seeded;
  it is not a claim that an actual frozen button click was automated.
- Separate static checks verify resources, exclusions, ZIP CRC, real entry
  member, retained bytes and preservation. All original document bytes remain.

No media/network/cookie-profile operation was used. Native window-title checks
are functional smoke checks, **not manual appearance review**. Inter is installed
on this host. Clean-Windows/private-Inter verification remains pending.

Build log, full-suite log, commands, assembly audit, binary inventory, preservation
baseline, smoke script/results and static results remain under the ignored
workspace above. Two tooling mistakes were corrected within the increment:
the build runner now reads the case-insensitive Windows `SystemRoot` value before
copying its environment, and the inspection helper is named `verify_candidate.py`
to avoid shadowing Python's `inspect` module. Final build/checks pass; no
application change was made to address either helper issue.

## Manual visual/behavior review

From the project root in PowerShell:

```powershell
.\packaging\launch_agreement_candidate.ps1 -ReviewProfile review-1
```

This starts only the new candidate with acceptance/preferences under
`packaging/vendor/agreement-candidate-20261127/profiles/review-1/`. It does not
use your real LOCALAPPDATA. The launcher restores its parent environment after
starting the child; no permanent PATH/settings changes occur.

1. Check fonts, palette, full text, selection/copy, scrolling, visible buttons,
   normal resizing and smaller-window action wrapping.
2. Open **Read original notices**, select Python's Windows notice and other
   documents, then close it. This must leave the agreement pending.
3. Try Exit, Escape and window close across launches. The main window must not
   open; relaunching the same profile must still show the agreement.
4. Choose **Agree and continue**. Check the normal GUI/Settings, press F1 to read
   notices again, then close. Relaunch with the same profile: skip the gate.
5. Use `-ReviewProfile review-2`: a new recipient/profile must see the agreement.
   No tools are bundled; do not start downloads in this review.

For a future rebuild, use a new workspace rather than overwriting this candidate.
The recorded first-build command was
`.\.venv\Scripts\python.exe -B scripts/build_app_only_candidate.py`; that runner
deliberately refuses to replace an existing output. It is a local candidate
builder, not a release assembler or a waiver of licence inventory roles.

## Remaining release work

Manual screen/notice-reader acceptance; final app-only tool setup/preflight and
release-profile/gate integration; final app-only README/asset verification;
independent Windows 11 testing without installed Inter/development dependencies
remain separate. AudioScribe's MIT licence-selection requirement is complete. Unrelated
release/redistribution requirements remain blocked as recorded. Adopting and
implementing these conditions is a project decision, not a guarantee of legal
sufficiency. Do not reopen closed FFmpeg collection or restart compiler research.

## Production app-only integration (latest)

The user accepted the agreement-refinement wording, appearance, window behavior,
scrolling, buttons, licence selector and full-document reading. Preserve this UI.
The explicit production profile and scoped inventory now use the existing spec
and tested UCRT/EPS policy, with fresh notices/guides and no external tools.
See APP-ONLY-BUILD.md for commands, output checks and isolated manual review.
MIT licence selection is complete. Public release approvals remain pending for
clean-Windows/private-Inter testing and release-specific functional checks.
Historical full-bundle research and inventories are preserved and not reopened.

## Text-menu follow-up

The separate `app-only-text-menus-20261127` production-profile candidate adds
Copy/Select all context menus to agreement and original-licence text, using the
same reusable helper as the main window/Settings. The licence selector is
unchanged. Canonical agreement bytes/digest, original notices and acceptance
behavior are unchanged; no consent migration occurs. See APP-ONLY-BUILD.md for
the isolated launch command, automated evidence and pending manual menu review.

# Production app-only profile — local review

**Latest independent status (recorded 2026-12-01):** the user reports the private
ZIP passed startup/acceptance persistence/missing-tool guidance and all four
downloads/output playback on a separate Windows 11 laptop. Python was never
installed and Inter was absent from Windows Fonts, per the report. Exact private
font loading was not measured. See the final independent-test section for the
artifact, limits, deferred unidentified warning and remaining release work;
earlier friend-test-pending statements describe the build-time state.

**User decision recorded 2026-12-01:** satisfactory independent appearance with
Inter absent from Windows Fonts is accepted for release purposes. Measuring exact
private Inter loading is **deferred, non-blocking follow-up**, to revisit after
other work is complete. It was not measured and is not marked passed. Do not
investigate fonts or add diagnostics now. This supersedes older measurement-as-
blocker wording; the latest targeted verification review is at the end below.

**Current licence decision:** AudioScribe's own code uses MIT, with
`Copyright (c) 2026 Lasha Less` explicitly confirmed by the user. The root
`LICENSE` and `packaging/application-licence.json` are hash-checked; the
licence-selection requirement is complete. Third-party licences and the adopted
Microsoft-component conditions remain separate and unchanged. This does not
clear any other release requirement. No rebuild accompanied this licence update;
previous candidates are unchanged and lack the new root LICENSE. The next fresh
build must include it before final release checks.

Use the existing pinned build environment from the repository root:

```powershell
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --check
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\production-app-only-review-20261127
```

The workspace must not exist. Choose a new name for every build. No existing
`dist/`, candidate, original spec or external-tool source collection is changed.
The existing PyInstaller app-only spec is used; this is a profile of the existing
build system, not another packager. No tools, installers or dependencies are
downloaded. Build children use System32-only PATH, an unrelated working directory
and temporary LOCALAPPDATA/APPDATA. Existing installed pinned tools are required.

## Output and checks

New app-only builds use this layout (the earlier recorded candidates below are
preserved unchanged):

```text
AudioScribe.exe
LICENSE                    AudioScribe own-code MIT licence, exact reviewed bytes
_internal/                 Python/native/Tcl/Tk runtime, Inter, agreement/notices
licenses/                  fresh unchanged original notices, provenance and OFL
tools/README.txt           guidance only; no executable or DLL
README.md                  current repository copy
TOOL-SETUP.md              current offline setup instructions
dependency-versions.txt    shipped versions, agreement digest, unbundled-tool scope
```

The canonical agreement is under `_internal/audioscribe/resources/component-terms/`.
The offline F1 reader uses `_internal/audioscribe/resources/notices/`. Original
document bytes remain unchanged; the agreement is AudioScribe-authored wording,
adopted by the user, not a legal-sufficiency guarantee. No accepted record ships.

`app-only-inventory.json` separately requires six reviewed roles: Python/native
libraries, Tcl/Tk, PyInstaller, Microsoft runtime decision, Inter and agreement.
Existing completed notice evidence and the adopted decision are hash-checked.
It pins all retained native/Tcl/Tk files to the reviewed candidate, all resource
bytes and accompanying notices. It validates the exact embedded executable,
PYZ module and base-library member sets. Changes require explicit inventory review;
it never automatically blesses a newly collected component. Source files and
external tool roles are outside this profile because none are shipped.

Assembly retains exactly the previously tested 43 UCRT/API-set basename and two
EPS path exclusions. VC runtime DLLs remain pinned and included. System32-only
PATH may prevent UCRT collection in the first place; the assembly filter also
blocks those names if collected. The audit records actual removals, not assumed
ones. Unexpected files/directories, tools/DLLs, archives, media, cookies, settings
or acceptance records are rejected by the complete output allowlist. Archive
member checks reject hidden contamination too. No old dist tree is copied.

Logs, the assembly audit, command/environment record and `verified-files.json`
remain outside the program folder, under the fresh workspace. They include file
sizes/hashes for later review. A build passes inventory checks, not release approval.

## Isolated manual review

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\packaging\launch_agreement_candidate.ps1 -CandidateName production-app-only-review-20261127 -ReviewProfile production-review-1
```

A fresh profile shows the accepted-design Microsoft conditions screen. Licence
viewing must not accept it. Agree explicitly, inspect Settings and F1, enter a
public URL (for example `https://www.youtube.com/watch?v=BaW_jenozKc`) and press
Download **without adding tools**. Expect a themed “Tool setup required” notice
and Results listing all four missing executables and setup directions, with no
job or download started. Read the two local guides; tool acquisition requires
Internet access. Close normally. A repeat with the same profile skips agreement;
a different profile shows it again. Real preferences/acceptance are unaffected.

## Public release gate (not approved)

The existing command supports `--profile app-only --release-zip --workspace ...
--release-id ... --repository-url ...`. Do not run it for this review. All six
component roles and hashes must pass again, alongside separate reviewed evidence
for: runtime/appearance review using the accepted independent user report,
release-specific functionality/setup/update checks, the
Android-client decision and final distribution review. Those entries remain false
and have no evidence until actually resolved. The separate application-licence
entry is reviewed and pins LICENSE plus the user-confirmed decision record.
A local pass cannot clear the outstanding entries.
Exact private-font measurement is deferred, non-blocking follow-up under the
user's 2026-12-01 decision; it is not a prerequisite for that review and is not
marked measured/passed. The composite inventory key is retained pending final
scope/evidence review, not a new font-diagnostic task.

The full-bundle profile remains the default and retains every historical tool,
notice, source-companion and hash requirement. Its inventory and completed FFmpeg
work are preserved. App-only public distribution contains no external-tool source
companions because it contains none of those tools. User-supplied tool copying
or sharing remains subject to their respective terms.

No release ZIP, publication or independent-Windows claim is made here. MIT
licence selection is now complete as recorded above. The approved agreement/main/Settings UI is unchanged.

## Actual local result — 2026-11-27

The command above completed successfully. The program folder contains **1,026
files, 28,416,772 bytes (27.10 MiB)**. AudioScribe.exe SHA-256:
`6ef71e32256a6585b55075801c3c940232cfdb86328671a82fdfb4741b01067f`.
The full suite passed **200 tests**, with no failures, errors or skips; 12 new
production-profile tests cover gates, inclusion, notices and stale/embedded
contamination. Build logs and exact file hashes are in the new workspace;
`../packaging/vendor/production-app-only-evidence-20261127/` holds the suite log,
preservation baseline and verification report. These local evidence files are
excluded from Git and are not distributed as part of the program folder.

Folder, CArchive, PYZ and base-library checks passed. Both VC runtime DLLs,
947 pinned runtime/resource files, both Inter faces, canonical adopted agreement,
31 original notices, their reader metadata, current guides and extra Inter OFL
copy were verified. All 43 UCRT/API-set names and both EPS resources are absent;
the audit actually removed the two EPS files, while the restricted build
environment had already prevented UCRT collection. No external tools/DLLs,
source payloads, preferences, cookies or acceptance records entered the output.

The actual executable launched with isolated profile `automated-ui-1` and exposed
the expected first-launch title, “Microsoft component conditions”. Computer Use
app approval timed out before interaction; only that test process was then
closed. **No button-by-button GUI pass is claimed for this fresh build.** The
actual preflight module extracted from the executable's PYZ was executed against
the candidate tools folder in packaged mode: all four missing executables were
reported together, and zero external processes ran. This is distinct from
pressing Download in the frozen GUI, which remains a manual follow-up using the
command above. Existing automated GUI tests cover job prevention/control recovery.

All five earlier program folders, real preferences/acceptance, the original
full-bundle spec and historical inventory matched their pre-build hashes. No
media downloads or release ZIP occurred. Independent clean-Windows/private-font
verification, final functionality/setup/update checks, the Android-client decision,
MIT licence selection is now complete; final distribution approval remains pending.

## User-approved setup wording follow-up

The user successfully completed the production app-only candidate's manual
missing-tool check. This closes that previously pending interaction check for
`production-app-only-review-20261127`; it is not clean-Windows verification.

Results now preserves its missing/failed/timed-out file lists and dynamically
resolved tools-folder path, followed by the user's approved four explanatory
paragraphs. The message explains all four programs, extraction/manual copying,
the shared FFmpeg download's sibling DLLs, and both included instruction files.
It no longer uses PATH or “packaged mode” terminology. Resolution, version probes,
timeouts and job prevention are unchanged. Both guides explicitly require all
four executables, with FFmpeg and FFprobe plus all matching sibling DLLs copied
from the same archive; installing tools elsewhere does not complete setup.

Build the separate wording-review candidate from the repository root:

```powershell
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\app-only-setup-wording-20261127
powershell -NoProfile -ExecutionPolicy Bypass -File .\packaging\launch_agreement_candidate.ps1 -CandidateName app-only-setup-wording-20261127 -ReviewProfile wording-review-1
```

The same fresh-profile review applies: explicitly agree, enter a URL and press
Download without adding tools. Expect the four missing executable names, the
folder beside this candidate's executable and the approved explanation, with no
download started. The revised wording remains available for the user's review.
No external tools, private records or source archives are supplied. Previous
builds and real preferences/acceptance are preserved. Public release requirements
and the previously adopted agreement remain unchanged.

The separate wording build completed: **1,026 files, 28,417,140 bytes**. EXE
SHA-256: `d3367cc94cf7d2d1ed7ca0b80f500e54ee90db90f78c2b06e84b1a89b64849ab`.
All 59 relevant existing checks and the full 200-test suite passed, with no
failures, errors or skips. Existing assertions were updated; no new test cases
were needed. Folder/embedded-resource inventory validation passed, retaining the
same UCRT/EPS exclusions, VC DLLs, fonts, agreement and original notices.

The actual preflight code extracted from this executable's PYZ produced the
approved text exactly, both for this candidate's executable location and a
simulated relocated executable path containing spaces and non-ASCII characters.
In each case its reported tools folder followed that executable, and no external
process ran. This is a code-level relocation check, not a claim that a second
copied executable was launched. Both supplied guide copies match the current
repository files. Six prior program folders, real settings/acceptance, original
full-bundle spec and historical inventory matched their pre-build hashes.
Evidence is under `packaging/vendor/setup-wording-evidence-20261127/`.
`git diff --check` passed. No GUI launch or revised-wording visual acceptance is
claimed in this increment; use the isolated command above for that review.

## FFmpeg wording and text-menu review

Results and both setup guides now use the approved instruction: “From the FFmpeg
download recommended in our guide, copy ffmpeg.exe, ffprobe.exe and all DLL files
from its bin folder into AudioScribe’s tools folder.” The recommended download,
resolution and startup checks remain unchanged.

A reusable themed text-menu helper in `audioscribe/gui_controls.py` is attached to
URLs, both Settings path entries, Results and the agreement/licence text readers.
Editable fields offer Cut, Copy, Paste and Select all; read-only documents offer
only Copy and Select all. Actions reflect current selection, content, clipboard
availability and disabled/readonly state. Right-click leaves selection, cursor
and focus untouched; dismissed menus restore an existing modal grab. Keyboard
bindings and the browser/licence dropdowns are unchanged. No agreement text,
original notice bytes, fonts, palette values or existing layout are changed.

Build and review the separate candidate:

```powershell
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\app-only-text-menus-20261127
powershell -NoProfile -ExecutionPolicy Bypass -File .\packaging\launch_agreement_candidate.ps1 -CandidateName app-only-text-menus-20261127 -ReviewProfile text-menus-review-1
```

Manual review checklist (new candidate, temporary preferences/acceptance):

1. Before agreeing, select agreement text, right-click elsewhere in that text
   area, and Copy. Verify selection survives; only Copy and Select all appear.
2. Open Third-party licences. Change documents with the existing selector and
   copy selected text or the full document. The selector's own menu is unchanged;
   reading notices does not accept the agreement. Close the reader and agree.
3. Paste a URL into the URLs box using its menu. Check Cut, Copy, Paste and
   Select all, existing keyboard shortcuts, and disabled actions when no text is
   selected or the clipboard is empty/unavailable.
4. Open Settings; try both path-entry menus (choose Cookies file to reveal its
   entry). Cancel to discard edits. Reopening must show the previous settings.
5. With no tools added, press Download with a URL entered. Check the revised
   FFmpeg instruction, executable-relative folder path and Results Copy/Select
   all menu. No tool or download job should start.

Visual/menu interaction acceptance is pending this review. Existing release
requirements remain unchanged, including independent Windows/private-Inter
verification and final functionality/distribution approval; MIT licence selection
is complete.

The text-menu candidate build completed: **1,026 files, 28,420,590 bytes**; EXE
SHA-256 `24c3f0cde7901d28f69346e9406a59e184f0ab0af7094a2dcfc5595bf954f244`.
The focused 43-check group and full **208-test** suite passed, with zero failures,
errors or skips. Seven dedicated menu tests use real hidden Tk widgets and a
mock clipboard, including a generated right-click event, selection/cursor/focus
preservation, modal-grab restoration, live disabled/readonly states and clipboard
read/write failures. The real GUI/Settings and agreement/licence-reader tests
also verify the helper wiring and untouched dropdowns. No user's clipboard is
modified by those tests.

Production folder/CArchive/PYZ/base-library validation passed; the helper and
approved FFmpeg sentence are present in the built code. Missing-tool preflight
from that code reported the candidate's own tools path without executing tools.
The seven earlier program folders, real preferences/acceptance, full-bundle spec,
historical inventory and canonical agreement matched their pre-build hashes.
Evidence: `packaging/vendor/text-menus-evidence-20261127/`. No media download,
release ZIP or GUI visual acceptance occurred. `git diff --check` passed.

## MIT implementation verification

The standard root MIT text uses the exact user-confirmed declaration
`Copyright (c) 2026 Lasha Less`. Its SHA-256 is
`00baa113a0c889580b325e967d26e215901d1b8fae7cb72232148019230c2678`.
`application-licence.json` records that ownership basis and own-code-only scope.
App-only source checks, staging, folder validation and future ZIP assembly require
LICENSE and its pinned bytes. LF checkout rules keep the licence and its decision
record hashes stable. Missing/changed source or packaged licence files are tested.

All **40 packaging tests passed**, with no failures/errors/skips. The app-only
configuration check and `git diff --check` passed. All 79 snapshotted original
notice/agreement/historical-inventory files retained their hashes. Evidence:
`packaging/vendor/mit-licence-review-20261127/`. Only the application-licence
requirement is marked reviewed/complete; independent Windows/runtime/fonts,
release functional checks, the Android-client decision and distribution review
remain blocked. No application behavior, acceptance record, original notice,
existing candidate or release asset was changed, and no rebuild was performed.

## Approved A/C cleanup — 2026-11-27

The user authorized only these eight exact targets, relative to
`C:\Users\lasha\Projects\audioscribe`. Each resolved inside the project, matched
the reviewed logical byte/file totals, and contained no link or junction.
Fresh per-file name/size/creation/modification metadata was compared immediately
before deletion. Only enumerated files and subsequently empty directories were
removed; parent folders were retained. There was no recursive blanket cleanup.

| Removed path | Files | Logical bytes |
| --- | ---: | ---: |
| `packaging/vendor/cargo-check-1.99.1/tools` | 122 | 495,158,604 |
| `packaging/vendor/cargo-check-1.99.1/downloads` | 2 | 86,956,348 |
| `packaging/vendor/cargo-check-1.99.1/work` | 21,048 | 329,416,883 |
| `packaging/vendor/cargo-check-1.99.1/reconcile-20261125/work` | 21,048 | 329,415,610 |
| `packaging/vendor/cargo-check-1.99.1/final-handoff-20261125/source` | 21,049 | 329,418,225 |
| `build/local-build-before-console-fix` | 1,016 | 317,274,688 |
| `build/pyinstaller` | 16 | 8,524,691 |
| `dist/AudioScribe-before-inter-20261119-060150` | 1,016 | 317,275,312 |
| **Total** | **65,317** | **2,213,440,361 (2.06 GiB)** |

No targets were skipped. This records logical bytes removed, not a measurement of
net free disk space after NTFS allocation and the new audit records.

The isolated Cargo/rustc 1.99.1 startup/target checks and frozen metadata/tree
commands in `cargo-check-1.99.1/reports` are historical evidence, not currently
executable commands: their absolute `tools/cargo/.../cargo.exe` and
`tools/rustc/.../rustc.exe` paths no longer exist. Any future rerun must separately
restore the exact two checksum-pinned official components from the retained
manifest/download records, and regenerate disposable source copies from the held
candidate/source handoff and the recorded lock overlay. The reconciliation helper
also expects the original `work/librsvg` copy; the final frozen checks expect
`final-handoff-20261125/source`. Do not recreate or overwrite old reports in place.
The preserved `verify_isolated.py` can download tools: do not rerun it as a routine
check. Future restoration/downloads need separate authorization and a fresh workspace.

All reports, command records, before/after locks, lock diff, transformation scripts
and source-handoff evidence are retained. Removing these scratch inputs does not
reopen or change the completed FFmpeg review. App-only builds/tests do not need
the isolated Rust environment. Removed PyInstaller intermediates can be regenerated
by a future authorized build; obsolete build snapshots are not current build inputs.

Groups B/D, both source archives and handoffs, `dist/AudioScribe`, all other
candidates (including the user-populated text-menu test copy and its tools),
virtual environments, wheels, notices, fonts, Git, settings, acceptance, cookies
and media remain protected. The pre-cleanup snapshot covers every non-target
project file, plus separate real settings/acceptance hashes. Only this document,
`FFMPEG-WINDOWS-SOURCE.md` and `BUILD-INTER.md` are authorized documentation changes.
Local preflight/deletion/protection records and the bounded cleanup command are
in `packaging/vendor/cleanup-a-c-20261127/`; the final comparison is in
`verification.json`. No tests, downloads, dependency changes, builds or release
assembly were performed, and no release requirement was advanced.

Final protection verification passed: all eight targets are absent, all eight
parents remain, and the same 25,163 non-target project files remain. Their hashes
are unchanged except for the three authorized documentation updates. No protected
files/directories were lost or added, no targets were skipped/incomplete, and the
real settings/acceptance records retain their hashes. `git diff --check` passed.

## B/D deletion-decision review — historical pre-deletion findings

This is a bounded hash comparison of the exact previously proposed B/D paths,
not new redistribution research or deletion authority. Every target was locally
present at that review; the later approved removals are recorded below. Review
scripts and per-file copy maps are retained under
`packaging/vendor/cleanup-b-d-review-20261127/`.

Group B has **296 files, 150 distinct SHA-256 values, 4,345,158,807 bytes**.
All have a currently retained byte-identical copy **outside every B/D target**:

| Proposed B target, relative to project root | Files | Bytes |
| --- | ---: | ---: |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261124/originals` | 145 | 2,120,922,586 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261124/notices` | 3 | 45,731,256 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/originals` | 144 | 2,082,834,586 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/dependencies` | 1 | 50,329,968 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/notices` | 3 | 45,340,411 |

The completed `sources/ffmpeg-complete-corresponding-source.tar.xz` was rehashed
against its recorded `5c14dd7ae04f7ece3beb5dcf1a3cac9889260cca815fefc8deea8bd7eaf9c591`.
Its 488 entries were streamed; 148 matching member contents cover the final
handoff's targeted files and most earlier ones. No full extraction was created.
The original `sources/download-cache.zip` likewise matches recorded SHA-256
`4a1234a9ecf8ea9c167dcb89bf17130460fe0296d44c0b0ebd348602e654f605`.
Its nested `cache.tar.gz` was streamed (258 entries, 84 matching members), without
following archive links. Compression trailers/ZIP CRCs were read through.

Two distinct earlier-file contents are deliberately not supplied by the completed
Windows-scoped archive, and these separate retained copies **must remain**:

- The original broader librsvg archive (38,088,000 bytes), SHA-256
  `58628fa669cda654477488b05599ba683f20e0a7ffb9884576a6f725ac976142`, matches
  `download-cache.zip :: cache.tar.gz :: .cache/downloads/99-librsvg_13350adcab840c02279f23f917e44cd2cd91dce9f2ddfe0d84370925c37c1eb3.tar.xz`.
  The scoped archive intentionally does not contain it; no exclusion was assumed
  from a package name or confused with loss of this original.
- The earlier `notices/NOTICES.html` (45,719,345 bytes), SHA-256
  `be4cde271f1fa24a8f88c8350a9d4d06aa48fd788f423886de52aa9fc985a64f`, matches
  `packaging/vendor/redistribution/ffmpeg/NOTICES.html` exactly.

There are no unmatched B files. Retain both source archives, both handoffs'
remaining indexes/manifests/controls/patches/overlays/instructions, all evidence
and the original notices outside these five targets. If B is later deleted,
those expanded bulk paths will be **absent**, not live complete source trees.
Restore their contents from the recorded retained files/archive members before
any historical expanded-handoff validation/integration/repacking command. The
latest handoff can be rehydrated from the completed source archive; recreating
the earlier one additionally needs the broader cache member and earlier HTML.
Do not regenerate or overwrite preserved manifests/findings against a pruned tree.
Original review flags and historical hash records are not changed by this proposal.

Group D results:

| Target | Bytes | Retention decision |
| --- | ---: | --- |
| `packaging/vendor/runtime` | 287,451,104 | Duplicate staging: all 11 files match both protected tool folders |
| `packaging/vendor/yt-dlp.exe` | 23,575,744 | Exact standalone copies remain in both protected tool folders |
| `packaging/vendor/deno-x86_64-pc-windows-msvc.zip` | 42,917,472 | No other byte-identical acquisition file found in retained project-file inventory; recommend retaining |
| `packaging/vendor/ffmpeg-n8.1.3-35-gf1acb0a266-win64-lgpl-shared-8.1.zip` | 80,312,510 | No other byte-identical acquisition file found in retained project-file inventory; recommend retaining |

The protected folders are `dist/AudioScribe/tools` and
`packaging/vendor/app-only-text-menus-20261127/output/AudioScribe/tools`.
Each retains yt-dlp, FFmpeg, FFprobe, Deno and the seven matching FFmpeg DLLs;
all 11 staging-file hashes match both copies. The three acquisition inputs match
their pinned hashes in `dependencies.json`. Streaming the Deno ZIP's executable
and the FFmpeg ZIP's two executables/seven DLLs also produced those same hashes.
These retained binaries are **not** byte-identical copies of the acquisition ZIPs,
and do not preserve ZIP metadata or other archive contents. Removing either sole
ZIP would give up that exact local acquisition archive; future full-bundle builds
would require restoring it, potentially by a separately authorized download.

Static reference review confirms `--profile app-only` uses neither B nor D.
Its spec collects the installed Python/Tk runtime, current app resources and
original notices; its staging copies only explicit documents. Normal packaging
tests use isolated synthetic artifacts; source-transformation tests use synthetic
archives. The historical full-bundle profile remains the default, and its
`stage_tools()` still requires all three pinned acquisition inputs at their
original vendor filenames. If any are removed, restore their exact bytes/hashes
before `--profile full-bundle --build`; do not weaken the check or substitute
an unverified/newer build. `vendor/runtime` is old staging, not a required app-only
input. Historical source-handoff scripts additionally require expanded B contents.
Full-bundle release assembly uses the retained complete source archive/recipes
and runtime program folder, but still has its existing unrelated review blockers.

The review recommended lossless duplicate cleanup: the five
B folders plus `vendor/runtime` and `vendor/yt-dlp.exe`, **4,656,185,655 bytes
(4.34 GiB)**. Keep the two acquisition ZIPs, totaling **123,229,982 bytes**.
Approving those unique ZIPs too would make the complete B/D proposal
**4,779,415,637 bytes (4.45 GiB)**, with the local-acquisition loss described above.
The review itself deleted no paths, ran no external tools, created no large
archive/extracted copy, and changed no build or release requirement. Subsequent
deletion required, and received, separate explicit approval as recorded below.

Final protection check rehashed all B/D target files and 11,912 protected files
covering source/tests, current build inputs, required notices/fonts, environments,
Git, project media and both working tool installations. They match the retained
pre-cleanup hashes; original inventory/findings and real settings/acceptance also
remain unchanged. `git diff --check` passed. These are inspection/hash checks,
not an application test run or new runtime compatibility evidence.

## Approved B/D removal — 2026-11-27

Only the seven separately approved targets were removed. Before deletion, their
complete path/file/size/SHA-256 inventories matched `cleanup-b-d-review-20261127`.
Every resolved target was confined to this project, with no links/junctions.
The two retained source-archive hashes revalidated the previously inspected
member-byte proofs; all mapped retained regular-file copies and all 22 protected
runtime copies were also rehashed. Both acquisition ZIPs retained their hashes.
No broader source/redistribution investigation or extraction was repeated.

| Removed path, relative to project root | Files | Logical bytes |
| --- | ---: | ---: |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261124/originals` | 145 | 2,120,922,586 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261124/notices` | 3 | 45,731,256 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/originals` | 144 | 2,082,834,586 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/dependencies` | 1 | 50,329,968 |
| `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/notices` | 3 | 45,340,411 |
| `packaging/vendor/runtime` | 11 | 287,451,104 |
| `packaging/vendor/yt-dlp.exe` | 1 | 23,575,744 |
| **This removal** | **308** | **4,656,185,655 (4.34 GiB)** |
| **Cumulative approved A–D removal** | **65,625** | **6,869,626,016 (6.40 GiB)** |

No targets were skipped or incomplete. Exact enumerated files were removed,
followed only by empty target directories; parent folders were not removed.
The Deno and FFmpeg acquisition ZIPs were **not** authorized for removal and remain
present (123,229,982 bytes together). This is logical removed data, not a claim
about net free space after audit records or filesystem allocation.

The expanded handoffs are now **metadata/instruction remnants**, not live complete
source trees. Their untouched indexes, manifests, controls, overlays, patches,
instructions and evidence remain; the completed source archive and original cache
remain byte-identical. To replay a source-handoff validator, integration or packing
command, first rehydrate an appropriate fresh workspace from the retained archive
and per-file member map. The older broader librsvg input must come from the
original cache, not the deliberately scoped final archive; the earlier HTML is
retained at `packaging/vendor/redistribution/ffmpeg/NOTICES.html`. Never regenerate
historical manifests against these pruned trees or overwrite preserved findings.

Historical `--profile full-bundle --build` now requires restoring the exact
`packaging/vendor/yt-dlp.exe` (SHA-256
`f5389d3698ecde4ef06f4e6b1ce0294fe9ac1396228c8990b8d3416d6d177a7d`).
An identical copy remains in each protected working installation, so restoration
can be offline. Both pinned acquisition ZIPs are still available. The removed
`vendor/runtime` is reproducible old staging, not an app-only build input. Frozen
Rust checks additionally retain the A/C restoration requirements above. Current
app-only builds need none of these removed inputs. No build/gate/review flag was
changed, and no tool restoration, download, test or rebuild was performed.

Old cleanup/preservation snapshots are point-in-time evidence; replaying an older
snapshot against the current layout would report intentionally removed paths.
Keep them unchanged and consult the newest cleanup record. The bounded removal
command, preflight SHA inventory, retained-copy validation, full non-target
protection snapshot and final verification are in
`packaging/vendor/cleanup-b-d-20261127/`. Only this document and PACKAGING.md are
authorized documentation changes in that comparison. All working builds/tools,
other candidates, environments, wheels, notices/fonts, source archives, Git,
settings/acceptance, cookies and media remain protected.

Final verification passed with 24,873 protected project files before and after,
zero unexpected changes/additions/losses, all seven targets absent and every
parent present. Real settings/acceptance retain their hashes. Only the two
authorized documentation files changed. The retained acquisition ZIPs, source
archives, original HTML and both working installations are included in that
hash comparison. `git diff --check` passed; no targets were skipped.

The initial verifier read the UTF-8 snapshot with PowerShell's legacy default
encoding and falsely flagged three non-ASCII media names. Its reader was corrected
to explicit UTF-8; an independent filename/hash comparison and the complete rerun
both confirmed the same files unchanged. The initial diagnostic is retained as
`verification-initial-encoding-failure.json`; the successful final result is
`verification.json`. No on-disk media rename or restoration was performed.

## Private friend-test ZIP — separate from public release

The user authorized one private Windows 11 app-only test ZIP for a friend. This
does not approve public release, change inventory/release requirements, or mark
independent Windows/private-Inter testing passed. The user's populated working
installation is not a packaging input. Use a new production workspace and a new
private-test output directory, preserving all previous candidates:

```powershell
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\private-friend-test-20261127
.\.venv-build\Scripts\python.exe -B scripts\create_private_test_windows.py --workspace packaging\vendor\private-friend-test-20261127 --output dist\private-tests\20261127 --test-id 20261127
```

The private wrapper validates the production inventory, complete program folder,
embedded resources and matching build receipt, then copies only reviewed files
plus `packaging/TEST-INSTRUCTIONS.txt`. The artifact is explicitly named
`AudioScribe-windows-x64-private-test-20261127.zip`, with one top-level AudioScribe
folder. Required runtime files, both Inter faces, MIT LICENSE, the adopted
agreement, unchanged original notices and current guides remain included.
External tools/DLLs, research/build files, source archives, test profiles, personal
settings/cookies/acceptance/media, 43 pinned UCRT names and both EPS resources
remain excluded. The current strict production validator/public gate are not
relaxed; this wrapper does not invoke public-release assembly or alter approvals.

The output also retains its private-test record, SHA256SUMS and file manifest
outside the ZIP. ZIP members/CRCs and a separate fresh extraction are checked
against every validated file's SHA-256. Any local temporary preferences or consent
used for startup checks stay outside the program/ZIP. A local launch is not an
independent Windows/font test. The friend must install nothing for the first
test, report security warnings without bypassing them, inspect the agreement and
licence reader/main/Settings/menus, check missing-tool guidance and acceptance
persistence, and report existing Python/development-tool/Inter installation
status (including “not sure”). No media download is expected. Send only the ZIP;
nothing is uploaded or sent by this workflow. The friend's test remains pending.

Private test 20261127 was built through the production app-only path and packaged
successfully. Artifact:
`dist/private-tests/20261127/AudioScribe-windows-x64-private-test-20261127.zip`;
**12,719,145 bytes**, SHA-256
`6c63f9775c861a9e6b506b349e58e2d531d005a638a63d8de509f962e3bd3247`.
It has 1,028 files (28,425,141 unpacked bytes) under one AudioScribe folder.
The source candidate is `packaging/vendor/private-friend-test-20261127/`.
Exact member allowlists, all notices/LICENSE/font hashes, executable/PYZ/base
library inventories, ZIP CRCs and every freshly extracted file hash passed.
No external tools, supporting FFmpeg DLLs, source archives, research, profiles,
settings, cookies, preaccepted consent, media, UCRT/API-set exclusions or EPS
logos are included. Python's own DLLs and the required VC runtimes remain.

**Checks:** 46 packaging checks (including six new private-assembly tests) and
nine existing preflight tests passed; zero failures/errors/skips. No full-suite
rerun was needed for the separate packaging wrapper/instructions; application,
UI, production spec and public gate behavior are unchanged. The public gate's
four outstanding requirements remain pending. `git diff --check` passed.

The verified fresh extraction launched with isolated temporary preferences and
System32-only PATH from an unrelated working directory. A fresh profile showed
the agreement title; a separately seeded temporary consent fixture showed the
main title. No actual consent click, Settings interaction, visual approval or
media download is claimed. Both processes were closed after observation. Python
and Tcl/Tk loaded from the extracted _internal folder, UCRT from System32.
Actual preflight code from the built PYZ reported all four tools missing with
zero external processes, separately from the friend's pending Download-button
check. Temporary profiles are outside the program/ZIP; the ZIP digest stayed
unchanged. This development laptop already has Python and Inter, so independent
Windows/private-font verification is still **PENDING**. Do not uninstall fonts
or mark that requirement passed from these checks.

Local evidence/preservation snapshots are under
`packaging/vendor/private-test-evidence-20261127/`; the private output's
PRIVATE-TEST-RECORD.json records integrity, local startup and pending friend/public
checks. Send only the named ZIP if the user chooses; no upload/send/publication
was performed. Existing builds and real preferences/acceptance are preserved.

## Independent private-ZIP test — user report recorded 2026-12-01

This follow-up supersedes the earlier **friend test pending** statements only
for the checks reported below. It does not replace the original build-time or
local-startup evidence, alter the ZIP, or approve public release.

The user identified `AudioScribe-windows-x64-private-test-20261127.zip` as the
tested artifact. Its existing `dist/private-tests/20261127/PRIVATE-TEST-RECORD.json`
and SHA256SUMS identify **12,719,145 bytes**, SHA-256
`6c63f9775c861a9e6b506b349e58e2d531d005a638a63d8de509f962e3bd3247`.
Those are the local artifact records, not a separately supplied tester hash.
Original ZIP/build records are preserved unchanged as point-in-time evidence.
The test execution date was not supplied; 2026-12-01 is the recording date.

Evidence source: the user's report from a **separate Windows 11 laptop**.
Python was reported never installed. Inter was reported absent from
**Windows Settings > Fonts**. This is not a claim of a pristine Windows
installation or of the absence of other development tools.

| Check | Recorded status | Evidence limit |
| --- | --- | --- |
| GUI launch on the separate laptop without a Python installation | Passed — user-reported | No screenshots, startup diagnostics or installed-software inventory supplied |
| Agreement appeared and was accepted | Passed — user-reported | No independent UI capture or acceptance-record inspection |
| Main window looked normal with Inter absent from Windows Fonts | Passed — user-reported appearance | Exact resolved font family/weights and private registration were not measured; a fallback is not ruled out |
| Reopening skipped the agreement | Passed — user-reported | Demonstrates reported persistence; no diagnostic record supplied |
| Missing-tool guidance before adding tools | Passed — user-reported | Do not infer a captured exact message, process trace or PATH contents |
| Single audio download after adding tools | Passed — user-reported | Cookie mode and URL not supplied |
| Single video download after adding tools | Passed — user-reported | Cookie mode and URL not supplied |
| Audio playlist download after adding tools | Passed — user-reported | Cookie mode, URL and playlist counts not supplied |
| Video playlist download after adding tools | Passed — user-reported | Cookie mode, URL and playlist counts not supplied |
| Downloaded outputs played correctly | Passed — user-reported | Playback report, not measured codec/quality/duration diagnostics |
| Exact Inter Regular/Bold resolution and private font loading | Not measured — deferred non-blocking follow-up by user decision | Satisfactory independent appearance is accepted; actual rendered families/private loading remain unknown; revisit after other work |

The user reported copying four executables and seven FFmpeg DLLs before the
successful download checks. No exact tool builds, cookie configuration, URLs,
playlist counts, PATH contents or absence of other development tools are inferred.
No screenshots or diagnostic logs were supplied. Independent checks of the
licence selector/full-document reader, Settings behavior, right-click menus,
progress/counts, partial failures and busy-state restoration were not reported;
earlier developer/source/local checks retain their own recorded scope.

A **repeated Windows security warning** was reported. Its type is unidentified.
The user chose not to investigate it now. Do not label it SmartScreen, antivirus,
a signature/reputation issue or an application error without evidence; do not
infer how it was dismissed or treat it as either cleared or a newly diagnosed
release blocker. Warning investigation is deferred by user choice.

### Remaining concrete work

Required by the retained project release checklist:

1. Finish only the specific frozen-package gaps detailed below: saved/session
   folder behavior across restart, A-to-B program-folder handover, actual Unicode/
   space-path media handling, and displayed progress/partial-failure/busy-state
   transitions. Unrelated-working-directory/System32-only-PATH startup already
   has local package evidence; do not repeat it alone. Existing
   local/source results are retained; record their coverage separately rather
   than treating them as new independent results. The four download operations
   and output playback above are now recorded as independent user-reported passes.
2. Resolve the outstanding Android-client decision using the existing comparison
   evidence. Successful downloads do not settle that separate design decision.
3. Complete final distribution/inventory/README/LICENSE/asset verification and
   explicit public-release review after the remaining checks. MIT selection,
   app-only implementation and the recorded notice work are already complete;
   do not reopen external-tool redistribution investigations. No public asset
   has been assembled or approved by this documentation update.

Measured private Inter loading is deferred, not passed, and not a release blocker
under the user's decision. Revisit it only after the remaining work, without
changing the evidence limitation or requiring font removal/diagnostics now.

Optional/deferred improvements: obtain screenshots/diagnostic logs to strengthen
the audit trail, and identify the repeated Windows warning if the user later
chooses. Missing screenshots alone do not turn the reported passes into failures;
they do limit independent corroboration. Do not investigate the warning now.

No application code, release requirements/review flags, original notices,
agreement, private ZIP, build output or private-profile files were changed.
No tests, builds, downloads, cleanup, commits or pushes were performed.

## Targeted final-package review — 2026-12-01

This is inspection of existing tests, recorded results and user reports, not a
new test run. Keep the successful independent startup/four-operation/playback
checks, existing ZIP integrity/inclusion checks and prior SL09 manual passes.
Do not repeat all operations, Cancel/Escape/cookie-control matrices or font checks.

| Area | Existing coverage | Specific gap, not a claim of failure |
| --- | --- | --- |
| Remembered versus session-only download folder | `tests/test_settings_dialog.py` real-widget checked/unchecked Apply, Browse/Cancel and a separate-process restart; `test_settings_integration.py` persistence/failure/override coverage; user accepted SL09 source-GUI restart behavior | No recorded download-folder restart check through this frozen private ZIP/candidate. Friend report covers agreement persistence, not saved download settings |
| Program-folder replacement | Settings/acceptance live outside the program; user manually verified the copied application at `C:\Users\lasha\Projects\test_env\AudioScribe`: saved settings restored and external settings/files preserved | Passed at user-reported manual handover scope; do not rerun. No cross-version upgrade or new file-hash measurements are inferred |
| Spaces/non-ASCII paths | `tests/test_tools.py` uses `AudioScribe 音楽 folder` and an accented source interpreter path; all-stage forwarding/preflight tests use inert/mocked executables; source settings tests cover Unicode values | Passed at user-report scope on 2026-12-01: actual download with spaces/non-ASCII program and output paths. The executable was the older protected build; exact output path was not supplied. See artifact comparison below |
| Working directory and PATH | Existing resolver tests forbid packaged PATH fallback; `private-test-evidence-20261127/local-startup.json` records actual extracted agreement/main startup from an unrelated directory with System32-only PATH; Python/Tcl/Tk loaded from the extraction | Startup isolation is complete at local recorded scope: do not repeat it alone. Combine any further actual-tool relocation check with the Unicode/media check, since friend PATH details were not supplied |
| Progress, partial failures and controls | `tests/test_gui_progress.py` covers live progress, failed-item processed counts, mixed final result and control restoration; real Settings/selector busy tests; user accepted SL09 source-GUI playlist counts, mixed success/failure and disabled/restored Settings | Current frozen artifact's displayed playlist counts, mixed-result text and busy-state transitions were not reported by the friend. Successful playlists alone do not establish those details |

No additional automated test or source-GUI rerun is needed just to rediscover
these covered behaviors. Remaining manual coverage can be bounded:

The copied-folder handover is now manually passed as recorded below; do not
repeat that check. The earlier Settings-only proposal below remains historical,
not an instruction to rerun already accepted source/Settings coverage. The next
step is the single-audio Unicode/space-path proposal at the end of this document.

With authorization for a later combined progress/failure check, one short known playlist plus
   one invalid URL from the relocated copy can cover Unicode media output,
   playlist totals/processed counts, partial failure and disabled/restored Settings
   in one run. Record the expected item count first. Do not repeat all four already
   successful operations or infer unreported counts/settings. No live run is
   authorized or performed by this documentation increment.

### Earlier Settings-only proposal — historical, not run by the assistant

From the project root, launch the frozen production candidate whose files formed
the tested ZIP (same EXE/runtime/assets, previously hash-verified), using the
existing isolated launcher:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\packaging\launch_agreement_candidate.ps1 -CandidateName private-friend-test-20261127 -ReviewProfile settings-final-20261201
```

Use a new ReviewProfile suffix if this profile has already been used, substituting
that suffix in the example output paths too. Its saved
data stays under `packaging/vendor/private-friend-test-20261127/profiles/`, not
the real LOCALAPPDATA. No tool copying, installation, font diagnostics or Download
click is needed. The launcher already supplies an unrelated working directory
and System32-only PATH; those completed startup checks are not a new test target.

1. Accept the conditions if you choose to. In Settings, explicitly select None
   for cookies, without testing cookie authentication. Type this test output path:
   `C:\Users\lasha\Projects\audioscribe\packaging\vendor\private-friend-test-20261127\profiles\settings-final-20261201\remembered café 音楽`.
   Check **Remember as default**, Apply, then reopen Settings: expect that path
   and a checked checkbox. Type the path rather than Browse; it need not exist
   because this check performs no download.
2. Change only the last folder name to `session only café 音楽`, uncheck the
   checkbox and Apply. Reopen Settings: expect the session path and an unchecked
   checkbox. Do not repeat the already verified Cancel/Escape/control matrix.
3. Fully close AudioScribe. Rerun the same launcher command/profile. Open Settings:
   expect the remembered path (not the session path), with the checkbox checked.
   Close normally. Report the two folder values, checkbox states and any notice.

Pass means frozen Settings persistence/session separation is confirmed. It does
**not** prove actual Unicode media writes, Unicode executable relocation or
program-folder replacement; those are the subsequent bounded checks above.
This proposal has not been executed and is not recorded as passed.

The legacy composite inventory key `clean_windows_runtime_and_fonts` remains
unchanged in this documentation-only increment. Its final review must apply the
user's accepted startup/appearance evidence and non-blocking font deferral;
do not make the deferred measurement a prerequisite or mark it measured/passed.
Other public requirements (remaining functional coverage, Android-client decision
and distribution review) are unchanged. No gate was automatically cleared here.

## Copied-folder handover — user manual pass recorded 2026-12-01

The user manually verified the copied application at
`C:\Users\lasha\Projects\test_env\AudioScribe` and reported that saved settings
were restored and external settings/files were preserved. Record **program-folder
handover: passed, user-reported manual check**. This also supplies positive frozen
application evidence for restoring existing preferences after relocation.
It is not a new checked/unchecked session-folder regression run, a measured
cross-version upgrade, or a separately rehashed transfer. No such details were
supplied or inferred. Do not rerun handover or investigate fonts. All earlier
passed checks and the non-blocking font deferral retain their scope.

## Smallest next check — actual media/tool use with spaces and non-ASCII paths

**Proposal only. No folder is created/copied/renamed, setting changed, tool run or
media downloaded by this documentation increment.** Existing Unicode tests use
inert/mocked tools; existing live startup isolation does not prove Unicode media
output. One short single-audio download is sufficient for the next path check;
do not repeat all four independently successful operations or add a playlist/
partial-failure matrix to it.

1. Close AudioScribe. Preserve the verified `test_env\AudioScribe` folder.
   Make a **second** complete program copy under a new parent so its executable
   will be:
   `C:\Users\lasha\Projects\test_env\Path test café 音楽\AudioScribe\AudioScribe.exe`.
   Retain `_internal`, licences, fonts/resources, guides and the already-working
   tools set. Confirm its `tools` folder has the four EXEs and seven matching
   FFmpeg DLLs from the same existing build. Do not download/change tool versions
   or move/edit external settings/cookie/media files into the program copy.
2. Launch **that executable** directly. In Settings choose a fresh empty output
   folder outside both program copies:
   `C:\Users\lasha\Projects\test_env\Downloads test café 音楽`.
   Uncheck **Remember as default** before Apply so this choice is session-only.
   Keep the cookie mode/source that already worked for the chosen URL; record
   the mode but do not change authentication settings or reveal cookie contents.
3. Use one short public video URL that already downloaded successfully. Select
   **Audio**, leave **Allow playlists** off, and click Download once. No new URL,
   browser or client experiment is needed.
4. Expect **1 success, 0 failures**, a newly created MP3 in the chosen Unicode/
   space-containing output folder, and successful playback. Confirm the file is
   in that folder, not the previously saved default or program directory. Report
   the result summary and playback; if it fails, stop and retain the displayed
   error rather than changing tools/settings to troubleshoot in this check.

This covers actual tool startup, audio processing/verification and media writing
where both the program/tools path and output path include spaces and non-ASCII
characters. Preflight starts all four tools; success is not proof that the URL
needed Deno's YouTube JS/EJS processing. It does not newly establish other media
formats, authentication modes, playlist counts or mixed failures. Packaged
progress/partial-failure/busy-state coverage remains a separate later spot check.
Font measurement remains deferred and non-blocking, with no new diagnostics.


## Path-check pass and right-click build comparison ? 2026-12-01

The user reports a successful actual download with the application at
`C:\Users\lasha\Projects\test_env\პროგრამის ტესტი\AudioScribe`.
Spaces/non-ASCII program and output path handling is manually passed at that
reported scope. The exact output path, URL and result details were not supplied;
none are inferred. This supersedes the earlier next-check proposal. No rerun or
font investigation was performed.

The user also reports no right-click menus in the three folders below and a
working menu on the friend's computer, believed to use the private ZIP. The
following comparison reads existing files and archived Python code only; it does
not launch the applications or execute their archived modules.

| Artifact | EXE bytes | EXE SHA-256 |
| --- | ---: | --- |
| `dist/AudioScribe/AudioScribe.exe` | 2,411,900 | `da69ae69a3fb0d2612fad084362956dc3771774a6e51be65b853c98765fda4cf` |
| `C:\Users\lasha\Projects\test_env\AudioScribe\AudioScribe.exe` | 2,411,900 | same as protected dist above |
| Georgian-path copy reported above | 2,411,900 | same as protected dist above |
| `AudioScribe/AudioScribe.exe` inside the private ZIP | 2,432,227 | `d17977c8e175af756fcb831994ef5d5210e4bfd3e6bfbe7483ff3150b5543887` |

The ZIP itself still hashes to
`6c63f9775c861a9e6b506b349e58e2d531d005a638a63d8de509f962e3bd3247`,
matching PRIVATE-TEST-RECORD.json. Its executable matches program-files.json and
the retained verification/extracted executable byte for byte. Historical
BUILD-INTER.md records the protected dist build; APP-ONLY-BUILD.md's later
text-menu section records the separate implementation/candidate. The private
record identifies `packaging/vendor/private-friend-test-20261127` as its fresh
production build workspace. Historical build-time pending flags are not rewritten.

**Confirmed binary difference:** all three older executables lack the
TextContextMenu class, its GUI references and Button-3 binding in their embedded
`audioscribe.gui_controls` / `audioscribe.gui` modules. They also lack the later
component_terms_ui module. The private ZIP's matching extracted executable
contains the helper, Button-3 binding, main text-box and Settings registrations,
and the agreement/licence-reader registration. This directly explains why the
three older copies cannot provide the subsequently implemented menus; a
machine-specific mouse/clipboard failure is not needed to explain this finding.

**Current source:** gui_controls.py binds Button-3 with add=True semantics and
retains the helper on the widget; editable fields offer Cut/Copy/Paste/Select all,
read-only fields Copy/Select all. gui.py attaches it through _text_box (URLs and
Results), plus both Settings path entries. component_terms_ui.py attaches it to
the agreement/licence text areas. Availability follows selection, clipboard and
editable state. The browser/licence selectors are deliberately not overridden.
The implementation and registrations are present; no missing source feature was
found. Actual right-click interaction was not rerun in this investigation.

**Limits and next action:** the friend's exact running executable was not hashed,
so its identity remains the user's recollection, consistent with the ZIP evidence.
The copied-folder/path passes remain valid for the older artifact actually tested;
they are not silently attributed to the private ZIP. For menu review, use a fresh
complete extraction of the existing private ZIP in a separate folder, rather than
rebuilding or replacing only AudioScribe.exe. No extraction/copy, code change or
build was performed in this increment. Remaining packaged progress/partial/busy
checks and final release review remain separate; font measurement stays deferred.


## Fresh private-ZIP menu pass and setup README formatting ? 2026-12-02

The user reports that a freshly extracted private ZIP worked in their manual
check, including the right-click Copy/Paste menu. Record this as a user-reported
pass for the fresh extraction and menu; no unspecified operation, field,
read-only menu, clipboard edge case, or other release check is inferred passed.
The existing private ZIP record identifies the artifact discussed; no new local
launch, extraction or hash verification was performed for this report.

The packaged setup README is tools/README.txt (the main README is README.md).
Its repository source now uses plain-text headings, blank lines, numbered setup
and update steps, consistent bullets and separate paths/links. Instructions,
versions, links and limitations are preserved. No commands were added because
this setup requires manual extraction and copying. The existing production
app-only staging copies that source directly and validates byte identity against
it; scripts and build behavior need no change. Original third-party notice
READMEs are unchanged. Existing ZIPs and builds retain their original bytes; the
formatting will enter future builds only. No rebuild or font investigation.


## Approved user documents and package placement ? 2026-12-02

README.md now contains exactly the supplied plain-text main user guide. Before
replacement, its entire mixed-purpose content was preserved byte for byte as
packaging/DEVELOPER-README-before-user-guide-20261202.md (SHA-256
5b62cf5493fbf9c7622a9ad8d0551b510ea165f48d426f830311b710211c52ca).
That snapshot retains CLI commands, build references, historical verification and
source/developer information. Its historical statements and relative links retain
their original context; current packaging policy is documented here.

The production app-only DOCUMENTS mapping stages root README.md as README.txt,
TOOL-SETUP.md separately, and the approved short tools/README.txt pointer. The
folder gate requires those names and byte-identical current source content. The
older separate-candidate helper also stages the guide as README.txt. Historical
full-bundle workflows and prior output records are unchanged. Public gates and
original notices are unchanged. No build, ZIP replacement or font investigation.

Two points were flagged without altering approved wording: the supplied label
the supplied filename label differs from the explicitly requested and referenced
TOOL-SETUP.md (the singular filename is retained); the tool-update step says to
close AudioScribe and then wait for active downloads, whereas waiting first
would avoid interruption. The supplied step is retained pending owner review.
Long lines, headings, links and wording in both approved documents are preserved.
No claim is made that historical download links were revalidated online.


Validation for approved document placement: 13 production app-only packaging
checks, 6 private-test packaging checks and 3 candidate-policy checks passed
(22 total, no failures/errors/skips). These use small inert fixtures; no real
candidate or release ZIP was assembled. Current inventory review/hash validation
passed within the production checks. Staging verifies README.txt against the
approved root README.md bytes and rejects stale README.md in app-only output.
The archived developer README hash was checked against its preservation record.
No full application test rerun was needed for guide/placement-only changes.


## Accepted documentation and non-font final review - 2026-12-03

The documentation is accepted. TOOL-SETUP.md now uses the approved correction:
"Wait for any active downloads to finish, then close AudioScribe." This resolves
the previously flagged step-order question without other user-text changes.
The canonical filename is TOOL-SETUP.md; no alternate setup filename is used.

See the current review at the top of APP-ONLY-COMPLETION.md for the finite
private-sharing/public-release distinction and artifact-specific remaining gaps.
In particular the older protected-build handover and Unicode/media passes are
not attributed to the newer private ZIP. The private ZIP's successful four
operations and later fresh-extraction menu pass remain valid at reported scope.
The next proposed check is no-download remembered/session-folder persistence on
the private-ZIP candidate, using isolated preferences, not another old-build run.
No tests, launches, rebuilds, ZIP replacement or font investigation were performed.
Public-release flags and all unrelated work are unchanged.


## Private-ZIP persistence pass and exact handover proposal - 2026-12-03

User-reported manual pass: folder persistence on the private-ZIP candidate,
including the requested remembered/session-only behavior across restart. Do not
repeat it. No exact profile, chosen path or additional result was supplied, so
none is assumed. The earlier isolated launcher/profile names are suggestions,
not proof of the user's actual environment.

The old handover record is a whole-folder copy check, not a measured cross-version
upgrade. Its older executable identity is already established. Preserve that
pass; use the following proposal solely to fill the newer private-ZIP candidate
gap. Nothing below was executed in this increment.

1. Start from the complete freshly extracted private-ZIP application that passed
   the user's latest checks (EXE d17977c8..., not protected dist/AudioScribe).
   Note the remembered folder from the completed persistence check, the actual
   settings-file location and one existing external file's path/content. Use an
   external file already available, not a cookie file to open or print. If no
   external media/file is available, report that limit rather than claim its
   preservation. Do not change settings or redo checked/unchecked Apply.
2. Close AudioScribe fully. In Explorer copy the entire candidate AudioScribe
   folder to a NEW location, for example:
   C:\Users\lasha\Projects\test_env\private-zip-handover-20261203\AudioScribe
   If this destination exists, choose another unused name; do not overwrite it.
   Keep the source, ZIP and all existing copies. Copy all supporting runtime,
   resources/notices and tools-folder contents already present; do not copy
   external preferences, acceptance, cookies or media into the program folder.
   No tool installation or download is needed.
3. Launch the copied AudioScribe.exe as the same Windows user with the SAME
   LOCALAPPDATA/APPDATA profile used in the successful persistence check.
   For a normal Explorer-launched check, double-click the copied EXE. If the
   completed check used the proposed isolated profile settings-final-20261203,
   launch the copy with the PowerShell example below instead. If another profile
   was used, substitute that actual existing profile; do not create a fresh one.
   The existing launcher cannot target an arbitrary copy, so rerunning it alone
   would launch the original candidate and would not test handover.
4. Open Settings in the copied application. Expect the same remembered default
   folder with Remember as default checked. Inspect without editing or Apply;
   close Settings with Cancel. No session-only folder should replace the saved
   default. This is restoration after handover, not another persistence matrix.
5. Close the copied app. Confirm the settings file remains in the same external
   profile location and the external file noted in step 1 remains present and
   unchanged. Neither should have moved into the copied program folder. Keep
   both program copies. Report the source/destination, restored folder and file
   preservation, or the exact notice/failure. Do not infer a media operation,
   Unicode tool handling, progress, partial failure or cross-version upgrade.

Conditional launch example: open a NEW PowerShell window; use only if the prior
passed check used this existing isolated profile. These environment values apply
to this shell and its child only. Run from the repository root, then close the
shell when the review is finished. No permanent environment setting is changed.

```powershell
$handoverProfile = 'C:\Users\lasha\Projects\audioscribe\packaging\vendor\private-friend-test-20261127\profiles\settings-final-20261203'
$env:LOCALAPPDATA = Join-Path $handoverProfile 'local'
$env:APPDATA = Join-Path $handoverProfile 'roaming'
$env:PATH = Join-Path $env:SystemRoot 'System32'
Start-Process -FilePath 'C:\Users\lasha\Projects\test_env\private-zip-handover-20261203\AudioScribe\AudioScribe.exe' -WorkingDirectory 'C:\Windows' -WindowStyle Normal -Wait
```

Expected: copied application restores the existing remembered default, while the
same external settings and selected external file stay intact. If a previously
accepted agreement reappears, check/report whether the same profile was used;
do not assume it is a settings failure or automatically accept to mask it.
This proposal neither edits nor deletes a real preference or media file. Any
subsequent manual execution belongs to the user; no copy or launch occurred now.


## Private-ZIP handover pass and smallest Unicode-path check - 2026-12-03

The user reports the private-ZIP candidate handover passed: saved settings were
restored, external files preserved and both program copies intact. No rerun or
independent measurement was performed. Do not infer cross-version upgrade or
other unstated checks. The old-build and new-candidate passes remain distinct.

The earlier spaces/non-ASCII procedure is sound, but its recorded live pass used
the older protected executable. Adapt only that procedure to the private-ZIP
candidate; do not repeat all four operations or completed Settings/handover work.
The following is a manual proposal, not an executed copy, launch or download.

1. Close AudioScribe. Preserve both successful handover copies and the ZIP.
   In Explorer copy the COMPLETE newer private-ZIP handover folder from:
   C:\Users\lasha\Projects\test_env\private-zip-handover-20261203\AudioScribe
   to a NEW, unused location:
   C:\Users\lasha\Projects\test_env\private ZIP path café 音楽\AudioScribe
   If that destination already exists, stop and choose a new suffix, updating
   the launch path below too; never overwrite another candidate. Retain all
   supporting files. This is a working copy, not a replacement ZIP/build.
2. In that copy's tools folder, keep the already-working four EXEs and seven
   matching FFmpeg DLLs. If absent, copy only that existing working tool set
   (and its accompanying notices) from the previously successful setup; do not
   download/update tools or copy an older AudioScribe.exe over the newer one.
   Do not add tools to the pristine production/private-ZIP source candidate.
3. Run the exact launch block below. It retains the SAME existing isolated
   settings-final-20261203 profile, System32-only PATH and unrelated working
   directory used by the reviewed launcher. Its child launches the new Unicode
   copy; the finally block restores the parent shell's environment. Close all
   other app instances first. Do not use the unmodified launcher, which targets
   the original candidate rather than this copied executable.
4. In Settings, set Download folder to a fresh empty external output folder:
   C:\Users\lasha\Projects\test_env\private ZIP downloads café 音楽
   Create that folder in Explorer if needed. Leave Remember as default UNCHECKED
   and Apply, so the remembered default stays unchanged. Keep the cookie choice
   that already worked for the selected URL; do not introduce an authentication
   experiment, reveal cookie contents or put cookie files in the program copy.
5. Enter ONE short public video URL that previously downloaded successfully.
   Choose Audio, leave Allow playlists OFF, and click Download ONCE.
6. Expect 1 success, 0 failures; a newly created MP3 at the exact external output
   path above; and successful playback. Confirm it is not in the remembered
   default or program directory. Report the two paths, result counts and playback.
   If it fails, stop and retain the displayed error; do not change tools or repeat
   downloads to troubleshoot within this bounded check.

```powershell
$candidateRoot = 'C:\Users\lasha\Projects\audioscribe\packaging\vendor\private-friend-test-20261127'
$profileRoot = Join-Path $candidateRoot 'profiles\settings-final-20261203'
$pathCheckExe = 'C:\Users\lasha\Projects\test_env\private ZIP path café 音楽\AudioScribe\AudioScribe.exe'
$savedLocal = $env:LOCALAPPDATA
$savedRoaming = $env:APPDATA
$savedPath = $env:PATH
try {
    $env:LOCALAPPDATA = Join-Path $profileRoot 'local'
    $env:APPDATA = Join-Path $profileRoot 'roaming'
    $env:PATH = Join-Path $env:SystemRoot 'System32'
    Start-Process -FilePath $pathCheckExe -WorkingDirectory (Join-Path $candidateRoot 'unrelated-cwd') -WindowStyle Normal
}
finally {
    $env:LOCALAPPDATA = $savedLocal
    $env:APPDATA = $savedRoaming
    $env:PATH = $savedPath
}
```

This targets real tool startup, media/audio processing and verification, and media
writing with spaces/non-ASCII paths. All four tools receive version preflight;
success does not establish that the video required Deno EJS processing, or verify
every media format, cookie mode, playlist count or mixed failure. No restart or
handover rerun is necessary. Progress/partial-failure/busy-state checks and final
release decisions remain separate. No copy, profile change, download or other
manual step above was performed by the assistant in this documentation increment.


## Private-ZIP path pass and evidence carry-forward - 2026-12-03

User-reported manual pass: spaces/non-ASCII program/output path tool/media handling
on the private-ZIP candidate. Do not infer the exact URL, cookie mode or other
unspecified result, and do not rerun this passed check.

The current review at the top of APP-ONLY-COMPLETION.md supersedes prior blanket
per-build retest proposals. Relevant progress/result/count handlers are unchanged;
preflight's new worker/failure paths have recorded passing coverage, and the
private executable's relevant archived code matches current source. Carry the
SL09 progress/partial/busy results forward without relabelling them as new private
manual observations. The recorded full suite passed 208; latest guide-placement
packaging checks passed 22. Neither was rerun for this review.

Only an explicit Android-client decision, evidence-backed public-checklist review
and final fresh artifact inclusion/inventory/integrity approval remain necessary
under unchanged behavior. Approved guides have not yet been included in a new
artifact. Final archive/document validation addresses changed guide placement;
it does not justify another live four-operation matrix. Future behavior/tool/
runtime changes require specific risk-based checks. No application changes,
release flags, original notices, ZIPs or builds were modified; no font work.


## Final release candidate - 2026-12-03

The fresh production workspace is packaging/vendor/release-candidate-20261203-rc1.
The existing production validator and ZIP assembler created only a separate
owner-review candidate, not an approved/public release:

dist/release-candidates/20261203-rc1/AudioScribe-windows-x64-app-only-20261203-rc1.zip

12,710,856 bytes; SHA-256
84c4723bdb60f70e658d5df31606c27a32cfd4d2d909f59707fd61cbf5ee3a2a.

APP-ONLY-COMPLETION.md's current section records the complete checks, source
command, preservation and carry-forward evidence. The 1,027-file payload has the
approved README.txt placement, TOOL-SETUP.md, tools/README.txt and LICENSE.
Current tool configuration/Android override is explicitly retained by the user;
that decision is complete. Required notices/resources and runtime hashes pass,
exclusions are intact, CRC/member/extracted hashes pass and no personal data or
preaccepted consent is included. Original working builds and the private ZIP
remain unchanged. The source GUI/application code is unchanged.

All relevant executable Python code/constants match the previously tested private
ZIP. Bootloader-prefix differences are only PE timestamps/checksum; native/support
resources are otherwise unchanged. The 22 focused packaging checks passed;
functional/manual passes carry forward without a new live matrix. No font work.

Reviewed public entries now cover the accepted runtime scope, functional evidence
and retained client decision, in addition to MIT. distribution_review remains
false pending owner final release review; public_gate still rejects publication
assembly. The candidate ZIP was explicitly authorized for preparation and uses
existing common assembly/verification utilities without relaxing the gate.
No publication, commit, push or previous-build/ZIP replacement took place.

Evidence and the reproducible candidate assembly command:

```powershell
.\.venv-build\Scripts\python.exe -B packaging\vendor\release-candidate-evidence-20261203\verify_release_candidate.py
```

The verification script refuses to overwrite the existing candidate output; it
records the actual completed preparation. It is not a second release system.
Keep RELEASE-CANDIDATE.json, program-files.json and SHA256SUMS.txt alongside the
candidate for review. Owner approval is the only remaining release blocker.


## Windows checkout and reviewed-artifact binding fixes - 2026-12-03

Original resources/notices and hash-pinned packaging JSON are now -text in Git
attributes, preserving their actual existing newline bytes. They are not
normalized to force an expected checksum. LICENSE retains its LF policy; application-licence.json now preserves its held
CRLF bytes rather than its former conflicting LF attribute. The full checkout
check exposed that conflict; its recorded digest was not changed. No original document or existing hash was
changed to make validation pass.

The production public release path now calls verify_reviewed_candidate after
structural validation and before creating output. It requires the pinned
packaging/reviewed-candidate-20261203-rc1.json, original verified-files.json bytes
and exact program-file hashes, including AudioScribe.exe and base_library.zip.
The new manifest is an unchanged copy of the held rc1 manifest/receipt, SHA-256
d372c65384f062337c93bd0c300efab7cb5f25046a9581105aecf6de7ecd8054.
Public distribution approval must separately specify candidate_manifest_sha256
matching that pin; a new build/receipt cannot refresh review automatically.
No approval is granted by adding the technical binding; distribution_review is
still false. Historical full-bundle gates are unchanged.

Use profile.verify_reviewed_candidate(workspace, record) for non-publishing
verification. The actual held rc1 passes this stronger check. Existing public
assembly commands will reject stale bytes, even if archive member names remain
the same. A future different candidate requires an explicit reviewed manifest
and approval update; do not generate those as a side effect of building.

Verification records/scripts: packaging/vendor/review-fixes-20261203/.
The disposable snapshot repository/index and checkout include tracked working
changes and non-ignored pending files under core.autocrlf=true. No commit is
created, and the real index is not staged/rewritten. Checkout tests include
metadata/resources plus the existing rc1 receipt binding; no GUI or downloader
is run. rc1 and the private ZIP remain byte-identical and require no replacement.


Fix verification completed: 29 affected checks passed (19 production packaging,
1 Git checkout regression, 6 private-test packaging, 3 candidate policy), with
zero failures/errors/skips. git diff --check passed. No functional/manual checks
or media downloads were repeated.

The full private Git tree checkout passed with core.autocrlf=true: 219 files,
including 152 pending untracked files, 44 pre-existing hash-pinned inputs byte-
identical, inventory/resource checks passing, all 1,027 held rc1 program files
matching the reviewed manifest. The real index and all original snapshot input
files remained unchanged; no commits or refs were created. The first snapshot,
which exposed the conflicting application-licence.json LF policy, is retained.
The successful checkout is packaging/vendor/review-fixes-20261203/checkout-verified.
Evidence is in checkout-verification.json and fix-verification.json alongside it.

Existing artifacts retain their hashes: rc1 ZIP
84c4723bdb60f70e658d5df31606c27a32cfd4d2d909f59707fd61cbf5ee3a2a;
private ZIP 6c63f9775c861a9e6b506b349e58e2d531d005a638a63d8de509f962e3bd3247.
Neither fix requires a replacement rc1: application/packaged resources were not
changed. The only modified hashes/records are the explicit new binding and the
repository files implementing these fixes, not any pre-existing pinned source
or artifact. No original agreement/notice bytes or approval flags were changed.
Owner final release approval remains pending.

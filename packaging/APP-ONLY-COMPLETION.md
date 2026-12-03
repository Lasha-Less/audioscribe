# App-only completion checklist

## Owner-approved rc1 - 2026-12-03

The project owner explicitly approved the existing exact artifact:

AudioScribe-windows-x64-app-only-20261203-rc1.zip
SHA-256: 84c4723bdb60f70e658d5df31606c27a32cfd4d2d909f59707fd61cbf5ee3a2a

Approval is pinned to packaging/reviewed-candidate-20261203-rc1.json, SHA-256:
d372c65384f062337c93bd0c300efab7cb5f25046a9581105aecf6de7ecd8054.
The original build receipt and held rc1 manifest are unchanged. Formal approval
is recorded separately in packaging/release-approval-20261203-rc1.json; the
app-only inventory's distribution_review now points to that record and requires
this exact candidate_manifest_sha256. All app-only public requirements are
reviewed; there is no remaining evidence gate blocker for this approved candidate.
No gate logic or previous evidence hashes were relaxed/refreshed to record it.

This supersedes earlier pending-owner-approval statements. Historical technical
build/verification records retain their original status at creation; do not
rewrite them. The scoped inventory test expectation now reflects the actual
approved state. Rejection tests for stale/missing approval remain unchanged.

No application change, rebuild, ZIP replacement, functional/manual retest or new
manual pass is associated with recording approval. Font measurement remains
unmeasured, deferred and non-blocking. The guidelines-review follow-ups are in
BACKLOG.md and do not reopen release requirements.

Git integration and publication have NOT occurred. User instructions expressly
withhold commit, push and publication permission at this step. Approval concerns
this exact reviewed artifact, not permission to rebuild another executable or
publish a differently generated ZIP under the same name.

Proposed Git step (requires a separate user instruction): make one coherent local
commit of the remaining reviewed app-only runtime, packaging, notices, technical
records, approval, backlog and documentation after inspecting explicitly staged
paths. Keep the three existing feature commits; avoid fragile partial-file splits
between overlapping code/records. Exclude all vendor inputs/builds, ZIPs, working
test copies, environments, personal settings, consent/cookies and media.

Then follow the existing workflow: fetch origin; confirm branch/tree and review
origin/master; push the reviewed feature normally; switch to master, pull
--ff-only, merge feature/package-windows --ff-only and push master normally.
Stop on command failure/divergence; no force push, branch deletion or publication
is part of this proposal. Reuse completed verification unless the actual staged
changes or integration state reveal a specific new risk.


## Release-review fixes - 2026-12-03

The two code-review findings are addressed without changing application/runtime
code or rc1 ZIP contents:

- Git attributes mark original resources/notices and packaging JSON metadata
  byte-preserving (-text). This intentionally retains each held file's existing
  LF or CRLF bytes rather than normalizing originals and refreshing hashes.
  LICENSE retains LF. The previously declared LF rule for application-licence.json
  conflicted with its already-pinned CRLF bytes; it is now -text too. Its digest
  is unchanged. This mismatch was detected by the first full snapshot checkout.
- Public assembly now requires the immutable reviewed-candidate manifest, the
  matching original build receipt and every program file's reviewed bytes.
  Distribution approval must identify that manifest's SHA-256. A changed EXE,
  Python library, receipt or manifest fails; changing a receipt cannot refresh
  approval. All checks occur before creating public output.

The new packaging/reviewed-candidate-20261203-rc1.json is an EXACT BYTE COPY of
rc1's existing program-files.json and verified-files.json, both already identical.
Its SHA-256 is d372c65384f062337c93bd0c300efab7cb5f25046a9581105aecf6de7ecd8054.
This adds the missing binding; no prior input/resource/artifact digest is replaced
or regenerated. The app-only inventory adds this manifest reference only; final
distribution approval remains false and no candidate approval was granted.

The current rc1 program/receipt passes the stronger binding. The fixes concern
repository checkout and maintainer assembly only: neither is shipped as runtime
application code, so rc1 does not require rebuilding or replacement. The original
rc1 build-time inventory hash describes that historical inventory; the present
inventory now also contains the added manifest binding. Do not rewrite the old
build record to disguise that metadata change. Existing functional/manual
results carry forward without a new matrix or font work.

Verification/evidence is retained in packaging/vendor/review-fixes-20261203/.
The focused regression cases cover unchanged bytes, changed EXE/base-library
bytes with unchanged member names, changed/missing reviewed manifest, refreshed
receipt, wrong candidate approval and rejection before public assembly. Git
checkout regression covers both LF/CRLF original resources and metadata.
Final affected-check and full pending-snapshot checkout results are recorded in
that directory and summarized in APP-ONLY-BUILD.md. Owner release review is
still pending; this increment does not approve or publish rc1.


## Final app-only release candidate prepared - 2026-12-03

The user explicitly retained the current yt-dlp configuration, including the
Android-client override. That decision is complete; no further release decision
or behavior change is required. Earlier outstanding/proposed-removal wording is
historical. All functional evidence is carried forward at its original scope;
no new manual pass is claimed and no live download tests were repeated.

Fresh production build command:

```powershell
.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\release-candidate-20261203-rc1
```

Candidate ZIP (one top-level AudioScribe folder):

  dist/release-candidates/20261203-rc1/AudioScribe-windows-x64-app-only-20261203-rc1.zip

Size: 12,710,856 bytes. SHA-256:
84c4723bdb60f70e658d5df31606c27a32cfd4d2d909f59707fd61cbf5ee3a2a

There are 1,027 files, totaling 28,404,716 extracted bytes. The approved main
README is staged as README.txt, with separate TOOL-SETUP.md and short
tools/README.txt; all three match source bytes. MIT LICENSE, adopted agreement,
original notices, runtime/supporting files and deliberate font resources pass
the inventory/resource checks. External tools/DLLs, source archives, research,
test instructions/profiles, preferences/cookies/consent/media, the 43 UCRT/API-set
files and two EPS resources are excluded. Both visible and relevant embedded
members are validated by the production gate. No preaccepted record is shipped.

Fresh folder and extracted-folder inventories, required hashes, ZIP CRC/safe
members, every extracted-file hash and asset-size checks passed. All 167 embedded
Python modules match the private ZIP's executable code/constants. Nine other
embedded members and 155 base-library members are unchanged or semantically
equal. Bootloader-prefix differences are confined to PE file/debug timestamps
and checksum. Other runtime/resources/notices are byte-identical to the private
extraction. No functional/runtime change was found to justify a live retest.

The 22 focused packaging checks passed (no failures/errors/skips), justified by
changed guide placement and approval records. The earlier recorded 208-test
functional suite and relevant manual results are retained; they were not rerun.
4,118 protected files were hash-checked unchanged, including the old private ZIP,
original dist/AudioScribe, user-populated text-menu working copy and private-test
folder records. Real preferences/acceptance hashes remain unchanged.

Completion records: the accepted runtime/appearance scope, functional evidence
and Android decision are now reviewed with pinned evidence in
release-verification-20261203.json. MIT was already complete. The only remaining
public-gate item is distribution_review: OWNER FINAL RELEASE REVIEW/APPROVAL.
Candidate assembly uses the existing production validator and ZIP assembler in a
separate review output; public release assembly remains gated. No gate was
weakened to bypass approval. No publication, commit or push occurred.

Technical verification/evidence:

- dist/release-candidates/20261203-rc1/RELEASE-CANDIDATE.json
- dist/release-candidates/20261203-rc1/program-files.json and SHA256SUMS.txt
- packaging/vendor/release-candidate-evidence-20261203/verification.json
- packaging/vendor/release-candidate-evidence-20261203/runtime-comparison.json
- packaging/vendor/release-candidate-20261203-rc1/build.log and build-command.json

No additional technical blocker was found. Font measurement remains deferred,
not passed and non-blocking; no font investigation or diagnostics were performed.
The unidentified security warning remains deferred by user choice. Existing ZIPs
and accepted builds were preserved. The candidate is ready for owner release
review, not already approved/published. This section supersedes earlier pending
functional-matrix/client-decision statements, retaining their historical evidence.


## Evidence carry-forward and shortest release route - 2026-12-03

The user reports the path test manually passed on the private-ZIP candidate.
Record actual tool/media handling with spaces/non-ASCII program and output paths
as passed at that scope. No exact URL, cookie mode, diagnostic measurement or
other unstated result is inferred. Do not rerun it.

This review supersedes earlier proposals that required a repeated manual check
solely because the program was built again. An unreported per-build manual
observation is not automatically an uncovered requirement when unchanged behavior
already has relevant evidence. Retain the origin and limits of each result;
carry-forward is not a new manual pass.

### Evidence and actual changes

- Source SL09 manual passes cover playlist progress/counts, mixed valid/invalid
  partial success and Settings disabled/restored, alongside all four operations.
  The private ZIP independently passed all four operations and output playback;
  later user reports add menus, folder persistence, handover and Unicode paths.
- Git diff/AST inspection against reviewed HEAD shows start_download,
  queue_progress, display_progress, display_result, append_result, show_results
  and open_settings unchanged. Core ingest/jobs/config are not in the pending
  application diff. The GUI worker/queue differences add preflight before ingest
  and the tool_setup failure branch; the successful-result and progress paths
  retain their previous behavior. Text menus attach bindings, not replacements
  for the job/results pipeline.
- The recorded text-menu full-suite.log establishes 208 passing tests, not a
  new run. It includes progress, failed-item processed counts, mixed final
  results/control restoration, progress forwarding, failed-preflight prevention
  and successful preflight preserving ingest arguments/result contracts.
- Read-only PyInstaller archive inspection compared the private ZIP's retained,
  previously hash-matched extracted executable to current source. Executable
  code/constants match for gui, gui_controls, core.tools, core.ingest,
  core.jobs and core.config, excluding filename/line-table metadata. No archived
  application module was executed. This supports applying those existing tests
  and earlier unchanged-path manual results; no runtime test was performed.
- Changes after the private ZIP are approved guide text, its correction,
  documentation and guide placement: production app-only output now uses
  README.txt, mapped from root README.md; TOOL-SETUP.md stays separate; the
  tools README is the short pointer. The latest 22 packaging fixture checks
  passed and cover guide staging/byte identity and exclusion policies. These
  changes do not alter media, progress, partial results or Settings semantics.

### Necessary remaining work

1. Record an explicit retain/remove decision for the existing no-cookie Android
   client override. Use the held comparison results before requesting another
   experiment. Both client selections produced successful verified audio/video
   outputs; forced Android emitted warnings. One default-audio repeat returned
   HTTP 403, followed by a successful default confirmation. This bounded evidence
   does not establish a universal winner. Retaining current behavior avoids a
   code change; removing it is a separate approved behavior change, not implicitly
   authorized by the path-test pass.
2. Reconcile existing results with the scoped public-release checklist, retaining
   report limitations and the non-blocking font deferral. In particular, carry
   progress/partial/busy coverage forward as justified above. No new live matrix
   is necessary for unchanged behavior. Machine-readable flags still remain
   unreviewed; they need evidence-backed final approval, not automatic clearing.
3. Prepare one final fresh production app-only folder/asset with the approved
   README.txt, TOOL-SETUP.md, tools/README.txt and LICENSE. The accepted private
   ZIP predates these guides and must not be overwritten. Verify final component
   inventory/hashes, actual document bytes/names, folder and embedded exclusions,
   no private data/preaccepted consent/tools, ZIP integrity/extracted hashes and
   final artifact identity. Do not include private TEST-INSTRUCTIONS.txt in the
   public asset. These are final-artifact checks justified by changed document
   placement and the possibility of assembly contamination, not media retests.
4. Obtain explicit public-release approval and any later requested Git/release
   operations. No public asset was built, replaced, published or approved here.
   Existing private sharing remains distinct and does not require public flags
   to be misrepresented as complete. Own-code MIT and shipped notice decisions
   are complete; do not reopen external-tool redistribution investigations.

### Justification for any future checks

| Proposed check | Specific justification / scope |
| --- | --- |
| Final staging/packaging checks, including README.txt byte equality and stale README.md rejection | Guide filename mapping and approved contents changed after the tested ZIP; validate the real final output as well as existing fixture coverage |
| Final inventory, embedded contents, private/tool exclusions, ZIP/extracted hashes | Final artifact does not exist yet; assembly must preserve runtime/notices and avoid contamination. This does not question existing functional passes |
| If Android override is removed: command-forwarding regression checks and focused cookie-free audio/video comparison | Actual changed yt-dlp arguments for both media types; shared _build_download_command applies to each expanded item. A full four-operation/cookie matrix needs additional distinct risk, not merely a new executable |
| Repeat progress/counts, partial failures, busy controls, persistence, handover, Unicode, or the four-operation matrix | Not required now: unchanged relevant handlers, recorded passing automated coverage and successful source/private checks. Revisit only if later code/tool/runtime changes affect them or a concrete failure is reported |
| Full-suite rerun | Not justified solely by the present documentation/placement change; relevant packaging checks already passed. Reassess after any actual application/dependency change or unresolved regression |

Optional: one final GUI launch to check final-folder assembly if desired, new
screenshots/logs, code signing/security-warning investigation if later requested,
and the already deferred non-blocking font measurement. No new compatibility
claim for untested tools, OS versions or cookie modes. Font work and warning
investigation were not performed or newly made release blockers.

Smallest next step: review the existing Android comparison and explicitly choose
to retain the current override for this release or authorize its removal. No
new download experiment is needed to present that decision. Then finish the
single final artifact/document/inventory approval pass. None of those operations
are authorized or performed by this inspection task.


## Current non-font completion review - 2026-12-03

This dated review supersedes older blanket pending/completed statements only at
its stated artifact scope. The user accepted the approved documentation. The
TOOL-SETUP.md update step now reads: "Wait for any active downloads to finish,
then close AudioScribe." The singular filename remains canonical everywhere.

Complete at the recorded scope:

- Production app-only profile, external-tool preflight/setup guidance, explicit
  external-tool/UCRT/EPS exclusions, required VC runtime retention, adopted
  agreement, original offline notices, own-code MIT and guide-staging checks.
  All six shipped-component inventory roles are reviewed; no external-tool
  redistribution work is required for files not shipped by this profile.
- Private ZIP integrity, exact file/extracted hashes, MIT/runtime/resource/notice
  inclusion, exclusions and absence of personal data/preaccepted consent were
  checked when the 20261127 artifact was created.
- That private ZIP has the recorded independent startup, agreement acceptance
  and persistence, missing-tool guidance, four operations and output-playback
  passes. The later fresh extraction has a user-reported working Copy/Paste menu.
  No further widget/clipboard or Settings checks are inferred from that report.
- Approved main/user-tool guides are implemented in source and placement tests;
  the 22 focused packaging checks passed in the previous increment. They have not
  been put into a new executable/folder/ZIP; the existing ZIP remains unchanged.

Artifact-specific remaining checks (not failures):

| Area | Older/source evidence already accepted | Private-ZIP candidate gap |
| --- | --- | --- |
| Existing settings and folder handover | Older EXE da69ae69... at test_env/AudioScribe restored settings and preserved external settings/files | Passed: user reports private-ZIP candidate settings restored, external files preserved and both program copies intact. Separate from the older-build pass |
| Spaces/non-ASCII actual tool/media paths | Older EXE da69ae69... downloaded successfully under the Georgian-path program folder and a user-reported Unicode/space output path | Passed: user reports the private-ZIP candidate path test complete on 2026-12-03. No unspecified URL, cookie mode or measurements inferred |
| Remembered/session-only folder restart | SL09 source manual and automated persistence checks passed | Passed: user reported the private-ZIP candidate folder-persistence check complete on 2026-12-03. No particular profile/path or other checks are inferred |
| Progress, counts, partial failure, busy state | SL09 source manual and automated checks passed | Carry forward SL09 manual and recorded 208-test coverage: handlers unchanged; preflight success/failure boundary covered. No new private-ZIP manual count/mixed/busy claim; no mandatory repeat absent a concrete change/risk |

Do not repeat the four-operation matrix, old-build tests, menu acceptance or
independent startup merely to reproduce existing passes. Later combine a current
candidate Unicode-path tool/media check (handover is now passed); a known short
playlist plus one invalid URL can also cover processed totals, partial failure
and Settings disabled/restored. Record expected playlist count first. This is a
proposal, not authorization or evidence of a live check.

Private sharing versus public release:

- The existing clearly labelled private-test ZIP may remain the reference for
  further private testing; its setup/README copies are the older ones. No new
  ZIP is required for the next candidate-settings check. If another private ZIP
  is requested with the newly approved documents, use a fresh production build
  and the private-test workflow, validate it, and give it a distinct identifier.
  Do not overwrite or repackage the user-populated test copy.
- Public release remains blocked on the targeted current-artifact functional
  checks above, an explicit Android-client retain/remove decision using the held
  comparison records (no new experiment merely to restart that review), and
  final distribution review. Any behavior change requires its own agreed scope
  and checks. A successful download does not decide the client policy.
- The final public candidate must include approved README.txt, TOOL-SETUP.md,
  tools/README.txt, LICENSE and required original notices; verify actual folder,
  embedded resources, inventory hashes, exclusions and eventual ZIP integrity.
  Assign/record the final artifact identity and obtain public-release approval.
- Four machine-readable public requirements remain false/unreviewed:
  clean_windows_runtime_and_fonts, release_functional_checks,
  android_client_decision, distribution_review. Record/reconcile evidence at
  final review rather than silently clearing flags. The legacy composite runtime
  key must respect the accepted independent startup/appearance evidence and
  existing non-blocking font deferral; no font investigation is requested.
  Own-code MIT is already complete. Historical full-bundle gates stay intact.

Completed Settings procedure (historical instructions; user reports passed 2026-12-03; do not repeat):

Use the already-built private-ZIP source candidate with a new isolated profile:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\packaging\launch_agreement_candidate.ps1 -CandidateName private-friend-test-20261127 -ReviewProfile settings-final-20261203
```

This candidate was recorded as matching the private ZIP's executable/runtime;
this command does not rebuild or replace it. The launcher creates profile data
only under its vendor workspace, leaving real preferences/acceptance unchanged.
If that profile was already used, choose a fresh suffix. The following test
paths are examples to type; they need not be created for this no-download check.

1. Review/agree if prompted. In Settings enter C:\AudioScribe check\remembered,
   check Remember as default and Apply. Reopen: expect that path, checked.
2. Enter C:\AudioScribe check\session, uncheck Remember as default and Apply.
   Reopen: expect the session path, unchecked. Leave cookie choices unchanged.
3. Close fully. Relaunch the same command/profile. Expect the remembered path,
   checked. Report the two values/states and any notice; no Download click.

The user-reported pass closes only the frozen Settings persistence gap. It does not claim handover,
Unicode media, progress or partial-failure checks passed. Do not copy tools into
this pristine candidate for this test. Later live checks need a separate working
copy. The unidentified Windows security warning remains deferred by user choice;
screenshots/logs and signing/reputation improvements are not newly imposed release
requirements. No legal research, fonts, tests, builds or ZIP changes this review.


## Latest independent check status — recorded 2026-12-01

The private ZIP `AudioScribe-windows-x64-private-test-20261127.zip` has a completed
user-reported test on a separate Windows 11 laptop: Python never installed;
Inter absent from Windows Settings > Fonts. Startup, agreement acceptance,
normal-looking main window, agreement skipped after reopening, missing-tool
guidance before tools were added, all four download operations after adding four
executables/seven FFmpeg DLLs, and output playback are **passed at user-report
scope**. These passes supersede earlier blanket friend-test-pending statements.

See APP-ONLY-BUILD.md's independent-test section for the recorded artifact hash,
per-check statuses and concrete remaining work. Exact Inter family/weight/private
loading was **not measured**; no screenshots or diagnostic logs were supplied.
Do not infer cookie mode, URLs, playlist counts, PATH or absence of other
development tools. The laptop is not described as pristine. A repeated Windows
security warning is unidentified and investigation is deferred at the user's
request. No warning diagnosis or resolution is claimed.

| Current requirement | Status after this report |
| --- | --- |
| Own-code MIT decision/inclusion checks | Complete, unchanged |
| Independent launch/acceptance/persistence/missing-tool checks | Passed — user-reported, within the limits above |
| Independent single audio/video and audio/video playlist downloads; output playback | Passed — user-reported |
| Independent runtime/appearance and deferred font measurement | User-reported startup/appearance accepted for release; exact private Inter measurement deferred, non-blocking, not passed |
| Copied program-folder handover and existing settings restoration | Passed — user manually verified `C:\Users\lasha\Projects\test_env\AudioScribe`; saved settings restored and external settings/files preserved. Do not rerun |
| Spaces/non-ASCII program and output paths | Passed — user-reported actual download from `C:\Users\lasha\Projects\test_env\პროგრამის ტესტი\AudioScribe`; exact output path not supplied. Tested executable is the older protected build, not the private ZIP build; see APP-ONLY-BUILD.md |
| Remaining final-package progress/failure checks | Packaged progress/partial-result/busy-state spot check remains later. Existing source/Settings passes are retained |
| Fresh private-ZIP extraction and right-click Copy/Paste menu | Passed ? user reported 2026-12-02; no unspecified checks inferred |
| Android-client decision | Complete: user explicitly retains the current configuration/override for this release |
| Final distribution/public-release review | Pending |

User decision (2026-12-01): satisfactory appearance on the independent laptop
without Inter in Windows Fonts is accepted. Exact private-loading measurement is
deferred follow-up after the other work, not a release blocker or a passed
measurement. Do not investigate fonts or add diagnostics now. The legacy combined
inventory key must be reviewed using this accepted scope rather than requiring
the deferred measurement. See APP-ONLY-BUILD.md for the evidence/gap matrix and
the completed user-reported Unicode/space-path check and artifact comparison. The manual folder-handover
pass above supersedes the earlier outstanding handover item; no rerun is needed.
No source test matrix or
already successful four-operation test needs repeating.

The machine-readable composite public-release flags remain unchanged. This
documentation-only update does not close every requirement or rerun tests/builds.
Historical sections below retain their original dated evidence scope.

**Current licence status:** AudioScribe own code is MIT, with the user-confirmed
declaration `Copyright (c) 2026 Lasha Less`. Root LICENSE is required, copied
unchanged and hash-checked by the app-only profile. Licence selection and its
implementation are complete; this does not mark other release checks complete.
Third-party licences, original notices, Microsoft-component conditions and
acceptance behavior are unchanged. Earlier licence-pending statements below
describe historical stages and are superseded by this decision. Previous builds
are preserved; none was rebuilt or patched to add LICENSE in this increment.

2026-11-26. Scope: files actually present in the successful disposable GUI-only
experiment. **Overall release readiness remains false.** No existing inventory
flag, accepted build, GUI source or production build configuration is changed.
External-tool redistribution work stays closed or paused, with materials preserved.

## This bounded notice review

The coverage map is `app-only-notice-coverage.json`. Original/derived evidence is
under `packaging/vendor/app-only-notice-review-20261126/`. Prepared original
notices and explanatory credits are under `packaging/notices/app-only/`; the
production builder does not consume this folder yet.

| Review | Status | Evidence and conditions |
| --- | --- | --- |
| CPython 3.14.5 core, standard library and included native-library notices | Complete at notice-coverage scope, excluding Microsoft runtime terms | Candidate file/build-table mapping; complete installed licence; versioned Python incorporated-software supplement; original additional stdlib, HACL/KaRaMeL and exact native notices |
| Ordinary Tcl/Tk 8.6.15 scripts/resources | Complete | All 926 candidate Tcl/Tk resource files scanned, including binary resources/encodings; 65 files have notice-related keyword matches; original file-level copyrights remain intact |
| Tango icons in icons.tcl | Complete with stated conditions | Explicit CC BY-SA 3.0 header, supplied project/script attribution, full legal text and retained original bytes; no public-domain assumption |
| Two Tcl EPS logo resources | Closed by exact exclusion in a separate candidate | Both paths excluded before assembly; reference scan and frozen GUI/Tk checks pass. Original materials preserved; see APP-ONLY-RESOURCE-CANDIDATE.md |
| PyInstaller 6.22.3 bootloader/loaders and included runtime hooks | Complete at notice-coverage scope | Executable .text matches pinned wheel runw.exe; five loader members mapped to the bootloader exception; both runtime hooks mapped to Apache; complete COPYING and original headers retained |
| Inter notices | Previously complete; preserved | Original OFL and approved fonts retained; clean-Windows font verification remains separate |

These statuses do not mark legacy full-bundle inventory roles reviewed. The future
app-only gate must distinguish notice coverage from VC terms, resource clearance,
actual notice inclusion and runtime testing. Own-code MIT licence selection is
now complete.

## Positive zlib identification

Two implementations are present; they are not competing guesses about one file:

1. **Python builtin: zlib-ng 2.2.4.** The preserved frozen probe reports builtin
   `zlib` and version strings `1.3.1.zlib-ng`. The identical installed
   `python314.dll` reports `ZLIBNG_VERSION == 2.2.4`. CPython 3.14.5's versioned
   external-input recipe pins 2.2.4, and `zlib-ng.vcxproj` builds a static library
   with `ZLIB_COMPAT`, referenced by `pythoncore.vcxproj`.
2. **Separate Tcl DLL: zlib 1.3.1.** Static decoding of its `zlibVersion` export
   finds `LEA RAX,[RIP+disp32]; RET` returning the literal `1.3.1`. Its version
   metadata identifies classic zlib; Tcl 8.6.15's Windows recipe copies
   `compat/zlib/win64/zlib1.dll`, and its source header identifies 1.3.1. Both
   original zlib-family permission records are retained.

The local DLL's Git blob does **not** equal the prebuilt DLL in the upstream Tcl
repository. That mismatch is recorded, not bypassed or claimed to be explained
by signing. Exact local DLL build/signing history and a byte-identical rebuild
were not established. This limits source provenance; it does not leave the
declared component's original zlib notice uncollected. No replacement DLL or
source archive was downloaded. Zlib product acknowledgement is optional under
its terms; retaining it is our documentation preference.

## Python and native coverage details

The exact installed Python licence already covers its historical PSF/BeOpen/CNRI/
CWI terms, bzip2, libffi, Zstandard, Apache text and Tcl/Tk notices. It was not
assumed to cover everything. The added version-matched Python legal supplement
supplies core Mersenne Twister, SipHash, dtoa, mimalloc, Zstandard-binding and
other original notices. Original local module notices supplement it for tarfile,
logging, platform, tkinter/simpledialog and Secret Labs SRE. The 304 actual
Python-library source paths in the build table were scanned; generated encoding
table entries mentioning a copyright symbol were not treated as licences.

Exact mpdecimal 4.0.0 copyright/permission text is reused from held materials;
the older generic documentation notice is not substituted for it. The frozen
runtime and CPython recipe select 4.0.0. liblzma uses the original 5.2.5 public-
domain/fallback grant; GPL helper scripts from the source package are not shipped.
Compiler-supplied Microsoft runtime code remains part of the separate VC review.

HACL's refresh script is byte-identified against CPython 3.14.5 and pins upstream
revision `8ba599b2f6c9701b3dc961db895b0856a2210f76`. Thirteen held C members match
the exact version's Git blob identities. The Windows project identifies the
compiled hash/HMAC/support members; macOS universal wrappers are not asserted
included. Generated implementations carry the original MIT header, while the
pinned project/support Apache terms and original KaRaMeL header are also supplied.
No separate root NOTICE filename was found in that exact project's root metadata.

OpenSSL's actual DLLs identify 3.0.20. Its exact root metadata lists LICENSE.txt
and no separate root NOTICE. The original Apache text is supplied without
inventing a NOTICE or demanding author credits beyond applicable requirements.
Original DLL copyright metadata is retained. This is notice coverage, not a claim
to have reconstructed OpenSSL's entire producing build.

The attempted mimalloc standalone LICENSE path returned 404. The canonical
CPython 3.14.5 legal supplement contains its original MIT notice, so that failed
path is recorded rather than expanded into an archive hunt or a fictitious blocker.

## Explicit Tcl/Tk exceptions

The ordinary Tcl/Tk permission applies unless a file explicitly supplies other
terms. The scan found these bounded cases:

- `icons.tcl`: its original header names Tango and CC BY-SA 3.0. Preserve the
  full legal text or licence URI, supplied attribution, warranty/licence notices,
  original icon bytes and recipients' licensed rights. Share-alike concerns the
  licensed work/adaptations, not unrelated independent works in a collection.
- `images/logo.eps` and `images/pwrdLogo.eps`: both include Adobe Illustrator
  procset copyright notices, including 1987–1993 and 1987–1994 statements. The
  held general Tk licence and exact-version `images/README` provide positive
  broad/logo-use permission, but do not expressly name the embedded Adobe code.
  The copyright statements alone do not prove prohibition or create a new licence.

**Historical input-build question (preserved):** whether reliance on that supplied broad grant is
sufficient for these embedded procsets. No original notice is being invented or
silently substituted, and no definite violation is asserted. This is the only
remaining interpretation question in this notice-review scope; it is separate
from VC terms. No shipped Tcl script names either EPS file. That bounded reference
check supports a later minimal exclusion proposal, not proof that arbitrary
resources can be deleted without checking a new build.

**A-NOTICE-EPS is now closed for the new disposable candidate by exclusion,**
not by resolving that historical licence interpretation. Both exact paths are
absent; all other Tk resources remain; GUI/Settings, GIF and canvas PostScript
checks pass. See `APP-ONLY-RESOURCE-CANDIDATE.md` and its measured JSON index.
The accepted build and upstream resources remain unchanged. Production policy
integration, VC terms and independent Windows verification remain pending.

## Required conditions versus project preferences

- **Applicable requirements:** retain original permission/copyright/disclaimer
  texts, required Apache notices, and CC attribution/licence/share-alike conditions;
  preserve component rights when writing AudioScribe's own terms. Supply the
  notices with the actual future program. VC conditions remain pending separately.
- **Project controls/preferences:** measured hashes, per-file provenance, broader
  canonical notice collection and optional zlib/liblzma acknowledgements. These
  are useful evidence, not universal requirements to provide private invoices,
  compiler sources, a byte-identical rebuild or a minimal source subset.
- **Unresolved interpretation:** the separate VC downstream arrangement. The EPS
  interpretation need not be settled for the candidate excluding that artwork.
  Further generic file collection is not a decision method.

## Finite remaining app-only plan

1. **A-NOTICE-EPS complete for the separate candidate:** exact build-time
   exclusions and runtime/resource-retention checks pass. Integrate this reviewed
   policy into the future production profile; no existing build is modified.
2. **Adopted notice/acceptance control implemented; manual review pending.**
   The user-adopted wording is canonical and separately labelled as AudioScribe's
   wording, not a legal-sufficiency guarantee. Packaged Windows startup checks
   a separate atomic digest record; original notices stay accessible offline.
   Source GUI/CLI startup is unchanged. See `BUILD-AGREEMENT.md` for 177 passing
   tests, actual isolated EXE checks and the separate review candidate. Preserve
   historical legal interpretation limits; no further compiler/archive research
   or unrelated release-flag clearance follows from this decision.
3. Implement the approved app-only distribution profile: no external tools or
   supporting DLLs in the release; retain reviewed own-runtime notices and the
   Windows-11 system-UCRT policy in a fresh production build/gate. Do not copy
   stale dist contents or mark old external roles complete by omission.
4. Finish external-tool instructions, missing-tool checks and the source-CLI
   dependency correction in their own increment. AudioScribe's own-code MIT
   licence selection is now complete, with third-party terms kept separate.
5. Perform clean-Windows verification, including Inter without installed fonts,
   then the final app/tools/update checks and release-asset inspection. Local
   experiment success is not substituted for independent verification.

No application tests, GUI launch, compilation or rebuild occurred in this notice
increment. Static inventory/hash, notice-copy, source-mapping and preservation
checks are recorded separately. Overall release readiness remains false.

## Subsequent bounded candidate verification

2026-11-26: `APP-ONLY-RESOURCE-CANDIDATE.md` records the separate build,
78 passing focused unit tests, 35 main/23 restart frozen assertions and exact
resource/hash checks. Its new app-only notice copies are intact; no old release
flags advance. Manual visual and clean-Windows/font verification remain pending.
The no-build statement above describes the earlier notice-review increment only.

## Bounded official-guidance review outcome

The existing VC assessment now separately identifies PSF binary permission,
PyInstaller's compiled-bootloader exception, Python's explicit Microsoft-code
conditions and the separate-VC-DLL route. Official version-matched guidance did
not identify the precise Microsoft startup-object grant/pass-through arrangement.
VC-TERMS remains pending at that narrow section 4(a)/(b) interpretation. A custom
agreement or acceptance screen remains unproven, not an implementation task.
Next: prepare one scoped clarification question for user review; do not contact
upstream or propose another packaging experiment without authorization.

## Concrete notice-presentation proposal (inactive)

`drafts/NOTICE-PRESENTATION.proposed.md` and its manifest are ready for review:
reuse Python's unchanged Windows Microsoft notice; keep all original third-party
texts; replace the earlier invented restriction/liability draft with a short
scope statement and explicit acknowledgement. Propose one first-launch accept/
exit choice and local notice access for both online and offline copies. This
pattern has Microsoft UX guidance, but is a project choice, not an established
mandatory UI. No prompt or acceptance state is implemented.

VC-TERMS remains pending only at the specific content/grant and recipient-
agreement adequacy question already recorded; notice existence is not proof of
completion. Approval of exact text/presentation and later verified package
inclusion/implementation remain required. No further compiler inspection or
archive collection is triggered. AudioScribe's own code is now MIT; see the root LICENSE.

## Latest adopted implementation (supersedes inactive-proposal action items)

The user's supplied agreement is adopted as a project decision and implemented,
with 177 passing automated tests and a separate actual-entry app-only candidate.
See `BUILD-AGREEMENT.md`. Prior draft-only/clarification next steps are historical;
do not reopen them. Manual visual acceptance, app-only release integration,
independent Windows/Inter verification and the other release requirements remain.
No legal certainty or overall readiness is claimed. AudioScribe own-code MIT
selection is now complete; other inventory review flags remain unchanged.

## Agreement wording/viewer follow-up (2026-11-27)

The user passed the first candidate's window behavior, scrolling and buttons.
Agreed explanation/button/introduction wording and readable component/document
selection are implemented in a new preserved-sibling candidate. Full-document
selection is tested for all 32 local readable resources; 179 full-suite tests
pass. The adopted text and US $5 clause/digest are unchanged, with no consent
migration. See the latest section of `BUILD-AGREEMENT.md` for the exact isolated
review command. Only the wording/viewer follow-up remains pending here; unrelated
release and clean-Windows/Inter requirements remain unchanged.

## Latest accepted UI and external-tool setup/preflight

The user manually accepted the agreement-refinement candidate: wording,
appearance, window behavior, scrolling, buttons, licence selector and full-
document reading passed. That UI and agreement/acceptance behavior are preserved.
This is not independent clean-Windows/font verification.

External-tool setup guidance and packaged preflight are now implemented in
source. The existing resolver stays executable-relative and never uses PATH in
packaged mode. The GUI's worker probes all four tools before ingest can create
jobs, with a three-second timeout per child and safe aggregate Results/themed
notice guidance. Source CLI/GUI lookup, optional helpers, commands and result
contracts remain unchanged. A failed preflight restores controls without calling
ingest. No raw tool output or exception detail is displayed in setup diagnostics.

TOOL-SETUP.md and tools/README.txt give existing verified publisher/provider
links, matching shared-FFmpeg DLL instructions, manual replacement steps and the
exact previously tested versions, distinguished from unverified combinations.
Only these documents are staged by the future local candidate builder; no tools,
preferences, cookies or media are copied. Source tool files are excluded from
Git except the deliberate README. Guidance is local; acquisition needs Internet.

188 tests pass, including nine focused preflight/guidance-staging regressions.
No rebuild, tool execution, media downloads or release ZIP occurred. Production
app-only gate/inventory/asset integration remains a separate next increment;
existing legacy gates and all completed historical collection work are preserved.
Next: integrate the reviewed app-only release profile and guides in a separately
authorized increment, then build/test a fresh candidate with user-supplied tools.
MIT licence selection is complete; independent Windows verification remains pending.

## Production app-only integration (latest)

The user accepted the agreement-refinement wording, appearance, window behavior,
scrolling, buttons, licence selector and full-document reading. Preserve this UI.
The explicit production profile and scoped inventory now use the existing spec
and tested UCRT/EPS policy, with fresh notices/guides and no external tools.
See APP-ONLY-BUILD.md for commands, output checks and isolated manual review.
MIT licence selection is complete. Public release approvals remain pending for
clean-Windows/private-Inter testing and release-specific functional checks.
Historical full-bundle research and inventories are preserved and not reopened.

## Setup wording follow-up

The user passed the production app-only candidate's missing-tool interaction
check. Results and both supplied setup guides now use the user-approved manual
extraction/copy explanation. All four EXEs are required; FFmpeg and FFprobe come
together with all sibling DLLs from the documented shared archive. The folder
path remains executable-relative. See APP-ONLY-BUILD.md for the separate wording
candidate and isolated review command. Release approvals remain pending.


## Approved user-guide placement ? 2026-12-02

Approved main-user wording is held in root README.md and staged verbatim as
README.txt by the production app-only profile. The approved TOOL-SETUP.md stays
separate; tools/README.txt is the approved short pointer. The previous mixed
README is preserved unchanged in
packaging/DEVELOPER-README-before-user-guide-20261202.md. See APP-ONLY-BUILD.md
for placement checks and the flagged filename/update-step wording points.
No accepted build or ZIP was changed; future build inclusion is implemented,
not verified by a new build. All other release requirements remain pending.


## Private-ZIP folder persistence passed; handover proposal - 2026-12-03

The user reports the folder-persistence check passed on the private-ZIP
candidate. Record remembered/session-only folder persistence across restart as
manually passed at that stated scope. The actual profile, chosen paths and any
additional checks were not supplied; do not infer them. Do not rerun this test.

The existing handover check restored saved settings after copying the entire
program folder and preserved external settings/files, but binary inspection
identified its executable as the older da69ae69... build. The candidate handover
must use the newer private-ZIP d17977c8... build. It remains proposed, not passed.
See APP-ONLY-BUILD.md's exact procedure below. No settings matrix, media download,
new tool acquisition, old-build rerun or font work is required for handover.


## Private-ZIP handover manually passed - 2026-12-03

The user reports the private-ZIP folder-handover check passed: settings restored,
external files preserved, and both program copies intact. Record this as a
user-reported manual pass on the newer candidate. No independent hashes,
cross-version replacement or unspecified operation is inferred. Do not rerun it.
The existing older-build pass remains separately scoped.

The next proposed check is one short single-audio download with the private-ZIP
candidate's program/tools and output locations both containing spaces/non-ASCII
characters. See APP-ONLY-BUILD.md for exact paths, the same isolated-profile
launch and pass criteria. No four-operation matrix, persistence/handover rerun,
new tool acquisition or font check is required. The path check remains pending.

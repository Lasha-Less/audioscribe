# Redistribution review — 2026-11-20

This review concerns the **existing** yt-dlp 2026.10.26, FFmpeg/FFprobe
n8.1.3-35-gf1acb0a266 (2026-11-12 LGPL shared x64 build), and Deno 2.9.8
Windows x64 binaries. No dependency version, application, or build behavior was
changed. This is an evidence inventory, not legal certification or release approval.

`redistribution-materials.json` records original download URLs, measured SHA-256
hashes, extraction provenance, and the local inventory snapshot. Materials are in
the Git-ignored `packaging/vendor/redistribution/` tree. Downloaded archives stay
unchanged; partial notices explicitly say they are incomplete. Publisher-checksum
verification is recorded separately from a locally measured hash. Public source
URLs are retained; temporary signed download redirects are not recorded in the
tracked catalogue.

## Evidence tied to the actual binaries

- The three cached release artifacts are checked against their pinned hashes and
  official release metadata. The shipped yt-dlp/Deno executables and all nine
  FFmpeg executables/DLLs are compared with the original artifacts.
- The actual yt-dlp executable reports Python **3.14.10**, OpenSSL **3.5.9**, and
  EJS **0.8.0**. Its Python is separate from AudioScribe's Python 3.14.5.
  Its build uses the upstream PyInstaller **6.22.0** distribution, separate from
  AudioScribe's build-only PyInstaller 6.22.3.
- yt-dlp's embedded `THIRD_PARTY_LICENSES.txt` was extracted directly. Its bytes
  differ from the previously collected repository text because of line endings;
  the text matches when whitespace is normalized. This was not a substantive
  missing-content finding by itself.
- The `libcurl-impersonate` DLL embedded inside yt-dlp matches the official
  **2.3.1 Windows x64** distribution byte-for-byte: SHA-256
  `ae864b926b0a86bfa3b18a664407a1abb71c31a30c317d938f8c88537d044e45`.
  That distribution supplies ten licence files, including c-ares, which is not
  named in yt-dlp's aggregate notice. These were retained separately and added
  to the incomplete combined notice inventory.
- FFmpeg reports `--enable-version3`, shared FFmpeg libraries, and statically
  linked third-party dependencies. It does not enable GPL/nonfree mode.
  A shared FFmpeg build does **not** mean its internal dependencies are all DLLs.
- Deno reports V8 **15.0.245.2-rusty** and TypeScript **6.0.3**. Its source lock
  selects rusty_v8 **150.4.0**, whose V8 submodule is
  `ac1e23989121713ca642f6650b34deff7b686896`. The V8 version header agrees.

No media download, browser profile, saved preference, or cookie file was needed
for this review. Version/help output and archive inspection are not behavioral
or independent clean-Windows verification.

## yt-dlp: collected and still required

The focused 2026-11-25 review in [YT-DLP-COMPLETION.md](YT-DLP-COMPLETION.md)
and `yt-dlp-materials.json` supersedes the broad unresolved list below with
seven finite tasks (Y1–Y7). It closes exact source availability for the thirteen
Python sdists, cffi's vendored Windows ffi, PyCryptodome, the nine curl native
inputs, and CPython's Expat, plus EJS notice availability. Missing preferred
source is now identified specifically for Meriyah 6.1.4, Astring 1.9.0 and the
Windows-selected mpdecimal 4.0.0 input. Native build/permission mapping, final
notice consolidation and source delivery remain unfinished. Both yt-dlp
third-party/source inventory roles remain unreviewed. No FFmpeg or Deno records,
source archives, binaries, release flags or packaging behavior changed.

The subsequent authorized Y1 acquisition closes Meriyah 6.1.4 and Astring 1.9.0
preferred-source acquisition: exact npm packages match the held EJS SHA-512
integrity records, and their published gitHead revisions supply upstream source
and build configuration. Astring's published ESM module is also byte-identical
to upstream editable source. Original permission documents are preserved.
Meriyah has no committed historical build-tool lock; that reproducibility
limitation is explicit in the checklist. Y2–Y7 remain open; no overall yt-dlp
role or unrelated redistribution flag was advanced.

Y2 is also complete: the exact CPython-selected mpdecimal 4.0.0 source ZIP
matches its official tag/commit tree, and its 141 upstream files match the
publisher-checksum-verified release unchanged. CPython adds only README.md.
Original source/documentation permissions and Windows build mapping are held;
the stale non-compiling vccompat.h project header listing is documented without
inventing a header or patch. Static shipped-module version evidence corroborates
4.0.0. See the Y2 follow-up in the checklist and `mpdecimal_source_followup` in
`yt-dlp-materials.json`. Y3–Y7 and both incomplete yt-dlp roles remain open.

The bounded Y3 review is recorded in [YT-DLP-NATIVE-BUILD.md](YT-DLP-NATIVE-BUILD.md)
and `yt-dlp-native-materials.json`. Eighteen native roles are mapped to exact held
archives/hashes, changes and build recipes; all five curl patches pass read-only
applicability checks. Y3 remains open only for the exact OpenSSL 3.5.9 Windows
prebuild preparation/naming recipe: the held helper does not establish the
current licence/output layout. Both actual embedded OpenSSL DLLs match official
prebuilt commit ddb46a415b4995440723183e644f8d2c346567a2; its tag contains no
preparation recipe. Only bounded official metadata was obtained, with no binary
or source archive download, compilation, source replacement or flag advancement.

The 2026-11-26 bounded [OpenSSL historical review](YT-DLP-OPENSSL-RECIPE.md)
corrects the earlier naming concern: the actual historical x64 project selects
`VC-WIN64A-masm no-asm no-uplink`, whose held target explains Python's DLL names.
Three exact historical files match the held helpers after BOM/line-ending
normalization. No producing same-commit checks/statuses/runs/PRs were found, and
the `LICENSE` versus `LICENSE.txt` copy mismatch remains. A documented minimal
reconstruction is proposed for review, not implemented or accepted. The producer's
actual invocation/overrides are unproven; Y3 and release flags remain open.
`yt-dlp-openssl-recipe.json` records origins, hashes and the bounded negative search.

The subsequent reconstruction increment closes Y3's bounded source/build-instruction
mapping. `packaging/openssl-reconstruction/` preserves the historical project,
one-item licence-copy derivative/diff, upstream licence, source pins, instructions
and offline generator. `yt-dlp-openssl-reconstruction.json` records static checks
of original pins, XML/byte minimality, naming/header/staging rules, patch
applicability and generator failures. No compilation or original-producer
recovery is claimed; those are distinct from this local mapping assessment.
Y1/Y2 limitations remain intact. Y4–Y7 and all release inventory review flags
remain separate; neither source-delivery assembly nor overall completeness is claimed.

The bounded Y4 review is in [YT-DLP-MICROSOFT-RUNTIMES.md](YT-DLP-MICROSOFT-RUNTIMES.md)
and `yt-dlp-microsoft-runtimes.json`. All 45 frozen Microsoft file identities
are verified, but permission is not inferred from hashes/signatures/public
availability. Primary VS/SDK grants, use-only runtime terms and redist lists are
held. The SDK list matches 39/43 non-VC filenames; four forwarders need matching
coverage evidence. Exact runtime acquisition/grant chains and the downstream
terms arrangement remain unestablished (Y4-V/Y4-U/Y4-T). Y4 remains incomplete;
no SDK/compiler/installer was downloaded and no inventory flag changed.

The follow-up [single provenance pass](YT-DLP-MICROSOFT-PROVENANCE.md) located
the release-associated Windows x64 job; its earlier text-log API request returned
403, with an exact browser page/manual filename recorded. Exact SDK 10.0.26100.1742 nuspec
records and their linked original RTF terms are held, not SDK payloads. Local
REDIST lists supplement the web list; the four-file eligibility check is still
unresolved. Actual third-party grant/recipient clauses are analysed without
assuming a personal VS licence or mandatory UI agreement dialog. Y4 stays open
at a finite evidence-or-distribution-alternative decision point. The user
has since supplied the [unchanged raw job log](YT-DLP-MICROSOFT-BUILD-LOG.md):
job/source/artifact and apparent completeness match; the exact Python package is
identified, but no per-Microsoft-DLL paths are logged. Static inspection of that
selected package and its original notices is the next bounded check. No
permission or reviewed-role flag advances merely from acquisition evidence.

[Versioned upstream licensing guidance](https://github.com/yt-dlp/yt-dlp/blob/2026.10.26/README.md#licensing)
distinguishes Unlicense source from the GPLv3+ standalone Windows executable.
The staging licence now contains both the source Unlicense and full GPLv3 text.
The aggregate embedded notice and exact curl distribution's notices are collected.

Collected source/build inputs include:

- The existing official yt-dlp release source tarball, plus the full versioned
  repository snapshot containing the omitted bundle requirements/workflows.
- All thirteen source distributions corresponding to the applicable locked
  Python dependencies: brotli, certifi, cffi, charset-normalizer, curl_cffi,
  idna, mutagen, pycparser, pycryptodomex, requests, urllib3, websockets,
  and yt-dlp-ejs. Their hashes match the exact versions' published PyPI hashes.
- Python 3.14.10 source, and the upstream yt-dlp PyInstaller 6.22.0 source
  distribution. The latter matches its release-asset SHA-256.
- curl-impersonate 2.3.1 source/build recipes and its exact binary/notice bundle.
  Additional native source downloads follow the versions/revisions selected by
  those recipes and Python's versioned Windows external-dependency script;
  their individual provenance and hash-check status are in the catalogue.

**Still incomplete:** a reconciled Windows component inventory covering native
libraries, Python extension modules and their required notices, plus a reviewed
corresponding-source set with the scripts/patches needed for the exact combined
executable. The collected native inputs are recipe-matched candidates; they are
not an assertion that all compiled inputs or local modifications are established.
In particular, reconcile the Python externals, curl native dependency closure,
cffi/libffi, PyCryptodome and the actual embedded subset against build evidence.
Account for any applicable System Library/build-tool exceptions explicitly.

The release exposes a yt-dlp source tarball, but no separately identified complete
source bundle for every embedded component was found among its 24 release assets.
The embedded notice offers an upstream contact for unavailable dependency sources;
that statement alone is not treated here as our fulfilled GPL source-distribution
arrangement. No contact message was sent.

## FFmpeg: source cache verified; source and notice review still incomplete

The 2026-11-23 review and 2026-11-24 acquisition follow-up are recorded in [FFMPEG-MATERIALS.md](FFMPEG-MATERIALS.md)
and `ffmpeg-materials.json`. It supersedes the earlier unavailable-cache finding.

[FFmpeg's legal guidance](https://ffmpeg.org/legal.html) calls for matching source,
build configuration, and appropriate licence notices. For this LGPLv3 build,
retain the LGPLv3 and incorporated GPLv3 texts and review requirements for the
actual linked libraries, modifications and any necessary relinking materials.
Do not substitute the plain FFmpeg source archive for all dependency sources.

Collected:

- Exact FFmpeg commit source and the dated build-repository snapshot, including
  dependency recipes, patches and Docker/build scripts.
- Observed binary configuration in
  `ffmpeg/BUILD-CONFIGURATION-AND-SOURCES.txt`.
- Recipe-selected GMP, FriBidi and GLib source snapshots with their root licence
  texts, now supplemented by the verified dependency cache and 552 unique notice
  texts from selected source inputs, nested vendors and NVIDIA header notices.

The exact successful [upstream build run](https://github.com/FFmpeg-Builds/FFmpeg-Builds/actions/runs/43215348406)
uses commit `c9fe5114060e507409f7ee07edfd82efaf25d767`. All **124** artifact
entries were inspected across both API pages. Artifact **13943338820**, named
`download-cache`, was unexpired at inspection and is **2,243,239,084 bytes**.
The workflow constructs it from `.cache/downloads/` and uploads it separately
from the binary releases. The unauthenticated download endpoint previously
returned **HTTP 401**. The user subsequently supplied `sources/download-cache.zip`;
its SHA-256 matches GitHub's recorded artifact digest exactly:
`4a1234a9ecf8ea9c167dcb89bf17130460fe0296d44c0b0ebd348602e654f605`.
The original ZIP is preserved.

Safe streamed inspection found 129 source archives and 129 alias links. All 84
source archives selected by the win64-lgpl-shared / 8.1 recipe analysis are
present. This includes exact LAME SVN revision **7113** and all 352 registry
packages in librsvg's captured lock. Source identities, build-script edits and
all four patches are recorded. Its multi-target content is not automatically
assigned to the distributed runtime, and no archive scripts or links were executed.

**Eleven-package acquisition complete:** all eleven exact Rust source-package
versions identified by compiled source-path markers in the shipped avcodec DLL
have now been downloaded and verified against their recorded checksums. Their
17 permission files are preserved unchanged; seven additional unique texts bring
the FFmpeg notice aggregate to 559. They are named, with provenance and hashes,
in the follow-up. This does not resolve other source-closure questions: rav1e's
cache has no vendor directory, and its recipe updates cc at build time.

**Current finite checklist:** the four unresolved original notices concern
packages now proven excluded by macOS target guards, not Windows binary inputs.
Six original notice-coverage questions were resolved, including difflib; source
copying of the four extras is separately disclosed under source handoff F4. Matching toolchain-runtime
permission evidence, final notice consolidation and pinned-input source handoff
are F1-F4 in [FFMPEG-COMPLETION.md](FFMPEG-COMPLETION.md). The original updated
lockfile is not independently required; unmodified cc host-tool source is optional.
F3 now marks the aggregate-notice role reviewed through `ffmpeg/NOTICES.html`;
the complete-source role remains unreviewed. The release gate was not bypassed.

## Deno: MIT collected; dependency notices incomplete

Follow-up: [DENO-NOTICES.md](DENO-NOTICES.md) and `deno-notice-materials.json`
record the broader version-matched notice collection. Deno is retained. The
follow-up uses the complete locked registry-package set rather than requiring a
minimal Windows dependency graph, and records the remaining missing-text gaps.
The Deno dependency-notice role is still unreviewed; other tool decisions below
are unchanged.

The exact [Deno 2.9.8 MIT licence](https://github.com/denoland/deno/blob/v2.9.8/LICENSE.md)
matches the existing collected text. MIT requires preserving its copyright and
permission notice; it does not itself require distribution of all Deno source.

Additional collected notices are rusty_v8's MIT licence, V8's BSD licence, the
exact V8-pinned ICU and Abseil licences, TypeScript 6.0.3's licence and third-party
notice file, and Deno's versioned Node/Undici/WebGPU notice files. Separate files
and their extraction hashes are retained. Some are source-tree supersets and
must not be mistaken for a demonstrated Windows runtime component list.

**Still incomplete:** the actual Windows release dependency/feature graph and its
complete third-party attribution set, including remaining V8/Chromium components,
Rust crates and native libraries selected for that target. Cargo.lock lists
**1,130 workspace packages**, including other targets and development dependencies;
collecting that whole list would not prove which components are distributed.
V8's own licence expressly points to separate licences for external components.

No complete ready-made Deno 2.9.8 dependency-notice bundle was identified in the
checked executable ZIP, its 56 release assets, or the versioned source tree's
licence files. `deno --license` is unsupported for this build. A release-specific
upstream notice/SBOM bundle, or a reproducible target-specific notice inventory,
is needed. Source archives are useful evidence; indiscriminate Rust/V8 source
collection is optional unless a particular included component's terms require it.

## Inventory decisions and next increment

Four local manifest roles are now marked reviewed (FFmpeg notice staging advanced in F3):

| Role | Scope of completion |
| --- | --- |
| `yt_dlp` | Source Unlicense and combined-binary GPLv3 licence texts collected. |
| `ffmpeg_build_recipe` | Exact dated recipe archive, including scripts/patches, identified against upstream build evidence. |
| `ffmpeg` | F3 self-contained FFmpeg notice bundle staged/hash-checked; source directions provisional pending F4. |
| `deno` | Exact first-party MIT copyright/licence text collected. |

These do not complete the separate dependency-notice/source roles. Both complete
source placeholders remain absent/null; no arbitrary archive was renamed to fill
them. The old partial FFmpeg file remains preserved, but F3 now selects the
reviewed self-contained FFmpeg notice bundle. Deno/yt-dlp third-party notice
roles retain their previous `reviewed: false` state. Existing Python/Tcl/Tk/Microsoft roles retain their previous
unreviewed state: their files/hash checks are available, but this three-tool review
does not certify the application runtime redistribution terms.

Automated inventory checks passed for 78 downloaded evidence files, 62 derived
notice files, four previously collected source archives and all nine present
manifest files. Thirteen source distributions matched PyPI's published hashes;
the three original tool artifacts matched official release digests, and all eleven
shipped executables/DLLs matched those artifacts. The real release gate rejected
the inventory before writing output. The pre-existing README.md and AGENTS.md
changes retained their exact starting hashes. No application suite, GUI manual
check, build or ZIP assembly was run in this documentation/materials increment.

The existing ZIP gate is unchanged and must continue to reject this inventory.
No AudioScribe public-release licence has been chosen. Other release requirements,
including current README inclusion and clean-Windows/font verification, remain
separate; no test here establishes them.

For FFmpeg, the eleven-package acquisition is complete. The user subsequently
supplied unchanged raw text for dependency-image job **131219647588** in run
**43215348406**. The preserved 8,586,559-byte log has SHA-256
`a2cc7db8b425fa62b19e069a69d8c5b833f2e2781d4440c660b192fac2f27346`.
Name/run/commit/target/timestamps corroborate the expected job; runner setup,
image publication and cleanup support apparent completeness, without a publisher
raw-log checksum. Earlier API/public-log failures remain historical evidence.

Fresh stage #61 explicitly updates **cc 1.2.26 to 1.11.1**, adding
**find-msvc-tools 0.1.15** and **shlex 2.0.1**; actual invocations identify these
as Linux-host build helpers. The latter two sources are already held; cc 1.11.1
is not. The log has 65 distinct Windows-target registry input versions, 17 held
(including all eleven acquired crates) and 48 then absent from the source
collection. These were build-source coverage gaps, **not 48 proven shipped
components**; all 48 have since been obtained and verified (2026-11-24). The full post-update lockfile is still not retained. A bounded
offline assessment is now complete for all 48: 19 library-facing routes,
28 CLI/default-feature routes and one cfg-inactive import (core2 with std).
All are target inputs; none is established as a host-only helper. The stripped
DLL does not settle individual retained contribution, and no new candidate was
silently promoted to proven shipped code. The follow-up records every candidate,
source/permission decision, checksum and evidence needed to resolve uncertainty.
The exact bounded build-input set is now held: **48/48 archives** matched recorded
checksums, with **92 unchanged packaged permission files** and **two recovered
profiling 1.0.16 licence files** from its embedded upstream commit. That commit's
manifest matches the packaged original byte-for-byte. No collection gap remains
in this batch, and all 65 logged Windows-target registry versions now have
matching sources. The 94 original permission documents are separately indexed;
the existing 559-text aggregate was preserved. F3 subsequently consolidates the
originals/runtime supplements and advances only the FFmpeg notice role.
The ten existing librsvg permission questions have now been reviewed: five were
closed from retained grants/headers and standard texts, and difflib 0.4.0 is now
covered by its retrieved original notice. Four original notice questions remain;
matched release/default-tip trees and rejected later-version evidence are recorded.
No generic MIT notice was substituted. [FFMPEG-COMPLETION.md](FFMPEG-COMPLETION.md) records
their macOS-only source/log evidence and the current tasks. F2 runtime permission
evidence is complete in [FFMPEG-RUNTIMES.md](FFMPEG-RUNTIMES.md): exact Rust commit
and 17 runtime artifact matches, original generated/supplemental permissions and
GCC 16.2.0 GPL/RLE3.1/runtime witnesses are recorded. F3 notice consolidation is now complete: `ffmpeg/NOTICES.html` carries 613
unique original payloads and all origins, with clearly separated explanations,
recorded changes and replacement directions. Source-access directions are
provisional. F4's pinned-input candidate folder is now staged and checked:
84 dependency archives, 59 additional crates, own sources/recipes, four patches,
32 recorded edits, overlays/instructions, notices and all 469 file hashes.
See [FFMPEG-SOURCE-HANDOFF.md](FFMPEG-SOURCE-HANDOFF.md). The source role links
the local index but remains unreviewed. No source archive, release or public
source location is claimed. Final source-only delivery review remains active.
F4 retains the source-only archive notice interpretation; preserving original
archives is practical but not an independent cure for any notice omission. The missing original
post-update lock is no standalone blocker, and unmodified host helper cc 1.11.1
source is optional preservation, not mandatory corresponding source on held facts.
No smallest-subset proof or additional broad package collection is required. Version-specific
runtime-notice applicability remains conditional; redistribution of the broader
source set also requires its own applicable permission materials.
The FFmpeg notice role is reviewed at F3; the complete-source role remains
unreviewed. No dependency version changed, and other tools remain outside scope.

A potentially simpler **future** arrangement is providing a reviewed, preserved
corresponding-source archive as an adjacent release asset with the binary ZIP,
using a suitable GPLv3 source-access route, instead of inflating the program ZIP.
This requires an explicit distribution-plan/gate change and sufficient durable
source access; merely linking to a mutable upstream tag/cache is not that plan.
That earlier in-ZIP placement has now been superseded by the user-approved
separate companion policy; all review/presence/hash requirements remain. Another future
option is selecting a supplier/build with a verified complete source/notice bundle;
that would require separate approval and validation. No supplier/build replacement
was implemented. Sources are copied unchanged to named tool-grouped companions,
and the program receives fresh matching-set directions. Missing/mismatched or
individually oversized companions prevent final release-set completion. No actual
release set was assembled while implementing this change; tests use tiny fixtures.


## Final FFmpeg handoff review — 2026-11-25

**Local FFmpeg F1–F4 preparation is complete.** The reviewed Windows-scoped
librsvg derivative and checked lock are integrated into a new complete source
archive; originals and the previous handoff remain preserved outside delivery.
The recursive source scan, complete hash/readback verification and exact final
frozen checks pass. Original permission payloads remain unchanged and notice
directions now identify the actual in-package source arrangement. See
[FFMPEG-SOURCE-HANDOFF-FINAL.md](FFMPEG-SOURCE-HANDOFF-FINAL.md) and
`ffmpeg-materials.json:final_source_handoff_review_2026_11_25`. Earlier pending
statements describe previous stages. No source rebuild or product release is
claimed; other dependency/release decisions and the existing gate are unchanged.

## Y4 selected-Python-package inspection completed

The [exact Python package inspection](YT-DLP-PYTHON-PACKAGE.md) is now complete; the earlier proposed ZIP lookup is fulfilled. The 33,210,246-byte official archive matches its published SHA-256. Read-only embedded-MSI/CAB inspection found exact matches for both VC 14.51.36247.0 DLLs and the accompanying Python CRT notice. None of the 43 UCRT/API-set objects, including the four forwarders, is present in the included installed-file inventory. The manifest references an external UCRT MSI; it was not downloaded or executed.

These results establish a matching VC payload and supplied conditional downstream guidance, not permission from hashes or official-package inclusion. Y4-V retains the grant/authorization interpretation, Y4-U the exact eligible-copy coverage, and Y4-T the recipient terms arrangement. No global review flag advances. Further generic archive collection is not the next step: review the concrete missing grant/REDIST evidence or a separately approved distribution alternative described in that report. Completed FFmpeg/Y1–Y3 and their limits remain intact.

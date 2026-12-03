# FFmpeg: finite completion checklist

**Current status — 2026-11-25: F1–F4 and overall local FFmpeg preparation are complete.**
See [FFMPEG-SOURCE-HANDOFF-FINAL.md](FFMPEG-SOURCE-HANDOFF-FINAL.md) for the accepted
scoped source, exact payload hash/size, final notices and verified coverage.
Earlier dated passages below are historical; the original broader archive stays
preserved outside delivery. No full source rebuild or product release is claimed.

Review: 2026-11-24. This concerns only the existing Windows x64 LGPL-shared
FFmpeg/FFprobe `n8.1.3-35-gf1acb0a266` build. It does not approve a release or
change any gate, binary, application behaviour or AudioScribe licensing.

The supporting record is `ffmpeg_completion_review_2026_11_24` in
[ffmpeg-materials.json](ffmpeg-materials.json). It contains exact source members,
hashes, primary-text references and the finite tasks below.

## Reviews completed

### Ten librsvg permission questions

All ten sources are already in the verified librsvg cache. The absence of a
file named LICENSE was a detection limitation, not proof of missing permission.
The first five coverage questions were closed using held material; the bounded
notice pass subsequently resolved difflib, bringing the total to six:

| Exact package | Supported coverage using held materials |
| --- | --- |
| selectors 0.40.0 | Original MPL-2.0 source headers plus the already-held full MPL text. Preserve those headers and source-access directions; no additional duplicate licence filename is necessary. |
| winapi-i686-pc-windows-gnu 0.4.0 | Original copyright/dual-licence source headers plus full Apache-2.0 terms using the expressly offered Apache option. No Windows-runtime inclusion is inferred for this architecture. |
| winapi-x86_64-pc-windows-gnu 0.4.0 | Same supported Apache route, preserving this package's own headers. No different version's MIT copyright notice is substituted. |
| anes 0.1.6 | Its original README expressly offers Apache-2.0/MIT and retains contributors' copyrights. Preserve that README/source and full Apache terms using its offered Apache option. |
| mutants 0.0.4 | Its manifest declares MIT; the original source supplies `Copyright 2021 Martin Pool`. Preserve that real header and the verbatim standard MIT permission/disclaimer body already collected. Another component's copyright line is excluded. |
| difflib 0.4.0 | Original upstream MIT notice retrieved at a commit whose Cargo.toml matches the held Cargo.toml.orig byte-for-byte; the same licence blob spans the adjacent version transition. Source-tree identity limits are documented below. |

These are source/notice coverage conclusions, not assertions that all five
contribute code to the final DLL. Their original sources and grants remain
unchanged. The review directory records lossless excerpts and byte offsets for
the MIT assembly; it is **not** labelled an upstream mutants LICENSE file.
Neither source authorship metadata nor an invented year supplies copyright text.

For the following **four** MIT-only packages, no original copyright/permission
packet was identified in the held package. Manifest author names alone do not
settle the missing notice. Their source is already held; another source package
is not needed merely to obtain a differently named file.

| Exact package | Repository to use for a bounded exact-version notice match |
| --- | --- |
| objc_id 0.1.1 | `SSheldon/rust-objc-id` |
| objc-foundation 0.1.1 | `SSheldon/rust-objc-foundation` |
| block 0.1.6 | `SSheldon/rust-block` |
| malloc_buf 0.0.6 | `SSheldon/malloc_buf` |

The missing original packets remain a source-copy consideration, but the target
review below closes F1 as a Windows binary blocker and moves that consideration
into F4. This is not a finding
that they all ship as runtime code: the planned broader source handoff also
redistributes source files and must preserve applicable permission notices.
Matching release manifests/code and the recorded package checksums can establish
version correspondence; do not guess a tag, owner/year or alternate version.

### Bounded original-notice retrieval pass

**One of the five requested questions is resolved; four remain unresolved.**
The request assumed recorded upstream commits. These older crates have no
embedded `.cargo_vcs_info.json`; prior records named repositories but did not
establish their exact release commits. This pass therefore matched version tags
against the held code/manifest rather than inventing commit provenance.

For **difflib 0.4.0**, obtained the unchanged original
[upstream LICENSE](https://raw.githubusercontent.com/DimaKudosh/difflib/6fd59b0c089e3baece7ac200b8220ce25d025e02/LICENSE),
SHA-256 `6725d1437fc6c77301f2ff0e7d52914cf4f9509213e1078dc77d9356dbe6eac5` (1086 bytes).
The held Cargo.toml.orig matches that commit's Cargo.toml exactly. Its licence
Git blob `5acedf0412212a99997b78bd36da90c8a91111a7` is unchanged from adjacent
manifest revision `41c8240cb748570c5d986307b0367eb4a6438ef4`. This associates the
actual project notice with the declared 0.4.0 line, not a generic MIT template.
The original copyright text is retained unchanged; it was not inferred from
Cargo author metadata.

**Limit:** commit `6fd59b0c089e3baece7ac200b8220ce25d025e02` includes a generic-code
refactor after the published source. Four of six held Rust files differ. The
review does not call this a complete source-tree match or prove the publication
commit; applicability rests on the exact original manifest, repository's MIT
grant and unchanged original notice through the version transition.

The other four exact release trees match all checked held Rust source files and
available original manifests/READMEs, but contain **no licence/notice file**:

| Exact package | Matched release commit | Bounded fallback and result |
| --- | --- | --- |
| objc_id 0.1.1 | `6527cdf28fef2b155c67c1681f548ecfd794003c` | Default tip is the same commit; no notice. |
| objc-foundation 0.1.1 | `0c157a59b7931430ed5ac7839381470b0c516d3c` | Default tip `15f9ebec1190889e48a4bc2d36601e61d303071f`; changed code, still no notice. |
| block 0.1.6 | `47178790cfc9d4a8b092051d8b413b78bd31254a` | Default tip `642ea4a4a5853a21b55b05c34832a5f1bb1af61c`; changed code, still no notice. |
| malloc_buf 0.0.6 | `a7811e5f4c6f9685dd57ad9bfe34e9bf6b0ba4f9` | Tip and single LICENSE-change commit `d9a3e539642bd90e07df458d226b19cdfa606863` are version 1.0.0. Its notice was not accepted for 0.0.6. |

**Precisely missing for each:** the original MIT copyright/permission packet
applicable to the pinned version, or explicit upstream clarification of its
complete notice. Held MIT metadata/author names were not converted into an
invented copyright, and a sibling/newer package's licence was not substituted.

The subsequent target review establishes that these four are not used by this
Windows build. Maintainer contact is **not** a prerequisite for the Windows
binaries. The retrieval results remain preserved as source-copy evidence; their
availability should not be confused with actual runtime dependency obligations.

Original responses, request URLs/statuses/hashes, matched trees/manifests and
source comparisons are under ignored
`packaging/vendor/redistribution/ffmpeg-five-mit-20261124/`, indexed by
`five_mit_notice_pass_2026_11_24` in the evidence JSON. The pass stopped after
fixed release/history/default-tip candidates; it did not search forks or other
packages. The retrieved notice is separately indexed pending F3, without changing
the partial aggregate or overall review flags.

### Four-package target review: macOS-only, not Windows binary blockers

The complete held Cargo.lock incoming edges and actual manifests establish a
single platform boundary, rather than an exclusion inferred from crate names:

- `librsvg-c -> librsvg -> locale_config 0.3.0` is part of the recorded build.
- In locale_config's manifest, **both objc and objc-foundation occur only under
  `target.'cfg(target_os = "macos")'.dependencies`**. The Windows target instead
  selects `winapi`. Its source separately cfg-gates `extern crate objc`, the
  `macos` module and the macOS locale initializer; Windows selects `win32`.
- objc-foundation depends on objc_id and block. objc depends on malloc_buf;
  objc_id also depends on objc. Every incoming route to those packages crosses
  the false macOS guard. No alternative parent was found in the complete lock.
  None of the four appears in the held rav1e lock/observed inputs.
- Exact log line **46206** mounts the recorded librsvg cache member; **46532**
  positively compiles locale_config 0.3.0. Line **47649** records cargo cbuild
  with `--locked --target x86_64-pc-windows-gnu -p librsvg-c`, while 46236/46240
  record disabled tests/converter features. Line 46439 builds Windows winapi.
  The macOS condition is false for both the Windows target and Linux host.

| Exact package | Established role in this build | Does it block the Windows binaries? |
| --- | --- | --- |
| objc-foundation 0.1.1 | Direct macOS-only dependency of locale_config. | No. Source-copy interpretation only if extra source is redistributed. |
| objc_id 0.1.1 | Dependency of macOS-only objc-foundation. | No. Same source-copy distinction. |
| block 0.1.6 | Dependency of macOS-only objc-foundation. | No. Same source-copy distinction. |
| malloc_buf 0.0.6 | Dependency of objc, reached only through the macOS branch. | No. Same source-copy distinction. |

This establishes **other-operating-system-only**, not merely "not seen".
Missing compile announcements are corroborative only; neither absent binary
strings nor a package name establishes exclusion. The conclusion concerns this
recorded FFmpeg build, not every possible use of these crates on Windows.

#### Practical handling of the original source archives

Retaining the **original selected librsvg source-cache archive unchanged** is a
practical, faithful source-delivery design. Keep its exact member/hash, root
COPYING.LIB, all vendor metadata/source and every notice actually provided, plus
our separately collected notices and explicit scope note. Label the vendor tree
as a broader cross-platform snapshot: the four crates are **not** claimed to be
Windows runtime components, and librsvg's root LGPL does not relicense them.
The complete 129-archive multi-target cache ZIP need not be distributed just
because it is preserved as provenance; the selected original source member can
remain intact within the documented source handoff.

**Established:** this preserves upstream bytes and all supplied notices; it
avoids silent source changes and invented copyright. The four are not library
inputs required by the shipped Windows object code. A broader source collection
is acceptable without proving the smallest dependency subset.

**Unresolved interpretation:** copying an unchanged archive is still copying
its source contents; the archive wrapper grants no extra permission and does
not independently cure a possible upstream omission. The MIT declaration alone
is not treated as proof of complete notice coverage. The
[MIT condition](https://opensource.org/license/mit) concerns retaining applicable
copyright/permission notices; none has been invented for these four. Their
unidentified original packets remain a disclosed **source-delivery** consideration
under F4, not four mandatory runtime notices or an automatic contact requirement.
This review does not certify that particular source-copy permission question.

If final source review cannot accept the intact-archive route, a scoped handoff
could omit these positively excluded sources while keeping originals privately.
That alternative needs a specific Cargo lock/registry-resolution and source-build
instruction check before adoption; no files were removed and no offline build
was tested here. No new licence, dependency version or gate policy is selected.

**F1's Windows-blocker classification is closed.** F2's runtime permission
review is now complete. F3 is now consolidated/staged; F4 remains open, explicitly retaining the
source-only archive consideration. The next increment is the exact source handoff,
not another search or maintainer contact for unused Windows components.

### Attribution and library replacement

The source-matched full GPLv3/LGPLv3 texts are already held. LGPLv3 section 4
requires prominent library/licence notices and preserves modification/debugging
rights. Its shared-library option, 4d1, fits the existing native FFmpeg mechanism:
retain all seven sibling DLLs and allow replacement with interface-compatible
modified libraries. Rebuilding or providing AudioScribe object files is not
required merely because AudioScribe starts these separate executables.

This settles the mechanism and the notice/replacement conditions to document.
It does not claim a modified DLL was manually built or tested. Do not introduce
signature enforcement or terms prohibiting permitted modification/debugging.
Upstream build recipes and LGPL/MPL covered source still need to accompany the
distribution through the chosen source-access route. Static dependencies inside
the FFmpeg DLLs do not become exempt merely because FFmpeg itself uses DLLs.

MPL source access and notice preservation follow
[MPL 2.0 sections 3.1, 3.2 and 3.4](https://www.mozilla.org/en-US/MPL/2.0/).
For the broader source collection, retain the original headers, all provided
copyright/patent notices and Apache NOTICE material where supplied. Bundling
both offered licence alternatives is acceptable and avoids unnecessary licence
minimisation. Nothing here selects AudioScribe's own public-release licence.

### The historical post-update lockfile is not a separate blocker

GPLv3 section 1 defines corresponding source by what is needed to generate and
modify the covered work, including scripts and relevant interfaces. It does not
require a historical file with a particular filename when adequate equivalent
input/control information is supplied.

The held evidence provides a practical alternative:

1. Retain the original captured rav1e Cargo.lock and source.
2. Supply the actual compiled package-version records and checksums, including
   all 65 logged Windows-target registry inputs now covered by held sources.
3. Document and pin the three observed changes: cc 1.11.1,
   find-msvc-tools 0.1.15 and the newly added shlex 2.0.1. Preserve any distinct
   older shlex package required by another part of the captured lock.
4. Generate a new lock from that information as necessary; label it regenerated,
   not a recovered original. Check the resulting library input versions against
   the recorded matrix. Include these controls in F4's source handoff.

Do not repeat the recipe's unqualified `cargo update cc` as an instruction to
select today's versions. Full historical environment recreation, an original
post-update lock, offline rebuilding and bit-identical output are useful
reproducibility goals; none is introduced as an independent licence requirement.
No regenerated lock or rebuild was produced or validated in this review.

### cc 1.11.1 is optional preservation work

The actual command at raw-log line 20599 compiles cc for the Linux host, and the
build scripts use it as an unmodified general-purpose compilation helper. There
is no evidence of its implementation being copied into target runtime code.
GPLv3 section 1 excludes qualifying unmodified general-purpose tools/free
programs used to build the work from corresponding source.

On these recorded facts, obtaining cc 1.11.1 source is **useful but not required**
for this FFmpeg distribution. Record its exact version and normal availability;
do not make its absent source another release blocker. Reassess its own terms
if it is modified or separately redistributed. This conclusion does not exempt
actual library implementations or generated protected material merely because
some code runs during compilation.

### Toolchain: F2 permission evidence complete

The log identifies Windows-target GCC/G++ **16.2.0**, distinct from Ubuntu's
Linux-host GCC 15.2.0. It records Cargo/rustc **1.99.1** at lines 46258/46261.
The base-win64 recipe uses static GCC runtimes; the Rust archive transformation
also identifies Rust standard-library/core/allocation objects. The precise
runtime permission packet is now established separately from application-crate
licences in [FFMPEG-RUNTIMES.md](FFMPEG-RUNTIMES.md). It includes verified official
Rust runtime/generated notices, exact supplements and GCC exception witnesses.

[GCC's official manual](https://gcc.gnu.org/onlinedocs/libstdc++/manual/license.html)
reproduces Runtime Library Exception 3.1. It permits qualifying target-code
combinations from eligible compilation processes under independent-module terms.
It applies to files bearing the relevant exception notice, so a compiler version
alone is not the complete applicability record. The exact GCC 16.2.0 runtime
file grants and recorded eligible pipeline now support the F2 conclusion. Rust's
full commit marker and 17 matching standard-runtime artifact IDs establish
version correspondence. Missing generated-packet entries were supplemented with
eight original notices for three exact library-lock versions, plus builtin/math
and credits materials. Full compiler sources, Docker layers and smallest-subset
proof were not required. No compiler was installed or executed.

## Exact source/build handoff instructions

These instructions describe what to supply and how to control a future source
build. They do not change or execute the application/package builder.

### Supply these existing inputs

- Main FFmpeg source commit
  `f1acb0a2666c78d92688f4c3d2803a132f5590f6`:
  `sources/ffmpeg-f1acb0a266.tar.gz`, SHA-256
  `3d9e59cb878618b9a334d2ce752fa6d9c6896bff39947bc3c3d299e63088f68d`.
- Complete build recipes at commit
  `c9fe5114060e507409f7ee07edfd82efaf25d767`, including Dockerfiles,
  cross-toolchain configuration, download/stage helpers, all four existing
  patches and the selected stage scripts. Its archive/hash is in the record.
- The **84 selected original dependency-source archives** from the verified
  download cache. The record identifies each nested member, byte size and hash.
  This includes librsvg's 352 vendored registry versions and their existing
  `.cargo/config.toml`. Do not imply the whole 129-archive multi-target cache is
  the Windows library; provide this already-reviewed broader target selection.
- The **59 additional original crates**: eleven shipped-marker-confirmed
  packages plus the 48 known build inputs, all with recorded hashes.
- Original source licence/header material, the 94 newly collected permission
  documents, the resolved inline notices above, the F2 runtime materials and the documented source-only handling for the four
  excluded extras under F4. Preserve source notices even when using a deduplicated summary.
- Captured locks, observed build-input/version matrix, original build
  configuration, the three pinned rav1e updates, and a source index carrying
  these paths/hashes. The source cache is pre-build source; do not describe it
  as already patched.

`source_handoff_plan` in the JSON supplies the exact 84-archive and 59-crate
lists, the source-edit/patch index and original recipe references. This avoids
manually reconstructing or guessing a smaller dependency collection.

### Future build instructions must make these controls explicit

1. Verify the supplied hashes and unpack sources into a separate build workspace.
   Restore selected cache filenames/aliases according to the retained cache
   inventory and pinned download recipes. Preserve upstream source structure;
   do not execute archive links or downloaded scripts during inventory checks.
2. Use the retained win64 / lgpl-shared / 8.1 recipe selection
   (`TARGET=win64`, `VARIANT=lgpl-shared`, `ADDINS_STR=8.1`, `FFVER=801`).
3. Use the supplied FFmpeg source at the exact commit. The stock build.sh clones
   mutable `release/8.1`; a **documented source-build working-copy overlay** must
   replace that clone step with the supplied pinned source, or explicitly
   check out the recorded commit before configure. Keep that overlay with the
   delivered build instructions. It is not an AudioScribe behaviour change.
4. Similarly document the rav1e working-copy override that replaces unqualified
   `cargo update cc` with the three recorded precise version selections before
   the existing Windows GNU `cargo cinstall` invocation. Check its resulting
   library inputs against the supplied matrix. Do not invent an original lock.
5. Retain the existing dependency patches, source edits, static-library settings
   and `55-rustdedup.sh` object-symbol transformation. The latter is an upstream
   archive modification; omitting it is not a faithful build recipe. Explain
   these upstream changes and their recorded build date, 2026-11-12.
6. Record the observed toolchain versions and target-image manifest digest from
   the log. Mutable `latest` tags are not exact identities. Ordinary unmodified
   build tools/registry metadata may be obtained normally; this is not promised
   as a fully offline or byte-identical reproduction.
7. Include the observed configure flags and keep LGPL/GPL-disabled/nonfree
   choices faithful to this variant. Verify the source/index and notice paths
   before a later authorized assembly; no source build was run in this review.

### Delivery arrangement

The user has approved separate source delivery: all required source roles become
clearly named companion assets grouped by tool. The completed FFmpeg archive is
copied unchanged as its own asset; no source collection/review is reopened. The
program retains notices, refreshed README and release-specific SOURCE-ACCESS.txt
and JSON with exact matching-set identity/hashes and online/offline directions.
Every inventory role remains required to be reviewed, present and hash-correct;
missing/mismatched or individually oversized companions block completion. See
[PACKAGING.md](PACKAGING.md). This changes placement, not source completeness or
recipient modification rights. Old in-program paths in preserved source snapshots
are historical and superseded by generated release-specific directions.

## Historical F3 completion — original staged notice bundle

The existing packaging inventory now selects one self-contained notice file:

- Staged: `packaging/vendor/redistribution/ffmpeg/NOTICES.html`.
- Program-folder destination: `licenses/ffmpeg/NOTICES.html`.
- SHA-256: `be4cde271f1fa24a8f88c8350a9d4d06aa48fd788f423886de52aa9fc985a64f`; **45,719,345 bytes**.
- **613 unique original payloads from 729 occurrences**, with every origin retained.

The bundle contains the verified FFmpeg/dependency/runtime permission documents,
original copyright/NOTICE/credits and labelled original licence-header excerpts,
exact tool copyright/licence outputs, source/build change and patch index, all
nine distributed tool/DLL hashes, and shared-library replacement directions.
Our explanatory sections and provenance labels are separate from upstream text.
Only byte-identical texts are merged; a readable rendering is accompanied by
an exact-original-byte download and hash for every payload. No semantic or
whitespace-normalised deduplication was used.

This single HTML file fits the existing `stage_licenses` file-copy mechanism;
no application or build code changed. `manifest.json` marks only the FFmpeg
**notice** role reviewed with the new path/hash. The original partial
`ffmpeg/LICENSES.txt` remains unchanged and preserved as previous evidence.
The recorded notice index is `notice_staging_review_2026_11_24` in the JSON.

Exact distributed tool `-version`/`-L` captures also show `--extra-libs=-lgomp`.
One bounded check of the exact GCC 16.2.0 libgomp header confirms the same
already-held GPLv3/Runtime Library Exception 3.1 terms; its unchanged original
licence header is included. An explicit link input is not a claim every object
is retained. The exception text was not replaced or invented.

**Source access is explicitly provisional:** the bundle states the candidate is
not ready for redistribution and that the planned complete source archive under
`licenses/sources/` is **not yet supplied**. Those final source-access directions
must be completed with F4. F3 has no remaining notice-content or staging gap;
it does not complete F4, the broader source-copy interpretation, overall FFmpeg
preparation or other release requirements. The complete-source inventory entry
remains unreviewed and the release gate remains blocked.

## F4 complete — final scoped source handoff

The scoped librsvg derivative and reviewed reconciled lock are accepted for this
Windows source delivery. The final dated-comment archive passes frozen metadata/
normal-build tree, the transformation reproduces byte-for-byte, the full source
payload is indexed/hash-checked/read back, and recursive container inspection
finds no copies of the four omitted macOS packages. Source/code/helper/permission
coverage was reviewed in addition to metadata. No archive wrapper is used to
cure a missing notice and no original broader librsvg source is included.

The actual assembled source archive and finalized notice inventory are detailed
in [FFMPEG-SOURCE-HANDOFF-FINAL.md](FFMPEG-SOURCE-HANDOFF-FINAL.md). All 83 unchanged
source archives plus the mapped derivative, 59 crates, own sources/recipes,
patches/changes and runtime permissions are supplied. Existing gate mechanics
are unchanged; other roles still prevent overall release assembly where unreviewed.

F1–F4 have no remaining local FFmpeg materials/delivery decision. Full rebuild,
native/modified-DLL operation, independent Windows release verification and whole
product publication remain distinct unverified work. Original archives, prior
handoff, old notice bundle and verification workspaces are preserved. No program
ZIP, application/binary change, commit or publication occurred.

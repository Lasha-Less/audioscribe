# FFmpeg materials after the source-cache download

Initial review: 2026-11-23; acquisition follow-up: 2026-11-24. **The download resolved most of the dependency-source
collection gap, but did not complete our FFmpeg redistribution materials.**
The subsequent eleven-package acquisition below closes that specific missing-file
list. The further 48 known build-input archives and their permission materials
are now obtained, as recorded below; other source-resolution and notice reviews
remain unfinished.
No application/build behavior or bundled version changed. The original ZIP is
preserved. No source/build script was executed and no release ZIP was assembled.

## Exact input and safe inspection

- Input: `packaging/vendor/redistribution/sources/download-cache.zip`.
- Size: **2,243,239,084 bytes**.
- SHA-256: `4a1234a9ecf8ea9c167dcb89bf17130460fe0296d44c0b0ebd348602e654f605`,
  matching the previously checked GitHub artifact digest exactly.
- Artifact 13943338820, `download-cache`, from
  [successful upstream run 43215348406](https://github.com/FFmpeg-Builds/FFmpeg-Builds/actions/runs/43215348406),
  recipe commit `c9fe5114060e507409f7ee07edfd82efaf25d767`.
  That is the recipe commit for our pinned
  `autobuild-2026-11-12-15-40` / win64-lgpl-shared-8.1 release.

The ZIP contains only `cache.tar.gz`. It was streamed without extracting archive
links. The nested tar contains **129 source archives and 129 alias symlinks**.
All source-archive content hashes and alias destinations are recorded. No unsafe
member paths were found; source links were never installed into the filesystem.
The complete ZIP member was read, exercising its CRC check as well as the
outer publisher-hash check. Selected nested source archives were inspected in
temporary files; only deliberate metadata/notices were retained separately.

`ffmpeg-materials.json` records the full inventory, target selection, identities,
original notice hashes, patch hashes and concrete missing-source evidence. Larger
local inspection records and unchanged extracted notice bytes live under ignored
`packaging/vendor/redistribution/ffmpeg-cache-review-20261123/`.

## Comparison with the existing collection

| Material | Verified finding |
| --- | --- |
| Shipped FFmpeg/FFprobe | Both executables and all seven supporting DLLs match the original publisher-hash-checked binary archive. |
| Main FFmpeg source | Already collected exact commit `f1acb0a2666c78d92688f4c3d2803a132f5590f6`, matching `n8.1.3-35-gf1acb0a266`. It is separate from the dependency cache. |
| Primary permission documents | The binary archive's LICENSE.txt matches that source's COPYING.LGPLv3. Full LGPLv3 and incorporated GPLv3 texts are retained. |
| Build instructions/configuration | Exact recipe archive already present, including build.sh, generate.sh, target variants, Dockerfiles, cross-toolchain configuration and download helpers. Observed configure flags remain in `ffmpeg/BUILD-CONFIGURATION-AND-SOURCES.txt`. |
| Dependency changes | All four patch files are present: one AOM patch and three aribb24 patches. Other source/packaging edits are recorded in the pinned scripts; their locations are indexed in the new evidence. No need to invent a changes.diff or apply patches to our original inputs. |
| GMP, FriBidi and GLib | Their cache source identities match the already collected pinned commits; the cache also supplies their build-related subprojects and notices. |
| LAME | The cache closes the exact-SVN-source gap: retained SVN metadata identifies repository `https://svn.code.sf.net/p/lame/svn` and revision **7113**, matching the recipe. Source and permission documents are present. |
| librsvg | Its cache includes all **352 registry package versions** in its captured Cargo.lock, with a vendored-source configuration. Source availability is established for that captured lock, separately from final notice review. |
| rav1e | Main source commit `31435de9d76fddd38f6dcc31d4014574cebb2092` is present, but its cache archive has **no vendored registry packages**. The eleven confirmed shipped-marker packages and the further 48 known build inputs are now obtained separately. All 65 logged Windows-target registry input versions have matching sources held; wider source/notice reviews remain open. |

The source cache is a pre-build input. Its Git/SVN trees have not had the later
build-script patches or in-place edits applied. Those changes are supplied by the
existing scripts/patches rather than an invented assertion that the snapshots
already contain them. No FFmpeg-core patch application was found in build.sh;
the identified dependency edits include GLib, VMAF, libudfread, aribb24, libbluray,
Cairo, Pango, oneVPL, SDL, SoXR, twolame, libva and zimg. Full locations are indexed.

## Materials relevant to this target

Static inspection of the pinned scripts for `TARGET=win64`,
`VARIANT=lgpl-shared`, `ADDINS_STR=8.1`, `FFVER=801` selects **90 build stages**
with **84 cached source archives**. Every selected source archive is present.
These are enabled build inputs, not a claim that every test file or every object
from every input is linked into the distributed DLLs. The source cache also has
Linux, GPL-only, nonfree-only and other-version inputs; those were not silently
assigned to our LGPL runtime.

The target dependency plan follows named dependencies and the final-script
enable rule for grouped stages, as generate.sh does. Four additional archives
inspected during initial group resolution are retained as supplementary evidence
but excluded from the target notice aggregate. Shell code was read, not sourced.

Identity evidence includes 76 exact root Git commit matches, retained resolved
heads/FETCH_HEAD for four tag-based sources, nested OpenCL and NVIDIA Git heads,
and LAME's SVN revision. AMF intentionally removes `.git` in its download recipe;
its provenance therefore relies on the verified build artifact and matching
download recipe fingerprint, not an invented retained Git HEAD. All 101 default
download fingerprints checked in the recipe inventory match their alias names.
Special OpenCL, AMF, NVIDIA and LAME fingerprints were also independently checked.
**These filename fingerprints describe download commands, not source-file hashes.**

For NVIDIA headers, FFmpeg 8.1 selects **ffnvcodec2 / SDK 13.0**, commit
`ced4f8eba3ba5dd431932cba17928f0dffdaeb2b`, rather than the recipe's newer primary
checkout. Five original leading copyright/permission blocks were collected from
the selected headers, with exact byte offsets and original header hashes.

The cache-inspection partial notice file contained **552 unique original notice texts**
from selected source trees, vendored packages, the selected NVIDIA headers and
the primary LGPL/GPL texts. Original bytes are preserved; the human-readable
aggregate deduplicates identical texts and decodes them to UTF-8. It explicitly
includes broader source-tree/build/test notices, without claiming they all govern
the runtime as a single work. This is substantial collection progress, not a
completed legal review or certification. The eleven-package acquisition adds
seven new unique texts, bringing that phase's preserved partial aggregate to **559**; the later F3 bundle
adds the verified supplements and runtime materials below.

## Eleven confirmed compiled source packages — now obtained

The following exact registry-package sources were absent from the cache's vendored
package trees and our prior FFmpeg-specific collection. **All eleven are now
downloaded and verified against their previously recorded Cargo.lock SHA-256
checksums. None was unavailable or mismatched.** Each has a
versioned compiled source-path marker inside the **shipped avcodec-62.dll**, so
these findings do not rely only on Cargo.lock. The DLL hash, marker offsets, paths
and expected source-archive SHA-256 values are recorded in `ffmpeg-materials.json`.

| Verified source package | Exact published source |
| --- | --- |
| aligned-vec 0.6.4 | https://static.crates.io/crates/aligned-vec/aligned-vec-0.6.4.crate |
| arrayvec 0.7.6 | https://static.crates.io/crates/arrayvec/arrayvec-0.7.6.crate |
| av-scenechange 0.14.1 | https://static.crates.io/crates/av-scenechange/av-scenechange-0.14.1.crate |
| bitstream-io 4.2.0 | https://static.crates.io/crates/bitstream-io/bitstream-io-4.2.0.crate |
| crossbeam-deque 0.8.6 | https://static.crates.io/crates/crossbeam-deque/crossbeam-deque-0.8.6.crate |
| crossbeam-epoch 0.9.18 | https://static.crates.io/crates/crossbeam-epoch/crossbeam-epoch-0.9.18.crate |
| equator 0.4.2 | https://static.crates.io/crates/equator/equator-0.4.2.crate |
| rayon 1.10.0 | https://static.crates.io/crates/rayon/rayon-1.10.0.crate |
| rayon-core 1.12.1 | https://static.crates.io/crates/rayon-core/rayon-core-1.12.1.crate |
| scan_fmt 0.2.6 | https://static.crates.io/crates/scan_fmt/scan_fmt-0.2.6.crate |
| v_frame 0.3.9 | https://static.crates.io/crates/v_frame/v_frame-0.3.9.crate |

Why needed: these form part of the distributed covered FFmpeg library, so the
corresponding-source collection needs their matching code and applicable
permission/attribution materials. Their code is not optional to redistribution
merely because AudioScribe might never request AV1 encoding. No replacement build,
runtime or other dependency version was downloaded.

The original crates are retained unchanged under
`packaging/vendor/redistribution/ffmpeg-eleven-20261123/`. All **17 accompanying
permission files** were preserved byte-for-byte under that directory's `notices/`
tree, with archive-member paths, source URLs and individual SHA-256 hashes in
`eleven_source_acquisition_2026_11_23` in `ffmpeg-materials.json`.

The packages declare MIT, MIT/Apache alternatives, or (v_frame) BSD-2-Clause.
Both packaged alternatives were retained where provided; no new application
licence was selected. Identical permission texts are associated with every
relevant package while appearing once in the aggregate: the 17 files comprise
ten distinct texts, seven additional to the previous collection.

**This closes only the eleven confirmed missing source-package acquisitions,
not the entire remaining Rust source closure.** The acquisition increment did
not investigate other unresolved packages. The subsequent user-supplied raw-log
review below establishes actual compilation inputs without downloading further
sources or treating all compiled inputs as shipped components.

## Exact Windows build-log check — 2026-11-23

All **128 jobs** in recorded workflow run **43215348406** were checked through
both public API pages. The run's recipe commit matches
`c9fe5114060e507409f7ee07edfd82efaf25d767`. Two successful jobs are relevant:

| Exact job | Why relevant |
| --- | --- |
| [131219647588: Build target-variant image (ubuntu-latest, win64, lgpl-shared 8.1)](https://github.com/FFmpeg-Builds/FFmpeg-Builds/actions/runs/43215348406/job/131219647588) | Step 11, **Build target base image**, builds the dependency stages. The pinned rav1e recipe places `cargo update cc` and `cargo cinstall -v` here. |
| [131284515204: Build ffmpeg (win64, lgpl-shared 8.1)](https://github.com/FFmpeg-Builds/FFmpeg-Builds/actions/runs/43215348406/job/131284515204) | Step 5, **Build ffmpeg**, invokes build.sh using that target-variant image. It is not the stage that ordinarily resolves/builds rav1e's dependencies. |

### Earlier access failures (historical)

The earlier job-log API requests returned **HTTP 403**, with GitHub's message
`Must have admin rights to Repository.` Public job pages displayed **Sign in to
view logs**, and their advertised step-log requests returned HTTP 404. These
responses did not establish expiry or deletion. Original public job/run JSON,
HTML and failure responses, with URLs/statuses/hashes, remain under ignored
`packaging/vendor/redistribution/ffmpeg-build-log-review-20261123/` and in
`build_log_review_2026_11_23` in `ffmpeg-materials.json`. They are historical
access evidence, not the source of the raw text now supplied by the user.

### Supplied raw job log: identity, preservation and completeness

The user opened **View raw logs** and saved the text unchanged as
`packaging/vendor/redistribution/ffmpeg-build-log-review-20261123/dependency-image-job-131219647588.txt`.
The original remains unchanged:

- **8,586,559 bytes; 51,208 UTF-8 text lines**.
- SHA-256: `a2cc7db8b425fa62b19e069a69d8c5b833f2e2781d4440c660b192fac2f27346`.
- Line 37 names the expected **Build target-variant image (ubuntu-latest, win64,
  lgpl-shared 8.1)** job. Lines 108/110/114/126 identify the exact recipe commit;
  the run ID 43215348406 is also recorded in the log.
- The text spans runner setup at **2026-11-12T13:38:08.2952870Z** through
  **2026-11-12T14:45:53.6967697Z**, ending with orphan-process cleanup.
  This fits the retained job metadata's 13:38:07Z to 14:45:55Z interval.
- Lines 50485-50486 record successful target-image publication, manifest digest
  `sha256:4f81f6f369ff2e4a56028b0164ef04d86e38fc1c1fd8298842d2e006fe92583d`,
  followed by post-job cleanup. There is no apparent truncation.

Together these corroborate the expected job and an apparently complete log.
**The numeric job ID is not printed in the text itself**: its association relies
on the user's provenance plus the matching name, run, commit, target and times.
No publisher raw-log checksum or original signed raw URL was supplied, so the
measured hash preserves this local input rather than independently authenticating
the whole server-side log. The relevant rav1e stage has its start/output/completion.

### Fresh rav1e execution and exact versions

BuildKit stage **#61** explicitly checks out rav1e commit
`31435de9d76fddd38f6dcc31d4014574cebb2092` (line 20394), runs `cargo update cc`
(line 20400), and reports:

| Resolution change | Original line | Held matching source | Observed role |
| --- | --- | --- | --- |
| cc 1.2.26 to **1.11.1** | 20403 | No; librsvg's cc 1.10.0 is a different version. | Linux-host build helper. |
| Add **find-msvc-tools 0.1.15** | 20404 | Yes, in the existing librsvg vendor sources. | Linux-host build helper, despite its name. |
| Add **shlex 2.0.1** | 20405 | Yes, in the existing librsvg vendor sources. | Linux-host build helper. |

The corresponding `rustc` commands at lines 20567, 20569 and 20599 use host output
paths and no Windows `--target`. The cc command references the other two helpers.
Their host role follows the actual invocations, not package names. cc 1.11.1 is
an unheld **build input**, not by itself proof of a missing shipped-runtime
component or a requirement to distribute an unmodified compiler helper's source.

`cargo cinstall -v` runs at line 20428 with Windows GNU target and static-library
output. The rav1e staticlib command is at line 21167; release completion appears
at 21819, installation follows, and line 21864 records **#61 DONE 268.6s**.
There is no `#61 CACHED` status: this stage demonstrably ran afresh. Other text
containing `CACHED_POW10` names is not BuildKit cache evidence. The prior concern
that this stage might hide all resolution output through caching is resolved.
The complete post-update Cargo.lock file itself has **not** been obtained.

### Comparison with held sources and limits (2026-11-23 snapshot)

Parsing the actual source-file arguments of **141 rustc commands** in stage #61
establishes the following. A command's dependency search paths are not mistaken
for its own source package.

| Observed compilation role | Commands | Unique registry package versions | Matching sources held | Not in held collection |
| --- | ---: | ---: | ---: | ---: |
| Windows target (`x86_64-pc-windows-gnu`) | 67 | 65 | 17 | 48 |
| Linux host (no explicit `--target`) | 74 | 66 | 9 | 57 |

The two non-registry Windows commands use retained rav1e/workspace source.
Packages can have both host and target invocations; the row totals must not be
added as a distinct package count. Held means the exact package/version occurs
in the verified cache vendor inventory or the eleven separately acquired crates.

**All eleven previously acquired packages appear in explicit Windows-target
compilation commands**, consistent with their earlier shipped-DLL source-path
markers. Their archives and permission files remain unchanged and checksummed.
The 48 unheld target inputs include, for example, av1-grain 0.2.4, av-metrics 0.9.1,
libc 0.2.172, cfg-if 1.0.1 and windows-sys 0.59.0. Each name/version and original
compile-line reference is recorded in the JSON, as are the host inputs.

These are confirmed **build-source coverage gaps**, not a finding of 48 further
proven shipped components. The root rav1e staticlib command enables default,
binaries, C API, threading, assembly and supporting features and passes numerous
`--extern` inputs. Compilation and `--extern` alone do not establish that every
crate's code survives into the final DLLs. Host-only, optional feature and
unlinked code need separate treatment. Neither the old 273-package captured lock
nor its broad unmatched list should replace this observed, target-specific evidence.
No new package was downloaded and no additional required-runtime-source finding
was silently added to the already-closed eleven-package list.

The JSON's `raw_log_supplied_by_user` section retains command/line references,
full target/host comparisons and interpretation. A numbered #61 excerpt and
preservation/check results are retained beside the ignored original log. The
previous failed API attempts remain recorded, but the request for another log ZIP
is superseded by this usable raw text.

That bounded offline review is now recorded below. Its per-candidate evidence
supersedes the earlier recommendation to perform it; no additional download or
runtime exclusion was inferred from a package name.

## Bounded offline classification of the 48 candidates

The saved raw log and existing source/cache/binary evidence were reviewed without
network access or executing upstream source. `rav1e_candidate_review_2026_11_23`
in `ffmpeg-materials.json` records **every exact name/version**, original compile
lines, dependency route, source/permission decision, captured-lock checksum,
source URL and the evidence needed to settle remaining uncertainty.

The graph resolves the actual `--extern` artifact hashes, not crate-name matches.
This distinguishes nom 7.1.3 (av1-grain) from the held nom 8.0.0 root input,
itertools 0.10.5 from 0.14.0, thiserror 1.0.69 from 2.0.12, and the root's `rayon`
alias (actually maybe-rayon) from its rayon dependency. Existing verified rav1e
source texts and six already-held crate archives supply the source checks.
The ignored review directory retains hashed source-member provenance and graph
records; original archives and the saved raw log were not modified.

### What the role review settles

- **19 have library-facing dependency routes.** This includes actual C-API/type,
  encoder, threading and macro inputs, but also auxiliary library APIs whose
  final retention is uncertain. It does not establish 19 separately identifiable
  crate implementations in the final DLL.
- **28 have only CLI/default-feature routes in this observed graph.** The root
  library does not declare `src/bin`; it is not sufficient to label every enabled
  `binaries` dependency as runtime code. The source channel API is also disabled
  by its `channel-api`/`unstable` cfg, so its crossbeam imports are not evidence of
  a live channel API. No final binary exclusion is claimed.
- **One, core2 0.4.0, has positively cfg-inactive imports:** all three bitstream-io
  import sites require `not(feature = std)`, whereas the actual command enables
  `std`. This is source/feature evidence, not an absence-of-name argument. Cargo
  nevertheless compiled core2 as a declared input.
- **None of the 48 is established as a host-only build helper.** All are target
  compilation inputs. Compile-time macros/interface types are distinguished from
  host executables; the separate cc/find-msvc-tools/shlex update is outside this
  48-item classification.

The observed avcodec DLL has no COFF symbols or debug sections. No new positive
per-candidate shipped-code attribution was established. Thus the final-output
classification for each row remains **uncertain**, with a narrower observed role
rather than an invented inclusion/exclusion. The previous eleven packages retain
their positive compiled source-path evidence and acquired-source status.
In particular, y4m cannot safely be dismissed as CLI-only: av-scenechange exposes
it in library APIs even with its binary feature disabled. Conversely, enabling
num-bigint through num-rational does not prove BigInt operations survive when
known encoder paths use Rational32.

### Source and permission decisions applying to every row

**Source:** all 48 exact archives are now held and checksum-verified (2026-11-24).
Retaining them supports a complete source handoff using the existing, unmodified
default-feature Cargo recipe: these are observed compile inputs, not unrelated
entries from a workspace lock.
The narrower legal minimum is not asserted to be 48. Existing LGPLv3 definitions
and incorporated GPLv3 section 1 cover the source needed to generate/modify the
covered object code, including relevant interface definitions and scripts, with
express exclusions for qualifying System Libraries and unmodified general-purpose
tools. Those exceptions are not inferred merely from package names. A stripped
DLL is insufficient to determine the smallest corresponding-source subset.

**Permission documents:** 94 original files are now collected (92 packaged and
two exact-commit profiling files). Their applicable source/runtime conditions
and final notice selection remain **unreviewed**, which is not a finding of 48
missing mandatory runtime notices. Preserve the original copyright/licence and
NOTICE files, then apply their actual terms. If we redistribute the broader build-input sources, their source-copy
permission conditions apply even where no code reaches the binary. Runtime
attribution is a separate question, conditional on incorporated material and the
exact terms. Generic MIT/Apache text or a different version is not automatically
adequate attribution. No missing copyright text or licence declaration was invented.

These source/permission decisions apply individually to every row below and are
also explicit fields in each JSON entry. The broader input collection is a
practical project check rather than a claim that the licences demand attribution
for every compiled dependency. It changes neither the build nor the release gate.
The existing primary texts used are the source-matched LGPLv3/GPLv3 documents
already indexed by original member and SHA-256 in `selected_notices`.

### Exact candidate register

The role analysis below is the **2026-11-23 snapshot**. References to absent
implementations describe that review's evidence, not today's source holdings.
All 48 sources are now held; no new linkage investigation was performed during
acquisition. Current archive/permission status and hashes are in each JSON entry
and `forty_eight_source_acquisition_2026_11_24`.

| Exact candidate | Observed route and classification | Supporting reason |
| --- | --- | --- |
| aligned 0.4.2 | Library route; final retention uncertain: `av_scenechange -> aligned` | Exact held av-scenechange source uses Aligned/A64 in src/analyze/inter.rs:3 and intra.rs:6, on its scene-analysis path. The aligned implementation itself is absent. Raw compile line 20846. |
| anstream 0.6.19 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20712. |
| anstyle 1.0.11 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstyle` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20691. |
| anstyle-parse 0.2.7 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> anstyle_parse` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20695. |
| anstyle-query 1.1.3 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> anstyle_query` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20700. |
| anstyle-wincon 3.0.9 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> anstyle_wincon` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20693. |
| anyhow 1.0.98 | Library route; final retention uncertain: `av_scenechange -> anyhow` | Held av-scenechange exposes anyhow results in src/lib.rs:90/138 and decoder.rs; these wrapper APIs are not proof that the C encoder calls them. av1-grain also references anyhow in the log. Raw compile line 20820. |
| as-slice 0.2.1 | Library route; final retention uncertain: `av_scenechange -> aligned -> as_slice` | Logged aligned library references as_slice. Its implementation and the exact aligned call sites are absent, so retained code cannot be established. Raw compile line 20797. |
| av-metrics 0.9.1 | CLI/default route; final retention uncertain: `av_metrics` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20877. |
| av1-grain 0.2.4 | Library route; final retention uncertain: `av1_grain` | Retained rav1e src/api/config/mod.rs:21 re-exports av1_grain; encoder.rs:93 stores GrainTableSegment; header.rs:839 uses film-grain parameters. Which grain parsing/generation subroutines reach the C API is not established. Raw compile line 20887. |
| cfg-if 1.0.1 | Library route; final retention uncertain: `cfg_if` | Retained rav1e src/lib.rs:71/82 uses cfg_if macros in library modules. Macro expansion is compile-time input; that does not prove separately retained cfg-if instructions or an attribution trigger. Raw compile line 20871. |
| clap 4.5.40 | CLI/default route; final retention uncertain: `clap` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20843. |
| clap_builder 4.5.40 | CLI/default route; final retention uncertain: `clap -> clap_builder` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20794. |
| clap_complete 4.5.54 | CLI/default route; final retention uncertain: `clap_complete` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20883. |
| clap_lex 0.7.5 | CLI/default route; final retention uncertain: `clap -> clap_builder -> clap_lex` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20778. |
| colorchoice 1.0.4 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> colorchoice` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20704. |
| console 0.15.11 | CLI/default route; final retention uncertain: `console` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20879. |
| core2 0.4.0 | Import disabled; final retention uncertain: `bitstream_io -> core2` | Held bitstream-io src/lib.rs:152-153, read.rs:13-14 and write.rs:13-14 guard every core2 import with not(feature=std). Its logged command at raw line 20839 enables std. No other logged parent references core2. It remains a compiled Cargo input, not a host helper; exclusion is based on positive cfg evidence, not binary-name absence. Raw compile line 20824. |
| crossbeam 0.8.4 | CLI/default route; final retention uncertain: `av_metrics -> crossbeam` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20836. |
| crossbeam-channel 0.5.15 | CLI/default route; final retention uncertain: `av_metrics -> crossbeam -> crossbeam_channel` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20828. |
| crossbeam-queue 0.3.12 | CLI/default route; final retention uncertain: `av_metrics -> crossbeam -> crossbeam_queue` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20826. |
| crossbeam-utils 0.8.21 | Library route; final retention uncertain: `av_scenechange -> rayon -> rayon_core -> crossbeam_utils` | Held rayon-core src/sleep/mod.rs:6 uses CachePadded; rayon-core and crossbeam-deque/epoch have prior shipped-DLL source markers. This supports a live threading route, not individual post-LTO provenance for crossbeam-utils. Raw compile line 20584. |
| either 1.15.0 | Library route; final retention uncertain: `itertools -> either` | Held rayon src/iter/extend.rs:5 and iter/mod.rs:84 use/re-export Either. The logged itertools 0.14.0 also depends on it. Exact retained instantiations are not available. Raw compile line 20669. |
| encode_unicode 1.0.0 | CLI/default route; final retention uncertain: `console -> encode_unicode` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20869. |
| fern 0.7.1 | CLI/default route; final retention uncertain: `fern` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20889. |
| is_terminal_polyfill 1.70.1 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> is_terminal_polyfill` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20710. |
| itertools 0.10.5 | CLI/default route; final retention uncertain: `av_metrics -> itertools` | The logged artifact-hash graph resolves this version only through av_metrics, which is referenced by the retained CLI source tree. Core rav1e activity/rdo use the separate itertools 0.14.0 artifact. No runtime exclusion is inferred from absent binary strings. Raw compile line 20852. |
| itertools 0.14.0 | Library route; final retention uncertain: `itertools` | For 0.14.0, retained rav1e src/activity.rs:14 and rdo.rs:17 use izip, encoder configuration uses its traits. Version 0.10.5 instead resolves through the separate av-metrics dependency; artifact hashes distinguish them. Raw compile line 20923. |
| lab 0.11.0 | CLI/default route; final retention uncertain: `av_metrics -> lab` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20854. |
| libc 0.2.172 | Library route; final retention uncertain: `libc` | Retained C API src/capi.rs:33-34 and x86 assembly wrappers use libc interface types such as ptrdiff_t/size_t. Type/ABI definitions are build source, not proof of retained libc machine instructions; no System Library exemption is inferred from the name. Raw compile line 20799. |
| maybe-rayon 0.1.1 | Library route; final retention uncertain: `rayon` | The root --extern rayon actually resolves to maybe-rayon 0.1.1, with threads/rayon enabled. Retained rav1e api/context.rs:31 uses its pool and encoder.rs:19 its iterators; the log resolves its rayon dependency to the held runtime crate. Raw compile line 20875. |
| memchr 2.7.5 | Library route; final retention uncertain: `av1_grain -> nom -> memchr` | Log routes include av1-grain -> nom 7.1.3 -> memchr. The bitstream-io -> core2 route is cfg-inactive, so it is not used as runtime evidence here. Missing grain/nom source and final linker evidence prevent a stronger conclusion. Raw compile line 20674. |
| minimal-lexical 0.2.1 | Library route; final retention uncertain: `av1_grain -> nom -> minimal_lexical` | Logged nom 7.1.3 references minimal_lexical through av1-grain; grain parsing need not be used by FFmpeg's C encoder. Exact implementations and retention evidence are absent. Raw compile line 20830. |
| nom 7.1.3 | Library route; final retention uncertain: `av1_grain -> nom` | This is nom 7.1.3 from av1-grain, not nom 8.0.0 passed directly to rav1e for CLI/test use. The two --extern artifact hashes and raw compile lines disambiguate them. Raw compile line 20834. |
| num-bigint 0.4.6 | Library route; final retention uncertain: `av_scenechange -> num_rational -> num_bigint` | Logged num-rational enables num-bigint and std. Held av-scenechange uses Rational32, not proof of BigInt use; av1-grain is another parent. Enabling the feature is insufficient to establish retained BigInt code. Raw compile line 20733. |
| num-integer 0.1.46 | Library route; final retention uncertain: `av_scenechange -> num_rational -> num_integer` | Logged num-rational references num_integer; held av-scenechange uses Rational32 in its analysis path. The exact generic implementations and final instantiations are not available. Raw compile line 20698. |
| once_cell 1.21.3 | CLI/default route; final retention uncertain: `console -> once_cell` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20873. |
| once_cell_polyfill 1.70.1 | CLI/default route; final retention uncertain: `clap -> clap_builder -> anstream -> anstyle_wincon -> once_cell_polyfill` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20687. |
| profiling 1.0.16 | Library route; final retention uncertain: `profiling` | Retained rav1e library code has profiling::function attributes. Log enables procmacros, but no profiling backend; neither no-op expansion nor retained runtime hooks can be proved without the exact profiling/procmacro source or expanded output. Raw compile line 20881. |
| stable_deref_trait 1.2.0 | Library route; final retention uncertain: `av_scenechange -> aligned -> as_slice -> stable_deref_trait` | Log route is av-scenechange -> aligned -> as_slice -> stable_deref_trait. These absent sources prevent deciding whether the trait is only a compile-time bound or contributes protected material to output. Raw compile line 20774. |
| terminal_size 0.4.2 | CLI/default route; final retention uncertain: `clap -> clap_builder -> terminal_size` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20770. |
| thiserror 1.0.69 | CLI/default route; final retention uncertain: `av_metrics -> thiserror` | The logged artifact-hash graph resolves this version through av_metrics. The retained core library and held av-scenechange instead use the separate thiserror 2.0.12 artifact. A compile-time Error derive input is not automatically an incorporated target-library implementation. Raw compile line 20840. |
| thiserror 2.0.12 | Library route; final retention uncertain: `thiserror` | Version 2.0.12 supplies the Error derive used by retained library configuration/partition types and held av-scenechange data/block.rs. The emitted implementation comes from a host proc macro; the target library's own retention is unproved. Version 1.0.69 instead resolves through av-metrics. Raw compile line 20841. |
| unicode-width 0.2.1 | CLI/default route; final retention uncertain: `console -> unicode_width` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20856. |
| windows-sys 0.59.0 | CLI/default route; final retention uncertain: `console -> windows_sys` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20611. |
| windows-targets 0.52.6 | CLI/default route; final retention uncertain: `console -> windows_sys -> windows_targets` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20607. |
| windows_x86_64_gnu 0.52.6 | CLI/default route; final retention uncertain: `console -> windows_sys -> windows_targets -> windows_x86_64_gnu` | The exact logged route is through a CLI/default-feature dependency, not one of the observed active library-source roots. Raw compile line 20585. |
| y4m 0.8.0 | Library route; final retention uncertain: `av_scenechange -> y4m` | Not safely excluded as CLI-only: held av-scenechange/src/lib.rs:28, decoder.rs:15 and src/y4m.rs expose Y4M decoding even with its binary feature off. Whether those auxiliary APIs survive FFmpeg's C-library link is unresolved. Raw compile line 20867. |

### Specific remaining evidence and one practical next step

For an exact minimum inclusion decision, inspect the now-held source for
implementation/cfg/macro expansion, and where needed obtain **same-build**
`librav1e.a`/rlibs or pre-strip debug/ThinLTO provenance together with libavcodec
linker-map/section-retention evidence. This would distinguish, for example,
auxiliary Y4M/grain-parser APIs from actual encoder entry paths. A rebuild with
different features or a missing string is not equivalent evidence. Final-link
artifacts of that specificity are not among the held materials. No repeated
broad package search will resolve this limitation.

The bounded acquisition recommended by the offline review is now complete.
It closes this batch's build-input collection gap without asserting the narrowest
runtime component set. Exact notice applicability and the other FFmpeg checks
below remain separate.

## Forty-eight known build inputs obtained - 2026-11-24

**48/48 original published archives were downloaded and matched their previously
recorded Cargo.lock SHA-256 checksums.** Exact-name local copies were checked in
project vendor staging and the standard Cargo archive cache; none was available
for reuse. No checksum or version substitution occurred. The archives total
**6,307,665 bytes** and remain unchanged under ignored
`packaging/vendor/redistribution/ffmpeg-48-20261124/`.

Each archive was checked for the expected package name/version and unsafe member
paths before copying permission files. Only regular files were copied; archive
links and scripts were not installed/executed. Download URLs, HTTP status/final
origin, measured hashes, manifest licence declarations, archive-member lists and
individual permission paths/hashes are in
`forty_eight_source_acquisition_2026_11_24` in `ffmpeg-materials.json`.

### Permission documents and the one resolved archive omission

- **92 packaged permission-related files** from 47 packages are retained unchanged
  under the new collection's `notices/` tree, including both supplied alternatives
  and accompanying notices where present.
- **profiling 1.0.16** declares MIT OR Apache-2.0 and links to LICENSE-MIT and
  LICENSE-APACHE in its README, but its published archive omits both documents.
  Its `.cargo_vcs_info.json` records commit
  `0ba524064aae5b4972e6be3424a2acb316f93ba3` of `aclysma/profiling` and subdirectory
  `profiling`. The exact commit's `profiling/Cargo.toml` matches the packaged
  `Cargo.toml.orig` **byte-for-byte**, supporting the version association.
- Retrieved the unchanged [MIT original](https://raw.githubusercontent.com/aclysma/profiling/0ba524064aae5b4972e6be3424a2acb316f93ba3/LICENSE-MIT)
  (SHA-256 `c8167fdeeed46d3f244d3f85c5bf998ce889343691c32be2c61a8bc4b5c08333`)
  and [Apache original](https://raw.githubusercontent.com/aclysma/profiling/0ba524064aae5b4972e6be3424a2acb316f93ba3/LICENSE-APACHE)
  (SHA-256 `10d30a673cd5e9349bdc02aeb48f14b3386d27d0da32df8f0a555d4aa16aa551`)
  into `profiling-upstream/`. They are identified as exact-commit recoveries,
  **not** misrepresented as packaged members or publisher-checksummed assets.
  Copyright text was preserved, never synthesized from author metadata.

There are **94 original permission documents**, comprising **39 distinct hashes**,
for this collection. **No source or permission-document collection gap remains
within these 48 inputs.** Final notice applicability is not certified merely by
collecting files. Their broader source distribution carries its own permission
conditions even when an input's code does not reach the runtime.

All **65 logged Windows-target registry input versions** now have matching
sources held (17 previously, 48 newly). This does not cover the entire host/workspace
lock or prove every input is present in the final DLL. The 19/28/1 role analysis
and final-contribution uncertainty are preserved. No Deno/yt-dlp investigation,
application change, package installation, build or release assembly occurred.

The existing 559-text partial `ffmpeg/LICENSES.txt` aggregate, its hash, the local
manifest and all completion/review flags remain unchanged. The 94 originals are
indexed separately pending final notice selection/staging; that is unfinished
review/assembly, not missing documents. The source-cache ZIP, saved build log,
earlier eleven crates/notices and unrelated work retain their original hashes.

The ten-package review is now complete as a review: five coverage questions
were resolved from held grants/headers and existing standard texts; the bounded
pass also resolved difflib. Six are now closed and four original notice questions
remain after the fixed retrieval pass. See [FFMPEG-COMPLETION.md](FFMPEG-COMPLETION.md) for
those packages, their now-established macOS-only target scope, the completed
lockfile/cc decisions, completed F2 runtime review and the staged F3 notices and remaining task F4.
Overall source/notice completeness and the release gate remain unchanged.

## Finite completion review - 2026-11-24

[FFMPEG-COMPLETION.md](FFMPEG-COMPLETION.md) is now the current completion
checklist. The detailed evidence is `ffmpeg_completion_review_2026_11_24` in the
JSON. It supersedes the previous broad four-question review list.

Completed conclusions supported by held evidence:

- Six vendor coverage questions are closed: selectors 0.40.0 (original MPL
  headers and held full text), both winapi architecture packages 0.4.0 and
  anes 0.1.6 (their explicit Apache grants and held full standard text), and
  mutants 0.0.4 (actual source copyright, MIT declaration and losslessly retained
  standard permission/disclaimer text), plus the original difflib 0.4.0 notice
  retrieved in the bounded pass. Its exact-manifest/unchanged-notice basis and
  source-tree identity limitation are documented in the checklist. No foreign
  copyright was substituted.
- The absent historical post-update Cargo.lock is not a standalone requirement.
  Captured lock, recorded input/version/checksum matrix and pinned update/build
  instructions provide an adequate handoff approach; do not claim the original
  file was recovered or that a regenerated lock was built/tested here.
- cc 1.11.1 is an observed unmodified host build helper, not target runtime code.
  Its source is optional useful preservation under the recorded GPLv3 section-1
  build-tool exclusion, rather than a required missing FFmpeg source package.
- The existing native shared-library mechanism provides the LGPL3 4d1 route,
  with notices and interface-compatible replacement/debugging rights preserved.
  No AudioScribe object-file kit is required just for subprocess invocation.
  Modified-DLL operation has not been manually verified in this review.
- A broader adequate source/notice collection is acceptable. Exact minimal
  crate attribution, an original lock, all host/test sources and bit-identical
  rebuilding are not introduced as additional release gates.

The current active task is F4 after F2 and F3 completion. F1's Windows-blocker interpretation was
closed by the subsequent positive target review:

1. **F1 - Closed as a Windows binary blocker:** objc_id 0.1.1,
   objc-foundation 0.1.1, block 0.1.6 and malloc_buf 0.0.6 are behind
   locale_config's explicit macOS target dependencies. Full incoming-edge and
   source cfg evidence plus the actual Windows parent build establish exclusion.
   Original notice availability remains a source-only consideration if the
   broader unmodified archive is distributed; carry that separately in F4.
2. **F2 - Complete at evidence-review scope:** exact Rust 1.99.1 standard-library
   commit/artifact links, official generated permission packets and exact missing
   notice supplements are collected. GCC 16.2.0 GPL/RLE3.1 and version-matched
   runtime file grants support applicability to the recorded process. See
   [FFMPEG-RUNTIMES.md](FFMPEG-RUNTIMES.md). No full compiler sources were required;
   collection is distinct from final notice staging or release approval.
3. **F3 - Complete at notice-content/staging scope:** `ffmpeg/NOTICES.html`
   consolidates 613 unique original payloads from 729 occurrences, preserving
   exact bytes, all origins and required credits with separate explanations,
   changes and replacement directions. Source access is explicitly provisional
   pending F4. The old partial aggregate remains preserved.
4. **F4 - Exact source handoff/staging:** the new checklist documents the finite
   84 original cache sources, main source, recipes/patches, 59 extra crates,
   version controls and upstream archive transformation. Prepare/check pinned
   clone/update working-copy overlays and source/change index before a separately
   authorized delivery assembly. Keep the complete-source placeholder unreviewed.

These distinguish missing notice/evidence from unfinished assembly/review.
No additional source package was discovered missing in this review. The current
inside-ZIP source policy is stricter than GPL6d's allowed companion-source-access
route; it remains unchanged. No AudioScribe public-release licence was selected.

**Subsequent target review:** all four unresolved original-notice cases are
macOS-only, not Windows binary blockers. Retain the original selected librsvg
archive and all supplied notices as a practical provenance-preserving design;
that is not independent legal clearance of missing source notices. F4 retains
that source-only interpretation. F2 and F3 are now complete within their scope;
F4 source handoff remains active. No maintainer contact or repeated
notice search occurred. Exact source/log/hash evidence is in
`four_package_target_scope_review_2026_11_24` and the completion checklist.

## F2 runtime evidence follow-up - 2026-11-24

[FFMPEG-RUNTIMES.md](FFMPEG-RUNTIMES.md) and
`compiler_runtime_permission_review_2026_11_24` record the completed review.
Rust commit `58cf8f9c35b355199727627d07ae34a4e2846d67` matches the distributed
avcodec source-path markers and official release manifest. Seventeen runtime
artifact IDs match the log and official Windows standard-library archive.
Both generated notice packets, supporting texts, eight notices from three exact
runtime packages, builtin/math licences and pinned compiler-rt credits are held.

GCC release `16.2.0` resolves to `78d4ac73dd391005b895a6148cd9831e28e1208b`.
Original GPLv3/RLE3.1 and four runtime file-licence witnesses support the recorded
ordinary GCC/Rust/LLVM pipeline's exception use. Marker/import evidence and static
link configuration are recorded without pretending to know every final routine.

Official binary archives were downloaded only as verified notice/provenance
carriers, never installed or executed; no full compiler sources were collected.
No exact F2 document or condition gap remains within its stated scope. The new
materials were separately indexed at F2 and are now included in F3. The old
partial aggregate and F4 source-only archive interpretation remain preserved;
only the FFmpeg notice role advances at F3. F3 is now consolidated/staged below; F4 remains. This is not overall FFmpeg
completion.

## F3 staged notice follow-up - 2026-11-24

**F3 complete:** staged `ffmpeg/NOTICES.html`, program path
`licenses/ffmpeg/NOTICES.html`, SHA-256
`be4cde271f1fa24a8f88c8350a9d4d06aa48fd788f423886de52aa9fc985a64f` (45,719,345 bytes).
It includes all verified original permission/credit material and exact tool
captures, with byte-identical-only deduplication and original-byte downloads.
Our explanation, source/patch change index and replacement instructions are
clearly separate. Every payload has an indexed hash and all provenance contexts.

The exact tools also identify `-lgomp`; the version-matched original GPL/RLE
header confirms applicability of the already-collected exception. No licence
text, dependency version or application/build behaviour was replaced.

Only the FFmpeg notice inventory role advances. The complete-source role remains
unreviewed; F4-dependent source directions are visibly provisional and no release
archive or complete-source archive was assembled. The old partial aggregate,
original cache/log/notices and unrelated work remain intact. Detailed staging,
file/payload hashes and coverage are in `notice_staging_review_2026_11_24`.

## Inventory outcome and checks

F4 now has an actual staged candidate folder, detailed in
[FFMPEG-SOURCE-HANDOFF.md](FFMPEG-SOURCE-HANDOFF.md): **469 files,
2,167,962,045 bytes**. All 84 recorded dependency archives and 59 additional crates,
FFmpeg source, recipes, patches, edits and notices are indexed and hash-verified.
Pinned working-copy overlays and source instructions are supplied; 13 control
tests and shell syntax checks pass, without a rebuild or lock regeneration.
The inventory's source role links the candidate/index, remains unreviewed and
does not pretend its planned source archive exists. The four macOS-only packages'
source-copy notice interpretation and approved final source payload/directions
still prevent F4 completion. Source integrity and F3 do not remove that caveat.
All original materials and unrelated work are preserved.

- The original source-cache ZIP is verified and recorded as downloaded/inspected.
- Main source, exact build recipes, documented dependency modifications, LAME SVN
  source and the captured librsvg vendor-source set are supported by evidence.
- All eleven confirmed missing source packages are now obtained and verified;
  their 17 permission files are recorded with original hashes. The aggregate
  contained 559 unique texts and remains preserved. The further 48 known build
  inputs and 94 original documents are now included with runtime supplements in
  the 613-payload F3 bundle. No collection gap remains within those 48.
- `ffmpeg_build_recipe` retains its reviewed status. The `ffmpeg` notice role
  is now **reviewed** for F3; `ffmpeg_corresponding_source` remains **unreviewed**. No arbitrary cache archive
  was renamed to fill the complete-source placeholder; the release gate is intact.
- Exact run/job identities, earlier access failures and the supplied raw log are
  recorded. Fresh rav1e update/compile versions are established; target/host
  source-coverage gaps remain distinct from proven shipped-component obligations.
- ZIP/inner-source hashes, metadata identities, notice hashes, source markers,
  inventory consistency and preservation checks are recorded in the evidence.
  Original ZIP hash is rechecked after inspection/acquisition. No application
  tests, live media downloads, rebuild, source compilation or release assembly
  were performed. The acquisition increment's archive/notice checks and
  preservation results are recorded separately from the initial cache inspection.

Unrelated files and the other redistribution roles are preserved. This increment
does not investigate or change Deno or yt-dlp.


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

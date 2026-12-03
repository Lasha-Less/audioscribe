# Windows-scoped librsvg source candidate

Review date: 2026-11-25. **Separate candidate only; not accepted into F4.**
The original archive, 2026-11-24 handoff and redistribution inventory are unchanged.

## Source-delivery assessment

Primary texts, taken unchanged from the held source-matched archives, are saved
with hashes under
`packaging/vendor/redistribution/ffmpeg-windows-source-review-20261125/primary-texts/`.

- [FFmpeg's exact GPLv3 text, section 1](https://raw.githubusercontent.com/FFmpeg/FFmpeg/f1acb0a2666c78d92688f4c3d2803a132f5590f6/COPYING.GPLv3)
  defines corresponding source in relation to generating, installing, running
  and modifying the object work, including control scripts. The LGPLv3 terms
  accompany the held FFmpeg source and F3 notices; this review does not change
  the selected distribution/licensing mechanism.
- [librsvg's exact LGPL-2.1 text, sections 0, 1, 2 and 4](https://raw.githubusercontent.com/GNOME/librsvg/0c074d0a25adefd65843067306f9bc1fb609f68f/COPYING.LIB)
  covers source, modules/interfaces and compilation/installation scripts, and
  requires preservation of notices and prominent dated changes when modified.
  librsvg 2.63.4 declares LGPL-2.1-or-later in its actual workspace manifest.
- The original **locale_config 0.3.0 LICENSE** expressly permits modification
  subject to retaining its copyright/permission notice. Its bytes, full source
  and all original credits remain in both the original vendor copy and new
  path-patch copy. This is that package's own grant, not a substitute notice
  for any of the four omitted packages.

**Established evidence:** the complete held lock/manifests and exact build job
place objc_id 0.1.1, objc-foundation 0.1.1, block 0.1.6 and malloc_buf 0.0.6 behind
locale_config's macOS-only branch. Neither the Linux build host nor Windows GNU
target selects that branch. No other incoming route was found. All required
Windows implementation source and build helpers are retained byte-for-byte.

**Interpretation, conditional:** omitting those unrelated platform implementations
can be consistent with supplying the complete sources required for the shipped
Windows object work. There is no established requirement here to distribute an
unchanged cross-platform cache merely because it was collected. However, sources
needed for Cargo resolution/build control still matter even if not compiled.
This approach cannot be accepted on target exclusion or archive hashes alone.
It must retain adequate real build inputs and workable controls. A modified
source candidate must also be identified as such rather than as the pristine
historical archive. This is not a finding that missing notice text has been found
or that preserving an intact archive cured the earlier source-copy question.

The project's stricter review gate and in-package source-delivery arrangement
remain unchanged. No licence text grants permission to weaken them, and none of
this chooses AudioScribe's own public-release licence.

## Actual candidate and exhaustive change record

Folder: `packaging/vendor/redistribution/ffmpeg-windows-source-review-20261125/`.

- `librsvg-windows-source-candidate.tar.xz`: **37,631,536 bytes**;
  SHA-256 `996ff23608cbc26420b90b1ce730f39fa6c4cd89f47d80f104394eb3ad67c20f`.
- Input: the original selected librsvg cache at commit
  `0c074d0a25adefd65843067306f9bc1fb609f68f`, SHA-256
  `58628fa669cda654477488b05599ba683f20e0a7ffb9884576a6f725ac976142`.
- `TRANSFORMATION.json`: every removed/retained/edited/added member, type,
  content hash, size and copy origin. `MANIFEST-CHANGES.patch` shows all manifest
  differences; `REVIEW.json` records original/candidate integrity and limitations.
- **36 entries removed**, exactly the four named package directories and their
  contents. **One original member edited**, the root Cargo.toml. **14 path-patch
  entries added**. The candidate contains **23,756 members** in total.

Root Cargo.toml has a dated comment, a workspace exclusion and an explicit
`[patch.crates-io]` entry for local locale_config 0.3.0. The added copy changes only
Cargo.toml and Cargo.toml.orig by removing the two macOS dependency declarations.
Its implementation and original licence stay unchanged. All retained original
registry vendor files, including locale_config and their `.cargo-checksum.json`
files, are untouched. The added path copy omits registry checksum metadata; the
original checksum file remains with the unmodified vendor copy.

This follows Cargo's documented distinction:
[source replacement expects matching source](https://doc.rust-lang.org/cargo/reference/source-replacement.html);
[`[patch]` supports an explicitly modified local dependency](https://doc.rust-lang.org/cargo/reference/overriding-dependencies.html).
No registry checksum was rewritten to disguise edited source. No package version,
Rust implementation, target feature or native build helper was changed. The root
Cargo.lock and original `.cargo/config.toml` remain exact originals. The retained
objc package and unrelated vendor trees are not pruned just to minimise size.

## Reproduce the transformation

Run from the repository root, choosing new output and record paths:

```powershell
.\.venv\Scripts\python.exe -B packaging\prepare_librsvg_windows_source.py `
  packaging\vendor\redistribution\sources\ffmpeg-source-handoff-20261124\originals\dependencies\99-librsvg_13350adcab840c02279f23f917e44cd2cd91dce9f2ddfe0d84370925c37c1eb3.tar.xz `
  NEW-CANDIDATE.tar.xz NEW-TRANSFORMATION.json `
  --expected-sha256 58628fa669cda654477488b05599ba683f20e0a7ffb9884576a6f725ac976142
```

The script reads archives without extracting or executing upstream files, verifies
package identities/input hash, preserves originals and refuses existing outputs.
The output tar's original members retain metadata/content except the declared
removals/root edit. A repeated synthetic transformation produced byte-identical
output; the actual candidate was exhaustively compared with its original. A
second full-size reproduction was not run, and cross-version Python/liblzma
compressed-byte reproducibility is not promised.

## Initial Cargo limitation (superseded by the checked follow-up below)

The exact saved log's line 47649 records
`cargo cbuild --locked --target x86_64-pc-windows-gnu --features avif -p librsvg-c`
with additional installation/static-library arguments. Lines 46258 and 46261
record Cargo/rustc **1.99.1**. `BUILD-EXCERPTS.txt` preserves these lines and the
original log's hash. Original source configuration replaces crates.io with local
`vendor`; both configuration and original lock are preserved.

**Tool limitation:** cargo, rustc and Docker are unavailable on PATH; the common
Rust/Cargo/Docker install locations inspected were absent. Windows has wsl.exe,
but `wsl --list --quiet` reports WSL is not installed. No package, toolchain,
container image or registry metadata was downloaded or installed.

`CARGO-CHECK.json` records `blocked_missing_tools`. No actual Cargo metadata,
Windows-target resolution, lock reconciliation or source build was performed.
The new `check_librsvg_windows_metadata.py` is a fail-closed checker for a future
extracted candidate in an **existing** pinned environment. It requires 1.99.1,
isolates CARGO_HOME, disables toolchain auto-installation and uses frozen/offline
metadata and normal/build dependency-tree checks for librsvg-c/avif/Windows GNU.
It does not run cbuild, build scripts or any dependency update command.

Cargo's [metadata documentation](https://doc.rust-lang.org/cargo/commands/cargo-metadata.html)
states that `--filter-platform` filters resolve output while package information
still includes other dependencies. Thus removal of four directories alone is
not sufficient evidence. The explicit local patch cuts their original macOS
manifest routes without falsifying registry source. Nevertheless changing a
package's source identity may require Cargo.lock reconciliation; the unchanged
historical lock is **not** asserted valid for this candidate. The frozen checker
will stop if reconciliation is needed, rather than silently updating versions.

Future check, after extracting this candidate separately in a suitable existing
environment:

```text
python packaging/check_librsvg_windows_metadata.py --source EXTRACTED_CANDIDATE --report NEW-CARGO-CHECK.json
```

An unsuccessful frozen check must be reviewed before explicitly reconciling a
new candidate lock. Preserve all retained name/version/checksum pins and document
the locale_config registry-to-path identity change and removal of unused lock
entries; do not refresh the full lock against current registry versions. Compare
the actual normal/build dependency graph with the original Windows inputs and
retain required host helpers. Metadata success would still not prove a rebuild
or source-delivery completeness by itself.

## Verification and exact remaining tasks

**Passed:** 10 focused transformation/metadata-guard tests; exhaustive comparison
of all real candidate members/hashes and removals; original lock/configuration,
notices, Meson/Cargo wrapper and helper preservation; 473 preservation-baseline
files unchanged, including the original cache ZIP, source handoff, inventory,
README and AGENTS. Mocked Cargo guard tests are not real Cargo resolution checks.

**To close the four questions:** review the candidate's source scope and delivery
adequacy using the successful Windows-target checks below and their stated host/
compilation limits. If accepted, do not include the original broader
librsvg archive inside the distributed source payload as well, since that would
reintroduce the four source copies. Preserve originals privately.

**Before F4 completion:** review/accept the candidate and its remaining limitations;
integrate the accepted derivative/change records into a new full source handoff
without replacing this task's preserved original; finalize/hash/review the source
payload inventory and source-access directions. The existing 84/59 collection
would then need an explicit exception mapping original librsvg to its reviewed
derivative. No flag advanced, release source archive assembled, download URL
invented, or successful rebuild claimed here.

## Checked offline reconciliation follow-up — 2026-11-25

The two already-downloaded official Windows components run as Cargo/rustc 1.99.1.
Startup and GNU target-cfg checks passed in the first isolated verification.
Its frozen metadata check stopped at the unchanged historical lock. That earlier
workspace and reports remain preserved. No Docker, WSL, linker, target standard
library, rustup or system installation was needed for these metadata checks.

The newly authorized reconciliation used another independent copy under
`packaging/vendor/cargo-check-1.99.1/reconcile-20261125/`. Cargo stayed offline
with a new local CARGO_HOME/temp/target directory and cleared compiler wrappers.
All commands used the existing absolute executable paths; PATH was unchanged.
Only Cargo.lock changed among the 21,048 source files in the new workspace.

The full textual difference is `reports/Cargo.lock.diff`; complete parsed
before/after package records and reasons are in `reports/lock-review.json`.
The Cargo log's "Adding locale_config" describes a source-identity change,
not a new version or upgrade.

| Package record | Exact authorized change |
| --- | --- |
| locale_config 0.3.0 | Registry source becomes the explicit local path patch. Its registry archive checksum no longer applies to that path record. Removes only objc/objc-foundation dependency references; lazy_static, regex and winapi stay unchanged. |
| objc-foundation 0.1.1 | Removed: its only route was locale_config's removed macOS dependency. |
| objc_id 0.1.1 | Removed: no remaining route through objc-foundation. |
| block 0.1.6 | Removed: no remaining route through objc-foundation. |
| malloc_buf 0.0.6 | Removed: no remaining route through objc. |
| objc 0.2.7 | Removed: orphaned by the removed macOS routes; this is a lock removal, not another source-package deletion. Its licensed vendor source stays retained. |

No name/version pair was added. All **355 other retained package records** are
identical, including **346 retained registry records and their exact checksums**.
The lock contains 356 package records after reconciliation, compared with 361
before. There are no unexplained lock changes.

- Original lock SHA-256:
  `c927ee202cec8128a8b0c0b32f9ddfdf780e78bc9eefa6a9e046957c648bf901`.
- Reconciled lock SHA-256:
  `ead9920366fee09a158983e5b26a0a7bfade135b1834697aa48eec31796aea7c`.

**Actual checks passed:** offline metadata reconciliation; repeat frozen metadata
for `librsvg-c`, `avif`, `x86_64-pc-windows-gnu`; frozen normal/build dependency
tree for the same selection. The frozen commands leave the reconciled lock
unchanged. The local locale_config path patch is active; all four excluded
packages are absent from the resolved Windows graph. The saved metadata contains
326 resolved nodes with no unexpected name/version pairs. Raw stdout/stderr,
exact arguments, exit codes and hashes are retained for each command. The
non-root fuzz-profile warning is nonfatal and unchanged.

These are real Windows-host Cargo checks, not mocked tests or a compilation.
They do not reproduce Linux-host build-script execution, native compilation,
binary equivalence or prove overall corresponding-source completeness. The
previous manifest/source-preservation evidence remains part of the review.
No further dependency or tool downloads occurred, and no source-package version
or implementation file was changed.

**Still pending:** user review/acceptance of the source derivative, dated change
record and reconciled lock; integration into a new full source handoff with an
explicit original-to-derivative archive mapping and reproducible lock overlay;
then final full-payload hashing/inventory review and source-access directions.
Do not ship the original broader librsvg archive alongside the derivative, since
that would redistribute the four omitted source packages again. The original
candidate archive and existing handoff were not replaced. F4 and overall FFmpeg
completion remain false; no release gate or acceptance flag advanced.

`reports/additional-disk-usage.json` records the measured extra logical/allocated
bytes for this new subtree, independently of the preserved previous usage report.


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

## Approved scratch cleanup — 2026-11-27

The user-approved A/C cleanup removed only the isolated Rust tools/downloads and
three disposable working copies, not source archives, handoffs or this review's
reports/locks/commands/transformation scripts. See APP-ONLY-BUILD.md for the exact
eight-path record and protection verification. The completed FFmpeg finding and
its retained archive hashes/review flags are unchanged.

Historical startup/target/metadata/tree commands refer to removed Cargo/rustc
1.99.1 paths. A future rerun requires restoring the two exact recorded components
and regenerating the appropriate source copy, including the applicable tested
lock overlay. `reconcile-20261125/reconcile.py` also needs `work/librsvg` restored;
the final checks need `final-handoff-20261125/source` regenerated. Keep the retained
reports (including Cargo.before.lock, Cargo.after.lock and Cargo.lock.diff) intact;
use a fresh workspace for any separately authorized rerun. No tool restoration,
download, metadata check, source rebuild or new completeness claim occurred here.

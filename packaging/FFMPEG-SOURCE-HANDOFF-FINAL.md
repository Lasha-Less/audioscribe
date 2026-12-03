# FFmpeg final Windows source handoff

Review date: 2026-11-25. **F4 and overall local FFmpeg preparation are complete.**
This is source/notice preparation, not an AudioScribe release, legal certification
or successful source rebuild. Other product/dependency release gates remain.

## Actual local payload and arrangement

- Complete source archive: `packaging/vendor/redistribution/sources/ffmpeg-complete-corresponding-source.tar.xz`.
- Archive size: **2,137,363,976 bytes**; SHA-256
  `5c14dd7ae04f7ece3beb5dcf1a3cac9889260cca815fefc8deea8bd7eaf9c591`.
- Expanded handoff: `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261125/`,
  **488 files, 2,188,037,331 bytes**.
- Source index SHA-256: `55a311fc63436e87b698d2e0a41a879f9b58ea34c6d1093f641d57f961228e2e`.
- File manifest SHA-256: `d24d54ac15411ef913e0a35828611212a44a636d7efa489350ca71634a6c05f9`.
- Final notices: `packaging/vendor/redistribution/ffmpeg/NOTICES-F4.html`,
  SHA-256 `274482ac96a30a188c443c0fc24fae4dfebb6b79a97a7a61416da828aa1645ce`.

The approved release layout now copies the source archive byte-for-byte to
`AudioScribe-RELEASE-ffmpeg-sources.tar.xz` beside the runnable ZIP. Its separately
recorded build-recipe input becomes `AudioScribe-RELEASE-ffmpeg-build-recipes.tar.gz`.
Notices stay in `licenses/ffmpeg/NOTICES-F4.html` in the program, with only our
source-access paragraph rendered for the release. `licenses/SOURCE-ACCESS.txt`
and `licenses/source-access.json` identify every matching companion, size, hash
and component mapping and give online/offline transfer directions.

Extract the source companion into a separate workspace, read README.md/BUILDING.md
and verify SOURCE-INDEX, FILE-MANIFEST and SHA256SUMS. Original in-program source
locations inside the unchanged archive describe the earlier staging arrangement;
the release-specific directions supersede those locations. No source/index,
permission content, archive hash or completed FFmpeg review is changed. No public
source URL or actual release set is represented as available yet.

## Accepted source scope and complete change record

The new source tree contains exact FFmpeg source and recipe snapshots, **83
unchanged selected dependency archives plus one explicit librsvg replacement**,
**59 original additional crates**, four original patches, 32 recorded source
changes, build/toolchain configuration, pinned controls and original permissions.
SOURCE-INDEX and metadata/original-to-replacement.json link each current input to
its origin, version/commit, actual path/hash and original counterpart. The cache
lookup fingerprint is labelled separately from the replacement's content hash.

The Windows-scoped librsvg derivative is accepted on the combined target/lock/
build-log, implementation/helper preservation, licence/notice and actual dependency
evidence. It omits objc_id 0.1.1, objc-foundation 0.1.1, block 0.1.6 and malloc_buf
0.0.6. The local locale_config 0.3.0 patch retains its own MIT grant and code,
removes only macOS manifest routes and uses the checked reconciled lock. No Rust
implementation or retained version was upgraded. Dated comments identify changed
manifests/lock without altering TOML semantics; AUDIOSCRIBE-SOURCE-CHANGES.md
identifies all source changes. Both transformation scripts and the exact lock
overlay are supplied; rebuilding the delivered source needs no private original.

The orphan objc 0.2.7 record disappears from the lock because its remaining
macOS routes were removed; its licensed source is still supplied. All 355 other
package records and 346 retained registry checksums remain identical. The source
archive contains no original broader librsvg archive or private full cache ZIP;
references to original hashes/package identities are provenance, not source copies.

The original MIT packets for the four omitted versions were not fabricated or
found. The source-only question is resolved for this delivery by actually excluding
those unused implementations, including nested copies, rather than claiming
archive integrity or root LGPL covers them. Source scope/permission reasoning is
in SOURCE-SCOPE-DECISION.md, based on held GPLv3 section 1, librsvg LGPL-2.1-or-later
and the exact platform/build evidence. Full existing runtime permissions, exception
texts, credits and replacement/debugging directions remain available. All **613
original notice payloads** are unchanged; only our explanatory directions changed.

## Verification and preserved originals

- All 488 payload paths, sizes, hashes and current indexed references verified;
  all 84 mapped dependency inputs, 59 crates, own sources and recipes accounted for.
- Recursive audit: **170 containers**, including **25 nested containers**,
  **189,512 entries** and **866 Cargo manifests**; no omitted package copies.
- Exact final derivative: both frozen Windows GNU librsvg-c/avif metadata and
  normal/build tree pass with Cargo/rustc 1.99.1; active local patch, exclusions and
  unchanged registry pins checked. Dated lock remains unchanged by frozen checks.
- Final transformation reproduced byte-for-byte. Full compressed source archive
  read back: every member/hash/length agrees with the staged payload.
- **19 packaging tests passed**, zero failures/skips. No full application-suite
  rerun was needed for source/notice-only preparation; application/build code is
  unchanged. Whitespace, inventory and preservation checks are recorded separately.

Original archives, first scoped candidate, historical/reconciled lock evidence,
verification workspaces, prior source handoff and original F3 notice bundle remain
outside this delivery and preserved. The inventory advances only completed FFmpeg
source/notice roles; all other dependency decisions remain unchanged.

## Remaining limitations

No full source rebuild, native compilation, Linux-host build-script execution,
byte-identical binary reproduction or modified-DLL operation was performed. The
review uses complete source/build/permission evidence as well as metadata; it
does not mark those manual checks passed. Independent release checks, final
program-folder/README inclusion, whole ZIP delivery validation and AudioScribe's
own licence remain separate release work. No exact FFmpeg material or source
delivery decision remains open within F1–F4. No program ZIP was assembled.

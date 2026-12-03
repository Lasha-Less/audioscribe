# FFmpeg F4: staged source handoff

Review: 2026-11-24. **The candidate folder is staged and integrity-checked;
F4 and overall FFmpeg preparation remain incomplete.** No source rebuild or
release assembly has been performed.

## Local staged materials

Folder: `packaging/vendor/redistribution/sources/ffmpeg-source-handoff-20261124/`.
It contains **469 files, 2,167,962,045 bytes (2.019 GiB)**, including:

- FFmpeg source commit `f1acb0a2666c78d92688f4c3d2803a132f5590f6` and complete
  build recipes at `c9fe5114060e507409f7ee07edfd82efaf25d767`.
- All **84** selected original dependency archives and **59** additional original
  crates, matched exactly to the existing component versions/snapshots and hashes.
- All four original patches, the **32** recorded source-edit references, original
  recipe files including `55-rustdedup.sh`, configure flags and build evidence.
- Captured rav1e lock, **120** observed registry input versions across host/target
  commands, known checksums, and two labelled source-build working-copy overlays.
- Unchanged F3 notice bundle and the recovered original profiling notice sidecars.
  Other packaged notices remain inside the original archives and F3's exact-byte
  permission-document downloads; no permission text was replaced.

`SOURCE-INDEX.json` links each component to its version or source identity,
origin, local path, size and SHA-256. `FILE-MANIFEST.json` covers every payload
file; `SHA256SUMS` additionally covers that manifest. Instructions and caveat are
in `README.md`, `BUILDING.md` and `SOURCE-ONLY-CAVEAT.md` inside the folder.
Their hashes and all staging details are recorded in
`ffmpeg-materials.json:source_handoff_staging_2026_11_24`.

The original `download-cache.zip`, all source archives, exact raw log and existing
F3 bundle remain unchanged. No original archive was renamed as complete source.
The ignored vendor staging folder is not Git staging or a published download.

## What the build directions establish

The hash-bound overlays use the supplied FFmpeg snapshot instead of cloning a
mutable branch, retain the recorded build date, and pin the three observed rav1e
updates: cc 1.11.1, find-msvc-tools 0.1.15 and new shlex 2.0.1. The embedded checker
requires the observed registry input versions/checksums in a future regenerated
lock. It does not claim that a historical updated lock has been recovered.

Instructions restore the 84 exact cache filenames and preserve all source edits,
patches, target settings, static-library transformations and original build
configuration. They identify the recorded dependency-image digest and toolchain
versions. The three source-control helpers work independently of AudioScribe's
application/package build code, which was not changed.

**Automated checks:** all 469 file paths/sizes/hashes and checksum references;
exact 84/59 component-set comparison; main source/recipe/four-patch identity;
all 32 original edit lines; 13 focused control tests; Bash syntax for both
overlays and Python syntax for their embedded checker. Tests include real overlay
application, idempotency, edit/cache conflicts, path safety, missing versions,
changed checksums and expected rejection of the captured pre-update lock.

**Not tested:** Cargo resolution/lock regeneration, Docker image availability or
construction, source compilation, matching rebuilt binaries, or modified-DLL
operation. A synthetic lock test is not a resolver or successful rebuild.
The directions do not promise a hermetic, offline or bit-identical reproduction.
cc 1.11.1 remains recorded optional host-tool source preservation, not a new
mandatory input. The historical updated lock remains unnecessary as a particular
file if equivalent adequate inputs/controls are supplied; their actual rebuild
has not been demonstrated here.

## Exact unresolved source-only issue

The original librsvg archive still contains **objc_id 0.1.1,
objc-foundation 0.1.1, block 0.1.6 and malloc_buf 0.0.6**. The existing complete
lock/manifests and exact job establish that these are behind a macOS-only branch,
not Windows binary inputs. Their original exact-version MIT copyright/permission
packets remain unidentified. An intact archive preserves what upstream supplied,
but neither integrity nor F3 completion resolves the source-copy permission
interpretation. librsvg's root licence is not substituted for theirs.

**Recommended next approach for review:** prepare a deliberately Windows-scoped
librsvg source derivative that omits only these four positively excluded source
packages, preserves the original privately, and documents each removal. Before
accepting it, check Cargo registry/lock metadata resolution and adequacy of the
build directions. Simply deleting vendor directories and promising an offline
build is insufficient. No filtering has been implemented. Alternatively, a
supported permission review/clarification for conveying the intact broader
snapshot could settle the issue; no new notice search/contact was undertaken.

## Inventory and delivery still pending

The `ffmpeg_corresponding_source` inventory entry now links the real staged
directory, source index, file-manifest hashes and size, while retaining
`reviewed: false`. Its planned single-file archive path is still absent and its
archive hash remains null. An index-only file is not offered as complete source.

After resolving the source-only approach, finalize the approved complete source
payload for the existing single-file staging mechanism, verify its archive hash,
review that role and finalize F3's provisional source-access directions. This is
procedural work still to do, distinct from missing known source archives.
The present distribution plan still requires sources under `licenses/sources/`
with the program folder. No public source URL is invented and no gate is relaxed.
F3's already-reviewed notice bundle stays unchanged and explicitly provisional
about final source access. No source archive or release ZIP was assembled here.

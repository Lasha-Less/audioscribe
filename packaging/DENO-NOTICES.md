# Deno 2.9.8 dependency-notice follow-up

Date: 2026-11-20. **Deno is retained. No Node substitution is proposed or implemented.**
The bundled runtime remains the official Windows x64 Deno 2.9.8 executable.
This increment concerns attribution materials only; no runtime, application,
build behavior or release gate has changed.

## Two-package follow-up — 2026-11-23

Only dlopen2 0.6.1 and fqdn 0.5.2 were investigated in this follow-up. Both have
versioned source-path evidence in the shipped Windows executable. The results
concern attribution coverage, not whether a particular download exercises the
code. Deno and all other dependency versions remain unchanged.

**dlopen2 0.6.1: resolved.** Its unchanged MIT copyright/permission notice is now
retained at `deno/resolved-notices/dlopen2-0.6.1/LICENSE` within the ignored local
redistribution tree and included in the partial aggregate. SHA-256:
`39fa265207450e77c62e90c5594a06c085b655d8374c7ced4bf7894b6bd95dd2`.
The original Szymon Wieloch, Ahmed Masud and OpenByte copyright statements were
preserved; none were constructed from package-author metadata.

The notice comes from the [upstream 0.6.1 version-bump commit](https://github.com/OpenByteDev/dlopen2/commit/8580a7c1eafad6507b6c5fd37cb2e404af7e214d),
at [its exact LICENSE path](https://raw.githubusercontent.com/OpenByteDev/dlopen2/8580a7c1eafad6507b6c5fd37cb2e404af7e214d/LICENSE).
The raw download matches the same file in that commit's source archive
byte-for-byte. Its manifest declares 0.6.1; the published Cargo.toml.orig, README
and all 38 source/example/test files (including 25 source files) match that
commit after **only CRLF/LF normalization**. Original archives and notice bytes
were not normalized or edited. The commit slightly postdates the registry
publication timestamp; matching is established by content comparisons rather
than timestamps or an assumed release tag.

**fqdn 0.5.2: unresolved.** Its publisher-checksummed source archive contains MIT
declarations but no full copyright and permission notice. The recorded publication
commit's complete file tree also has no licence file; its Cargo.toml matches the
published Cargo.toml.orig after newline normalization and declares 0.5.2. The
published `.cargo_vcs_info.json` marks the working tree dirty, so this does not
assert that every published file equals a clean commit checkout.

Exact attempts, responses and hashes are recorded in `two_gap_followup_2026_11_23`
in `deno-notice-materials.json`, including:

- [Published fqdn 0.5.2 archive](https://static.crates.io/crates/fqdn/fqdn-0.5.2.crate),
  SHA-256 `886ac788f62d16d6b0f26b2fa762b34ef16ebfb4b624c2c15fbcadc9173c0f72`.
- [Recorded commit tree](https://api.github.com/repos/Orange-OpenSource/fqdn/git/trees/a23fef8570522a3b98a79afc45322d6487166cd9?recursive=1)
  and [Cargo.toml](https://raw.githubusercontent.com/Orange-OpenSource/fqdn/a23fef8570522a3b98a79afc45322d6487166cd9/Cargo.toml).
- Upstream tags metadata returned an empty list. The earlier twelve exact-commit
  candidate licence/notice URLs and their 404 results remain recorded; those
  failed requests were not repeated. Published source-file contents were also
  inspected, rather than relying only on the absence of a LICENSE filename.

No different version, current-branch licence, generic MIT template or invented
copyright was substituted. No maintainer was contacted. The specific outstanding
fqdn material is its applicable copyright/permission notice, or an authoritative
version-matched statement establishing the attribution terms.

The broad unresolved-candidate list is now **56**, after removing only dlopen2.
This is not a count of missing notices in the shipped runtime. All other coverage
questions remain open; `deno_third_party` stays **unreviewed** and the release gate
is unchanged. The follow-up records original/source hashes and the 38-file
comparison. No application tests, rebuild, archive assembly, commit, push or
publication occurred.

## Version matching and collected coverage

`deno-notice-materials.json` records the full bounded collection, original URLs,
publication metadata, file hashes, successful requests, failed requests and
explicit unresolved coverage. Local inputs are kept under the Git-ignored
`packaging/vendor/redistribution/deno-notices-20261120/` directory.

The evidence chain is:

- The existing official Deno 2.9.8 Windows ZIP matches the pinned publisher hash;
  its executable matches the shipped `tools/deno.exe` byte-for-byte.
- The versioned Deno source archive supplies Cargo.lock, first-party notices,
  npm packaging instructions and rust-toolchain.toml. Its measured archive and
  lockfile hashes are recorded. The runtime previously reported V8
  15.0.245.2-rusty and TypeScript 6.0.3.
- Cargo.lock selects rusty_v8 150.4.0. Its source metadata pins V8 commit
  `ac1e23989121713ca642f6650b34deff7b686896` and the V8 submodule revisions used
  for the additional notices. This is stronger provenance than current-branch
  notices for unrelated versions.
- All **1,048 registry packages** in Cargo.lock were downloaded from the official
  crates.io distribution service and checked against the lockfile's exact SHA-256.
  Source archives were inspected, not installed or executed; only notice files
  were retained. The wider workspace also contains 82 first-party/path packages,
  covered at project level by Deno's collected MIT text and retained separate
  notices where supplied. A project's MIT text does not override vendored terms.
- This deliberately includes other-platform, development and build dependencies.
  No effort was spent deriving a minimal Windows runtime graph, and listing a
  component does not assert that it is linked into the executable.

The initial archive pass found 1,674 candidate files. Five source-code filename
matches (`copying.rs`, `copying-phase.cc`, etc.) were excluded from the selected
notice text; an AUTHORS file alone was not accepted as licence coverage.

In the initial collection, of 116 packages with no packaged candidate notice, exact publication-commit
requests supplied notices for 62. The bounded upstream pass made **741 requests**,
retrieving **102** notice texts, including the V8 tree, V8 submodules and Rust
toolchain references. Those 661 unique selected notice byte sequences remain retained
with all source/package associations. Identical texts appear once in the combined
UTF-8 notice file; original bytes and hashes remain available separately.

The declared Rust toolchain is 1.95.0, and its versioned COPYRIGHT/MIT/Apache texts
were collected as broader references. This is not independent measurement of the
compiler actually used by the official Deno build.

Previously collected Deno MIT, rusty_v8 MIT, V8 BSD, ICU/Abseil, TypeScript 6.0.3
licence/third-party notices and Deno Node/Undici/WebGPU notices remain included.
The resulting **partial** combined file is about 2.68 MB. It is not a source
archive and does not claim all its terms apply to the runtime as a single work.

## Applicable requirements and primary sources

| Material / terms | Requirement relevant to this collection |
| --- | --- |
| [Deno MIT](https://github.com/denoland/deno/blob/v2.9.8/LICENSE.md), and other MIT components | Retain the copyright and permission notice. Deno's MIT text alone does not supply every dependency's attribution. |
| [Version-matched V8 BSD text](https://github.com/denoland/v8/blob/ac1e23989121713ca642f6650b34deff7b686896/LICENSE) and other BSD components | Preserve the applicable copyright, conditions and disclaimer in binary-distribution documentation/materials; observe non-endorsement clauses. V8 explicitly excludes externally maintained libraries from its own blanket licence. |
| [Apache 2.0, section 4](https://www.apache.org/licenses/LICENSE-2.0) | Supply the licence and applicable upstream NOTICE attribution; preserve required notices and mark modifications where applicable. Include LLVM exceptions when those are part of the grant. A bare SPDX expression is not a replacement for the text. |
| [Unicode licence](https://www.unicode.org/license.txt) | Retain the applicable copyright and permission notice with the data/software or accompanying documentation. Collected versioned texts, rather than today's mutable text, are the actual notice inputs. |
| [CDLA-Permissive 2.0, section 2.1](https://cdla.dev/permissive-2-0/) | Make its agreement text available when sharing covered data. The broader locked set includes data packages under these terms. |
| ISC, Zlib, Boost and other packaged terms | Retain their actual component texts and any required attribution; conditions differ. Dual-licence expressions are alternatives where stated, not a reason to discard copyright notices. |
| [MPL 2.0, sections 3.2 and 3.4](https://www.mozilla.org/en-US/MPL/2.0/) | If covered code is distributed in executable form, retain applicable notices and inform recipients how to obtain its covered source. Collecting a licence text alone is not proof of source-access fulfillment. |

The broad lockfile includes MPL-declared cooked-waker 5.0.0, cssparser 0.36.0,
cssparser-macros 0.6.1, dtoa-short 0.3.5 and smartstring 1.0.1. Their source URLs
and hashes are recorded in the package index; no conclusion is made that all five
are linked into this Windows executable. Any applicable source-access obligation
must be reflected in the eventual release arrangement, separate from this notice
collection. This work does not assert that every dependency is permissive.

A minimal SBOM and full source for every Rust workspace package are not blanket
MIT/BSD/Apache notice requirements. The current inability to close attribution
is a missing-text/coverage problem, not a demand to prove the smallest graph.

## Specific remaining gaps and attempted sources

**The `deno_third_party` inventory role remains `reviewed: false`.**

1. **56 locked packages remain without retrieved licence/copyright coverage.**
   Their exact IDs, declared terms, archive checksums, publication commits where
   supplied and every attempted URL/status are in the catalogue's `coverage_gaps`.
   The initial 57-candidate list was reduced only by the dlopen2 resolution above.
   It also contains candidates with only source filename matches or an AUTHORS file. Examples
   potentially relevant to Deno include deno_core_icudata 0.77.0,
   deno_native_certs 0.3.0 and deno_tunnel 0.8.1, plus numerous SWC packages.
   Windows inclusion is not established for the whole list, so **56 is not a count
   of proven missing Windows runtime notices**. Package names alone do not prove exclusion.
2. **Four pinned V8 submodule roots yielded no candidate notice:** dragonbox,
   Jinja2, partition_alloc and the Chromium Rust subtree. Exact revisions and
   attempted licence filename URLs are recorded separately. They need applicable
   notice text or documented coverage by an already collected broader notice;
   their inclusion in the Windows runtime was not assumed. Failed root lookups
   do not prove that no notice exists elsewhere in those repositories.
3. **Native/generated attribution coverage is not established merely by finding
   a crate licence.** Packaged nested notices were retained, including notices
   from native dependency trees. A suitable upstream aggregate or confirmation
   that those collected texts cover the native/generated runtime portions is
   still needed before declaring the full role complete. For example, ICU data
   coverage must be resolved together with the deno_core_icudata gap, rather than
   treating the crate's MIT identifier as the Unicode-data notice.

Attempted official sources were tightly bounded to the Deno release ZIP/assets,
versioned source, the official crate archives, publication-commit repository
notice filenames, and pinned V8 tree/submodule notice files. The 56 release assets
contain no identified notice/SBOM bundle. The versioned npm publishing script
copies the first-party licence for the wrapper but does not stage an aggregate
dependency notice for the platform package. The npm version metadata request
returned 404. The attempted V8 `tools/generate_licenses.py` path also returned 404;
its existence was not assumed after that result. Missing notices were **not**
replaced with a current main-branch licence or invented copyright statements.

The next material needed is a version-specific upstream notice collection that
covers these identified gaps, or the missing component texts at the recorded
versions/commits. No request to maintainers was sent. Further lookups stop here
for this increment rather than broadening into unrelated runtime alternatives.

## Inventory and verification

The partial `deno/THIRD-PARTY-LICENSES.txt` has a measured hash in the local
manifest, the cross-tool catalogue, and the Deno-specific catalogue. Its incomplete
header is retained and `reviewed` stays false. Other role decisions are unchanged.
The release ZIP gate remains closed. No legal certification is claimed.

Automated checks passed for all 1,048 lockfile archive checksums during the initial
collection and 1,674 retained candidate-file hashes. The two-package follow-up
rechecks the current 662 unique selected notice hashes and 103 successful upstream
notice hashes. The lockfile matches the versioned source
archive; the combined UTF-8 file and its manifest/catalogue hashes agree.
Cross-tool inventory checks also passed, including all eleven shipped tools'
match to the original publisher-hash-checked artifacts. The unchanged real gate
rejected the inventory before writing output. Existing README, AGENTS, packaging
instructions and top-level notice edits were preserved byte-for-byte.
No application suite, GUI manual verification, build or ZIP assembly was run.
Clean-Windows/font verification remains pending.

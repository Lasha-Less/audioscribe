# yt-dlp redistribution completion checklist

Review date: 2026-11-25. Scope: the existing **2026.10.26 Windows x64
standalone executable**, not AudioScribe's own Python or build environment.
FFmpeg remains closed; no Deno review was performed. This is an evidence review,
not legal certification, a rebuild, or release approval.

## Exact executable and evidence

`packaging/vendor/yt-dlp.exe` and `dist/AudioScribe/tools/yt-dlp.exe` both hash to
`f5389d3698ecde4ef06f4e6b1ce0294fe9ac1396228c8990b8d3416d6d177a7d`, matching
the pinned official release artifact. Static frozen-code constants identify
yt-dlp 2026.10.26, commit `c91f8de0bfb3577894abad716eaaa01659e6bd14`, and
yt-dlp-ejs 0.8.0. No frozen module was imported or executed.

Local evidence is under the ignored folder
`packaging/vendor/redistribution/yt-dlp-review-20261125/`:

- `review.py`: repeatable static inspection using the already installed build
  environment's PyInstaller archive reader and pefile. Run with
  `.\.venv-build\Scripts\python.exe -B packaging/vendor/redistribution/yt-dlp-review-20261125/review.py`.
- `evidence.json`: all 153 archive entries, 119 native-file hashes/imports/version
  resources, frozen module names/version constants, input hashes and comparisons.
- Fifteen original archive members, preserved byte-for-byte, including Python's
  Windows dependency pins and CRT conditions, Expat's permission text,
  PyInstaller's licensing/exception text, and EJS build recipes/lock.
- `core.min.js` and `lib.min.js`: actual embedded EJS scripts with original
  versioned dependency banners, not reconstructed licence text.

The tracked summary is `yt-dlp-materials.json`; original origins remain in
`redistribution-materials.json`. Review output hashes establish local integrity;
they do not turn tag downloads into independently publisher-signed artifacts.

## Reviews supported and closed by held materials

1. **Executable identity:** pinned vendor and distributed hashes agree. Embedded
   notice SHA-256 is
   `5b7bc105c562b81b90d1a2cd5a8cc8b336ee107ae0ae81ce58450cd8b1bc2ad4`.
2. **Python dependency source availability:** all thirteen exact sdists below
   are present and rechecked against the recorded download hashes and the held
   version-specific PyPI metadata's published SHA-256. Their original extracted
   permission files are present. This closes archive acquisition, not final
   consolidation of every nested native notice.
3. **cffi Windows source availability:** cffi 2.1.1 contains
   `src/c/libffi_x86_x64/`, including `win64.asm`, its object file and C sources.
   Its `setup.py` explicitly uses that directory for MSVC x64. The shipped
   `_cffi_backend.cp314-win_amd64.pyd` does not import CPython's `libffi-8.dll`.
   Do not conflate this vendored implementation with CPython's separate
   libffi 3.4.4. The former's exact identifier is the vendored source in cffi
   2.1.1; no unsupported standalone libffi version is assigned to it.
4. **PyCryptodome source availability:** pycryptodomex 3.24.1 is confirmed by
   frozen constants and its Cryptodome extension modules. Its held sdist contains
   the `src/` implementation, `src/libtom/`, build script and original licence.
   No external cryptography source download is established as missing here.
5. **curl native source coverage:** the shipped DLL is byte-identical to the
   official libcurl-impersonate 2.3.1 Windows x64 bundle. All nine native sources
   selected by its CMake recipe are held, as are its patches, Windows build
   instructions and ten original permission documents (including c-ares).
   Eight archives additionally match the recipe's SHA-256 directly. BoringSSL
   is the recorded tar.gz of the same exact commit; the recipe fetches a ZIP,
   so its archive hash intentionally differs. This is NOT a failed checksum
   being waived. Repack instructions must preserve this distinction (Y3).
6. **EJS attribution availability:** the actual `lib.min.js` banner supplies
   Meriyah 6.1.4's ISC copyright/permission and Astring 1.9.0's MIT
   copyright/permission. The EJS package lock agrees. These notices are already
   held; another search for their copyright wording is unnecessary. The Y1
   follow-up below also closes preferred-source acquisition.
7. **Expat source availability:** CPython 3.14.10 includes Expat **2.9.0**,
   `Modules/expat/COPYING`, the implementation and `PCbuild/pyexpat.vcxproj`;
   `pyexpat.pyd` is actually shipped. No separate Expat archive is required
   merely to duplicate this held source tree.

| Python distribution | Exact version | Binary connection |
| --- | --- | --- |
| brotli | 1.2.1 | Frozen `brotli`, `_brotli.cp314-win_amd64.pyd`; Windows dependency lock |
| certifi | 2026.10.23 | Frozen version constant and shipped `cacert.pem` |
| cffi | 2.1.1 | Frozen version and `_cffi_backend` |
| charset-normalizer | 3.5.2 | Frozen version and `cd`/`md` extensions |
| curl_cffi | 0.17.0 | Embedded dist-info metadata, `_wrapper.pyd` and matched curl DLL |
| idna | 3.20 | Frozen `idna.package_data` version |
| mutagen | 1.48.1 | Frozen version tuple |
| pycparser | 3.11 | Frozen modules and applicable Windows dependency lock |
| pycryptodomex | 3.24.1 | Frozen Cryptodome version tuple and native modules |
| requests | 2.34.2 | Frozen version constant |
| urllib3 | 2.8.0 | Frozen version constant |
| websockets | 17.3 | Embedded dist-info metadata and speedups extension |
| yt-dlp-ejs | 0.8.0 | Frozen version constant and embedded solver scripts |

## Finite remaining checklist

Do not expand this into collection of every build-time package. The component
lists below bound each review. A newly demonstrated discrepancy must be recorded
explicitly rather than silently extending the requirements.

| ID / component and version | Missing material versus unfinished review | Evidence connecting it to this executable | Practical closure |
| --- | --- | --- | --- |
| **Y1: Meriyah 6.1.4; Astring 1.9.0**, inside EJS 0.8.0 | **Complete: preferred source and build configuration acquired.** Original npm packages match the held EJS SHA-512 integrity values. Matching upstream revisions, notices and build scripts are held; see the follow-up below. | Actual embedded JS banner and EJS lock; exact npm metadata `gitHead`; identical published/upstream manifests and licence bytes. Astring's published `dist/astring.mjs` is identical to upstream editable source. | Include these unchanged archives and build instructions in Y7. No further component-source search needed. Meriyah's absent historical build-tool lock is a reproducibility limitation, not a missing editable implementation. |
| **Y2: mpdecimal 4.0.0**, CPython 3.14.10 Windows `_decimal` | **Complete: exact recipe-selected source and original permissions held.** Official release SHA-256 verified; all 142 CPython archive files match the official Git tree; the sole addition to upstream is CPython's README. | Recorded Windows pin/fetcher/project, signed-tag metadata, source headers identifying 4.0.0, and a 4.0.0 literal beside the shipped `_decimal.pyd` version-export name. | Include the unchanged archives, permission documents and recipe mapping in Y7. No implementation patch is required. Preserve the documented stale `ClInclude` entry and rebuild limitation below. |
| **Y3: CPython 3.14.10 native build inputs and curl-impersonate 2.3.1 native recipe** | **Complete for bounded source/build-instruction mapping.** All 18 native roles are mapped; the [pinned OpenSSL reconstruction](openssl-reconstruction/README.md) preserves the original project and changes only the licence-copy input, with a reproducible generator, diff, source pins and static checks. | Historical x64 target/options, held naming/template/build rules, exact source/archive hashes, one-item XML/byte diff and generator/patch checks. No configuration or compilation occurred; actual producer invocation/toolchain remain unknown. | Preserve all mapped originals, notices and the labelled reconstruction in Y7. Y4–Y7 and release-role review remain separate. Byte-identical rebuild/original environment recovery is not claimed or required to close this scoped mapping task. |
| **Y4: Microsoft VCRUNTIME 14.51.36247.0; UCRT/API-set 10.0.26100.1742 family** | **Incomplete: three bounded conditions remain.** [Microsoft runtime review](YT-DLP-MICROSOFT-RUNTIMES.md) collects primary grants/use terms/redist lists. It separates 2 VC runtime files from 43 UCRT/core/CRT candidates. Exact acquisition/grant chains, four unmatched forwarder filenames and downstream protective terms remain unestablished. | All 45 actual embedded hashes/versions verified. Python's CRT notice is already embedded. Published SDK x64 list matches 39/43 non-VC names; the four absences are not declared illegal. Standalone runtime EULA grants use, not redistribution; licensed VS/SDK grants are separate and conditional. | Resolve Y4-V/Y4-U through upstream runtime acquisition/redist-path and matching small licence/manifest evidence; then decide/document Y4-T's recipient terms packet. Do not install an SDK, assume personal paid VS entitlement is necessary for an authorized downstream route, or claim that attribution alone establishes permission. |
| **Y5: cffi 2.1.1 vendored ffi; PyCryptodome 3.24.1; CPython 3.14.10/native components above; EJS 0.8.0; curl native components above** | **Final notice review/staging unfinished**, not a general absence of permission documents. Forty-seven existing yt-dlp notice files rehash correctly; original source headers also carry copyright statements. The combined notice still declares itself incomplete. | Embedded module/native inventory; source headers; embedded aggregate; exact curl bundle's ten notice files; EJS banner. cffi's root MIT-0 expressly defers to individual exceptions, and its vendored ffi files contain MIT copyright/permission headers. | Consolidate original applicable texts/credits, retaining broad version-matched notices where adequate. Include cffi ffi file-specific copyrights, relevant PyCryptodome source credits, Expat COPYING, zstd and Microsoft conditions after Y2–Y4. Do not synthesize missing notices or delete distinct copyright statements as duplicates. |
| **Y6: yt-dlp's PyInstaller 6.22.0 bootloader/runtime hooks and build-tools classification** | **Exception/build review unfinished.** Source, upstream build workflow and COPYING are held; the original COPYING/bootloader exception is now extracted. This is separate from AudioScribe's PyInstaller 6.22.3. No full compiler source requirement is established. | Versioned Windows x64 lock names the exact custom 6.22.0 wheel; workflow builds a MinGW GCC bootloader. Comparing the held sdist's prebuilt `run.exe` `.text` with actual yt-dlp gives different hashes: it does not identify that prebuilt as the shipped bootloader. Frozen runtime hooks are actually present. | Record use of the supplied bootloader source/workflow and exception; classify Apache runtime hooks and any embedded compiler-runtime obligations using held sources/imports. Do not infer the GCC version from another tool or require byte-identical rebuilding. Build-only packages need no separate runtime notice simply because they appear in a lock. |
| **Y7: combined yt-dlp 2026.10.26 corresponding-source delivery and final role hashes** | **Delivery artifact and local instructions missing; final review unfinished.** `sources/yt-dlp-complete-corresponding-source.tar.xz` is absent; its inventory hash is null and review false. Notices role also remains false. | GPLv3+ standalone combined-work licensing; current source role and separate companion-asset release gate. | After Y1–Y6, stage a broader verified source handoff with original archives, patches/recipes/locks, source index, changes statement and practical build steps; verify paths/hashes, preserve original permission bytes and produce the declared companion only in an authorized assembly increment. Then review both yt-dlp roles. No published URL is invented here. |

For Y3, zlib 1.3.1 is also already held through curl if a Python project needs it;
the Windows project settings must determine use, not the presence of an unused
property. Tcl/Tk, readline, ncurses and platform-optional Python packages are not
new source requirements merely because a cross-platform notice/lock mentions them.
Retaining broader original notice collections is acceptable; claiming runtime
inclusion requires the applicable build/module evidence.

## Requirements versus project preferences

- [Versioned yt-dlp licensing guidance](https://github.com/yt-dlp/yt-dlp/blob/2026.10.26/README.md#licensing)
  describes the standalone combined work as GPLv3+. Held `GPL-3.0.txt` sections
  1 and 6 require corresponding source, including scripts controlling compilation
  and installation, under an applicable delivery arrangement. Preferred source
  is different from generated/minified code. General-purpose tools and System
  Libraries have defined exclusions; they are not blanket exclusions for every
  DLL bundled by a packager.
- MIT/ISC/BSD permissions require the specified notices; Apache terms also govern
  licence/NOTICE/changes handling where applicable. These texts are held in the
  exact upstream sources/embedded notice. certifi 2026.10.23's MPL-covered
  material must retain the source/licence access required by its original terms.
  A broader corresponding-source collection may cover this without a separate
  minimal-source investigation.
- [PyInstaller's licensing explanation](https://pyinstaller.org/en/stable/license.html)
  is consistent with held **6.22.0 COPYING.txt**: its bootloader exception permits
  combined distribution without PyInstaller's GPL imposing additional restrictions
  on that combination. Providing its source/COPYING is useful project evidence,
  not automatically a separate obligation to ship all PyInstaller build dependencies.
  Actual Apache runtime-hook terms remain applicable.
- Our reviewed-role flags, locally measured archive hashes, explicit exact-input
  mapping and companion manifest are **project release checks**, not a claim that
  each licence prescribes SHA-256, one archive format, an offline compiler SDK,
  a full rebuild, or proof of the smallest possible source set. Do not weaken
  those checks to pass the gate. No successful rebuild or legal certification
  follows from archive inspection.

GNU's live licence page timed out during the initial review; the previously
collected original GPLv3 text was used. That inspection downloaded no archives.
The subsequently authorized Y1 acquisition is recorded below.

## Y1 follow-up: preferred sources acquired

Both source gaps are closed. Downloads and original documents are in
`packaging/vendor/redistribution/yt-ejs-source-20261125/`. `source-evidence.json`
records original URLs, SHA-256 hashes, exact SRI values, component-to-commit
relationships and build limitations; `yt-dlp-materials.json` records its hash.
Original npm and upstream archives remain intact. The fourteen selected
documents under `documents/` are unchanged member bytes; per-source file indexes
hash all 304 Meriyah and 60 Astring original regular files. No arbitrary archive
paths were extracted and no package code or build scripts were executed.

| Component | Verified npm package | Exact upstream source | Archive download sizes |
| --- | --- | --- | --- |
| Meriyah 6.1.4 | [npm tarball](https://registry.npmjs.org/meriyah/-/meriyah-6.1.4.tgz), SHA-512 matches held EJS lock and exact registry metadata | [Commit abbbfe0c4e4d52649716028a4416bd0fe6644e57](https://github.com/meriyah/meriyah/tree/abbbfe0c4e4d52649716028a4416bd0fe6644e57), identified by published `gitHead` | npm 278,043 bytes; source 944,070 bytes |
| Astring 1.9.0 | [npm tarball](https://registry.npmjs.org/astring/-/astring-1.9.0.tgz), SHA-512 matches held EJS lock and exact registry metadata | [Commit 96dfb2b347fc7e4f359b26579198097b9f0b1256](https://github.com/davidbonnet/astring/tree/96dfb2b347fc7e4f359b26579198097b9f0b1256), identified by published `gitHead` | npm 60,574 bytes; source 153,057 bytes |

The exact npm manifests and upstream manifests are equal, as are their original
ISC/MIT permission files. Both npm tarballs also match the registry SHA-1 values;
the security/integrity check is the held lock's SHA-512, not SHA-1. Upstream
archive SHA-256 values are locally measured, not claimed publisher checksums:

- Meriyah npm: `c0f105d9fb01bb48c76ea6ee382e6099277b95e3f351fb99b67ddfb79d6088b8`.
- Meriyah source: `addecf994d152cfdfbe0acf492ce9a51aa16220ace76a5538de17d1cee46b2d1`.
- Astring npm: `422cca9707aca293e85eb54fdbbc5a0a167ad415236a325ff342e720e67afb49`.
- Astring source: `cc907fe097a83c529235823820c787b1112d77c6ff216cae5fe17b14e5524fd5`.

**Published-package findings:** Meriyah's 33 files contain generated `dist/`
JavaScript and declaration files, not its editable TypeScript or build script.
The exact upstream snapshot supplies all 24 `src/` files,
`scripts/build.mjs`, `tsconfig.json` and `tsconfig.bundle.json`. Its manifest
defines `npm run build`; the script uses Rollup, TypeScript,
rollup-plugin-typescript2, @rollup/plugin-json and @rollup/plugin-terser.

Astring's 13-file npm package has no `src/` directory or Babel configuration,
but **does include editable source**: its 35,359-byte `dist/astring.mjs` is
byte-identical to upstream `src/astring.js` (SHA-256
`3e85db1495bf8e54324a5e3b610d8db2f7f2b27f1b49a12355c39f0c5d545c3d`).
The upstream snapshot adds `babel.config.js`, `package-lock.json`, source tests
and `docs/CONTRIBUTING.md`. Manifest build commands invoke Babel and copy the
source to the ESM output; minification is a separate script. Thus the initial
review's uninspected absence of dependency source in EJS should not be read as
a claim that Astring's separately published package contains generated code only.

**Build-input limitations:** Meriyah's exact revision has no committed npm,
Yarn, pnpm or Bun dependency lock, although `.npmrc` enables package-lock
generation. Several development/build dependencies use version ranges; the
historical resolved build-tool versions remain unknown. Astring supplies a lock.
Neither component's development dependencies were downloaded or installed, and
neither build was run. These are limits on offline/byte-identical reproduction,
not an outstanding absence of these two editable sources. Preserve the existing
EJS 0.8.0 source, package locks and Rollup integration when preparing Y7; no
expansion into all compiler/linter/test package sources is justified here.

Total downloads: **1,435,744 archive bytes + 7,776 metadata bytes = 1,443,520
bytes**, six original files. No existing source archive, notice or binary was
replaced. Y2–Y7 were still open at the end of that Y1 increment; Y2 is now
completed by the following bounded review.

## Y2 follow-up: exact mpdecimal 4.0.0 Windows input acquired

**Y2 is complete.** Materials and repeatable collection/comparison/review scripts
are under `packaging/vendor/redistribution/yt-mpdecimal-source-20261125/`.
`source-evidence.json` records original origins, sizes, SHA-256 values, recipe
mapping, static binary corroboration, source comparison and limitations;
`yt-dlp-materials.json` records that evidence file's hash.

| Original archive | Origin / applicability | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `cpython-mpdecimal-4.0.0.zip` | [Exact recipe URL](https://github.com/python/cpython-source-deps/archive/mpdecimal-4.0.0.zip); official tag resolves to commit `48316ec025c1ebe500854c332be0a12c640c7301` | 406,042 | `270f5fbee4cc02f6ebe28d5be9c4e1268696bff9ead14d1e7f674e2eef759a07` |
| `mpdecimal-4.0.0.tar.gz` | [Publisher's release](https://www.bytereef.org/software/mpdecimal/releases/mpdecimal-4.0.0.tar.gz); checksum agrees with the preserved [official download page](https://www.bytereef.org/mpdecimal/download.html) | 315,325 | `942445c3245b22730fd41a67a7c5c231d11cb1b9936b9c0f76334fb7d0b4468c` |

The recipe ZIP's SHA-256 is locally measured. Its content is additionally
verified against all **142** official Git blob identities from the exact
tag/commit tree. GitHub reports the annotated tag signature as valid; this is
not a claim of independent local GPG verification. CPython's recipe records a
tag rather than a publisher ZIP checksum; no such checksum was invented.

**Comparison and changes:** all **141** original release files are present and
byte-identical in the CPython archive. No implementation, Windows header,
assembly, build script or permission document differs or is omitted. The only
addition is `README.md`, CPython's source-update instructions; its original bytes
are preserved under `differences/added/cpython/README.md`. No implementation patch
or locally modified derivative is needed. The two differently formatted original
archives remain intact; their different archive hashes are expected.

**Original permissions:** `COPYRIGHT.txt` contains Stefan Krah's 2008–2024
copyright and BSD two-clause source/binary permission conditions. The separately
preserved `doc/COPYRIGHT.txt` includes both source-code conditions and the
documentation's own conditions (including modified-document notices). Neither
text was rewritten or deduplicated; all file-level headers remain in the full
archives. Final program notice consolidation is still Y5, not silently completed
by this acquisition.

**Exact Windows recipe mapping:** reuse the verified `Python-3.14.10.tar.xz`.
Its `PCbuild/get_externals.bat` requests `mpdecimal-4.0.0`; `get_external.py`
constructs the exact GitHub ZIP URL above and places its contents at
`Python-3.14.10/externals/mpdecimal-4.0.0/`. `PCbuild/python.props` selects this
directory. `_decimal.vcxproj` compiles the library C files directly into the
extension, selects `libmpdec/mpdecimal64vc.h` for x64, and runs `ml64` on
`libmpdec/vcdiv64.asm`. The Python-provided
`Modules/_decimal/windows/mpdecimal.h` wrapper is also preserved in the mapping.
The available **30** external project-listed input paths are checked individually.
The exact-version x64 header declares `MPD_VERSION "4.0.0"`; the old Python
vendored 2.5.1 was neither substituted nor altered.

**One stale project listing, not a fabricated source gap:** `_decimal.vcxproj`
also lists absent `libmpdec/vccompat.h` as a `ClInclude` item. A full scan of the
exact mpdecimal archive and Python's `Modules/_decimal/` finds no reference to
that filename; the only reference is this project header-list entry. Microsoft's
[MSBuild walkthrough](https://learn.microsoft.com/en-us/cpp/build/walkthrough-using-msbuild-to-create-a-visual-cpp-project?view=msvc-170)
distinguishes `ClCompile` source compilation from `ClInclude` header listing.
The evidence supports treating this as stale project metadata, not an absent
implementation dependency. Preserve the original project unchanged; do not copy
the obsolete 2.5.1 header or invent a patch. No successful MSBuild run is claimed.

**Binary corroboration:** the existing shipped `_decimal.pyd` has SHA-256
`9605f332fb52636d77a3125abc7e42ba22b3838dcf136d81f37fe5875cbd62d6`.
Static extraction locates `__libmpdec_version__` at offset 187,928 and `4.0.0`
at 188,024. This corroborates the recipe selection without importing the module;
it is not a regenerated-binary comparison or execution test.

Downloads: **721,367 archive bytes + 54,703 metadata/page bytes = 776,070 bytes**,
seven original responses. Eleven selected original permission/build/header
documents are preserved byte-for-byte and indexed, with all 142 source file hashes.
Y2 has no remaining component-source or permission-document gap. Full native
build mapping (Y3), runtime conditions (Y4), notice consolidation (Y5), PyInstaller
classification (Y6), and source handoff (Y7) remain open. No dependency was
installed, source rebuilt, application changed or release role advanced.

## Y3 follow-up: native source/patch/build map recorded

The bounded review is in [YT-DLP-NATIVE-BUILD.md](YT-DLP-NATIVE-BUILD.md) and
`yt-dlp-native-materials.json`. All 18 component roles have exact versions,
archive paths/full hashes, consumer recipes and changes mapped, including the
completed mpdecimal input. Forty-six original recipe/document members are
preserved with hashes. Seventeen held parent/native archives were rehashed.
Five direct Windows projects reference 281 external files: 280 are held; the
one absent zstd header-list item has no source reference and is documented as
metadata, preserving the analogous Y2 caveat. The broader zstd 1.5.7 archive
covers every checked compilation path; no additional minimal collection was
required. All five curl patches pass `git apply --check --no-index` against held
original source-file copies, without applying patches or compiling.

Practical instructions identify the curl Windows x64 workflow, source layout,
libffi preparation, Windows projects, generated zlib-ng headers, and explicit
disposable CMake adaptations for local archives and the BoringSSL tar/ZIP
difference. They also warn that Python's wrapper fetches externals by default;
omitting `-e` alone does not make it offline. Build steps are unexecuted and do
not establish successful compilation or matching rebuilt binaries.

**The historical investigation initially left reconstruction acceptance open.**
The 2026-11-26 [historical review](YT-DLP-OPENSSL-RECIPE.md) and
`yt-dlp-openssl-recipe.json` record ten HTTP-200 responses (30,664 bytes), three
pinned historical files and eleven original held source/recipe documents.
The same-commit public provenance queries found no producing checks, statuses,
Actions runs or associated PRs; there was no sign-in block or identifiable log
file to retrieve manually. Historical file content matches the held helpers
after only BOM/line-ending normalization. Configuration, correct target naming
and staging rules are now established as an available historical route.

The earlier `VC-WIN64A` suffix concern was incorrect for the actual historical
x64 helper: it uses `VC-WIN64A-masm`, which omits that suffix. The real remaining
copy mismatch is `LICENSE` versus `LICENSE.txt`. No evidence establishes how the
producer handled it or what local overrides/toolchain it used. A minimal explicit
reconstruction could provide practical build directions after review and scoped
validation; that reconstruction is now implemented and statically checked below.
The old `prepare_ssl.py` route is not applicable and was not adopted. Original
archives and current binaries are preserved, and Y3 has not been marked complete.

Y1/Y2 completion and their historical build-tool/stale-header/rebuild limitations
are unchanged. Neither overall corresponding-source completeness nor a completed
native rebuild is claimed; both incomplete yt-dlp inventory flags remain false.

### Y3 reconstruction completion assessment

`packaging/openssl-reconstruction/` now holds the byte-preserved historical
project, corrected derivative, one-line `license-copy.patch`, upstream Python
licence, change notice, source/artifact manifest, instructions and an offline
regeneration/check tool. `yt-dlp-openssl-reconstruction.json` records each step's
supporting evidence and the completed static checks.

The only project change is `LICENSE` to `LICENSE.txt` in one copy item (+4 bytes).
Target `VC-WIN64A-masm`, options `no-asm no-uplink`, staging paths, DLL/import
names and all other project bytes remain intact. Checks cover the exact source
pins, supported naming/option rules, generated-header templates/declarations,
Python's expected layout, patch applicability, refusal of altered baselines,
working-directory independence and refusal to overwrite existing output.

**Y3 can close as source/build-instruction mapping.** The scoped validation
needed here is the above static artifact/input/output-contract check. Recovery
of private producer history, the original toolchain and a byte-identical rebuild
are stronger provenance/reproducibility goals, not separate express GPLv3 section
1/6 requirements or requirements of this mapping task. Compilation is useful
additional engineering validation, but no executed build is asserted. Unknown
producer overrides, signing and local changes remain visible; this assessment
does not certify that no undiscovered changes exist or complete the final Y7
corresponding-source review. The global release gate is unchanged.

No tools or archives were installed/downloaded. Execution is not necessary to
complete this documentation/mapping increment, so current tool download need is
0 bytes. Optional future OpenSSL-only compilation needs a separately selected
MSVC/SDK/MSBuild/NMake and native Perl environment; actual official installer
size/disk manifests must be obtained before any installation rather than guessed.

## Y4 follow-up: Microsoft runtime conditions and remaining evidence

The review is in [YT-DLP-MICROSOFT-RUNTIMES.md](YT-DLP-MICROSOFT-RUNTIMES.md)
and `yt-dlp-microsoft-runtimes.json`. It verifies 2 VCRUNTIME, 1 UCRT base,
13 CRT-forwarder and 29 core-forwarder files and records separate rights channels.
Thirteen small primary-document responses are preserved with original hashes;
one unrelated redirect is excluded from licence evidence. No SDK, compiler or
full installer was obtained.

The published x64 SDK list does not name these 10.0.26100.1742 files:
`api-ms-win-core-fibers-l1-1-0.dll`, `api-ms-win-core-fibers-l1-1-1.dll`,
`api-ms-win-core-kernel32-legacy-l1-1-1.dll`, and
`api-ms-win-core-sysinfo-l1-2-0.dll`. A matching release's list/directory grant
and actual source paths could settle their eligibility; absence from this older
list is not proof of prohibition. The other 39 filename matches do not establish
exact-copy acquisition provenance either.

Collected primary terms distinguish runtime installation/use from Visual Studio
distribution authority and SDK rights. They include conditional third-party
distribution routes: no new personal/paid Visual Studio purchase or SDK install
is presumed necessary for an authorized downstream distributor. Existing workflow
metadata does not establish the exact runtime source directories/grant chain.
The README/notice collection also does not establish how required downstream
protective terms are agreed to. No agreement mechanism or app licence is chosen.

Preserve Microsoft notices and the original embedded Python CRT notice, and
finalize applicable component/recipient terms and actual accompanying notices
after grant mapping. Full VS/SDK EULAs and redist lists are useful review evidence,
not automatically required attribution attachments. System Library source
classification is analysed separately and does not grant Microsoft redistribution
rights or require proprietary source collection. No final notice packet is certified.

**Y4 remains open for Y4-V (VC acquisition/grant chain), Y4-U (SDK provenance and
coverage) and Y4-T (recipient terms/document packet).** Completed Y1–Y3, including
their uncompiled reconstruction/producer uncertainty and other recorded limits,
remain intact. All incomplete release inventory flags remain unchanged.

The follow-up [bounded provenance pass](YT-DLP-MICROSOFT-PROVENANCE.md) and
`yt-dlp-microsoft-provenance.json` locate release run 40409891306 and Windows x64
job 121877791023 using the embedded source head rather than the later publication
tag. The earlier job-log API returned 403. The user has now supplied the raw
log; [the bounded follow-up](YT-DLP-MICROSOFT-BUILD-LOG.md) records its hash and
apparent completeness, exact Python package and omitted Microsoft source paths.
Exact 10.0.26100.1742 Microsoft SDK base/x64 nuspec records identify the package
and its declared original RTF licence, but not its individual DLL contents or the
frozen copies' acquisition paths. That licence incorporates product-local lists
as well as the web list: the web page is not the sole exhaustive eligibility
source, nor is every SDK file automatically licensed for redistribution.

The primary VS/SDK third-party clauses permit authorized downstream distribution
with the upstream program; lack of a personal Visual Studio purchase/installation
is not itself a blocker. Protective terms first bind the Microsoft licensee
exercising the grant and must be carried through the authorized distribution
chain. They concern Microsoft components, not unrelated GPL/app source, and
do not specify a mandatory GUI click-through or SDK developer licence for users.
The exact-copy eligibility/terms chain and particular agreement method remain
unresolved. See the report for the short clause's source, concrete effect and
the finite selected-Python-package inspection next step instead of repeating
broad searches. Acquisition details alone have not closed Y4.

## Next bounded increment

The exact Python ZIP inspection is complete; see
[YT-DLP-PYTHON-PACKAGE.md](YT-DLP-PYTHON-PACKAGE.md). Both VC files match; the
43 UCRT/API-set installed files are absent. Do not repeat that package lookup
or download the externally referenced UCRT installer as an assumed solution.

Review the distribution route: an applicable exact-copy eligibility/grant record
and scoped downstream terms are still needed to retain this unchanged binary.
The producing TOC plus its versioned REDIST/directory grant, or authoritative
equivalent, could settle that question, but no retained public record is known.
If unavailable, review a separate Windows 11 system-UCRT/documented-runtime
packaging alternative. No gate waiver, application change or app-licence choice
is made here. Y1?Y3 and their limits remain closed; Y5?Y7 are separate.

## Verification and limitations

Initial-review static checks passed: both executable hashes; 51 recorded yt-dlp/Python metadata
and source download hashes; all 13 Python sdists against held PyPI hashes;
47 existing notice hashes; 15 original extracted document hashes; nine curl
recipe comparisons (eight byte/hash matches and one explicitly different-format
BoringSSL archive). Frozen constants were inspected without execution.

The different bootloader `.text` hashes are recorded as an unresolved attribution
comparison, not hidden or treated as a broken application. The Y1 follow-up also
verified both npm SRI values, all six download hashes, fourteen original document
hashes, upstream manifest/notice equality and Astring's source-copy equality.
No application tests,
media download, cookie/profile/settings access, manual GUI check or rebuild was
performed. No source-delivery archive or release asset was assembled. Original
archives, manifest review flags, FFmpeg materials and Deno materials are unchanged.

## Y4 selected-Python-package inspection completed

The [exact Python package inspection](YT-DLP-PYTHON-PACKAGE.md) is now complete; the earlier proposed ZIP lookup is fulfilled. The 33,210,246-byte official archive matches its published SHA-256. Read-only embedded-MSI/CAB inspection found exact matches for both VC 14.51.36247.0 DLLs and the accompanying Python CRT notice. None of the 43 UCRT/API-set objects, including the four forwarders, is present in the included installed-file inventory. The manifest references an external UCRT MSI; it was not downloaded or executed.

These results establish a matching VC payload and supplied conditional downstream guidance, not permission from hashes or official-package inclusion. Y4-V retains the grant/authorization interpretation, Y4-U the exact eligible-copy coverage, and Y4-T the recipient terms arrangement. No global review flag advances. Further generic archive collection is not the next step: review the concrete missing grant/REDIST evidence or a separately approved distribution alternative described in that report. Completed FFmpeg/Y1–Y3 and their limits remain intact.

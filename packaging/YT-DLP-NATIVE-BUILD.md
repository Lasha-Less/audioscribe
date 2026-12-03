# yt-dlp native source and build mapping (Y3)

2026-11-25. Scope: the existing yt-dlp 2026.10.26 Windows x64 executable's
CPython 3.14.10 and libcurl-impersonate 2.3.1 native inputs. These instructions
are source-delivery documentation, **not commands executed in this increment**.
No compiler/build tools were installed, no source/binary dependency downloaded and no source
or application compiled. FFmpeg is outside this review.

## Status

**Y3 is complete for bounded source/build-instruction mapping.** Exact source/archive mapping is recorded
for all 18 native component roles below. All five curl patches pass read-only
applicability checks. CPython direct compilation inputs checked here are held.
The 2026-11-26 [historical OpenSSL follow-up](YT-DLP-OPENSSL-RECIPE.md) identifies
a compatible x64 route. The separate [pinned reconstruction](openssl-reconstruction/README.md)
now preserves the original project, corrects only its licence-copy input, and
supplies a reproducible offline generator, diff, upstream licence and validated
static source/output mapping. Its actual use by the producer remains unproven;
no successful configuration/compilation or byte-identical rebuild is claimed.
This local Y3 assessment does not complete Y4–Y7 or advance release inventory roles.

Detailed origins, full hashes, patch paths/hashes/target lists, conditions and
checks are in `yt-dlp-native-materials.json`. Original byte-preserved recipes,
input archive member lists and check results are in the ignored folder
`packaging/vendor/redistribution/yt-native-map-20261125/`. No earlier archive,
permission text, Y1/Y2 evidence or release role was replaced.

## Exact source map

The following table is generated from the rehashed held archives. Filenames
under `audit-20261120/yt-dlp-sources/` refer to the original recorded source
downloads, not newly repacked inputs. mpdecimal refers to the completed Y2
folder. Expat is embedded in the full Python source archive. The machine-readable
map gives full project-relative paths and original URLs for every row.

| Consumer / component | Exact version | Original archive | SHA-256 |
| --- | --- | --- | --- |
| python / bzip2 | 1.0.8 | `cpython-bzip2-1.0.8.tar.gz` | `ab8d1b0cc087c20d4c32c0e4fcf7d0c733a95da12cedc6d63b3f0a9af07427e2` |
| python / libffi | 3.4.4 | `cpython-libffi-3.4.4.tar.gz` | `9d802681adfea27d84cae0487a785fb9caa925bdad44c401b364c59ab2b8edda` |
| python / OpenSSL | 3.5.9 | `cpython-openssl-3.5.9.tar.gz` | `d6cf0d9a651f25fe506f6b3dc133a80b9b79a0bc565f570dcf8fdbd597551485` |
| python / SQLite | 3.50.4.0 | `cpython-sqlite-3.50.4.0.tar.gz` | `fb5ab81f27612b0a7b4861ba655906c76dc85ee969e7a4905d2075aff931e8d0` |
| python / XZ/liblzma | 5.2.5 | `cpython-xz-5.2.5.tar.gz` | `a15c168e39e87d750c3dc766edc7f19bdda57dacf01e509678467eace91ad282` |
| python / zlib-ng | 2.2.4 | `cpython-zlib-ng-2.2.4.tar.gz` | `00bbd88709bc416cb96160ab61d3e1c8f76e106799af7328d0fe434dc7dd5004` |
| python / zstd | 1.5.7 | `curl-zstd-1.5.7.tar.gz` | `eb33e51f49a15e023950cd7825ca74a4a2b43db8354825ac24fc1b7ee09e6fa3` |
| python / mpdecimal | 4.0.0 | `cpython-mpdecimal-4.0.0.zip` | `270f5fbee4cc02f6ebe28d5be9c4e1268696bff9ead14d1e7f674e2eef759a07` |
| python / Expat | 2.9.0 | `Python-3.14.10.tar.xz` | `de414a57119abef52784d8993e341d53aed635fc2b05c2607d9f98a2c5b72032` |
| curl / curl | curl-8_23_0 | `curl-curl-8_23_0.tar.gz` | `d0605d5883124ef5ae64c6d2b307e1417c482b362583b57491fdf37d9a99a792` |
| curl / BoringSSL | 156c7b75ae9b8c3b3f847acf264f17594c3859fb | `curl-boringssl-156c7b7.tar.gz` | `4cbd70611e6400616fd5a58f42e19e7bafd568c674ecb3a6418c43ae1e3ac93b` |
| curl / Brotli | 1.2.1 | `curl-brotli-1.2.1.tar.gz` | `98d35d11a78dc453aebb7d10c3748f3f73ff78c8267c0dc697b8631f67bf7e8f` |
| curl / c-ares | 1.34.9 | `curl-cares-1.34.9.tar.gz` | `9364b70a12eb59a06830fb488d9357f90100dff0d98b23ea3593a183d43e6f2f` |
| curl / nghttp2 | 1.63.0 | `curl-nghttp2-1.63.0.tar.bz2` | `607b174554d22a828bc532d1d734fe0f729b5d5ed207f2f12e96a62e83f29c55` |
| curl / nghttp3 | 1.15.0 | `curl-nghttp3-1.15.0.tar.bz2` | `c6c491a52804814098e446630e6efc459afc0d3da7952ffe6cbdc0b3f99b2b62` |
| curl / ngtcp2 | 1.20.0 | `curl-ngtcp2-1.20.0.tar.bz2` | `871ec97ad86803cf312901b0c393b0ee70163e25a87c9b2894d1234341ce4e97` |
| curl / zlib | 1.3.1 | `curl-zlib-1.3.1.tar.gz` | `9a93b2b7dfdac77ceba5a558a580e74667dd6fede4585b91eefb60f03b72df23` |
| curl / zstd | 1.5.7 | `curl-zstd-1.5.7.tar.gz` | `eb33e51f49a15e023950cd7825ca74a4a2b43db8354825ac24fc1b7ee09e6fa3` |

### Source changes and consumers

- **CPython bzip2 1.0.8:** unpack the original Python source-deps snapshot into
  `externals/bzip2-1.0.8/`; `_bz2.vcxproj` compiles its C files directly into
  `_bz2.pyd`. Nine direct file references are present. No additional patch is
  applied by the held project; retain the snapshot, not a guessed replacement.
- **XZ 5.2.5:** use `externals/xz-5.2.5/`; `liblzma.vcxproj` supplies the library
  compiled into `_lzma.pyd`. All 140 external project file references are present.
  Preserve the project's Windows configuration/defines; do not run an unrelated
  Unix configure recipe instead of this Windows integration.
- **SQLite 3.50.4.0:** the Python source-deps archive intentionally contains the
  editable official amalgamation, not a checkout of SQLite's source generator.
  Its README identifies that arrangement. `sqlite3.vcxproj` compiles `sqlite3.c`
  and uses the held `sqlite3.h`/`sqlite3ext.h`; all three paths are present.
  Output `sqlite3.dll` is copied alongside `_sqlite3.pyd`. No source generation
  is required by this recorded Windows recipe; preserve its original amalgamation.
- **zlib-ng 2.2.4:** `zlib-ng.vcxproj` builds the compatibility library used by
  `pythoncore.vcxproj`; all 76 external file references are present. Its build
  target generates zlib headers from held templates (`WriteLinesToFile` targets)
  and supplies `ZLIB_COMPAT` and architecture flags. Those generated outputs are
  build products, not missing source files. The unused `zlibDir` property alone
  does not select a second zlib implementation for this Python configuration.
- **zstd 1.5.7:** reuse the broader verified `curl-zstd-1.5.7.tar.gz` at
  `externals/zstd-1.5.7/`; `_zstd.vcxproj` directly compiles the library into
  `_zstd.pyd` with `ZSTD_MULTITHREAD=1`. All 30 external C compilation paths and
  the actual included headers are held. One `ClInclude` entry for
  `lib/compress/zstd_compress.h` is absent; no source file in the held zstd tree
  or Python `_zstd` implementation refers to that filename. Preserve the stale
  project listing as metadata, as with Y2's vccompat.h; do not invent a header.
  The checked canonical upstream source covers the listed build inputs; this
  does not assert byte equality to an uncollected Python source-deps tag or
  claim that an MSBuild run passed.
- **libffi 3.4.4:** separate from cffi 2.1.1's vendored ffi. Preserve the Python
  source-deps snapshot, `PCbuild/prepare_libffi.bat`, `libffi.props` and the
  source's configure/build files. The helper creates `amd64/include`, import
  libraries and `libffi-8.dll`. `_ctypes` links that DLL; it is in the actual
  frozen executable. Source preparation/configuration is available but unexecuted.
- **OpenSSL 3.5.9:** the exact Python source-deps snapshot, `Configure`,
  `NOTES-WINDOWS.md`, `INSTALL.md` and platform configurations are held. `_ssl`
  and `_hashlib` use `openssl.props` and expect the prepared outputs described
  below. Source availability is established; the exact compatible Windows
  preparation/naming recipe is the remaining gap, not a missing whole source tree.
- **mpdecimal 4.0.0:** reuse Y2's exact ZIP and mapping unchanged. All 141
  publisher release files match, with only CPython's README added. The x64
  header and `vcdiv64.asm` are present. Retain the recorded unused vccompat.h
  `ClInclude` caveat. No implementation patch or 2.5.1 substitution is needed.
- **Expat 2.9.0:** the complete implementation, COPYING and Windows project are
  already in Python 3.14.10 under `Modules/expat/` and `PCbuild/pyexpat.vcxproj`.
  No additional Expat archive is necessary for this mapping.
- **curl native inputs:** CMake applies the five original `-p1` patches to
  BoringSSL, Brotli, curl, nghttp3 and ngtcp2. No project patch is selected for
  c-ares, nghttp2, zlib or zstd. Preserve the actual patch text and target lists
  recorded in JSON; passing applicability is not a claim that the patched code
  was compiled or that historical local modifications are independently ruled out.

The six Python source-deps snapshots are preserved whole, including their changes
and Windows build files. No assertion is made that each is byte-identical to a
separately unheld pristine upstream archive. That extra comparison is unnecessary
to preserve the version-specific source snapshot actually named by the recipe.

## Practical Windows source layout

Work in a **new disposable build directory**, not the application's installed
program folder, reviewed archives, or any previous handoff. Safely unpack each
archive's top-level directory into the following intended paths, preserving
permission documents and checking the recorded SHA-256 before use:

```text
native-work/
  Python-3.14.10/
    PCbuild/ ...                  # full original Python source
    externals/
      bzip2-1.0.8/
      xz-5.2.5/
      sqlite-3.50.4.0/
      zlib-ng-2.2.4/
      zstd-1.5.7/
      libffi-3.4.4/
      openssl-3.5.9/
      mpdecimal-4.0.0/
      openssl-bin-3.5.9/amd64/    # generated preparation outputs, not sources
  curl-impersonate-2.3.1/        # full original recipe/patch snapshot
  archives/                      # unchanged nine curl dependency archives
```

Tool prerequisites are development tools, not additional runtime component claims:
Windows C++ SDK/MSVC for Python, x64 developer command environment, MSBuild,
Perl/OpenSSL prerequisites, and Cygwin shell/autotools for the held libffi helper.
Curl's exact Windows workflow uses `windows-2022`, `vcvars64`, clang-cl/link,
CMake/Ninja, NASM, Make, Git and a patch utility. The workflow's Python 3.11,
fingerprint pytest tools and pagefile setup are build/test infrastructure; they
are not evidence that those packages are shipped in the DLL.

### CPython preparation and build sequence (not executed)

1. Prepopulate the above source directories from checked local archives. Do not
   run `get_externals.bat` to fetch unrelated platforms or overwrite these inputs.
   The original fetcher normally downloads prebuilt OpenSSL/libffi outputs;
   source preparation is required if rebuilding those libraries instead.
2. For libffi, follow the held helper in an already provisioned build environment.
   These process-local settings illustrate its x64-only route; replace paths
   with the disposable workspace and actual installed tool locations:

   ```bat
   set LIBFFI_SOURCE=C:\native-work\Python-3.14.10\externals\libffi-3.4.4
   set LIBFFI_OUT=%LIBFFI_SOURCE%
   set SH=C:\cygwin64\bin\sh.exe
   set VCVARSALL=C:\path-to-Visual-Studio\VC\Auxiliary\Build\vcvarsall.bat
   set BUILD_X64=1
   set BUILD_X86=0
   set BUILD_ARM32=0
   set BUILD_ARM64=0
   set COPY_LICENSE=1
   set INSTALL_CYGWIN=0
   call PCbuild\prepare_libffi.bat
   ```

   Verify `libffi-3.4.4/amd64/include`, `libffi-8.lib` and `libffi-8.dll` before
   attempting `_ctypes`. No Cygwin installation or helper execution occurred here.
3. OpenSSL's own version-matched `NOTES-WINDOWS.md` documents the general route
   `perl Configure VC-WIN64A`, `nmake`, `nmake test`, `nmake install` with MSVC,
   Perl and NASM. This is useful upstream guidance, **not the pinned
   CPython reconstruction**. For that route use the pinned historical
   `VC-WIN64A-masm no-asm no-uplink` project and explicit licence-copy correction
   documented in `openssl-reconstruction/README.md`, not the generic target.
4. After preparation, the full Python source's recorded general entry point is:

   ```bat
   PCbuild\build.bat -p x64 -c Release
   ```

   **Do not run that wrapper for a bounded offline build:** `build.bat` defaults
   to fetching externals, even without `-e`. Its `-E` flag suppresses external
   extensions as well, so it is not a drop-in offline setting for this task.
   The default solution also includes modules not shipped by yt-dlp. With an
   already initialized compiler/MSBuild environment, the component-level route
   is direct project invocation, for example:

   ```bat
   MSBuild.exe PCbuild\_bz2.vcxproj /m /p:Platform=x64 /p:Configuration=Release
   MSBuild.exe PCbuild\_zstd.vcxproj /m /p:Platform=x64 /p:Configuration=Release
   ```

   Use the same approach for the mapped `_lzma`, `_sqlite3`, `_ctypes`, `_ssl`,
   `_hashlib`, `_decimal` and `pyexpat` projects after external output preparation;
   their recorded project references supply the related core/library projects.
   Preserve the full Python build tree and its generated-file recipes. This
   increment has not tested environment initialization, project selection,
   generation or compilation. Do not claim a successful complete interpreter
   rebuild or an offline SDK solely from these mapped source inputs.

### curl Windows preparation and build sequence (not executed)

The exact Windows x64 workflow invokes:

```bat
win\build.bat vcvars64
```

The held script selects clang-cl/link, Ninja, Release, static MSVC runtime and
`USE_LIBIDN2=OFF`, then builds `install-all`. Its CMake superbuild statically
links the nine listed dependencies into the shared curl library. Windows uses
native IDN; do not add libidn2/libunistring merely because Unix recipes name them.
`curl_cffi` 0.17.0's held `libs.json`/`scripts/build.py` selects this shared Windows
library, and the actual frozen curl DLL matches the official 2.3.1 x64 archive.

For an archive-only workspace, record these **explicit disposable recipe
adaptations**, retaining the original source and patch text unchanged:

1. Preserve the original `win/build.bat` arguments in a manual CMake invocation.
   Add `-DCURL_IMPERSONATE_VERSION=2.3.1` because a source archive lacks the Git
   tag that otherwise supplies the version; do not silently label it `local`.
2. In a disposable copy of `CMakeLists.txt`, replace each of the nine original
   `set(NAME_URL ...)` lines with a `file:///...` URI to its unchanged verified
   local archive (use `pathlib.Path(...).resolve().as_uri()` for spaces/non-ASCII).
   Check each expected original line occurs once before replacing it and retain
   a before/after diff. These variables are assigned by the script, so bare `-D`
   URL cache settings cannot be assumed to override them.
3. Keep the original eight matching `NAME_URL_HASH` values. BoringSSL is the
   recorded tar.gz of exact commit `156c7b75ae9b8c3b3f847acf264f17594c3859fb`;
   the original recipe expects a ZIP of that commit. Change **only the disposable
   BoringSSL URL/hash pair** to the recorded tar.gz URI and its own SHA-256.
   Do not claim that its hash equals the original ZIP hash, or bypass the hash
   check. All original BoringSSL patch targets pass applicability against the tar.
4. Run the script-equivalent configuration/build in the prepared environment:

   ```bat
   cmake -S . -B build -GNinja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=packages -DUSE_LIBIDN2=OFF -DCMAKE_POLICY_DEFAULT_CMP0091=NEW -DCMAKE_MSVC_RUNTIME_LIBRARY=MultiThreaded -DCMAKE_C_COMPILER=clang-cl.exe -DCMAKE_CXX_COMPILER=clang-cl.exe -DCMAKE_LINKER=link.exe -DCURL_IMPERSONATE_VERSION=2.3.1
   cmake --build build --config Release --target install-all
   cmake -P build/CollectLicenses.cmake
   ```

   Use an absolute install prefix in an actual disposable run, as the original
   script does. The generated licence collector and original `cmake/` templates
   remain part of the recipe. Preserve the full supporting CMake files, patches
   and source archives, not just these command excerpts. No such configuration,
   source mutation or build was performed here.

## Historical gap and reconstructed closure

The original producer's invocation is still unproven. The source/build directions
gap is addressed by the separate pinned reconstruction and its static checks.
The following historical findings remain visible so the reconstruction is not
misrepresented as a recovered original recipe.

- Python's held `openssl.vcxproj` copies `$(opensslDir)\LICENSE`, but the held
  3.5.9 source has `LICENSE.txt`, not `LICENSE`.
- **Corrected on 2026-11-26:** the retained/historical x64 project selects
  `VC-WIN64A-masm no-asm no-uplink`, not generic `VC-WIN64A`. Its target omits
  the generic sibling's `-x64` multilib suffix; held source naming rules and
  `SHLIB_VERSION=3` explain Python's expected DLL names. No renaming patch is
  needed to explain that route. This correction comes from historical scripts
  and source configurations, not inference from matching binary hashes.
- Python expects DLLs, import libraries and generated headers under
  `externals/openssl-bin-3.5.9/amd64/` (headers in `include/openssl/`). The source
  historical project specifies the required staging groups, but its `LICENSE`
  copy entry does not match the held `LICENSE.txt`. Its actual producing use or
  the producer's handling of that mismatch remains unknown.

A bounded official metadata check identified the actual prebuilt commit:
[`ddb46a415b4995440723183e644f8d2c346567a2`](https://github.com/python/cpython-bin-deps/commit/ddb46a415b4995440723183e644f8d2c346567a2).
Both embedded DLLs match the `amd64/` files' Git blob identities exactly, using
locally extracted bytes; no replacement binary was downloaded. The complete
official tag tree contains `.gitignore`, `amd64`, `arm64` and `win32`, with no
build script, workflow or README. Ref/tag/commit/tree responses and their origins
are preserved as evidence. The tag alone therefore does not close the recipe gap.

The bounded 2026-11-26 investigation found zero public checks, statuses,
same-commit Actions runs and associated PRs. Three exact historical preparation
files available before the prebuilt commit match the held files after only BOM
and line-ending normalization. `prepare_ssl.py` is a legacy route incompatible
with this tree; the batch/project route is materially applicable, subject to the
licence-copy correction and untested build conditions.

See [YT-DLP-OPENSSL-RECIPE.md](YT-DLP-OPENSSL-RECIPE.md) and
`yt-dlp-openssl-recipe.json` for exact historical links, flags, naming, staging
and uncertainties. No sign-in block or identifiable producing log/run was found;
do not invent a manual log download request.

The minimal reconstruction is now prepared in `packaging/openssl-reconstruction/`.
Its static validation confirms the sole XML/byte edit, target/options, supported
source naming and header-generation rules, expected Python layout, original pins,
patch applicability and generator failure handling. These scoped checks support
Y3's mapping/instruction closure without requiring a build or original toolchain
recovery. Preserve all original inputs and this explicitly labelled derivative
in Y7. Build execution remains optional additional validation, not a claimed result;
the global reviewed-role/present/hash release gate is unchanged.

## Verification boundaries

Passed offline checks: 17 existing native/parent archive hashes; direct file
references from five Windows projects; five `git apply --check --no-index`
patch checks in disposable, ignored source-file copies. No patch was applied.
The checks deliberately preserve the distinction between absent metadata-only
headers and missing compilation inputs. All original recipes are byte-preserved
and hashed. Only the bounded official prebuilt ref/commit/tree metadata check used
network access; no source or binary archive was downloaded. No compilation, GUI
check, runtime test or release assembly occurred. Existing Y1's unpinned Meriyah build-tool limitation and Y2's
unused project-header/rebuild caveats remain in force. Y4–Y7 and both incomplete
yt-dlp inventory roles remain open independently of Y3.

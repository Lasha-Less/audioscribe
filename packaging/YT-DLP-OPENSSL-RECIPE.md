# OpenSSL 3.5.9 historical preparation review

2026-11-26. Scope: Y3's exact recipe gap for the existing yt-dlp executable.
No source/binary archive was downloaded, compiler installed, script executed to
build software, or application changed. FFmpeg and completed Y1/Y2 work remain
closed. Original responses and source documents are preserved under
`packaging/vendor/redistribution/yt-openssl-recipe-20261126/`.

## Outcome

**The exact producing recipe is not proven.** A historically
available preparation route is now identified, including its explicit options
and staging rules. Its DLL naming is compatible with Python; the earlier
generic-target suffix concern is corrected. One known staging defect remains,
and no public run/log record establishes the producer's actual fix or overrides.
The subsequent [pinned reconstruction](openssl-reconstruction/README.md) now
closes Y3's bounded source/build-instruction mapping through static checks;
this historical evidence does not become proof of a producing build.

## Bounded historical trace

The official prebuilt commit remains
[`ddb46a415b4995440723183e644f8d2c346567a2`](https://github.com/python/cpython-bin-deps/commit/ddb46a415b4995440723183e644f8d2c346567a2),
dated 2026-09-29 15:36:49 UTC. Previously checked Git blob identities tie both
actual embedded x64 DLLs to that commit. That establishes binary identity,
**not** the configure flags or producing environment.

The public API returned HTTP 200 for all four bounded provenance queries:

- `/repos/python/cpython-bin-deps/commits/<sha>/check-runs`: zero checks.
- `/repos/python/cpython-bin-deps/commits/<sha>/status`: zero statuses.
- `/repos/python/cpython-bin-deps/actions/runs?head_sha=<sha>`: zero runs.
- `/repos/python/cpython-bin-deps/commits/<sha>/pulls`: zero associated PRs.

These observations do not prove that no private, expired, different-repository
or locally executed build ever existed. They provide no identifiable producing
run whose logs could be retrieved. **Sign-in did not block these queries**;
there is no known log filename/run page to hand off for manual retrieval, and
none is invented. The exact commit page above remains a useful browser reference.

The final bounded lookup inspected three CPython paths' last recorded changes
before the prebuilt timestamp, then fetched each file at that exact historical
commit rather than from a current branch:

| Historical file | Exact revision | Last recorded change |
| --- | --- | --- |
| [prepare_ssl.bat](https://github.com/python/cpython/blob/fb7e7505ed1337bf40fa7b8b68317d1e86675a86/PCbuild/prepare_ssl.bat) | `fb7e7505ed1337bf40fa7b8b68317d1e86675a86` | 2019-05-15 |
| [openssl.vcxproj](https://github.com/python/cpython/blob/d260631be063d97f1a6d1c8f9fa2ce9b0e4f8a58/PCbuild/openssl.vcxproj) | `d260631be063d97f1a6d1c8f9fa2ce9b0e4f8a58` | 2025-03-28 |
| [prepare_ssl.py](https://github.com/python/cpython/blob/2904ec2273762df58645a8e245b2281884855b8c/PCbuild/prepare_ssl.py) | `2904ec2273762df58645a8e245b2281884855b8c` | 2025-03-05 |

The historical files match the held Python 3.14.10 files after **only** UTF-8 BOM
and line-ending normalization. Raw bytes and separate hashes are preserved.
Historical availability and content equality do not prove invocation by the
prebuilt producer.

## What the historical route actually specifies

`prepare_ssl.bat` finds MSBuild, Python and Perl, obtains the selected OpenSSL
sources, then invokes `openssl.vcxproj` in Release for Win32, x64, ARM and ARM64.
For a bounded x64 reconstruction, use the x64 project path rather than executing
the downloading/all-architecture wrapper unchanged.

The x64 project explicitly specifies:

```text
OpenSSLPlatform = VC-WIN64A-masm
ArchName = amd64
IntDir = <OpenSSL source>/tmp64dll
OutDir = <Python externals>/openssl-bin-3.5.9/amd64/
```

From that build directory, the recorded configure/build command is equivalent to:

```text
<Perl> <OpenSSL source>/Configure VC-WIN64A-masm no-asm no-uplink
nmake
```

The original script spells `configure` in lowercase; normal Windows filesystem
case handling resolves the held `Configure`. These options come from the
historical source, not inference from DLL hashes. `no-uplink` is explicitly
recognized by held OpenSSL 3.5.9's `Configure`, and the source contains the target
in `Configurations/50-masm.conf`. The target is marked experimental upstream;
`no-asm` disables assembly for this recorded command. No substitution of NASM's
generic target is justified as an account of this historical recipe.

### DLL naming: earlier concern resolved

`VC-WIN64A-masm` inherits `VC-WIN64-common` and does **not** set the `-x64`
multilib value of sibling `VC-WIN64A`. The held Windows platform naming code
combines the library name with `SHLIB_VERSION=3` from `VERSION.dat`. Thus the
recorded target explains `libcrypto-3.dll` and `libssl-3.dll` and unsuffixed import
library names without post-build DLL renaming. Preserve the target/configuration
and import libraries together; renaming a generated DLL is not the proposed fix.

### Staging and changes

The historical `_CopyToOutput` target copies:

- `libcrypto.lib`, `libcrypto-*.dll` and matching PDBs from `tmp64dll` to `OutDir`;
- `libssl.lib`, `libssl-*.dll` and matching PDBs likewise;
- source `Include/openssl/*.h` and generated build `include/openssl/*.h` to
  `OutDir/include/openssl/`;
- source `LICENSE` to `OutDir`.

The last entry is a confirmed mismatch: held OpenSSL 3.5.9 has `LICENSE.txt`, not
`LICENSE`. The subsequently prepared reconstruction changes only that copy input
to `LICENSE.txt`, retaining the original permission bytes. This is an explicit
correction to a separate preparation recipe, not a discovered historical patch.
No source implementation patch is established
as required by the identified route. Whether the producer used this fix, created
a temporary alias, overrode project properties or used another script is unknown.
Optional signing and compiler/SDK versions are also not established by a run log.

`prepare_ssl.py` is **not applicable as the replacement builder**: it expects
legacy `ms/do_win64a`, `ms/ntdll*.mak` and older header-copy layout. Relevant
legacy build files are absent from the held 3.5.9 tree. The historical batch
wrapper does not call that Python script. Do not apply its old uplink patch or
adopt its `no-idea no-mdc2` flags as evidence for this build.

## Could a documented reconstruction address the gap?

**The subsequent static reconstruction review supports Y3 mapping closure.** The sources,
historically available command, compatible naming rules and staging layout now
support a finite reconstruction: pin the original project and held source,
record the one-line licence-copy correction, keep the original and full diff,
and use an x64-only, source-prepopulated route. Preserve the generated headers,
import libraries and DLLs as a matching output set.

This provides practical source build directions without claiming discovery
of the actual producing command or byte-identical reproduction. It could support
the final source handoff while preserving the outcome of the scoped static review.
Compilation remains additional validation. It does not already
establish that the reconstruction builds, that all historical local changes are
known, or that redistribution preparation is complete. No legal certification
or weakening of the current release gate follows from this assessment.

The subsequent reconstruction increment prepared that exact minimal derivative
and diff, retained the original bytes and licence, and checked its configuration,
staging and regeneration against held sources. See `openssl-reconstruction/README.md`
and `yt-dlp-openssl-reconstruction.json`. This satisfies the scoped Y3 mapping
task without claiming an executed build or acceptance of overall corresponding
source. The next separate checklist item is Y4. Original-producer uncertainty
and optional future execution validation remain explicit; no release role advances.

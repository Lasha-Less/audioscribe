# Pinned OpenSSL 3.5.9 x64 preparation reconstruction

This is an AudioScribe source-delivery reconstruction, **not the recovered
producer recipe**. No configuration, compilation, signing or installation has
been executed. Original upstream files and current distributed binaries remain
unchanged. This directory is intended for the later yt-dlp source handoff, not
the runnable program ZIP; it has not been assembled into a release asset.

## Inputs and the single project correction

`manifest.json` pins the original historical project, full Python 3.14.10 source,
and the held `cpython-source-deps` OpenSSL 3.5.9 source snapshot by SHA-256/origin.
It records expected outputs and unknown producer details. The project came from
CPython commit `d260631be063d97f1a6d1c8f9fa2ce9b0e4f8a58`, available before the
official prebuilt commit. The complete source trees and their notices must also
be supplied; this small recipe directory alone is not corresponding source.

- `original/openssl.vcxproj` is byte-identical to the historical download.
- `reconstructed/openssl.vcxproj` changes only the copy input `LICENSE` to
  `LICENSE.txt`. All other bytes, including line endings, remain unchanged.
- `license-copy.patch` is the explicit one-line unified diff.
- `LICENSE.python.txt` is the unchanged Python source licence for the upstream
  project, not a choice of AudioScribe's application licence. The OpenSSL source's
  own `LICENSE.txt` remains unchanged and is the file the corrected project copies.
- `reconstruct.py` checks all pinned recipe artifacts and reproduces the corrected
  bytes offline. It never executes MSBuild, Perl, a compiler or a network request.

Check from the AudioScribe source workspace:

```powershell
.\.venv\Scripts\python.exe -B packaging\openssl-reconstruction\reconstruct.py --check
```

## Reconstructed steps and evidence

| Step | Instruction / selection | Support and classification |
| --- | --- | --- |
| 1 | Verify and unpack the pinned full Python 3.14.10 source in a new disposable directory. | Existing verified archive; supplies original `PCbuild/python.props`, `pyproject.props` and full supporting build tree. Proposed workspace choice, not the producer's original path. |
| 2 | Unpack the pinned OpenSSL source at `Python-3.14.10/externals/openssl-3.5.9/`, with its contents at that root. | Held `python.props` selects that source directory. No substitute version or implementation patch. |
| 3 | Regenerate the corrected project to a new filename beside the original PCbuild project. | Pinned historical project plus the one explicit licence-copy correction. Original project is retained. |
| 4 | Use the x64/Release project, target `VC-WIN64A-masm`, options `no-asm no-uplink`, then `nmake`. | Explicit historical XML and recognized held OpenSSL target/options. Historical availability is established; producer invocation is not. |
| 5 | Build in source `tmp64dll`; copy DLLs/import libraries and source/generated headers to `externals/openssl-bin-3.5.9/amd64/`. | Historical `IntDir`, `OutDir` and `_CopyToOutput` rules combined with pinned Python properties. |
| 6 | Copy original OpenSSL `LICENSE.txt` without changing its contents. | Actual held permission filename; explicit reconstruction correction, not a discovered producer patch. |
| 7 | Verify outputs before using them for Python extension builds. | Python `openssl.props` expects the DLL/import/header layout; future execution validation, not performed here. |

Use a normal case-insensitive Windows build directory, as assumed by the original
lowercase `configure` path. Supply Perl at a path without spaces (for example
the normal Strawberry Perl location): the original NMake command does not quote
the `Perl` property. This known constraint is documented, not silently fixed by
another project edit. Do not use the legacy `prepare_ssl.py`, the downloading
all-architecture wrapper, or a generic NASM target instead.

## Commands for a future authorized validation — not executed

Prerequisites: Windows x64 C++ developer command environment, MSBuild/MSVC,
NMake, an appropriate Windows SDK, and Windows-native Perl. No NASM is needed for
this `no-asm` route. This is a modern validation environment, not an assertion
about the historical compiler/SDK/MSBuild/Perl versions. Use an already provisioned
environment; these instructions do not install tools or change permanent PATH.

After safely unpacking the pinned sources, choose your own disposable source
root. From the AudioScribe repository in PowerShell:

```powershell
$recipePythonRoot = (Resolve-Path 'C:\native-work\Python-3.14.10').Path
$recipeOutput = Join-Path $recipePythonRoot 'PCbuild\openssl-audioscribe-reconstruction.vcxproj'
.\.venv\Scripts\python.exe -B packaging\openssl-reconstruction\reconstruct.py --output $recipeOutput
# In an initialized x64 developer environment, with a no-spaces native Perl path:
$recipeMsbuild = 'C:\path-to-MSBuild\MSBuild.exe'
$recipePerl = 'C:\Strawberry\perl\bin\perl.exe'
& $recipeMsbuild $recipeOutput /p:Platform=x64 /p:Configuration=Release "/p:Perl=$recipePerl" '/p:_SignCommand='
```

The generator refuses an existing output file. No `get_externals.bat` invocation
is needed with prepopulated sources. Disabling optional signing for validation is
an explicit invocation choice, not evidence about the producer's signing.

The corrected project retains the historical default `nmake` target. Do not
rename resulting DLLs: the held target configuration and Windows naming code
already explain `libcrypto-3.dll`/`libssl-3.dll`. Expected matching output set:

```text
externals/openssl-bin-3.5.9/amd64/
  libcrypto-3.dll
  libssl-3.dll
  libcrypto.lib
  libssl.lib
  LICENSE.txt
  include/openssl/             # all source + generated .h files
    ssl.h
    crypto.h
    opensslv.h
    configuration.h
    ...
```

PDBs are optional wildcard outputs. Static review confirms that these header
templates/generation declarations exist; no generated header or compiled output
is claimed to have been produced. A useful optional execution check would run
this OpenSSL-only build, check the whole required output set and version headers,
and inspect DLL/import-library names together. It need not build AudioScribe,
all Python extensions or a release, or reproduce upstream hashes.

## Adequacy and limits

For **Y3's bounded source/build-instruction mapping**, the pinned inputs,
reproducible one-item correction, supported historical command and explicit
staging checks are sufficient to close the documentation gap. This is a project
assessment of the supplied instructions, not legal certification or a claim of
overall corresponding-source completeness. Y5/Y7 must retain these resources,
their source/notice mappings and the stated limits when consolidating materials.
All existing reviewed-role/present/hash release gates remain in force.

GPLv3 section 1 describes source needed to generate/install/run/modify a work,
including controlling scripts; section 6 governs object-code source delivery.
Neither makes recovery of the original private command history, the original
compiler SDK, or a byte-identical rebuild a separate express condition. Working
build directions matter; the static assessment here does not prove that a run
will succeed with any arbitrary current compiler. Full rebuild/reproducibility
testing is a stronger validation goal, not a result inferred from these checks.

Unknowns remain explicit: actual producer invocation/property overrides,
compiler/SDK/MSBuild/Perl versions, its licence-copy workaround, optional signing
and unrecorded local changes. No public producing run was found. This recipe
does not claim to reconstruct undiscovered private source modifications.

**Execution is not required to close this bounded documentation/mapping task.**
No installation/download plan is proposed: current download requirement is
**0 bytes** and no toolchain disk allocation is needed for these static checks.
A PATH/standard-installer probe did not find the needed tools, but is not a
complete machine inventory. If the optional execution check is commissioned,
first select exact official compiler/SDK/Perl components and obtain their actual
installer download/install-size manifest; sizes are not invented here. Do not
install from an unmeasured generic workload estimate.

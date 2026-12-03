# Y4: exact selected Python package inspection

2026-11-26. **Y4 remains open.** This bounded pass inspects only the exact
Python ZIP selected by the already reviewed yt-dlp Windows build. It resolves
the package-content comparison, not all runtime redistribution questions.
Completed FFmpeg and yt-dlp Y1–Y3 work and all release review flags are preserved.

## Download and safe inspection

No verified copy of this ZIP was found in the held vendor collection. Downloaded
the [exact official actions/python-versions asset](https://github.com/actions/python-versions/releases/download/3.14.10-40336797752/python-3.14.10-win32-x64.zip):

- File: `python-3.14.10-win32-x64.zip`.
- Download: **33,210,246 bytes**, approximately 31.67 MiB.
- Measured SHA-256, equal to the previously saved official release asset digest:
  `6cc56cec3d548538f418dfe2d8e18fdfcc6d2565616c82ebbde7a82ae1bb2692`.
- Original retained under
  `packaging/vendor/redistribution/yt-python-package-review-20261126/`.

The digest was verified **before** opening the ZIP. ZIP CRC checks pass. Its
two original members are `python-3.14.10-amd64.exe` (33,498,520 bytes, SHA-256
`92480239264744fe0386a1bd8275786fefa126e3129e56a68e22b52c73329965`)
and `setup.ps1` (6,822 bytes). The installer is part of the authorized ZIP;
no additional installer, SDK, IDE or runtime package was downloaded.

Neither member was executed. Inspection used Python's ZIP reader, existing
Windows `expand.exe` for validated embedded CAB data, and the Windows MSI API
with databases opened read-only. No MSI installation/action sequence or custom
action was invoked. All retained archive and permission bytes are unchanged.

The two top-level Burn CAB containers have preserved offsets and hashes. A
third CAB signature detected inside the attached payload is a nested MSI CAB,
not an additional top-level Burn container. The attached container's SHA-1
matches the Burn manifest. All 11 unique embedded MSI databases match their
manifest SHA-1/size; those internal identities supplement the verified outer
SHA-256, rather than replace it. Their **3,529 File-table entries** and CAB
member indexes are recorded. Duplicate all-user/per-user payloads have the same
declared identity and do not represent different runtime versions.

## Comparison with all 45 frozen runtime files

The held yt-dlp executable still hashes to
`f5389d3698ecde4ef06f4e6b1ce0294fe9ac1396228c8990b8d3416d6d177a7d`.
All 45 Microsoft members were reread statically from its PyInstaller archive;
their sizes, hashes, PE architecture and file versions match the held inventory.
No executable or extracted DLL was run or loaded as code.

| Frozen files | Selected Python package result | Meaning |
| --- | --- | --- |
| `VCRUNTIME140.dll`, 14.51.36247.0, 178,616 bytes | Exact SHA-256 match to `exe.msi` / `vcruntime140.dll` | An identical upstream Python-distribution source is established; the log does not prove which path PyInstaller actually read |
| `VCRUNTIME140_1.dll`, 14.51.36247.0, 50,112 bytes | Exact SHA-256 match to `exe.msi` / `vcruntime140_1.dll` | Same distinction |
| `ucrtbase.dll` and 42 API-set files, 10.0.26100.1742 | Not present as installed files in any included MSI File table or named CAB payload | This ZIP does not supply the 43 compared objects as installed files; do not infer their actual runner path |

The two VC hashes are respectively
`d1f4225df2cd877dbf130d5668a021dce3f94118455ff5ec952061c30afc9ce7`
and `a7146c08f89fe5b04541ab507cdb59ff7b44534d4ba3c668a426c6450a03434e`.
Both are x64 PE objects. Exact rows for all 45, including absence findings,
are in `yt-dlp-python-package.json` and the retained local comparison records.

In particular, these four are absent from the included installed-file inventory:

- `api-ms-win-core-fibers-l1-1-0.dll`
- `api-ms-win-core-fibers-l1-1-1.dll`
- `api-ms-win-core-kernel32-legacy-l1-1-1.dll`
- `api-ms-win-core-sysinfo-l1-2-0.dll`

This is a file-table/payload result, not an inference from missing binary strings.
It does not assert that similar functionality cannot be statically linked into
another component or that every nested wheel has been audited for other purposes.

## Acquisition and permission records inside the package

`setup.ps1` selects this installer for CPython 3.14.10 x64 and installs it under
the toolcache. Its instructions agree with the saved producing-job log. The
script is evidence only: its registry, deletion, installation, pip and symlink
commands were **not run** in this inspection.

`exe.msi` identifies the manufacturer as **Python Software Foundation**, product
`Python 3.14.10 Executables (64-bit)`, MSI product version `3.14.10150.0`.
It places both VC files with the interpreter and `LICENSE.txt`. The licence is
35,407 original bytes, SHA-256
`935cf13e19f8c31b497d20b05d73623431a226b230c3599bc30fa3348979bc68`.
It includes the previously held `PC/crtlicense.txt` text after newline
normalization and outer-whitespace trimming; original bytes were not normalized
on disk. It describes Microsoft Distributable Code, conditional further
redistribution and required downstream protections. It is affirmative upstream
distribution guidance, not merely a copyright-free package listing.

That supports the intended conditional downstream Python/VC distribution route,
together with the held Microsoft third-party distribution provisions. It does
not independently disclose the producer's Visual Studio edition/acquisition
agreement, turn Microsoft's use-only runtime EULA into a distribution grant, or
settle AudioScribe's actual protective-terms arrangement. Exact copy paths,
edition invoices and hash ledgers are project evidence preferences, not
universally prescribed licence attachments. The licence still requires an
applicable authorized grant and its conditions; matching bytes alone supply none.

No separate Microsoft REDIST.TXT or exact SDK/VC acquisition grant was found
among the included installed-file names or retained licence/acquisition records.
This is not a finding that the Python distributor lacked permission. It means
this package does not itself provide the missing independent record.

### External UCRT reference is not an included distribution

Burn declares `ucrt.msi` **external**, size 552,960 bytes, manifest SHA-1
`6b809f65dbaa46a288a83f276d46dee0cf608a29`, with this acquisition URL:

```text
https://www.python.org/ftp/python/3.14.10/amd64/ucrt.msi
```

Its install condition includes **not CRTInstalled**. The held exact Python
bootstrapper source tests for an existing UCRT; its UCRT recipe draws files from
`$(CRTRedist)\ucrt\*.dll`. Those are recipe facts, not evidence of the contents
of the absent external MSI or of its execution on this runner. The MSI was not
downloaded: the current authorization excludes an additional installer.
No claim is made that it contains the 43 exact 26100.1742 files, or that merely
retrieving it would answer the licensing question.

## Permission assessment and finite stopping point

The held and rechecked primary
[Visual Studio redistribution list](https://learn.microsoft.com/en-us/visualstudio/releases/2026/redistribution),
[Windows SDK terms](https://learn.microsoft.com/en-us/legal/windows-sdk/license)
and [SDK list](https://learn.microsoft.com/en-us/legal/windows-sdk/redist) remain
conditional. Local lists can supplement the SDK web list; no blanket permission
for arbitrary system DLLs is inferred. The four missing web-list names still
need an applicable eligibility record. Generic runtime use permission, a
signature, package publication and matching hashes do not replace that record.

| Y4 question | What this pass settles | Exact remaining issue |
| --- | --- | --- |
| Y4-V | Both VC copies are identical to this exact Python distribution; the accompanying original CRT notice supports a conditional downstream route | Which governing grant/authorization and conditions cover the actual upstream-to-AudioScribe distribution; producer edition remains unknown, without presuming a personal VS purchase is required |
| Y4-U | None of the 43 objects is supplied as an installed file by the included payload; the separate UCRT reference is identified | Applicable SDK/other grant covering these exact copies, particularly the four forwarders; actual source paths remain unlogged |
| Y4-T | The actual Python-package notice confirms downstream protection conditions were supplied | A documented, component-scoped way of satisfying those conditions and final notices for this ZIP; no UI/agreement mechanism is silently chosen |

**Another generic source/package search is not justified.** A concrete existing
record could still settle Y4-U: the producing job's file-to-source-path TOC plus
its corresponding versioned REDIST/directory grant, or equivalent authoritative
upstream coverage for these exact SDK objects. No retained public copy of that
TOC or definitive four-file grant is currently identified. Further hash matching
alone cannot answer that legal-coverage question. The external UCRT installer is
not proposed as an automatic cure or an authorized next download.

**Next decision:** pause archive hunting and review the distribution route. To
retain this exact executable, obtain/review the specific eligible-copy/grant
record above and settle the scoped recipient terms; do not waive the gate based
on official-package inclusion. If no such record is practically available, a
separately approved Windows 11 packaging route using system UCRT and explicitly
documented distributable runtime inputs is the practical alternative. Its
compatibility, licences and build would require their own increment; no binary
or application behavior is changed here. This is not a finding of illegality or
a legal certification, and no application licence is selected.

## Evidence, cleanup and verification

`yt-dlp-python-package.json` records the archive, 45-file comparison, original
document hashes, manifest facts, primary-source references and remaining gaps.
Detailed original/derived records, static inspection scripts and read-only
extraction command logs are under the review directory above. `disk-usage.json`
there records additional logical bytes and allocated disk bytes for cleanup;
the whole directory is temporary vendor evidence, excluded from Git. It contains
the original download and must be retained until cleanup is approved.

Checks cover the published outer digest, ZIP CRC, Burn/container and MSI identities,
all 45 frozen file identities, both matching package DLLs, notice comparison,
record paths/hashes, preserved prior work and whitespace. No application tests,
GUI/manual execution, installer execution, compilation or release assembly was
performed. Overall Y4 and all existing incomplete inventory flags remain open.

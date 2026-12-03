# Y4: supplied Windows x64 build-log review

2026-11-26. **Y4 cannot close from this log.** It establishes the selected Python
package and build environment, not the per-file Microsoft runtime acquisition
paths or redistribution permission. Y4-V, Y4-U and Y4-T remain open. Completed
FFmpeg and Y1–Y3 work, their limitations and release review flags are unchanged.

## Preserved original and apparent completeness

The user saved View raw logs from the
[expected Windows x64 job](https://github.com/yt-dlp/yt-dlp/actions/runs/40409891306/job/121877791023).
The original remains unchanged at:

```text
packaging/vendor/redistribution/yt-ms-provenance-20261126/
  yt-dlp-2026.10.26-windows-x64-job-121877791023.txt
```

- 71,658 bytes; 718 lines.
- Locally measured SHA-256:
  `c542adb97b950fa208c587e7252577f919eaaf389b16c7a161130f3fdc8535d4`.
- First timestamp 2026-10-26 22:07:29.8129427 UTC; last timestamp
  22:09:53.3662150 UTC. Timestamped entries are ordered and within the held job
  metadata's 22:07:28–22:09:55 interval.
- Job name `Build / windows (x64)` (line 47), exact source/workflow head
  `c91f8de0bfb3577894abad716eaaa01659e6bd14` (line 34), and stable version
  `2026.10.26` (409, 643) match the held release records. This is the source head,
  not the later publication-tag commit.
- Both one-file and one-folder builds finish; the matching
  `build-bin-windows-x64` artifact is finalized as ID `12692618283`, size
  47,461,594 bytes (697–701). Its ZIP digest matches the held artifact metadata:
  `75497cad4bf55340a915dec7dd1f592c6e259a8badba062f31821e6e9a0003d3`.
  That digest is not the executable digest, nor a hash of this raw log.
- All 22 logged groups close; runner setup, dependency preparation, builds,
  verification, upload and post-job cleanup are present. Final line 718 is orphan
  cleanup. No truncation marker was found. Lines 664–665 are an untimestamped
  ZIP-path continuation and blank line, not an inferred missing step.

This supports an **apparently complete job view**. It does not independently
authenticate the user's saved bytes against GitHub's server copy: no publisher
raw-log checksum is available in the held evidence. The prior API 403 response
remains intact in `windows-x64-job.log`; it is not the supplied text log and is
not overwritten or represented as a successful log retrieval.

## What acquisition is actually logged

| Item | Established fact | Raw-log lines |
| --- | --- | --- |
| Runner | Windows Server 2025 Datacenter, OS 10.0.26100; image `windows-2025-vs2026`, version `20261021.278.1` | 11–18 |
| Python selection | `setup-python` selects CPython 3.14.10 x64 | 173–179, 310 |
| Download | `python-3.14.10-win32-x64.zip` from the exact actions/python-versions release below | 176 |
| Installation | ZIP extraction, installation script execution, copying to `C:\hostedtoolcache\windows\Python\3.14.10\x64` | 177–179, 276–280 |
| Build environment | `D:\yt-dlp-build-venv`; PyInstaller 6.22.0 | 340, 433, 526 |
| Explicit shared-library source | `C:\hostedtoolcache\windows\Python\3.14.10\x64\python314.dll` | 449, 542 |
| Additional DLL search | `D:\yt-dlp-build-venv\Lib\site-packages\curl_cffi.libs`; extra PATH directory list empty | 492–494, 585–587 |

The selected package is available in the
[exact official Python package release](https://github.com/actions/python-versions/releases/tag/3.14.10-40336797752):

```text
https://github.com/actions/python-versions/releases/download/3.14.10-40336797752/python-3.14.10-win32-x64.zip
```

The saved release API metadata reports size **33,210,246 bytes** and published
SHA-256 `6cc56cec3d548538f418dfe2d8e18fdfcc6d2565616c82ebbde7a82ae1bb2692`.
The package was **not downloaded or locally hash-verified** in this review.
The metadata is recorded separately from the raw log; the log itself does not
print that package digest. An exact jobs API query using the release-tag suffix
as a candidate producing-run ID returned **502 Server Error**; no producing job
identity or missing log contents are inferred from that response. It was not retried.

**The log does not print source paths for the 45 Microsoft DLLs.** Neither the
Python installation root, `python314.dll` path, `--upx-exclude=vcruntime140.dll`
option, empty extra-PATH list nor curl search directory establishes that all
Microsoft files came from the Python ZIP. Standard loader/system search remains
distinct from PyInstaller's logged extra search paths. No inference of SDK/VC
licence eligibility is made from the runner image's OS version or software list.

## Comparison with held rights evidence

The [runtime review](YT-DLP-MICROSOFT-RUNTIMES.md) preserves the exact 45 file
identities and primary Microsoft/Python documents. No DLL versions or hashes
have changed: two VC files are 14.51.36247.0; the 43 UCRT/API-set objects are
10.0.26100.1742. The embedded Python CRT notice remains relevant and preserved.

The [Visual Studio redistribution list](https://learn.microsoft.com/en-us/visualstudio/releases/2026/redistribution)
and [SDK terms](https://learn.microsoft.com/en-us/legal/windows-sdk/license),
including the held exact-package-linked RTF, establish conditional rights routes.
The new log does not identify the particular eligible VC/SDK copy locations,
applicable producer grant or downstream terms chain. Acquisition alone is not
permission, and runtime use-only terms do not become a redistribution grant.

The older published SDK list covers 39 of the 43 non-VC names. Eligibility of
the following four remains unestablished, rather than disproved:

- `api-ms-win-core-fibers-l1-1-0.dll`
- `api-ms-win-core-fibers-l1-1-1.dll`
- `api-ms-win-core-kernel32-legacy-l1-1-1.dll`
- `api-ms-win-core-sysinfo-l1-2-0.dll`

The previously established local-REDIST/list scope and conditional downstream
routes still apply. The log supplies no new agreement method or evidence that
the proposed recipient terms/document packet satisfies those conditions. It does
not establish a requirement to purchase Visual Studio, accept an entire developer
EULA as an end user, or add an application dialog.

## Finite next step and remaining limits

Inspect **only the exact 33,210,246-byte Python ZIP above**, as a separate bounded
increment, after checking its published digest. Inventory its original Microsoft
licence/REDIST/manifests and compare names and hashes against the 45 frozen files.
Read archive members statically; do not run its installer or setup scripts.
This is a precise missing acquisition record, not a request for an SDK/compiler.

That check can establish which frozen copies are actually supplied by the selected
Python distribution and what rights evidence it carries. It may not resolve
files absent from the package or settle legal interpretation. For remaining
unmatched objects, the specific useful record is the producing PyInstaller
`Analysis-00.toc`/`PKG-00.toc` file-to-source-path mapping, or an equivalent exact
copy/REDIST record. The current job does not log it, and no retained public copy
is established; do not claim the uploaded dist artifact includes it.

Y4-V (exact VC grant linkage), Y4-U (exact SDK coverage, particularly the four
forwarders) and Y4-T (scoped downstream terms/notice arrangement) remain explicit.
Exact path/hash ledgers are project evidence controls, not universally prescribed
licence attachments. Actual eligible-copy and applicable grant conditions still
need support; an evidence gap is not itself a finding of prohibited distribution.

`yt-dlp-microsoft-build-log.json` indexes the unchanged log, selected safe line
citations, held job/artifact comparison, two new metadata responses and limits.
Original responses and pre-edit record snapshots are retained under
`packaging/vendor/redistribution/yt-ms-log-review-20261126/`.
No application tests or manual GUI checks were needed for this evidence-only
increment. No package/runtime/SDK payload, build or release asset was obtained.

## Y4 selected-Python-package inspection completed

The [exact Python package inspection](YT-DLP-PYTHON-PACKAGE.md) is now complete; the earlier proposed ZIP lookup is fulfilled. The 33,210,246-byte official archive matches its published SHA-256. Read-only embedded-MSI/CAB inspection found exact matches for both VC 14.51.36247.0 DLLs and the accompanying Python CRT notice. None of the 43 UCRT/API-set objects, including the four forwarders, is present in the included installed-file inventory. The manifest references an external UCRT MSI; it was not downloaded or executed.

These results establish a matching VC payload and supplied conditional downstream guidance, not permission from hashes or official-package inclusion. Y4-V retains the grant/authorization interpretation, Y4-U the exact eligible-copy coverage, and Y4-T the recipient terms arrangement. No global review flag advances. Further generic archive collection is not the next step: review the concrete missing grant/REDIST evidence or a separately approved distribution alternative described in that report. Completed FFmpeg/Y1–Y3 and their limits remain intact.

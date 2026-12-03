# yt-dlp Microsoft runtime review (Y4)

2026-11-26. Scope: the Microsoft files inside the existing yt-dlp 2026.10.26
Windows x64 executable, not AudioScribe's separate Python runtime. **Y4 remains
incomplete:** primary grants and conditions are collected, but exact acquisition
channel/file eligibility and the downstream terms arrangement are not established.
This is an evidence review, not legal certification or a new application licence.

No SDK/compiler/installer, replacement executable or runtime binary was downloaded.
Only bounded Microsoft licensing/deployment pages and original linked licence
documents were preserved. No application/build/release behavior changed.

The subsequent [single provenance pass](YT-DLP-MICROSOFT-PROVENANCE.md) identifies
the release-associated Windows x64 job, exact SDK package manifests and their
declared original RTF licence. Its earlier log API request returned 403; the user has since supplied the
raw log, reviewed in [the bounded log follow-up](YT-DLP-MICROSOFT-BUILD-LOG.md).
SDK package metadata does not provide a DLL-content manifest. It also clarifies that local REDIST.TXT
files supplement the web list and that third-party distribution does not
automatically require the recipient to hold a personal Visual Studio licence.
The raw-log handoff is fulfilled. The next bounded step is static inspection
of its exact selected Python ZIP, not another open-ended search or SDK install.

## Exact files and acquisition evidence

The vendor and packaged yt-dlp executable hashes still match the pinned official
artifact. All **45** embedded Microsoft files rehash against the earlier static
inventory; versions and hashes are individually recorded in
`yt-dlp-microsoft-runtimes.json`:

| Group | Version | Files | Rights channel to establish |
| --- | --- | ---: | --- |
| `VCRUNTIME140.dll`, `VCRUNTIME140_1.dll` | 14.51.36247.0 | 2 | Applicable Visual Studio distributable-code grant/redist origin, or authorized upstream distributor chain |
| `ucrtbase.dll` | 10.0.26100.1742 | 1 | Applicable Windows SDK/UCRT redistribution terms and source redist location |
| `api-ms-win-crt-*` forwarders | 10.0.26100.1742 | 13 | Same SDK provenance/list question, checked by filename |
| `api-ms-win-core-*` forwarders | 10.0.26100.1742 | 29 | Same provenance question; do not assume all are UCRT-eligible merely from their names |

Existing evidence establishes: download of the official yt-dlp artifact; the
versioned workflow's x64 `windows-2025` runner, Python `3.14`/`check-latest`,
locked dependencies and PyInstaller packaging; and the actual frozen file bytes.
It does **not** record each runtime's original VC redist/SDK redist versus system
directory or its applicable grant chain. The supplied log now identifies the
precise upstream CPython 3.14.10 x64 ZIP and installation path, but not individual
Microsoft DLL origins. Published package digest metadata is held; the ZIP itself
has not been downloaded or inspected in this increment. A file version, valid signature, Windows installation, runner availability
or public download is not treated as redistribution permission.

Python 3.14.10's original `PC/crtlicense.txt` is held. Its text is already present
in the actual embedded upstream notice. It summarizes Microsoft conditions but
refers to Microsoft's terms; it is not a replacement for the governing grant.
Do not substitute AudioScribe's Python 3.14.5 notice for this separate runtime.

## Primary documents collected and what each establishes

Original documents, resolved URLs, sizes and locally measured SHA-256 hashes are
under `packaging/vendor/redistribution/yt-ms-runtime-20261126/`; derived text is
kept separately. The tracked JSON indexes all original responses. Word documents
were read through their XML; they were not resaved or installed.

1. [Visual Studio 2026 distributable list](https://learn.microsoft.com/en-us/visualstudio/releases/2026/redistribution)
   permits listed, unmodified runtime files under the applicable Visual Studio
   licence. It includes the `VC/redist` directory/folder grant and excludes debug
   non-redist and pre-release/preview components. It does not grant rights just
   because a matching basename exists on a machine.
2. [Visual Studio Community 2026 terms](https://visualstudio.microsoft.com/license-terms/vs2026-ga-community/),
   original linked `Visual_Studio_2026-License-Community_ENU.docx`, last updated
   2025-10-01: the actual distributable-code grant, conditions and third-party
   distribution clause. This is a documented possible licensed route, not an
   assertion that upstream or the user acquired the files under Community.
   Another licensed edition's applicable terms may instead govern.
3. [Visual C++ V14 runtime terms](https://visualstudio.microsoft.com/license-terms/vs2026-ga-visualcpp-v14-redist-runtime/),
   original `Visual-C-V14-License-Redistributable_and_Runtime_ENU.docx`, dated
   2025-10-01: permits installation/use; its scope restrictions prohibit sharing/
   distribution absent another applicable grant. **The end-user runtime licence
   alone is not a redistribution grant.** Copying this document does not fix that.
4. [Diagnostic/Build Tools 2026 terms](https://visualstudio.microsoft.com/license-terms/vs2026-ga-diagnostic-buildtools/),
   original linked DOCX: contains build/use rights, including a limited open-source
   dependency build route. Those permissions must not be confused with the
   Visual Studio distributable-code grant or a licence to redistribute an SDK.
5. [Windows SDK terms](https://learn.microsoft.com/en-us/legal/windows-sdk/license),
   officially titled SDK for Windows 10 and applying to specified updates unless
   other terms accompany them: grants conditional redistribution of listed code,
   includes a third-party distributor clause and sets downstream requirements.
   Applicability to the exact 26100 acquisition channel still needs mapping;
   a generic family document is not proof of where these copies were obtained.
6. [Windows SDK REDIST.TXT list](https://learn.microsoft.com/en-us/legal/windows-sdk/redist),
   marked updated 2024-10-21: identifies x64 `Windows Kits/10/Redist/ucrt/DLLs`
   paths, subject to the SDK terms. **39 of the 43 non-VC filenames match.**
7. [UCRT deployment guidance](https://learn.microsoft.com/en-us/cpp/windows/universal-crt-deployment?view=msvc-170)
   identifies UCRT as an OS component, SDK app-local deployment, and Windows
   10/11's preference for the system UCRT. This is deployment guidance, not a
   substitute licence. Ignoring a bundled local copy at runtime does not stop
   shipping that copy from being redistribution.

The attempted older `LinkId=510669` resolved to an unrelated PowerShell page.
It is preserved only as an excluded retrieval attempt, **not SDK licence evidence**.
No third-party mirror is used as the governing permission document.

## Four filenames not established by the published SDK list

These exact 10.0.26100.1742 files are absent from the preserved x64 list:

- `api-ms-win-core-fibers-l1-1-0.dll`
- `api-ms-win-core-fibers-l1-1-1.dll`
- `api-ms-win-core-kernel32-legacy-l1-1-1.dll`
- `api-ms-win-core-sysinfo-l1-2-0.dll`

Absence from that older list is **not proof that redistribution is forbidden**.
It means this list does not establish their eligibility. A matching SDK release's
local REDIST/licence/manifest, an applicable broader directory grant with proven
origin, or another actual applicable Microsoft grant could settle them. The
other 39 matches establish listed names, not the missing acquisition provenance.
Do not remove/replace files or infer exclusion from an absent binary string.

## Conditions versus the current arrangement

| Condition | Evidence / current status |
| --- | --- |
| Actual eligible distributable copies and applicable grant | **Unestablished** for the exact two channels; four forwarders additionally lack published-list coverage. |
| Distribute only unmodified permitted runtime objects with a functional application, not standalone runtime/tool distributions | Current hash-preserved bundled objects and AudioScribe/yt-dlp's substantial function support this form. This does not supply the missing grant. |
| Windows platform limitations where applicable | Intended Windows 11 x64 distribution meets the stated target; no non-Windows deployment is proposed. |
| No pre-release/debug non-redist components | Names are release-like; exact production/redist provenance remains part of the first condition. A version/name alone cannot prove this. |
| Preserve copyright, trademark, patent and supplier notices; no implied Microsoft endorsement | Bytes and original embedded notice are preserved; final Y5 notice staging remains unreviewed. |
| Downstream distributors/end users must agree to protective terms where the grant requires it | **Not established by current release documentation.** README/third-party notices are not evidence of an implemented agreement arrangement. No mandatory new GUI dialog is inferred; an appropriate delivery/terms method must be selected and documented. |
| SDK-specific copyright/program notice and indemnity obligations; Visual Studio grant's applicable distribution/indemnity and excluded-source-licence conditions | Conditions need assessment under the actual grant. They are not resolved by a notice hash or by calling the whole package GPL. No application licence is selected here. |

Visual Studio terms allow a licensed developer to permit third-party distributors
to redistribute code as part of its applications. SDK terms also contain such a
route. Therefore **do not require a new paid Visual Studio purchase or personal
SDK install merely because AudioScribe is a downstream distributor**. Establish
the actual upstream permission chain or a valid direct grant instead. The
current evidence does not settle that channel; no invoice, acceptance or licence
is invented on the user's or upstream's behalf.

## What must accompany files; what is merely review evidence

- Keep the Microsoft/supplier notices in the unchanged DLLs and the original
  upstream Python CRT notice/other required Python licence material. The CRT
  notice is already embedded; preserve it during final Y5 consolidation.
- Supply the applicable component terms/notices and the downstream protective
  terms required by the actual grant. Do not apply Microsoft restrictions to
  unrelated AudioScribe/GPL source, or describe the Microsoft DLLs as freely
  sublicensed under GPL. An agreement method is still undecided; simply adding
  an attribution file is not shown to meet an agreement requirement.
- Preserve any separate component notices actually required/accompanying the
  matched licensed distribution. No specific extra third-party notice text is
  invented from a generic "may include" clause; that check depends on provenance.
- Full VS/SDK EULAs, distributable lists and acquisition hashes are useful primary
  **review evidence**. The reviewed clauses do not universally require shipping
  the complete Visual Studio/SDK licence agreement as an attribution attachment
  to every application, let alone an SDK or compiler. Do not turn that conservative
  archival practice into an asserted licence obligation.
- A final mandatory document packet cannot yet be certified: the exact SDK/grant
  mapping and recipient arrangement are unfinished. The collected runtime EULA
  is not used to manufacture redistribution rights.

## GPL System Library analysis

GPLv3 section 1 excludes qualifying System Libraries from Corresponding Source;
it describes OS/compiler major components and interfaces. UCRT is documented as
an OS component, supporting that classification for a Windows-targeted program.
VCRUNTIME is a compiler support runtime, providing a separate compiler-major-
component analysis. These are strong, reasoned source-exclusion candidates, not
a declaration that every DLL bearing an API-like name is automatically exempt.
Retain the classification and Microsoft terms separately in the final Y7 review.

This does not require collecting Microsoft's proprietary source or whole SDK.
Nor does a GPL source exception supply Microsoft redistribution permission,
erase a separate licence's terms, or establish all excluded-licence/combined-work
conditions. No SDK/compiler source collection is proposed and no Y1–Y3 review is
reopened. Y3's reconstruction remains statically checked but uncompiled.

## Finite remaining blockers and next step

| ID | Exact missing evidence/decision | Why it matters / practical closure |
| --- | --- | --- |
| **Y4-V** | Acquisition/redist-path and applicable grant chain for VCRUNTIME140/140_1 **14.51.36247.0** | Trace the exact yt-dlp Windows x64 build/selected Python binary package and VC redist origins. Record applicable Visual Studio edition/released redist grant or licensed upstream third-party distribution route; the use-only runtime EULA is insufficient. No installer is needed merely to inspect those records. |
| **Y4-U** | Acquisition/source directory plus matching SDK/UCRT grant/list for the **43 files at 10.0.26100.1742**, expressly covering the four named forwarders | Obtain the producing environment's small SDK licence, version-specific REDIST/manifest or applicable directory grant and compare source paths/hashes. Do not assume current generic name matches cover every byte or system-file copy. No SDK package/compiler download is authorized or necessary just to request these texts/manifests. |
| **Y4-T** | Recipient/distributor terms arrangement and final scoped document packet | Once the actual grant is mapped, specify how applicable protective terms are delivered/agreed to and which actual notices must ship. No app licence or GUI behavior is chosen here; Y5 will consolidate the verified packet. |

**One concrete next action:** review the distribution decision described in
[the completed Python-package inspection](YT-DLP-PYTHON-PACKAGE.md). The selected
ZIP lookup is fulfilled. Both VC copies and their original conditional notice
are established; the 43 UCRT/API-set objects are absent from its installed-file
inventory. A specific eligible-copy/REDIST grant or equivalent upstream record
could still settle coverage, but no retained public record is known. Repeated
archive/hash searches are not a substitute. Do not waive the gate; if the record
is unavailable, review a separately scoped Windows 11 distribution alternative.

Static verification: 45 embedded file hashes/versions, complete filename comparison,
document response hashes and original CRT notice inclusion. No application tests,
manual runtime checks, installation, compilation or release assembly occurred.
Y4 and all existing incomplete inventory flags remain unreviewed. Y1–Y3 and
their documented limits, FFmpeg and unrelated changes remain preserved.

## Y4 selected-Python-package inspection completed

The [exact Python package inspection](YT-DLP-PYTHON-PACKAGE.md) is now complete; the earlier proposed ZIP lookup is fulfilled. The 33,210,246-byte official archive matches its published SHA-256. Read-only embedded-MSI/CAB inspection found exact matches for both VC 14.51.36247.0 DLLs and the accompanying Python CRT notice. None of the 43 UCRT/API-set objects, including the four forwarders, is present in the included installed-file inventory. The manifest references an external UCRT MSI; it was not downloaded or executed.

These results establish a matching VC payload and supplied conditional downstream guidance, not permission from hashes or official-package inclusion. Y4-V retains the grant/authorization interpretation, Y4-U the exact eligible-copy coverage, and Y4-T the recipient terms arrangement. No global review flag advances. Further generic archive collection is not the next step: review the concrete missing grant/REDIST evidence or a separately approved distribution alternative described in that report. Completed FFmpeg/Y1–Y3 and their limits remain intact.

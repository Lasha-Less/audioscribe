# Y4: bounded Microsoft runtime provenance pass

2026-11-26. This pass concerns only the existing yt-dlp 2026.10.26 Windows x64
executable's Microsoft runtime files. It does not reopen FFmpeg or Y1–Y3.
**Y4 remains incomplete for exact-copy eligibility/provenance and a documented
downstream terms arrangement.** A downstream redistribution route is established
in the primary terms; requiring the user to buy/install Visual Studio is not the
conclusion of this review.

## Exact release/build trace

The publication tag resolves to `f264a6cbd1f630894da0f368df00f8aae50140e0`,
whereas frozen version constants identify source commit
`c91f8de0bfb3577894abad716eaaa01659e6bd14`. Querying only the later tag's runs
missed the producing release context. The source-head/publication-day query
identified the release-associated run:

- [Release 40409891306](https://github.com/yt-dlp/yt-dlp/actions/runs/40409891306),
  started 2026-10-26 22:06:56 UTC, source head `c91f8de...`.
- [Build / windows (x64), job 121877791023](https://github.com/yt-dlp/yt-dlp/actions/runs/40409891306/job/121877791023).
- The run publishes artifact `build-bin-windows-x64`, ID `12692618283`, recorded
  archive digest `75497cad4bf55340a915dec7dd1f592c6e259a8badba062f31821e6e9a0003d3`.
  This is an artifact-archive digest, not the yt-dlp.exe digest. No artifact
  payload was downloaded and no claim is made to have read its internal TOC.

This matches the cached publication timestamps, exact source head and pinned
workflow. The held workflow chooses `windows-2025`, Python `3.14` with
`check-latest`, locked packages and PyInstaller. Frozen evidence identifies
Python 3.14.10 and all 45 Microsoft file hashes/versions. The pinned PyInstaller
source explains that collected libraries can come from MSVC/SDK or system paths,
then be flattened to the bundle root: archive-root placement does not recover
the original acquisition path.

The exact job-log request returned **HTTP 403**, with a repository-admin-rights
message. This identifies an access boundary, not absent historical logs. It does
not prove that signing into the browser will provide access. No credentials,
permissions or account settings were changed and no log result was invented.
That was the API result at the end of the earlier pass. The user has now
supplied the raw browser log, reviewed in [the bounded log follow-up](YT-DLP-MICROSOFT-BUILD-LOG.md).
It establishes the selected Python package and runner image; per-DLL collection
paths and the applicable grant chain are still not established.

### Manual retrieval fulfilled: unchanged raw log reviewed

The user supplied `yt-dlp-2026.10.26-windows-x64-job-121877791023.txt` in the
recorded directory. The 71,658-byte/718-line log hashes to
`c542adb97b950fa208c587e7252577f919eaaf389b16c7a161130f3fdc8535d4`.
It matches the expected job/source head/artifact and appears complete through
cleanup, without an independently verified server raw-log digest. All 22 groups
close. The prior API-error file is preserved separately.

The log names CPython 3.14.10 x64's exact `actions/python-versions` package,
toolcache installation and `python314.dll` source. The release metadata reports
the package size and digest; no Python/SDK/installer payload was downloaded.
The log omits all 45 Microsoft DLL source paths. See the follow-up for safe
line citations, limits and the exact package to inspect next, rather than asking
the user to retrieve the same log again.

## Exact SDK package records and list scope

Official NuGet manifest endpoints for **Microsoft.Windows.SDK.CPP** and
**Microsoft.Windows.SDK.CPP.x64**, both **10.0.26100.1742**, returned the exact
versioned Microsoft package metadata. The x64 package pins the base package to
`[10.0.26100.1742]`. Both declare licence acceptance and link to
`https://aka.ms/WinSDKLicenseURL`, which resolves to Microsoft's original
`sdk_license.rtf`. That RTF is now preserved byte-for-byte; derived readable text
is separate. **No nupkg, SDK payload, installer or DLL was downloaded.**

These records establish a real exact-version package and its declared licence
route. They are **package-level manifests, not file-content manifests**. They
neither prove the four named DLLs are in that package nor prove the frozen
executable acquired its DLLs from NuGet rather than an SDK/VC/system directory.

The package-linked RTF's section 2(a)(i) incorporates local REDIST.TXT files **and**
the web list. It also says editions can differ and lists can be extended.
Therefore the 2024 web filename page is **not the sole exhaustive eligibility
source for every SDK edition/version**. It is not, however, a blanket grant to
redistribute every file in an SDK: an applicable local list/directory grant or
other permission must still cover the objects concerned.

The four forwarders remain a concrete unresolved check, not an automatic denial:

- `api-ms-win-core-fibers-l1-1-0.dll`
- `api-ms-win-core-fibers-l1-1-1.dll`
- `api-ms-win-core-kernel32-legacy-l1-1-1.dll`
- `api-ms-win-core-sysinfo-l1-2-0.dll`

Their 10.0.26100.1742 identities remain verified locally. Neither their legal
coverage nor their origin is established by the nuspec, the generic page's
absence, file presence, a signature or an operating-system version string.

## Downstream permission: no automatic personal VS licence requirement

The held Microsoft Visual Studio Community 2026 terms' **Right to Use and
Distribute / Third Party Distribution** provisions let a licensed developer
authorize distributors to pass Distributable Code on **as part of its
applications**, subject to the applicable conditions. The exact SDK package's
RTF section 2(a)(i) contains the equivalent route for its programs. Other licensed
Visual Studio editions may govern the actual upstream build; Community is not
silently asserted to be the producer's edition.

This is a real downstream route, separate from a direct development-tool licence.
The absence of a personal Visual Studio installation/invoice is **not itself a
blocker** for an authorized downstream distributor. Python's original CRT notice
expressly contemplates further distribution under conditions, and yt-dlp offers
redistribution of the upstream program with that notice embedded. These support
an intended downstream chain. They do not replace the exact Microsoft eligibility
check or authorize copying arbitrary DLLs as a standalone runtime product.

For AudioScribe, the relevant form is redistribution of the unchanged upstream
yt-dlp program, including its eligible Microsoft objects, with our application.
The established clauses permit such third-party distribution in principle; the
remaining question is whether these exact copies and this grant chain meet the
conditions. Neither a new paid licence nor disclosure of a private invoice is
prescribed as the sole means to establish that evidence.

## What “recipient protections” actually means

The exact SDK RTF **2(a)(ii), Distribution Requirements**, imposes on the SDK
licensee distributing Distributable Code the duty to require protective terms
for downstream distributors and end users. The Visual Studio Community terms
have the parallel requirement. The short clause is quoted in the task Report;
the original RTF and extracted text preserve the exact wording for checking.

**Whom it binds:** in the first instance, the Microsoft licensee exercising the
distribution grant. A downstream distributor's actual obligations come from the
permission/terms passed down to it and any Microsoft terms it separately accepts.
It does not make every end user a Visual Studio developer or require them to
accept the entire IDE/SDK developer agreement merely to run AudioScribe.

**Concrete effect on this ZIP:** retain Microsoft/Python notices; identify the
Microsoft components and their separate terms; preserve the applicable rights
and restrictions through further sharing. The recipient terms must provide the
required protection for **Microsoft's code**, not impose Microsoft source-code
restrictions on unrelated GPL/AudioScribe code. Use-only runtime terms are not
misrepresented as the distribution grant.

**What is not established:** whether the intended delivery/documentation method
constitutes sufficient agreement under the actual applicable terms and law.
Copying an attribution file is not proof of agreement. Conversely, the reviewed
clause does **not** prescribe a click-through GUI, installer, account or signature;
the earlier review must not be read as requiring one. A scoped runtime-terms
notice made available with the download and retained in the ZIP is a concrete
candidate for review, not an already implemented or legally certified mechanism.
No app licence or UI behavior is chosen in this pass.

## Requirements, preferences and the finite stopping point

- **Actual conditional obligations:** eligible objects, an applicable upstream
  or direct grant, unmodified permitted copies with a substantive application,
  preserved notices, and the protective downstream terms/restrictions imposed
  by that grant. Platform, source-licence and other stated conditions still apply.
- **Project evidence preferences:** exact pinned hashes, recorded source paths,
  archived terms, local manifests and reviewed-role flags. These help show
  compliance; the licences do not universally demand a private invoice or a
  file-by-file chain-of-custody ledger. Lack of our preferred record is not proof
  of infringement. Still, the exact four-file eligibility/terms question is real.
- **Unresolved interpretation:** sufficiency of the actual downstream grant/terms
  chain and recipient agreement method for this arrangement. No claim of legal
  certification or automatic personal Visual Studio licence requirement is made.

**The unanswered question:** which applicable Microsoft distributable-file
grant/list covers the exact runtime objects collected by the identified release
job, particularly the four forwarders, and how are its protections carried through
our distribution? The bounded pass stops here; no indefinite package/term search
is initiated and Y4 stays open.

Practical alternatives are finite:

1. The raw-log retrieval is complete. Inspect the exact selected Python ZIP
   statically, verifying its published digest, original licensing materials and
   runtime-file hashes. No installer execution or SDK payload is needed. Do not
   assume files missing from it came from a particular SDK/system directory.
2. If that evidence cannot be obtained, keep this build unreleased. In a separately
   reviewed future implementation, consider an upstream-supported Windows 11 build
   relying on the OS UCRT and a runtime payload with documented distribution
   coverage. That is an alternative packaging change, not a change made here,
   and does not waive VC runtime permissions or require users to install Python.

**One next step:** review the distribution route after
[the completed selected-Python-package inspection](YT-DLP-PYTHON-PACKAGE.md).
The ZIP contains both matching VC objects with a conditional notice, but not
the 43 UCRT/API-set installed files. Exact eligible-copy coverage and scoped
recipient terms remain; no additional generic archive hunt is proposed.

Original metadata/manifest/licence responses and hashes are indexed in
`yt-dlp-microsoft-provenance.json`. The 403 is preserved, not labelled successful.
No source/SDK/installer/runtime payload, account change, build, application change,
message or release occurred. Completed work and release flags remain unchanged.

## Y4 selected-Python-package inspection completed

The [exact Python package inspection](YT-DLP-PYTHON-PACKAGE.md) is now complete; the earlier proposed ZIP lookup is fulfilled. The 33,210,246-byte official archive matches its published SHA-256. Read-only embedded-MSI/CAB inspection found exact matches for both VC 14.51.36247.0 DLLs and the accompanying Python CRT notice. None of the 43 UCRT/API-set objects, including the four forwarders, is present in the included installed-file inventory. The manifest references an external UCRT MSI; it was not downloaded or executed.

These results establish a matching VC payload and supplied conditional downstream guidance, not permission from hashes or official-package inclusion. Y4-V retains the grant/authorization interpretation, Y4-U the exact eligible-copy coverage, and Y4-T the recipient terms arrangement. No global review flag advances. Further generic archive collection is not the next step: review the concrete missing grant/REDIST evidence or a separately approved distribution alternative described in that report. Completed FFmpeg/Y1–Y3 and their limits remain intact.

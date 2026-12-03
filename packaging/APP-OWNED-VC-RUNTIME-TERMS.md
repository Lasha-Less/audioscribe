# AudioScribe's retained VC runtime: bounded terms assessment

2026-11-26. This review concerns the two Python-supplied VC 14.42.34438.0
runtime DLLs in the disposable app-only GUI candidates. It does not reopen
external tools, UCRT source collection or completed FFmpeg work.

**Latest project state:** the user has adopted specific component wording and
its implementation. The packaged-Windows control is delivered and automatically
verified; manual appearance acceptance remains pending. This decision is not a
guarantee of legal sufficiency and does not clear unrelated release requirements.
The conditional grant/interpretation analysis below remains historical evidence,
not an instruction to restart compiler inspection or redistribution research.

The user subsequently passed the first candidate's window-behavior, scrolling
and button checks. Agreed wording and third-party document-selection refinements
are in the separate `agreement-refinement-20261127` candidate. The original
agreement/digest and all original notices remain unchanged; only this limited
follow-up review is pending. See the latest section of `BUILD-AGREEMENT.md`.
No licensing research or release-condition change accompanies these refinements.

## Previous review proposal (historical)

The latest bounded presentation task replaces the earlier custom restriction/
liability draft with an unchanged copy of Python's original Windows notice,
short Microsoft-only scope text and our proposed acknowledgement. See
`drafts/NOTICE-PRESENTATION.proposed.md` for the concrete offline-capable first-
launch proposal and `drafts/THIRD-PARTY-NOTICES.proposed.md` for the fresh notice
front page. Earlier references below to the custom draft describe its previous
version; they are not instructions to activate it. No prompt is implemented.

## Adopted project decision and delivered control

The user has now adopted specific Microsoft-component wording and authorized
its implementation. `audioscribe/resources/component-terms/microsoft-components.txt`
is canonical, with adoption basis in sections 4, 7, 10, 13 and 14 of the reviewed
VS Community 2022 terms and Python's Windows notice. The text is AudioScribe's
wording; no legal-sufficiency guarantee or exact-producer-contract claim is made.
Earlier unadopted drafts and clarification plans below are historical and do not
instruct more research. They are superseded operationally by this project decision.

The packaged Windows gate and separate atomic digest record are implemented;
original notices are bundled unchanged and accessible offline/on later launches.
Source GUI/CLI startup is unchanged. `BUILD-AGREEMENT.md` records 177 passing
tests, the separate candidate and isolated EXE checks. The implementation is
delivered, with manual visual acceptance still pending. No old reviewed-role
flags or overall release readiness are cleared by this decision. No application
licence is chosen. Do not resume compiler inspection or redistribution searches.

## Exact objects and origins

| Candidate path | Version | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `_internal/vcruntime140.dll` | 14.42.34438.0 | 120400 | `052ad6a20d375957e82aa6a3c441ea548d89be0981516ca7eb306e063d5027f4` |
| `_internal/vcruntime140_1.dll` | 14.42.34438.0 | 49776 | `6a99bc0128e0c7d6cbbf615fcc26909565e17d4ca3451b97f8987f9c6acbc6c8` |

The existing real Analysis assembly audit names `C:\Program Files\Python314\`
as the source of both objects. Fresh hashes match those installed copies,
the accepted build and both successful isolated candidates. Windows file
metadata identifies the version above. These are not yt-dlp's 14.51 objects.
Python's full installed licence matches the reviewed notice collection; its
Windows CRT notice matches the original versioned CPython 3.14.5 text after
line-ending normalization. Prior interpreter identification is not a claim
that we verified an installed interpreter by hashing an unrelated installer.

Hashes and publisher signatures establish identity/integrity, not permission.
No new runtime binaries, installers, SDKs or source archives were obtained.

## Primary basis, and what it does not prove

1. [CPython 3.14.5 Windows CRT notice](https://github.com/python/cpython/blob/v3.14.5/PC/crtlicense.txt)
   explicitly addresses further distribution, states that redistribution of
   the Windows interpreter complies if its stated restrictions are observed,
   and requires protection of Microsoft's code. It expressly separates that
   code from Python and programs running on Python. This is positive upstream
   conditional downstream guidance, not just an attribution/signature.
2. [Visual Studio Community 2022 terms](https://visualstudio.microsoft.com/license-terms/vs2022-ga-community/),
   section 4(a), permits listed object-code distribution and third-party
   distribution as part of the licensed developer's applications. Section
   4(b) supplies functionality and recipient-protection conditions; 4(c)
   supplies restrictions. Sections 7, 10, 12-14 address reserved rights,
   exports, mandatory rights, warranties and liability.
3. [Visual Studio 2022 REDIST list](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution),
   **Visual C++ Runtime Files**, permits unmodified files in the VC redist
   directory hierarchy with the program, excluding debug-nonredist directories.
   Its leading condition ties permission to the applicable licence. The list
   is a directory grant, not a hash/version-by-version catalogue.
4. [Microsoft deployment guidance](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files?view=msvc-170)
   describes app-local DLL deployment, with servicing caveats. Its direct
   licensed-user limitation must be read with the licence's express
   third-party-distributor route, not as a requirement that every downstream
   app user buy or install Visual Studio.

**Interpretation supported for this arrangement:** distributing the unchanged
Python interpreter/runtime as part of substantive AudioScribe functionality
follows Python's supplied downstream permission/conditions and the Microsoft
third-party route. We are not claiming an independent right to extract arbitrary
Windows files, distributing a standalone VC product, or relicensing Microsoft's
code as AudioScribe code. Retaining both DLLs with Python supports this reading.

**Limit:** the installed files do not identify PSF's exact Visual Studio edition,
private developer agreement or originating redist directory by themselves.
Community 2022 is the public version-family grant analysed, not an assertion
that PSF used that edition. Python's explicit downstream notice is the basis for
reasonable reliance on authorized redistribution; a private invoice or a full
compiler archive is not prescribed proof. If that reliance is rejected, the
alternative is a targeted authorization clarification or a separately reviewed
user-installed Microsoft runtime prerequisite, not indefinite file collection.

Do not import later Visual Studio 2026 terms into these 2022-family objects.
In particular, the downloaded 2022 Community section 4(b) has the functionality
and protective-agreement requirements, **not** the indemnity added in the held
2026 Community text. A different upstream edition may have different terms;
this review neither imposes an unestablished indemnity on our users nor claims
the producer's full private agreement has been recovered.

## Conditions and practical effect

| Condition / supporting clause | Practical effect and assessment |
| --- | --- |
| Authorized listed object code; VS 2022 4(a), REDIST Visual C++ Runtime Files; Python CRT notice | Keep these unchanged Python-supplied release runtime objects with Python/AudioScribe. The established downstream route supports this; public availability alone would not. Exact producing edition remains the qualified reliance described above. |
| Significant primary functionality; VS 2022 4(b), first item | AudioScribe supplies its actual GUI/download orchestration and Python application, rather than repackaging a runtime as the product. Supported by existing implementation; a free price does not remove or defeat this condition. |
| Downstream protective agreement; VS 2022 4(b), second item, reiterated by Python CRT notice | Distributors and external end users must agree to protective terms for Microsoft code. Draft wording is separate. Neither hash checks, a licence filename nor an OS signature establishes agreement. Delivery/assent remains the concrete decision. |
| Unmodified code and preserved notices; REDIST directory grant, VS 2022 7 notice restriction, Python CRT notice | Preserve the DLL bytes and embedded copyright/trademark/patent notices; retain Python's full licence/CRT conditions and scope information. Verified bytes are unchanged. Preserve these on later redistribution too. |
| No preview/pre-release/beta components; VS 2022 4(c), first item | Ship the existing stable Python release runtime payload, not debug or preview runtime replacements. The established Python release provenance and ordinary release DLL identities support this; a version string alone would not establish a grant. No debug DLLs are in scope. |
| No misleading Microsoft branding; VS 2022 4(c), second item; Python CRT notice | Do not name/advertise AudioScribe as Microsoft-produced or endorsed. Plain factual third-party attribution is appropriate. Nothing in the current app identity claims Microsoft endorsement. |
| No source-relicensing of Microsoft code under an Excluded License; VS 2022 4(c), final item | Do not grant recipients source-disclosure/modification rights over Microsoft's proprietary code through AudioScribe's licence. It does not automatically forbid a separately licensed open-source Python application. The final application licence/combined-work analysis must retain third-party carve-outs. No licence is chosen here. |
| Platform restriction; Python CRT notice | These copies are for Microsoft operating systems/runtime/application platforms. Windows 11 x64 satisfies the proposed target. Do not present these objects as a cross-platform binary payload. |
| Technical-limitations/reverse-engineering/reserved-rights restrictions, subject to overriding rights; VS 2022 7 and 12 | Proposed recipient protection addresses only Microsoft code; preserve nonwaivable legal/open-source rights. Do not apply a blanket no-reverse-engineering rule to AudioScribe, Python, Tk, fonts or other third parties. General IDE restrictions cannot be read to cancel the specific section 4 redistribution grant. |
| No unlawful/malicious/deceptive use; VS 2022 7; Python CRT notice | Keep prohibited conduct out of the Microsoft-component terms. AudioScribe's stated lawful personal-productivity purpose is consistent, but this is not a guarantee about every future user action. |
| Export/end-use compliance; VS 2022 10 | Applicable destination/end-user/end-use laws still apply. No blanket permission for all destinations follows from a free GitHub download. This is a distribution compliance condition, not a requirement to download another permission file. |
| Warranty/liability protection and mandatory local rights; VS 2022 12-14 | Draft disclaims Microsoft warranties/liability only to the extent law allows and preserves mandatory rights. It does not falsely promise Microsoft support or transplant developer IDE obligations onto unrelated components. Whether the final drafting provides sufficient protection is part of the remaining terms review. |

The key Microsoft 4(b) clause is:

> require distributors and external end users to agree to terms that protect the Distributable Code at least as much as this agreement.

This initially binds the developer using the grant. Python passes that condition
to redistributors in its own Windows notice. It does **not** say that every
AudioScribe user must accept the full Visual Studio developer contract or install
an IDE. No cited clause prescribes a particular checkbox, installer or signature.
Conversely, absence of a prescribed interface is not proof that passive inclusion
constitutes agreement under the applicable law.

## Recipient materials and free/application-licence compatibility

The concrete proposed packet is Python's unchanged full licence (including its
Windows CRT conditions), the separate Microsoft-component identification/terms
after review, and retained component notices. Keep them available before download
and in the program folder for offline sharing. The original Microsoft 2022 terms
and REDIST evidence are preserved locally for review; the evaluated clauses do
not expressly require every recipient to receive/accept the entire Visual Studio
IDE agreement. A runtime use-only EULA is not the redistribution grant and is
not substituted for one.

No reviewed clause requires a sale price, per-copy royalty, AudioScribe to be
proprietary or AudioScribe to adopt Microsoft's licence. A free ZIP is therefore
compatible **conditionally**, with genuine assent to adequate component terms,
preserved notices and the remaining conditions. Because AudioScribe's licence
is undecided, final compatibility cannot be declared for every possible choice.
A licence must cover our own code only, acknowledge third-party terms and not
purport to grant rights over Microsoft components. An eventual copyleft choice
needs its own compatibility/system-library analysis; no decision is made here.

`drafts/MICROSOFT-COMPONENT-TERMS.proposed.md` is explanatory proposed text,
**not an upstream permission document or accepted end-user contract**. It is
outside the staged notices and is not consumed by any build. Its protection of
embedded Microsoft runtime code must not be misread as licensing whole Python,
PyInstaller or app binaries under Microsoft terms.

## Finite decision and next step

**Remaining exact question:** does the reviewed component-specific wording,
made conspicuous alongside the download and retained in every online/offline
copy, create the protective agreement required for recipients in the intended
distribution jurisdictions, or is an explicit acknowledgement needed? Are its
warranty/reserved-rights provisions adequately protective? These are drafting/
agreement interpretations, not missing binary/source files.

Recommended next step: review the separate draft and decide the recipient-
agreement arrangement. If assurance is needed, obtain a narrowly scoped legal
review of that text/method, not another SDK/archive. If a binding arrangement
is unacceptable for a simple ZIP, assess requiring users to obtain/install the
official Microsoft runtime separately; Windows 11 alone must not be assumed to
provide VC runtime DLLs. That alternative needs its own technical check and is
not implemented here. No new install or UI step is mandated by this assessment.

That DLL-focused plan proposed closing VC-TERMS after accepting and implementing
the arrangement. The incorporated-code follow-up below qualifies that plan: an
agreement decision alone does not supply a missing static-code grant mapping.
VC-TERMS remains pending; no release flag advances.
All other completed app-only reviews and the pending independent Windows/Inter
verification remain separate.

## Verification and retained evidence

`app-owned-vc-runtime-terms.json` indexes primary documents, hashes, exact
runtime comparisons and preservation checks. Evidence is under
`packaging/vendor/app-vc-terms-review-20261126/`. Only the specific 2022 terms
document, 2022 REDIST web page and exact Python CRT text were retrieved:
127,213 bytes total. Existing 2026 documents were read for comparison, not
applied as the producer's agreement. No generic searches for archives or further
runtime/installer payloads were made.

Static checks establish byte identity of both runtime copies across installed
Python, accepted build and two candidates, exact-version CRT notice inclusion,
and unchanged candidate/build/original-spec/release-manifest hashes. No tests,
GUI runs, builds, release assembly, staging, commits or pushes occurred in this
documentation/terms increment. Overall readiness stays false.


## Follow-up: exact incorporated-code review, 2026-11-26

This follow-up separates a technical finding from its permission interpretation.
It does not activate the proposed agreement. Earlier discussion of that draft
must not be read as establishing that a custom contract or acceptance screen is
required for every compiler-generated binary or for a future DLL-free package.

### Exact candidate and inspected binaries

The retained candidate is:
`packaging/vendor/gui-eps-ucrt-candidate-20261126/output-reviewed/AudioScribe/`.
It is the instrumented EPS/UCRT experiment, not a published release. Its two
separate VC DLLs have not been excluded. Exact inputs inspected:

| File | SHA-256 | Measured size |
| --- | --- | ---: |
| `AudioScribe.exe` | `ad2c986caf94786568fa6ac871dc7b5b62c1b34267dea9b43b5fa4e374b0ffce` | 2,424,643 bytes |
| `_internal/python314.dll` | `18310593c50ad109fc5c95db1fd5c92ecec9e1bfc66c976df9fc11dd62616d5a` | 6,776,544 bytes |

The launcher's full `.text` matches the installed PyInstaller 6.22.3
`bootloader/Windows-64bit-intel/runw.exe`; that file matches the pinned wheel
member exactly. Its bytes are therefore not merely an assumed generic
PyInstaller launcher. The Python DLL matches the installed Python 3.14.5 DLL.
The earlier accepted build and both candidates remain unchanged.

### Positive binary findings

Both are x64 native PE binaries with nonzero native entry points. Neither
supplies a COFF symbol table. The launcher's linker field is 14.51 and Python's
14.44; those fields indicate tool provenance, not a licence or an object list.

Each entry point calls a **local** function that:

- Reads and writes the address identified as `SecurityCookie` by its own PE
  load-configuration directory.
- Checks the conventional x64 default cookie value `0x2B992DDFA232` and handles
  that default specially.
- Collects time, process/thread identity and performance-counter values through
  four positively resolved IAT calls: `GetSystemTimeAsFileTime`,
  `GetCurrentThreadId`, `GetCurrentProcessId` and `QueryPerformanceCounter`.
- Mixes/masks that state and writes the local cookie and its complement.

| Binary | Entry RVA | Local initializer RVA | Function bytes |
| --- | --- | --- | ---: |
| Launcher | `0xE770` | `0xEA00` | 191 |
| Python DLL | `0x1E4174` | `0x1E45BC` | 175 |

The Python entry point checks the process-attach reason before its initializer
call, consistent with native DLL CRT startup. These routines reside inside
these files' executable code, not inside a separately loaded VC DLL. This is
positive structural/behavioral evidence of incorporated CRT startup/security
support. The identification as `__security_init_cookie` is an informed symbol
attribution from behavior, not a recovered PDB name or a byte-identical source
object match. No binary was executed or loaded for this inspection.

This is stronger than an absent import name, a default cookie alone, or an MSVC
version string. It does not identify every runtime object, copyrighted line,
compiler intrinsic, object revision or applicable permission. In particular,
we do not infer that all Python/native binaries contain identical Microsoft
code or that all statically linked runtime functionality is present in Python.

### Separately supplied code and source/build cross-check

- Python directly imports `VCRUNTIME140.dll`, including `memcpy`, `memmove`,
  `memset`, `memcmp`, string helpers, `__C_specific_handler` and type-info cleanup.
  Their implementation is supplied by that separate DLL, not proved embedded
  by these import entries. The full exact import list is retained in evidence.
- Python's many `api-ms-win-crt-*` imports request UCRT stdio, heap, math,
  environment, startup-table and other services from Windows system runtime
  resolution. Prior frozen module evidence records System32 `ucrtbase.dll`.
  The API contract names are not evidence that those DLL files are in the ZIP.
- The launcher imports only Windows system libraries (USER32, COMCTL32,
  KERNEL32, ADVAPI32 and GDI32), with no VC/UCRT import library or delay import.
  This absence alone does not prove static CRT inclusion; the local startup
  routine and exact upstream bootloader mapping provide positive evidence.
- `VCRUNTIME140_1.dll` is separately packaged and used by the included `_wmi.pyd`;
  Python core itself does not directly import it. The whole process's dependency
  graph must not be conflated with one binary's imports.

The [exact CPython 3.14.5 `pyproject.props`](https://github.com/python/cpython/blob/v3.14.5/PCbuild/pyproject.props)
selects `MultiThreadedDLL` for release compilation. The already-held exact
`pythoncore.vcxproj` imports that project configuration. This is the `/MD`
model: dynamic UCRT/vcruntime **plus native startup support in the output**,
not a promise that the executable contains zero CRT implementation. We read the
versioned primary configuration online; no source package/document payload was
downloaded or installed, and the producing command line was not recovered.

Microsoft's [CRT library table](https://learn.microsoft.com/en-us/cpp/c-runtime-library/crt-library-features?view=msvc-170)
explicitly distinguishes `msvcrt.lib` (static native startup for `/MD`) from
`libcmt.lib` (static startup for `/MT`), and explains that startup remains
statically linked with a dynamic UCRT. Its
[DLL startup documentation](https://learn.microsoft.com/en-us/cpp/build/run-time-library-behavior?view=msvc-170)
describes `_DllMainCRTStartup` and security setup, and its
[security-cookie documentation](https://learn.microsoft.com/en-us/cpp/c-runtime-library/reference/security-init-cookie?view=msvc-170)
describes the observed initialization role. These primary explanations support
the component-family attribution; they do not supply our producer's link map.

PyInstaller's [versioned Windows bootloader documentation](https://pyinstaller.org/en/v6.22.3/bootloader-building.html#building-for-windows)
says its supplied bootloaders are self-contained statically linked executables
built with Visual C++. The [pinned `wscript`](https://github.com/pyinstaller/pyinstaller/blob/v6.22.3/bootloader/wscript)
contains the MSVC target/build setup and supplies no producer object manifest
or licence acceptance record. No explicit `/MT` text was found in that file;
we do not manufacture an explicit flag from its absence. Taken with the exact
wheel/code match and local cookie initializer, the documentation supports a
static CRT contribution in this launcher. Its full routine/version inventory
is not recovered from a no-import observation.

### Original notices and legal limits

Python's original Windows notice is positive upstream instruction about
Microsoft Distributable Code and recipients. It does not identify each linked
object or demonstrate identical contributions in every `.exe`, `.dll` and
`.pyd`. The pinned PyInstaller COPYING supplies the project's GPL bootloader
exception and hook notices; it does not contain a separately identified
Microsoft CRT grant. Neither that omission nor the GPL exception cancels or
creates Microsoft's rights. An attribution-only conclusion would be equally
unsupported.

**Technical result:** native CRT startup/security support is incorporated in
both inspected binaries. Python additionally relies extensively on separate
runtime DLLs. The launcher has a self-contained CRT contribution supported by
the exact bootloader mapping and upstream description. Removing two standalone
DLLs would leave the identified local startup routines intact.

**Terms result:** the held VS 2022 section 4(a)-(c) and Python downstream notice
support the earlier conditional route for the two unchanged Python-supplied VC
DLLs. They are not by themselves an exact object-to-grant mapping for the
`msvcrt.lib` startup objects or the later compiler-family static runtime inside
the launcher. The DLL-directory REDIST grant must not be silently stretched
into a complete static-library grant, nor its omission treated as prohibition.
The precise producer edition, library revision and any applicable separately
supplied library terms/permission remain unestablished. The launcher has linker
14.51 metadata, so assuming the 2022-only contract automatically governs it is
particularly unwarranted. Linker version alone is not the actual licence.

Where the actual grant classifies that contribution as Distributable Code and
passes down section 4(b)-equivalent protections, that condition must be met.
What has **not** been proved is that the two exact incorporated contributions
are governed by our selected example agreement on precisely that basis, or that
a custom AudioScribe agreement/acceptance screen is required. The existing
Python CRT notice must be preserved. Its instruction cannot be dismissed merely
because dependencies move to System32, but it does not resolve the narrower
applicability/delivery interpretation for a DLL-free variant by itself.

The proposed agreement remains an inactive draft, not an established release
requirement. It should not be activated to paper over this missing mapping.
No claim is made that simply using Microsoft's compiler creates a recipient-
agreement obligation, nor that a system runtime installer covers copies of
startup code still distributed in other binaries.

### Specific remaining checks and finite next action

- **Python object names:** no matching PDB is held locally. The DLL embeds
  PDB identity `3FB16E44-1E7A-4054-8CB8-86EBF783E4A4`, age 1, filename
  `D:\a\1\b\bin\amd64\python314.pdb`. A matching original PDB may name
  the startup functions and library/object contributions, depending on its
  retained debug streams. This is not guaranteed and was not downloaded.
- **Launcher object list:** no PDB record is present. The exact producing
  link map/build logs or explicit upstream runtime-build declaration could
  identify the static objects and toolchain revision. A Python PDB cannot answer
  that question. No broad binary/source collection is proposed.
- **Permission:** extra symbols or another local launch cannot decide the
  grant/downstream interpretation. Existing evidence is already sufficient to
  reject a claim of zero incorporated runtime code. Avoid demanding a proof of
  every object merely to establish the presence of startup support.

**One concrete next step:** obtain a narrowly scoped interpretation of the
upstream redistribution permission for native CRT startup/compiler-library code
in these unmodified Python and PyInstaller outputs, using this evidence and the
existing notices/terms. The exact question is whether, and under which grant,
those embedded contributions pass a recipient-protection requirement to a
DLL-free downstream package. If clarification from an upstream licence authority
or qualified legal adviser is chosen, prepare that question for user review;
do not contact anyone on the user's behalf. This is not a recommendation for
another archive hunt, compilation or an automatic acceptance-screen requirement.

Read-only inspection evidence, full imports, byte ranges and original findings
are under `packaging/vendor/app-incorporated-runtime-review-20261126/`.
`app-owned-vc-runtime-terms.json` indexes this scoped correction. Preservation
checks pass for 1,019 accepted-build files, 1,978 earlier-experiment files and
1,022 newer-candidate files, original spec and release manifest. No runtime
execution/tests, downloads, installations, builds or release flags changed.


## Bounded official-guidance conclusion, 2026-11-26

This closes the requested official-guidance lookup, not overall redistribution
readiness. No further broad searches, packaging experiment, symbol collection
or upstream message is proposed by this review.

| Scope | Explicit official permission and conditions | Limit |
| --- | --- | --- |
| CPython 3.14.5 itself | Exact-version `LICENSE`, PSF v2 section 2 permits binary redistribution with the licence/copyright retained; section 3 requires a change summary for distributed derivatives. Historical and separately identified incorporated-software terms remain applicable. | PSF's licence does not purport to override Microsoft's conditions. Unchanged interpreter bytes do not become Microsoft-free through packaging. |
| Microsoft code in the Windows CPython build | Exact-version `PC/crtlicense.txt` explicitly addresses embedded Microsoft code, says Windows-interpreter redistribution complies subject to its conditions, and passes on Microsoft's restrictions/protective-recipient-terms requirement. This is affirmative upstream downstream guidance. | It does not name each startup object, the producing Microsoft agreement/edition or a separate static-startup exception. It cannot determine a specific assent mechanism by itself. |
| PyInstaller 6.22.3 bootloader/loader code | Exact `COPYING.txt`, Bootloader Exception, permits embedding/linking the compiled bootloader and related files with other programs and distributing the combination without restrictions arising from those PyInstaller files. Exact `doc/license.rst` reiterates distribution of bundled apps under a chosen licence **subject to dependency licences**. | This exception is from PyInstaller's authors. It is not a separately stated Microsoft CRT licence or authority to waive a third party's conditions. No explicit Microsoft static-CRT pass-through explanation was found in these versioned licence sources. |
| Two separate VC runtime DLLs 14.42.34438.0 | Existing Python origins/Windows notice and the held VS 2022 section 4(a) third-party route support conditional distribution of the unchanged eligible copies with substantive application functionality. The official 2022 REDIST directory grant and section 4(b)-(c) conditions remain the earlier qualified basis. | This is not a proof that the directory grant for separate binaries also covers all startup objects linked from static libraries. No private producer agreement was recovered, and none is assumed necessary just because we use Python. |

Official sources consulted online, without downloading binary/source packages:

- [Exact Python LICENSE](https://github.com/python/cpython/blob/v3.14.5/LICENSE),
  PSF v2 sections 2-3 and incorporated-software qualification.
- [Exact Windows CRT notice](https://github.com/python/cpython/blob/v3.14.5/PC/crtlicense.txt),
  further-distribution paragraphs and Microsoft-only restriction list.
- [Exact Python Windows documentation](https://github.com/python/cpython/blob/v3.14.5/Doc/using/windows.rst),
  reviewed for redistribution/embedding guidance; no specific startup-code
  Microsoft grant/assent explanation was located.
- [Exact PyInstaller COPYING](https://github.com/pyinstaller/pyinstaller/blob/v6.22.3/COPYING.txt),
  Bootloader Exception and runtime-hook distinction.
- [Exact PyInstaller licence guidance](https://pyinstaller.org/en/v6.22.3/license.html)
  and its [versioned source](https://github.com/pyinstaller/pyinstaller/blob/v6.22.3/doc/license.rst),
  including its express dependency-licence qualification.
- [Microsoft 2022 REDIST](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution),
  Visual C++ Runtime Files. Relevant 2022 section 4 terms are already held.

The archived Python documentation URL was not accessible through the web tool;
its exact source-tag LICENSE and Windows documentation were used rather than
silently substituting current-version guidance. No release files were fetched.

### Established recipient conditions versus an unproven mechanism

Retaining Python's licence/copyright and its original Windows Microsoft notice
is supported. That Windows notice explicitly requires protective recipient
terms for Microsoft Distributable Code; it is not merely an acknowledgement.
Its restrictions concern Microsoft code only. It does not require an IDE
installation, assert that every binary contains identical code, or prescribe a
custom AudioScribe contract/acceptance screen. PyInstaller's own exception does
not force an application licence, and does not excuse dependency obligations.
Our broader original-notice staging remains preserved; this review does not
claim every staged document is a mandatory bootloader acknowledgement.

**Exact unresolved grant/clause:** Microsoft VS section 4(a) defines the covered
Distributable Code/grant by reference to a list; section 4(b) requires protective
recipient agreement for code within that scope. Which grant covers the specific
CRT startup objects already linked into the official Python 3.14.5 output and
PyInstaller 6.22.3 runw output, and what downstream conditions does that grant
pass through when those unchanged outputs are redistributed without separate
VC DLLs? Does the existing upstream notice/terms arrangement satisfy it, or is
some additional recipient agreement needed? The reviewed sources do not answer
that application-specific last question. It is not resolved by another binary
hash, /MD versus /MT alone, or the bootloader's GPL exception.

Microsoft's licensing authority can clarify the scope and conditions of its
startup/compiler-library grant. PSF's Windows release/licensing representatives
and PyInstaller's release maintainers can identify the grants/terms used for
their exact output and explain their intended downstream arrangement; they
cannot simply waive rights they do not own. If the grant is identified but
agreement sufficiency remains disputed, qualified legal interpretation in the
intended distribution jurisdiction can address that issue. No clarification
request or other message has been sent.

**One practical next step:** prepare for the user's review a single narrowly
scoped clarification question about section 4(a)/(b) and these two unchanged
upstream outputs, with links to their original notices and the existing binary
findings. Seek an authoritative grant explanation, not another licence archive
or a new packaging experiment. Do not send anything without authorization.
The custom draft stays inactive; its necessity remains unproven. No overall
release readiness or redistribution flag advances.


## Notice-presentation proposal ready for review

2026-11-26. The existing verified Python 3.14.5 Windows notice is copied unchanged
into `drafts/upstream/Python-3.14.5-Windows-CRT-NOTICE.txt`. All 30 original
permission/header documents remain unchanged in the existing notice collection;
a new draft front page provides current, component-specific navigation and
credits. Two historical authored explanations are not proposed as the release
front page. There is no app-licence decision or production staging change.

The previously inactive bespoke draft is simplified: remove our blanket
liability exclusion, reverse-engineering language and other extra restrictions.
Use the upstream notice's own wording and Microsoft-only scope. Our short
acknowledgement and clear source labels are explanatory, not a new grant.
The original old draft is preserved under the ignored review workspace.

One bounded search of primary guidance did not identify an applicable universal
Microsoft-approved downstream EULA template. Python's own notice is reusable
upstream wording; its PSF licence/full notices stay with the packet. The held
standalone newer runtime EULA is not adopted: it grants use of a distinct
Microsoft product, contains distribution restrictions and is neither the grant
for our older copies nor a verified template for incorporated startup code.
No third-party app agreement was copied or treated as authoritative.

**Established method, adapted as a project choice:** Microsoft's documented
[LicenseAgreement dialog](https://learn.microsoft.com/en-us/windows/win32/msi/licenseagreement-dialog)
uses full scrollable text and an explicit accept/reject choice without
preselection. [Microsoft setup guidance](https://learn.microsoft.com/en-us/windows/win32/uxguide/exper-setup)
recommends an agree-and-proceed action and locally available terms. These
installation UX sources support the presentation pattern, not the legal
sufficiency or mandatory use of a first-launch ZIP dialog. Our concrete adaptation
is proposed only: show the original Microsoft-code conditions, `Agree and
continue`/`Exit`, and an independent third-party-notice view; record only the
accepted text digest locally outside the program folder. Offline recipients
make their own choice; the sharer's acceptance state is not part of the ZIP.

**Confirmed requirements:** retain original licences, notices and applicable
credits, preserve Microsoft-only scope, and address the explicit protective-
recipient requirement passed down by Python. **Project preferences:** this
particular prompt, a digest record, consolidated navigation and broader notice
coverage. **Unmet conditions:** final content/assent review must establish that
the original notice plus acknowledgement supplies the protections actually
required; the precise embedded-code pass-through mapping remains the same scoped
interpretation, not a new technical collection task. No consent action or fresh
release packet has been implemented/tested. Merely creating or approving a
presentation document does not set the reviewed flag or establish permission.

The review-ready packet is indexed by `drafts/notice-presentation-manifest.json`.
The next step is user review of the exact wording and single proposed experience,
with only a focused content/grant interpretation if needed. No compiler
inspection, archive collection or packaging experiment follows from general
uncertainty. Builds, application behavior and existing release flags are intact.


### User manual acceptance update (2026-11-27)

The agreement-refinement candidate passed the user's wording, appearance, window
behavior, scrolling, buttons, licence selector and full-document reading checks.
There is no remaining agreement/viewer follow-up review for that candidate.
Preserve it and its UI. This is local manual acceptance, not independent Windows/
Inter verification or legal certification. The subsequent external-tool setup
increment changes no agreement text or licensing decision and reopens no review.

# First-launch Microsoft notice: complete screen and condition review

Review-only transcript, 2026-11-26. No screen, acceptance state or release gate
is implemented or changed. This records the current proposal; the separately
labelled corrections below are not silently inserted into the original notice.

## Complete current proposed screen

**Title:** Microsoft component conditions

**Explanation (our proposed wording):**

AudioScribe includes Python's Windows runtime and Microsoft components.
The conditions below apply only to Microsoft's code. AudioScribe, Python,
Tcl/Tk, PyInstaller, Inter and other components retain their separate licences.

**Scrollable notice (original CPython 3.14.5 text, unchanged):**

```text


Additional Conditions for this Windows binary build
---------------------------------------------------

This program is linked with and uses Microsoft Distributable Code,
copyrighted by Microsoft Corporation. The Microsoft Distributable Code
is embedded in each .exe, .dll and .pyd file as a result of running
the code through a linker.

If you further distribute programs that include the Microsoft
Distributable Code, you must comply with the restrictions on
distribution specified by Microsoft. In particular, you must require
distributors and external end users to agree to terms that protect the
Microsoft Distributable Code at least as much as Microsoft's own
requirements for the Distributable Code. See Microsoft's documentation
(included in its developer tools and on its website at microsoft.com)
for specific details.

Redistribution of the Windows binary build of the Python interpreter
complies with this agreement, provided that you do not:

- alter any copyright, trademark or patent notice in Microsoft's
Distributable Code;

- use Microsoft's trademarks in your programs' names or in a way that
suggests your programs come from or are endorsed by Microsoft;

- distribute Microsoft's Distributable Code to run on a platform other
than Microsoft operating systems, run-time technologies or application
platforms; or

- include Microsoft Distributable Code in malicious, deceptive or
unlawful programs.

These restrictions apply only to the Microsoft Distributable Code as
defined above, not to Python itself or any programs running on the
Python interpreter. The redistribution of the Python interpreter and
libraries is governed by the Python Software License included with this
file, or by other licenses as marked.


```

**Acknowledgement (our proposed wording):**

I agree to the Microsoft-component conditions set out in Python's original
Windows notice above. This agreement concerns Microsoft's code only; it does
not change the licences of AudioScribe or other components.

**Buttons:** `Agree and continue` | `Exit` | `Read third-party notices`

No agreement is preselected. Viewing notices does not accept them. Escape and
closing the prompt have the same effect as Exit. Reading the original notice
and the separate notice index is possible without accepting. There is no
combined licence for AudioScribe, Microsoft and the other dependencies.

## Condition-to-wording crosswalk

**W** below means Python's unchanged Windows notice shown above. **VS** means the
retained official Visual Studio Community 2022 terms, section numbers as held;
this is the previously qualified reference for the Python-supplied separate
VC DLL route, not a recovered producer agreement for all embedded contributions.

| Condition and source | Exact coverage in current screen | Assessment |
| --- | --- | --- |
| Retain Microsoft notices; W first restriction; VS 7 | W prohibits altering any copyright, trademark or patent notice in Microsoft's Distributable Code. | Expressly covered; actual files/notices must also remain intact. |
| No misleading Microsoft endorsement; W second restriction; VS 4(c) | W prohibits use of Microsoft trademarks in program names or to suggest Microsoft origin/endorsement. | Expressly covered. |
| Microsoft platform only; W third restriction | W prohibits distributing the code to run on a platform other than Microsoft operating systems, run-time technologies or application platforms. | Expressly covered; proposed target is Windows 11 x64. |
| No malicious/deceptive/unlawful program; W fourth restriction | W prohibits including the code in malicious, deceptive or unlawful programs. | Expressly covered. |
| Protective agreement for further distributors/end users; W further-distribution paragraph; VS 4(b) | W requires downstream protective terms; our acknowledgement agrees to W's conditions. | The obligation is displayed. Its reference does not reproduce every potentially applicable Microsoft protection or prove equivalent protection. |
| Source-relicensing limitation; VS 4(c), final item | No express wording. The Microsoft-only scope statement is not that source restriction. | See proposed correction A. It concerns Microsoft source redistribution, not ordinary modification of AudioScribe. We distribute no Microsoft source in this app-only payload. |
| Export/destination/end-user/end-use compliance; VS 10 | No express wording. W's general reference is not a reproduction of VS 10. | See proposed correction B; actual applicable law must also be obeyed by the distributor. |
| Significant primary functionality; VS 4(b), first item | No user-facing promise required to create application functionality. | Distributor/product condition, addressed by AudioScribe's actual functionality; a sentence cannot satisfy it. |
| Eligible unchanged release binaries, no preview/beta/debug-nonredist; VS 4(a), 4(c) and REDIST runtime-file grant | No screen text verifies binary eligibility or release provenance. | Distributor/build conditions, checked from actual files/evidence; do not manufacture recipient clauses as a substitute. |

The table's first four screen cells identify the exact original restrictions
reproduced in full above; they are not new paraphrased substitute terms. W's
Microsoft-only final paragraph limits their scope. The other components' own
notices remain separately available, unchanged.

## Specific omissions and concrete corrections for review

**A - Source-relicensing:** if this recipient packet is intended to spell out
the held VS 4(c) distribution restriction, add this exact upstream text in a
separate Microsoft-only supplement, leaving W unchanged:

> modify or distribute the source code of any Distributable Code so that any
> part of it becomes subject to an Excluded License. An "Excluded License" is
> one that requires, as a condition of use, modification or distribution of
> code, that (i) it be disclosed or distributed in source code form; or (ii)
> others have the right to modify it.

Introduce it as **"For Microsoft's Distributable Code only, you may not:"**.
The quoted words are from VS 2022 4(c), last item; the introductory scope label
is ours. Do not apply this to AudioScribe/Python/Tk/Inter source. Its absence
is a missing explicit statement in the screen, not evidence that our present
binary-only distribution actually distributes Microsoft source under another
licence. Do not claim that merely adding it settles the startup-code grant.

**B - Export compliance:** if passing on the held VS export condition, add this
exact upstream sentence in the same separate Microsoft-only supplement:

> You must comply with all domestic and international export laws and
> regulations that apply to the software, which include restrictions on
> destinations, end users and end use.

Source: VS 2022 section 10, Export Restrictions. Label "software" as the
Microsoft code for this scoped supplement; do not redefine other licences.
This is not contained verbatim in W. It addresses legal compliance, not a new
blanket geographic restriction invented by AudioScribe. The distributor remains
responsible for its own compliance; an acknowledgement does not do that work.

If either supplement is adopted, place it after the unchanged W text and before
the acknowledgement, and change the latter to the following **our wording**:

> I agree to the Microsoft-component conditions in Python's original Windows
> notice and the Microsoft-only supplement above. This agreement concerns
> Microsoft's code only; it does not change the licences of AudioScribe or
> other components.

Neither addition is active or already part of the current screen transcript.
The references to VS 7 (reserved rights/reverse engineering), VS 13 (warranty)
and VS 14 (liability) likewise are **not reproduced by W**. This bounded review
does not establish that all IDE/developer clauses must become recipient terms.
We do not restore our previous invented blanket liability/reverse-engineering
text, transplant a standalone runtime EULA or silently make users accept the
entire Visual Studio agreement. If a scoped interpretation identifies one of
those protections as required downstream, the correction is a separately
identified original applicable component clause, including mandatory-rights
qualifications, reviewed before display - not a generic reference or invented
restriction.

**Single unresolved interpretation:** under the exact applicable grant, do W
and the proposed source/export supplement provide the equivalent recipient
protection required by VS 4(b)-equivalent conditions, or must particular
reserved-rights/warranty/liability provisions also be passed through? That
cannot be answered by the displayed general reference. An authoritative
Microsoft grant explanation, informed by PSF/PyInstaller's actual upstream
terms, or a qualified interpretation of those terms could settle it. No new
compiler inspection, archive collection or message is authorized or proposed.
A custom agreement or acceptance screen is not declared a licence-mandated
mechanism; this screen remains our proposed means of recording an explicit
choice. No legal sufficiency or release completion is claimed.

## Timing, decline, storage and offline sharing

- Proposed timing: first launch after extraction, before the normal main window
  or any download starts. The native loader/Python have already initialized to
  show a Tk prompt; this is not consent obtained before any native code executes.
  The cited condition does not itself prescribe that timing.
- Agreement would save only the accepted notice/acknowledgement version digest
  to `%LOCALAPPDATA%\AudioScribe\component-terms.json`, separate from download
  and cookie settings. Ask again if text changes or the record is absent.
  No acceptance state is written in this documentation increment.
- Exit/decline/Escape/window close: stop without starting downloads or recording
  acceptance. Proposed implementation must handle a failed acceptance save
  explicitly; no claim is made that it has been implemented or tested.
- Offline sharing: transfer the complete program and its local notice packet;
  provide the first-launch explanation before use. Do not transfer the sharer's
  LOCALAPPDATA record. Each recipient/profile gets the same text and makes its
  own choice without a network connection or online account.
- Full notice display, explicit choice, digest storage and buttons are project
  presentation choices. Original licence/notice retention and actual applicable
  distribution conditions are requirements independent of those choices.

## Sources and preservation

- W: https://github.com/python/cpython/blob/v3.14.5/PC/crtlicense.txt ; unchanged
  local copy `upstream/Python-3.14.5-Windows-CRT-NOTICE.txt`, 1,738 bytes,
  SHA-256 `3c71b3ae243121f6f227374cd1ef7c59ed07b1969b330d0e947f91a3a1b3fd73`.
- VS: https://visualstudio.microsoft.com/license-terms/vs2022-ga-community/ ;
  exact retained original `Visual-Studio-2022-Community-License-EN.docx` and
  readable extraction under `packaging/vendor/app-vc-terms-review-20261126/`.
  Source/export text above follows the retained original; Markdown quotation
  normalizes its typography only and does not edit the original document.
- REDIST: https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution .
- Presentation pattern only: https://learn.microsoft.com/en-us/windows/win32/msi/licenseagreement-dialog .

Only this new review transcript/crosswalk is added. Existing draft sources,
original notices, manifests, build outputs and gates remain unchanged. No
research or application tests/builds are needed for this document-only review.

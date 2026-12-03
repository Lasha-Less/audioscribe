# Microsoft conditions and third-party notices: presentation proposal

Review proposal only, 2026-11-26. No prompt, acceptance state, package staging
or release behavior has been implemented. AudioScribe's licence is undecided.

## Recommended single method

Use **one explicit first-launch agreement to the Microsoft-component conditions**,
with the complete original Python Windows notice available locally in the prompt.
Keep all other third-party notices available to read, without asking users to
accept them as a new combined AudioScribe agreement. Do not require an account,
network connection, email reply, installation or change to the Windows registry.

This is a familiar explicit-choice pattern, rather than a claim that Microsoft
requires this particular UI. Microsoft's primary
[LicenseAgreement dialog guidance](https://learn.microsoft.com/en-us/windows/win32/msi/licenseagreement-dialog)
describes scrollable text and accept/reject choices without preselection.
Its [setup guidance](https://learn.microsoft.com/en-us/windows/win32/uxguide/exper-setup)
recommends explicit agree-and-proceed wording and a local licence link. Those
pages describe installation interfaces; applying the same pattern to first
launch of our ZIP is our practical adaptation, not an upstream certification.
No universal Microsoft-approved downstream EULA/template was identified in the
bounded applicable-source check. No other app's agreement has been copied.

## Exactly what a user would see and do

The release page and proposed package start instructions explain before launch:

> On first launch, AudioScribe asks you to review Python's original Windows
> conditions for Microsoft's runtime components. Read them and choose whether
> to agree. Other third-party licences are supplied separately. No online
> account or online activation is required.

After extracting the complete folder and double-clicking `AudioScribe.exe`, a
single proposed prompt appears before the main AudioScribe window:

**Title:** Microsoft component conditions

**Introduction:**

> AudioScribe includes Python's Windows runtime and Microsoft components.
> The conditions below apply only to Microsoft's code. AudioScribe, Python,
> Tcl/Tk, PyInstaller, Inter and other components retain their separate licences.

**Scrollable body:** the entire unchanged
`upstream/Python-3.14.5-Windows-CRT-NOTICE.txt`, including its heading,
recipient/distributor provision, all four restrictions and scope statement.
Do not replace it with a summary or display only its restriction bullets.

**Our proposed acknowledgement, immediately above the choices:**

> I agree to the Microsoft-component conditions set out in Python's original
> Windows notice above. This agreement concerns Microsoft's code only; it does
> not change the licences of AudioScribe or other components.

**Actions:** `Agree and continue` and `Exit`, plus `Read third-party notices`.
No acceptance is preselected or triggered by merely opening the prompt. Escape
and closing the prompt exit. Opening other notices does not accept anything.
Do not force scrolling as evidence that a person read or understood the text.

If the user agrees, continue to the existing main window. If they exit, stop
without starting a download or modifying their download/cookie settings. The
proposed local acceptance record is separate from preferences and outside the
replaceable program folder: `%LOCALAPPDATA%\AudioScribe\component-terms.json`.
Record only the accepted notice/acknowledgement version digest; do not transmit
it or collect a name, browser data or cookie contents. Ask again only if that
text changes or the record is absent. Do not infer agreement from an existing
settings file, a previous app launch or a software update. These are proposed
implementation choices requiring approval, not changes made in this increment.

This adaptation needs normal palette/accessibility/layout review before any
implementation is accepted. It does not change the approved main/Settings UI.

## Online and offline delivery

Online: publish the same notice packet alongside the ZIP description and inside
the complete program folder. A release-page notice is useful prior disclosure;
the proposed agreement action happens locally on first launch and therefore
does not depend on a GitHub asset-link gate. Direct asset links do not bypass
the proposed first-launch behavior.

Offline: transfer the whole program folder or ZIP, including all original
notices, the Microsoft notice, scope text and start instructions. Tell the
recipient about the first-launch conditions before use. Do not transfer your
LOCALAPPDATA preferences/acceptance record or treat your acceptance as theirs.
The next Windows user/profile sees the same prompt and makes their own choice
without Internet access. Preserve the same packet and explanation when sharing
again. This operational instruction does not invent broader copying rights
than the applicable upstream licences supply.

## Proposed program-folder documents and source mapping

These are proposed paths, not files added to a working candidate:

| Proposed package location | Review source |
| --- | --- |
| `MICROSOFT-COMPONENT-CONDITIONS.md` | The user-facing scope/acknowledgement portions of `MICROSOFT-COMPONENT-TERMS.proposed.md` after approval |
| `licenses/microsoft/Python-3.14.5-Windows-CRT-NOTICE.txt` | The unchanged `drafts/upstream/` copy with provenance/hash below |
| `THIRD-PARTY-NOTICES.md` | `THIRD-PARTY-NOTICES.proposed.md`, with links rewritten to package-local paths during later staging |
| `licenses/third-party/` | All 30 original documents/header extracts from the reviewed `notices/app-only/` collection, retaining subfolders and bytes |
| `START-HERE.md` or the README launch section | The proposed first-launch/keep-folder/sharing instructions above, adapted after approval |

Do not copy the two historical authored explanation files
`notices/app-only/README.md` and `notices/app-only/THIRD-PARTY-NOTICES.txt` as the
current release front page. They describe the earlier EPS-containing experiment.
Preserve them as historical evidence; the fresh front page must describe the
actual eventual payload. Original permission documents are never rewritten.
The later builder/gate must require the chosen packet to be present/hash-correct.
Nothing in this proposal stages a release or changes the existing gate.

## Authoritative wording and applicability

The original reusable notice comes from CPython **3.14.5**
[`PC/crtlicense.txt`](https://github.com/python/cpython/blob/v3.14.5/PC/crtlicense.txt).
It matches the Microsoft-condition text inside the full installed Python
licence already held. The standalone original copy has **1,738 bytes** and
SHA-256 `3c71b3ae243121f6f227374cd1ef7c59ed07b1969b330d0e947f91a3a1b3fd73`.
Its unchanged reproduction follows the upstream Python licence/notice packet;
we do not claim authorship of it or alter its permission statements. The
full PSF/historical licence stays in the third-party packet.

The held **Visual Studio Community 2022, section 4(b), Distribution Requirements**
requires protective terms agreed by distributors and external end users. Python
passes that condition down in its notice. The upstream text is preferable to
our earlier invented limitations. It is a notice/conditions document, however,
not an official fill-in AudioScribe EULA template or a complete recovered
Microsoft producer contract.

The held newer standalone **Visual C++ V14 Redistributable and Runtime** EULA
is for that Microsoft product and includes use-only restrictions on further
distribution. It is not a grant to repackage our two older DLLs or a verified
template for the incorporated Python/PyInstaller code. Do not substitute it,
the entire Visual Studio developer agreement, another app's EULA or a generic
Internet template as the recipient contract. The latter were not copied.

Our scope/introduction/acknowledgement and presentation instructions are
AudioScribe-authored proposed text. They add no reverse-engineering ban,
indemnity, new liability exclusion or restriction on unrelated open-source code.

## Confirmed requirements, preferences and specific remaining condition

- **Confirmed:** preserve original component licences/notices and required
  acknowledgements. Python's Windows notice expressly passes on Microsoft
  restrictions/protective-recipient terms. Keep their Microsoft-only scope.
  Other components, including CC icons and Inter, retain their own rights.
- **Project proposal/preferences:** one local explicit-choice prompt, no
  preselection, a digest-based local record, pre-launch disclosure, full offline
  text, consolidated notice navigation and broader original-notice coverage.
  These make presentation usable/reviewable; the cited clause does not mandate
  that precise UI, record format or a new custom EULA.
- **Specific unmet content condition:** acceptance must protect Microsoft code
  at least as much as the applicable grant requires. The existing evidence does
  not establish that presenting/agreeing to Python's notice alone supplies all
  those protections for both the linked startup contributions and the two VC
  DLLs. Nor does this packet establish the precise PyInstaller static-code
  pass-through grant. An acknowledgement cannot create a missing permission.
- **Specific unmet delivery condition:** this is a proposal. No consent action,
  acceptance record or fresh package inclusion has been implemented or tested.

For review, decide whether to adopt this upstream-first packet and single
explicit-choice method. For the one content/grant question, use a scoped
interpretation/authoritative clarification of the existing notices and grants;
do not infer completion from a document, initiate more compiler inspection or
collect archives. If additional protective wording is identified, add only that
supported wording to the review packet before implementation. Local UI behavior
would still need manual review, and legal sufficiency is not certified here.

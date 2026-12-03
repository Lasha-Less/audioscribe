# Microsoft-component conditions ? upstream-first review draft

Inactive proposal only. This replaces our earlier custom restriction/liability
text. The previous draft is preserved in the review evidence. No agreement,
acceptance record or screen is active or included in a build.

## Proposed user-facing scope

AudioScribe includes Python's Windows runtime and Microsoft components. The
conditions in Python's original Windows notice apply only to Microsoft's code.
AudioScribe, Python, Tcl/Tk, PyInstaller, Inter and other components retain their
separate licences. This does not select AudioScribe's application licence.

## Authoritative text to present unchanged

Display the complete original
[Python 3.14.5 Windows notice](upstream/Python-3.14.5-Windows-CRT-NOTICE.txt).
That local file is an unchanged copy of CPython 3.14.5 `PC/crtlicense.txt`, also
present within the full Python licence. Keep its heading, every paragraph, all
four restrictions and its Microsoft-only scope statement. The notice is
upstream wording, not an AudioScribe-authored licence or Microsoft-approved
custom EULA. Source and hash are recorded in `NOTICE-PRESENTATION.proposed.md`.

## Proposed acknowledgement ? our wording

> I agree to the Microsoft-component conditions set out in Python's original
> Windows notice above. This agreement concerns Microsoft's code only; it does
> not change the licences of AudioScribe or other components.

Proposed actions: **Agree and continue**, **Exit**, and **Read third-party
notices**. No acceptance is preselected. The full experience, local-only record,
online/offline delivery and review points are specified in
[the presentation proposal](NOTICE-PRESENTATION.proposed.md).

## Boundaries for review

There is no newly drafted reverse-engineering restriction, indemnity or blanket
liability exclusion. No other app's agreement or newer Microsoft runtime EULA
is substituted for the applicable upstream text. The original notice's reference
to Microsoft's requirements remains intact; acknowledging that reference does
not establish that every applicable protection has been supplied.

The single specific content question is whether this unchanged notice packet
and acknowledgement provide the protection required by the applicable upstream
grant for this exact payload. Presentation approval and a document alone do not
answer that question. Keep VC-TERMS pending until supported; do not restart
compiler inspection/archive collection merely because interpretation remains.

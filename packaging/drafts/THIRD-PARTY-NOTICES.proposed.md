# AudioScribe third-party notices — proposed front page

Review draft only. This identifies the app-owned runtime in the app-only
EPS/UCRT candidate; it is not a release or AudioScribe's application licence.
Package-local links and exact inclusion will be checked during later staging.
The links below resolve to existing review materials in this repository.

The program uses separately licensed components. Their original copyright,
permission and disclaimer texts remain unchanged in the accompanying notice
collection. Inclusion of broader upstream notices does not assert that every
optional component mentioned in those notices is in this program.

| Component | Original notices and acknowledgements |
| --- | --- |
| CPython 3.14.5 and included native libraries | [Python licence](../notices/app-only/python/LICENSE-installed.txt), [incorporated software](../notices/app-only/python/INCORPORATED-SOFTWARE-3.14.5.rst) and the other original documents in [python/](../notices/app-only/python/) |
| Microsoft components supplied with Windows Python | [Original Python Windows notice](upstream/Python-3.14.5-Windows-CRT-NOTICE.txt); [Microsoft-only scope and proposed acknowledgement](MICROSOFT-COMPONENT-TERMS.proposed.md). This does not change other components' licences. |
| Tcl/Tk 8.6.15 and LibTomMath | [Tcl/Tk notices](../notices/app-only/tcl-tk/TCL-TK-8.6.15-NOTICES.txt), [LibTomMath permission](../notices/app-only/tcl-tk/LibTomMath-LICENSE.txt) and original per-file notices retained with the resources |
| Tango icons supplied through Tk | [Original header](../notices/app-only/tcl-tk/Tango-original-header.txt), [CC BY-SA 3.0](../notices/app-only/tcl-tk/Tango-CC-BY-SA-3.0.txt). Credit: Tango Desktop Project; script copyright 2009 Pat Thoyts. Source: https://github.com/tcltk/tk/blob/core-8-6-15/library/icons.tcl ; original project URI: http://tango.freedesktop.org/Tango_Desktop_Project ; licence: https://creativecommons.org/licenses/by-sa/3.0/ . Icon data is unchanged. Preserve these credits and licensed rights; this does not relicense unrelated app code. |
| PyInstaller 6.22.3 bootloader/loaders and included runtime hooks | [Original COPYING](../notices/app-only/pyinstaller/COPYING-6.22.3.txt) and [original runtime headers](../notices/app-only/pyinstaller/). The bootloader exception and hooks' Apache terms remain distinct and do not replace third-party conditions. |
| Inter 4.1 Regular and Bold | [Original copyright and SIL Open Font License](../notices/app-only/fonts/Inter-OFL.txt) |

This proposed app-only profile does not distribute yt-dlp, FFmpeg/FFprobe, Deno
or their supporting files. Users obtain any external tools separately; those
publishers' terms apply to those tools. No earlier external-tool collection is
waived, deleted or represented as part of this app-only notice packet.

The candidate excludes exactly the two optional EPS logo files and 43 UCRT
copies. The original logo-use README is conservatively retained as part of the
broader original notice collection; its inclusion does not put the omitted EPS
files back in the program. Microsoft VC DLLs remain present in this candidate;
no decision to exclude them is implied.

Keep the complete notice collection with the program when sharing or updating.
These third-party terms are separate from AudioScribe's still-undecided licence.
Only Microsoft's code is the subject of the proposed first-launch agreement;
the remaining notices are available for reading without a new combined agreement.

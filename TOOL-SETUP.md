AUDIOSCRIBE: EXTERNAL TOOL SETUP
==============================

AudioScribe requires these external tools:

- yt-dlp: downloads media from YouTube.
- FFmpeg: converts and combines audio/video.
- FFprobe: checks downloaded media.
- Deno: runs JavaScript needed by yt-dlp for YouTube support.

These tools are not included with AudioScribe. Download them
separately using the links below. AudioScribe does not download,
install or update them automatically.


1. DOWNLOAD THE TOOLS
---------------------

Use Windows x64 versions.

The following versions worked in previous testing. Other versions
and combinations have not been verified.

yt-dlp 2026.10.26
Includes yt-dlp-ejs 0.8.0.
Download yt-dlp.exe:

https://github.com/yt-dlp/yt-dlp/releases/download/2026.10.26/yt-dlp.exe

FFmpeg and FFprobe
Previously tested shared build: n8.1.3-35-gf1acb0a266.
Download and extract:

https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/download/autobuild-2026-11-12-15-40/ffmpeg-n8.1.3-35-gf1acb0a266-win64-lgpl-shared-8.1.zip

Deno 2.9.8
Download and extract:

https://github.com/denoland/deno/releases/download/v2.9.8/deno-x86_64-pc-windows-msvc.zip

Publisher/provider release pages for other versions:

- yt-dlp:
  https://github.com/yt-dlp/yt-dlp/releases
- FFmpeg:
  https://ffmpeg.org/download.html#build-windows
- Deno:
  https://github.com/denoland/deno/releases


2. PUT THE FILES IN PLACE
-------------------------

Locate the tools folder beside AudioScribe.exe.

Copy these four programs directly into it:

  tools/yt-dlp.exe
  tools/ffmpeg.exe
  tools/ffprobe.exe
  tools/deno.exe

For the FFmpeg build linked above, copy ffmpeg.exe, ffprobe.exe
and ALL DLL files from its extracted bin folder into tools.

Keep the FFmpeg programs and DLLs from the same archive together.
Do not mix builds or leave the files inside tools/bin.

Keep the providers' accompanying licences and notices with their
files.

Installing tools elsewhere on your computer does not complete this
setup. AudioScribe uses the tools folder beside the executable you
opened.


3. CHECK THE SETUP
------------------

Open AudioScribe and start a download.

Before beginning the job, AudioScribe checks whether all four tools
can start. If any are missing or cannot start, no download job begins.
Read Results for the affected tools and the expected folder.

Passing these checks confirms that the tools start. A successful
media download is still needed to check the complete workflow.


4. IF A TOOL CANNOT START
-------------------------

- Check that all four programs have the exact filenames listed above.
- Check that they are directly inside the correct tools folder.
- Confirm that you downloaded Windows x64 versions.
- For FFmpeg and FFprobe, copy the complete matching DLL set from
  the same archive. Missing or mismatched DLLs can prevent startup.
- If a tool times out or still fails, try extracting its download
  again and replacing the affected files.

If setup succeeds but a download fails, read the specific Results
message. The cause may concern the URL, connection or cookies
rather than the tool installation.


5. UPDATE TOOLS MANUALLY
------------------------

1. Wait for any active downloads to finish, then close AudioScribe.
2. Keep a backup of your working tools folder.
3. Prepare a replacement tools folder containing the four programs,
   matching FFmpeg DLLs and accompanying licences/notices.
4. Replace the old tools folder with the complete replacement.
5. Reopen AudioScribe and check a download.

Do not mix old and new FFmpeg files. If the replacement does not
work, close AudioScribe and restore your backup.

Keep settings, cookie files and downloaded media outside the tools
folder.

AUDIOSCRIBE
===========

Download audio or video from YouTube URLs and playlists using a
Windows desktop application.


1. FIRST-TIME SETUP
------------------

Extract the complete ZIP into a folder on your computer. Do not run
AudioScribe from inside the ZIP.

AudioScribe requires four external programs to download and process
media: yt-dlp, FFmpeg, FFprobe and Deno. They are not included in this
package. You must download them separately.

Follow TOOL-SETUP.md to obtain the programs and place them, together
with the required FFmpeg DLL files, in the tools folder beside
AudioScribe.exe.

AudioScribe does not download, install or update these tools
automatically.

Once setup is complete, double-click AudioScribe.exe. AudioScribe includes its own runtime and fonts. No separate installation is needed for these components.

Keep the complete AudioScribe folder together. Moving only the
executable will break the application.

On first launch, review the Microsoft component conditions.
Third-party licence documents are available in the application;
press F1 to reopen the reader later.


2. DOWNLOADING
--------------

1. Enter one YouTube URL per line in the YouTube URLs box.
2. Select Audio for MP3 or Video for video downloads.
3. Check Allow playlists if you want to download a playlist.
4. Click Download.

Multiple individual URLs can be downloaded together.

Progress shows how many items have been processed, including both
successes and failures. Results shows saved file paths, warnings,
errors and final counts. Some items may succeed while others fail.

Right-click in the URL box to access Copy/Paste options. Drag the
divider above Results to adjust the Results area's height.


3. SETTINGS AND DOWNLOAD FOLDERS
--------------------------------

Click the gear icon to open Settings.

Downloads go to your Windows Downloads folder, inside an AudioScribe
subfolder, unless you choose another location.

To change the location, enter a Download folder or click Browse:

- Check Remember as default to save it for future launches.
- Leave it unchecked to use it only until you close AudioScribe.
  The next launch restores your previously saved default.

Click Apply to use your changes. Cancel closes Settings without
applying changes.


4. COOKIES
-----------

Try downloading with Cookies set to None first.

If YouTube requires authentication, open Settings and choose:

- Browser: select a browser containing your YouTube sign-in.
- Cookies file: select a readable Netscape-format cookies file.

Click Apply to save the selection.

Cookies do not guarantee that a download will succeed. AudioScribe
does not request or store your Google password.

Cookie files contain sensitive account information. Keep them
private and outside the AudioScribe program folder. Do not share
them or include them in problem reports.


5. COMMON PROBLEMS
------------------

Missing or unstartable tools:
Read the message in Results and follow TOOL-SETUP.md. FFmpeg and
FFprobe may require matching DLL files from the same download.

Browser cookie errors:
If cookies cannot be read from your selected browser, try Firefox, which has worked in our testing. Alternatively, use a freshly exported Netscape-format cookies file. A JSON cookies export is not the same format.

Other download failures:
Check the URL, Internet connection, video availability and the
specific message in Results.


6. UPDATING AUDIOSCRIBE
-----------------------

1. Close AudioScribe.
2. Extract the new ZIP into a separate folder.
3. Follow its tool setup instructions. If reusing external tools,
   keep matching FFmpeg executables and DLLs together.
4. Open the new copy and check Settings before removing the old one.
5. Update your desktop shortcut if the application location changed.

Keep downloads and cookie files outside the program folder.

Saved settings are stored separately at:

  %LOCALAPPDATA%\AudioScribe\settings.json

Replacing the program folder preserves those settings and files
stored outside it.

External tools are updated manually. See TOOL-SETUP.md.


7. LICENCE AND NOTICES
----------------------

AudioScribe's own code is licensed under the MIT License.
See LICENSE.

Copyright (c) 2026 Lasha Less.

Third-party components retain their own licences and notices.
See the included licence documents or press F1 in AudioScribe.

# AudioScribe

AudioScribe is a working Windows desktop application for downloading audio or
video from individual YouTube URLs and playlists. It is a personal productivity
and learning project, intended for personal use and sharing with friends and
family. A source CLI uses the same download workflow. Downloads do not require a
database.

## Release status

The target distribution is a Windows 11 x64 ZIP containing a complete program
folder. **No public release ZIP has been created or published yet.** The ZIP launch
and update instructions below describe the intended distribution once release
requirements are complete.

The current route is an **app-only** Windows package: Python/Tk and Inter are
included; users obtain yt-dlp, FFmpeg/FFprobe and Deno directly from their
publishers/providers and place the complete required files in `tools/`.
See [the offline setup guide](TOOL-SETUP.md) and `tools/README.txt` for names,
matching FFmpeg DLLs, tested versions and manual update steps. AudioScribe does
not download, install or update tools automatically. Tool acquisition needs
Internet access; the instructions and third-party notices are available offline.

Earlier full-bundle/source-companion research remains preserved as historical
packaging work. It is not the setup model for this app-only route, and its
release gate is not silently waived. The production app-only profile has separate
inventory and public-release checks; no release is announced by these instructions.

The local rebuilt executable passed manual appearance review and single audio
and video downloads. The source GUI also passed playlist progress/counts,
partial-failure and Settings busy-state checks. The last full automated suite
passed 208 tests. The user also accepted the
agreement-refinement candidate's wording, appearance, window behavior, scrolling,
buttons, licence selector and full-document reading. These results
do not establish clean-Windows compatibility.
A user-reported independent test of the private ZIP on a separate Windows 11
laptop passed startup, agreement acceptance/reopening, initial missing-tool
guidance and all four download operations after tools were added; outputs played
correctly. Python was reported never installed, and Inter was absent from Windows
Settings > Fonts. Exact font resolution/private loading was not measured, and no
screenshots or diagnostic logs were supplied. This is not a pristine-Windows or
no-development-tools claim. A repeated Windows security warning was unidentified;
the user deferred investigation. The user accepted the independent appearance
for release purposes; exact private-font measurement is deferred, non-blocking
follow-up after other work, not a passed measurement. Remaining package checks
and public-release review are still outstanding. See the repository's
`packaging/APP-ONLY-BUILD.md` for the recorded artifact and evidence limits.
AudioScribe's own-code licence selection is complete: MIT, as described below.

## Licence

AudioScribe's own code is licensed under the [MIT License](LICENSE), including
commercial use, modification and redistribution subject to its notice condition.
Copyright (c) 2026 Lasha Less.

The app-only build process includes the root `LICENSE` with the program folder. This licence
does not relicense bundled third-party material: Python, Tcl/Tk, PyInstaller,
Inter and other components retain their original licences and notices in
`licenses/` and the offline **Third-party licences** reader. The adopted
**Microsoft component conditions** apply separately to Microsoft's code;
AudioScribe's MIT licence does not replace them or change acceptance behavior.

## Launching the Windows ZIP version

When a Windows release ZIP becomes available:

1. Save it to your computer and use **Extract All** to unpack it into a writable
   folder. Do not launch the application from inside the ZIP.
2. Follow [TOOL-SETUP.md](TOOL-SETUP.md) to populate the extracted `tools/` folder
   with the four required executables and matching FFmpeg companion DLLs.
3. Open the extracted `AudioScribe` folder and double-click `AudioScribe.exe`.
4. Keep the entire folder together, including `_internal/`, `tools/`,
   `licenses/`, `LICENSE`, `README.md` and `dependency-versions.txt`. Moving only the executable
   will break the application.

The app-only package includes Python/Tk and Inter fonts. Users do not need
Python or PyCharm installed, but must obtain the external tools separately.
Packaged downloads preflight all four tools before creating a job; missing,
unstartable or timed-out tools are reported together in Results with setup
instructions. Packaged mode does not search PATH. Source resolution is unchanged.
Clean-Windows verification remains pending.

On first packaged launch, review the Microsoft-component conditions. Agreement
is separate from download/cookie settings; only the current accepted-text digest
is stored in `%LOCALAPPDATA%\AudioScribe\component-terms.json`. Exit does not
start jobs. **Third-party licences** lets you select and read complete original
notice documents offline; press **F1** to reopen the reader on later launches.
These Microsoft-specific conditions are separate from AudioScribe's MIT licence.

For an optional shortcut, right-click `AudioScribe.exe`, choose **Show more
options**, then **Send to > Desktop (create shortcut)**. The shortcut points to the
executable; leave the complete program folder in place.

## Downloading

Enter one YouTube URL per line in **YouTube URLs**. Choose **Audio** or **Video**
with the two-position selector, then click **Download**.

| Operation | Selector | Allow playlists |
|---|---|---|
| Single audio download | Audio (MP3) | Leave unchecked |
| Audio playlist download | Audio (MP3) | Check before downloading |
| Single video download | Video (prefers MP4) | Leave unchecked |
| Video playlist download | Video (prefers MP4) | Check before downloading |

Playlist downloads require explicit permission through **Allow playlists**. If a
request needs that permission, enable it and retry. Multiple individual URLs can
also be entered together.

Progress shows the current item and the number of processed items. Processed
counts include both successes and failures; the bar measures items, not downloaded
bytes. **Results** lists saved paths, warnings and errors, with final success and
failure counts. A mixed batch can finish with some successful downloads and some
failures; inspect each result rather than assuming the entire batch succeeded.

The URL and Results text areas scroll independently. Drag the divider above
Results to adjust its height. Settings and the Audio/Video selector are disabled
while a download is running and restored afterward.

## Settings and download folders

Open the gear beside **AudioScribe** to edit Settings. The gear's tooltip is
**Settings**.

- Edit **Download folder** directly or use its **Browse** button.
- **Apply** validates the selected options, saves the required preferences and
  closes Settings only on success.
- **Cancel**, Escape or closing Settings discards unapplied changes, including
  folders chosen through Browse.
- A validation/save notice leaves Settings open and the previous active choices
  unchanged. Correct the problem and retry Apply, or cancel.

By default, downloads go to the current user's Windows **Downloads** known folder,
in an `AudioScribe` subfolder. Windows folder redirection is respected; if the known
folder cannot be resolved, the fallback is `Downloads\AudioScribe` under the user's
home folder.

**Remember as default** controls how Apply handles the folder:

| Checkbox on Apply | Effect |
|---|---|
| Checked | Use the chosen folder now and save it for future launches. |
| Unchecked | Use the chosen folder for this application session only; retain the previously saved default. A full restart restores that default. |

When Settings opens, the checkbox reflects whether the active folder matches the
saved default. Opening Settings, browsing or clicking Download does not save a new
default. Cookie choices are saved through Apply independently of this checkbox.

Preferences are stored outside the program folder in UTF-8 JSON at
`%LOCALAPPDATA%\AudioScribe\settings.json`. If LOCALAPPDATA is unavailable or invalid,
the fallback is `%USERPROFILE%\AppData\Local\AudioScribe\settings.json`. Missing,
unreadable or damaged settings fall back safely without preventing launch; loading
alone does not overwrite a damaged file.

## Cookies and troubleshooting

Choose a cookie mode in Settings, then click Apply:

| Mode | What to select |
|---|---|
| **None** | No cookies. This is the fresh-configuration default when no saved choice or legacy environment override exists. |
| **Browser** | Choose the browser whose local cookies yt-dlp should use. |
| **Cookies file** | Browse to an existing, readable file in Netscape cookies format. |

Browser mode reveals the browser selector; Cookies file reveals its path and
Browse button. Inactive selections are retained while switching modes. Only the
active cookie source is validated, so an old missing file does not block None or
Browser mode. Applying an explicit None disables cookies even if the legacy
browser environment variable is set.

Many URLs work with None, but some content or YouTube checks require
authentication. Cookies do not guarantee success or grant access that your account
does not have. AudioScribe never requests or stores your Google password.

- **Browser access/decryption failure:** try another browser. Firefox has worked
  for the developer, but is not guaranteed to work on every machine. The external
  Netscape cookies-file mode is another option.
- **Invalid/expired cookies:** refresh your YouTube sign-in in the browser, or
  choose a freshly exported cookies file or another cookie source.
- **Unreadable/malformed cookies file:** select a readable Netscape-format file.
  A JSON export is not the same format.
- **Other failures:** check the URL, network connection, video availability and
  the specific Results message. Tool or conversion failures are not automatically
  browser problems. For missing or unstartable external tools, follow
  TOOL-SETUP.md and read the preflight report in Results.

Cookie files can contain sensitive account data. Keep them private and outside
the program folder, Git repository and distributed package; do not attach them to
bug reports or share their contents or raw cookie diagnostics. Settings remember
only the mode, browser selection and external cookies-file path, not cookie
contents. Keep that external file available at its saved location.

## Updating the Windows program folder

Updates use manual folder replacement; there is no in-app updater. Once a newer
release ZIP is available:

1. Close AudioScribe completely.
2. Extract the new ZIP into a separate folder, leaving the old program folder
   intact until extraction is complete.
3. If you deliberately stored downloads or cookie files inside the old program
   folder, move them outside it first and update the relevant Settings paths.
   Click Apply, checking Remember as default for a relocated download folder.
   Close AudioScribe again before replacement.
4. Replace the old program folder with the complete new extracted folder. Do not
   mix individual files from different versions.
5. Reopen `AudioScribe.exe` and check Settings. Update your shortcut if the program
   folder's location changed.

Replacing the program folder does not replace
`%LOCALAPPDATA%\AudioScribe\settings.json` or the default Downloads folder. Your
remembered settings and downloaded media therefore stay in place when kept at
their normal external locations. A custom external download folder and external
cookie file also remain in place. Session-only folder choices are not remembered
after closing the app.

## Running from source and using the CLI

The Windows ZIP instructions above do not require a development environment.
For source development, use Python with Tkinter and the dependencies pinned in
`packaging/requirements-source.txt`. The existing Windows build uses CPython
3.14.5 x64. Source downloads also need yt-dlp, FFmpeg/FFprobe and Deno in the active
Python environment or PATH; source mode does not obtain them automatically.

From the repository root, with the project's `.venv` and tools already configured:

```powershell
# Desktop interface
.\.venv\Scripts\python.exe -m audioscribe gui

# Single audio / audio playlist (replace the example URLs)
.\.venv\Scripts\python.exe -m audioscribe ingest "https://www.youtube.com/watch?v=VIDEO_ID" --cookie-mode none
.\.venv\Scripts\python.exe -m audioscribe ingest "https://www.youtube.com/playlist?list=PLAYLIST_ID" --allow-playlist --cookie-mode none

# Single video / video playlist
.\.venv\Scripts\python.exe -m audioscribe video "https://www.youtube.com/watch?v=VIDEO_ID" --cookie-mode none
.\.venv\Scripts\python.exe -m audioscribe video "https://www.youtube.com/playlist?list=PLAYLIST_ID" --allow-playlist --cookie-mode none

# Command-specific options
.\.venv\Scripts\python.exe -m audioscribe ingest --help
.\.venv\Scripts\python.exe -m audioscribe video --help
```

Use `--output-dir "D:\Media\AudioScribe"` for an invocation-only folder override.
Use `--cookies-from-browser firefox` or
`--cookies-file "C:\path\outside-project\youtube-cookies.txt"` to explicitly choose
a cookie source; supply one source at a time. The cookies file must already exist.

Explicit CLI cookie arguments take precedence over saved preferences, followed by
the legacy `AUDIOSCRIBE_COOKIES_FROM_BROWSER` environment variable, then no cookies.
An explicit `--cookie-mode none` overrides both saved cookies and the environment.
Without `--output-dir`, the CLI uses the saved default folder. CLI overrides do not
save preferences. Download commands print structured JSON and a job ID when
available; unsuccessful overall results return a nonzero exit code.

## Runtime components, tested tools and building

The app-owned runtime uses CPython 3.14.5 x64 (Tcl/Tk 8.6.15) and Inter 4.1.
The following external-tool inputs were tested previously; the app-only package
does not include them. Newer combinations remain unverified:

| Component | Recorded version/build |
|---|---|
| Python runtime and Tcl/Tk | CPython 3.14.5 x64 |
| yt-dlp standalone executable | 2026.10.26, with yt-dlp-ejs 0.8.0 |
| FFmpeg and FFprobe, with required shared DLLs | n8.1.3-35-gf1acb0a266 |
| Deno JavaScript runtime | 2.9.8 |
| Inter Regular and Bold | Distribution 4.1; internal version 4.001 |

Inter is loaded privately for the application rather than installed system-wide;
existing font fallbacks remain available. Verification without installed Inter is
still pending. User-supplied tools resolve from `tools/` beside the executable,
independent of working directory and PATH. Replace tools manually as described
in TOOL-SETUP.md; an app rebuild is not needed merely to replace those external
files, but each new tool combination needs appropriate verification.

Packaging uses PyInstaller 6.22.3 in a separate `.venv-build`; it does not modify
the source-development environment. The following links point to the reviewed
packaging records in the source repository, which are not included as a
`packaging/` directory in the program folder:

- [Windows build instructions and release gates](https://github.com/Lasha-Less/audioscribe/blob/70be3e1/packaging/PACKAGING.md)
- [Pinned sources, versions and SHA-256 records](https://github.com/Lasha-Less/audioscribe/blob/70be3e1/packaging/dependencies.json)
- [Inter build and verification record](https://github.com/Lasha-Less/audioscribe/blob/70be3e1/packaging/BUILD-INTER.md)

Keep all supporting files and original notices with the program. The packaged
F1 reader accesses the original documents under its application resources,
including Python's Windows notice and Inter's copyright/Open Font License.
The app-only build profile checks its shipped runtime, resources and notices;
the MIT licence-selection requirement is complete. Public release remains gated
on independent Windows verification and the other release-specific checks.

**Maintainer build:** from the source repository, use
`.\.venv-build\Scripts\python.exe -B scripts\build_windows.py --profile app-only --build --workspace packaging\vendor\NEW-REVIEW-NAME`.
The workspace must be new. This builds a local review folder, not a public
release. It copies the root LICENSE, this README, TOOL-SETUP.md, tools/README.txt and original notices
afresh, while retaining Inter, the first-launch agreement and required app-owned
runtime. It excludes external tools and source archives. Do not manually update
accepted `dist/` or old candidates. The full-bundle gate and completed historical
research are preserved separately. No release ZIP or downloadable release is
provided by this increment.

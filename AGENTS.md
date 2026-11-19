# AudioScribe

## Purpose
AudioScribe downloads audio or video from individual YouTube URLs and playlists. It has a CLI and a Tkinter desktop interface. It is primarily for personal use, sharing with friends and family, and practical development experience.

## Working style
- Prioritize efficient development, simplicity, and low cost.
- Use plain language and explain changes briefly.
- Follow our cycle: Idea, Design, Implementation, Testing, Integration, Review.
- Work in small slices. Complete the agreed step before proceeding.
- Discuss design decisions with the user before implementing unagreed behavior.
- Preserve the current colour palette exactly: it is the final approved theme and supersedes the earlier burgundy preference.
- Layout changes require the user's review. Describe proposed changes before implementing them. After implementation, pause for the user to inspect the GUI before accepting the changes as complete.

## Reporting
- At the end of each requested task or increment, present a final section headed exactly "Report".
- Keep the Report self-contained and easy to copy into the planning conversation.
- Include what changed and which files were affected.
- Include verification results, distinguishing tests from manual checks.
- Include any unresolved issues or decisions.
- Include the current branch and whether changes are committed.
- Keep progress narration outside the Report section.
- After the Report, do not append timing information, action logs, or other commentary under your control.

## Engineering
- Keep reusable logic in the core; keep interfaces thin.
- Give each function one clear responsibility.
- Preserve public result contracts and predictable error structures.
- Prefer explicit, readable code and descriptive names.
- Use comments to explain intent or non-obvious decisions.
- Keep refactoring incremental and separate from behavior changes.
- Avoid unnecessary dependencies and premature abstraction.
- The download workflow must remain usable without a database.
- Document new or modified modules, classes, functions, and methods with concise docstrings.
- Place module docstrings at the top of the file, before imports; place class, function, and method docstrings as the first statement inside their body.
- Explain the purpose and behavior in plain language. Include inputs, return values, side effects, or exceptions where useful.
- Focus on information that helps a future reader understand the code; avoid merely repeating its name.
- Do not document the entire existing codebase during unrelated work.

## Git workflow
- The stable branch is master.
- Use short-lived feature/<description> branches for changes.
- Inspect git status before editing; preserve existing user changes.
- Run relevant checks before integration.
- Do not commit, push, merge, or delete branches unless the user requests it.

## Local verification
- Use the existing Windows virtual environment: .venv\Scripts\python.exe.
- Existing test command:
  .\.venv\Scripts\python.exe -m unittest discover -s tests -v
- Do not perform network downloads or launch the GUI as tests unless requested.

## Current work
- Current slice: C5_SL09_IMP — Simplify the Desktop Experience.
- C5_SL07_IMP Inter bundling and the local rebuild are complete; release preparation remains incomplete. Preserve the reviewed work on feature/package-windows.
- Codex setup slice C5_SL08_IMP is complete.
- Target Windows 11, 64-bit, using a PyInstaller one-folder ZIP distribution.
- Keep settings at %LOCALAPPDATA%\AudioScribe\settings.json and downloads outside the replaceable program folder by default.
- Follow the supplied packaging handoff and review each small increment before proceeding; do not infer missing decisions.
- SL09 step 1 manual review is complete: Cancel discards drafts, checked Apply saves the default, and unchecked Apply resets to the saved default after restart. Preserve these verified semantics.
- SL09 visual review and all five manual behavior checks passed: single audio, single video, playlist progress/counts, mixed-URL partial success, and Settings disabled/restored during downloads. These source-app checks do not establish independent package verification.
- The Inter-bundled executable passed the user's manual appearance review and single audio/video downloads. These local packaged-app checks are distinct from the completed SL09 source-app checks and automated suite.
- Current step: save the reviewed work in local commits only. Preserve the approved layout, palette, typography, Settings semantics, progress/results behavior and divider limit. Keep existing font fallbacks. Clean-Windows verification without installed Inter remains pending; do not uninstall the user's fonts.
- Keep release ZIP assembly blocked until required redistribution materials are complete; public-release licensing, README completion and independent release verification remain separate.
- Resolve preferences at interface boundaries: explicit cookie choice (including None), then saved cookie choice, then legacy browser environment variable, then no cookies. Direct core calls must not load saved user preferences.

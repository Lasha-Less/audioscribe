# AudioScribe

## Purpose
AudioScribe downloads audio or video from individual YouTube URLs and playlists. It has a CLI and a Tkinter desktop interface. It is primarily for personal use, sharing with friends and family, and practical development experience.

## Working style
- Prioritize efficient development, simplicity, and low cost.
- Use plain language and explain changes briefly.
- Follow our cycle: Idea, Design, Implementation, Testing, Integration, Review.
- Work in small slices. Complete the agreed step before proceeding.
- Discuss design decisions with the user before implementing unagreed behavior.
- Treat Coding_guidelines_1.docx as guidance for future changes where feasible, especially KISS/YAGNI and the cautions against unnecessary abstraction. Explain material exceptions briefly. Deferred guidelines-review work is recorded in BACKLOG.md.
- User-facing content is written and approved by the project owner and ChatGPT. Codex applies approved wording and handles formatting, placement and packaging. Flag factual inconsistencies without silently rewriting content. Codex may author structured technical documentation directly tied to code, such as docstrings and implementation comments.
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
- Current slice: C5_SL07_IMP — Package AudioScribe for Windows.
- C5_SL09_IMP — Simplify the Desktop Experience is complete, including approved visual review and the recorded manual behavior checks.
- C5_SL07_IMP release preparation and owner review approval are complete for the exact rc1 artifact; Git integration and publication are not performed or authorized yet. Preserve the reviewed work on feature/package-windows.
- Codex setup slice C5_SL08_IMP is complete.
- Target Windows 11, 64-bit, using a PyInstaller one-folder ZIP distribution.
- Keep settings at %LOCALAPPDATA%\AudioScribe\settings.json and downloads outside the replaceable program folder by default.
- Follow the supplied packaging handoff and review each small increment before proceeding; do not infer missing decisions.
- SL09 step 1 manual review is complete: Cancel discards drafts, checked Apply saves the default, and unchecked Apply resets to the saved default after restart. Preserve these verified semantics.
- SL09 visual review and all five manual behavior checks passed: single audio, single video, playlist progress/counts, mixed-URL partial success, and Settings disabled/restored during downloads. These source-app checks do not establish independent package verification.
- The Inter-bundled executable passed the user's manual appearance review and single audio/video downloads. These local packaged-app checks are distinct from the completed SL09 source-app checks and automated suite.
- Current increment: record the owner's exact rc1 approval against ZIP SHA-256 84c4723bdb60f70e658d5df31606c27a32cfd4d2d909f59707fd61cbf5ee3a2a and reviewed-manifest SHA-256 d372c65384f062337c93bd0c300efab7cb5f25046a9581105aecf6de7ecd8054. Reconcile approval records and record guidelines follow-ups in BACKLOG.md. Propose Git integration only; no rebuild, repeated completed checks, commit, push, merge or publication.
- The production app-only profile copies the current README, TOOL-SETUP.md and tools/README.txt afresh; never edit accepted dist/ or previous candidates. See packaging/APP-ONLY-BUILD.md.
- Require reviewed redistribution materials and candidate-specific approval for public assembly. AudioScribe own-code MIT licence selection is complete (Copyright (c) 2026 Lasha Less, explicitly user-confirmed); third-party terms and the adopted Microsoft conditions remain separate. The retained Android-client decision and final candidate README/LICENSE inclusion/integrity checks are complete; existing independent results carry forward under their recorded scope. Owner approval is recorded in packaging/release-approval-20261203-rc1.json for the exact rc1 artifact; it does not authorize publishing or replacing it. Independent startup/appearance/download checks have user-reported passes on a laptop where Python was never installed and Inter was absent from Windows Settings Fonts; exact font/private-loading measurement is deferred, non-blocking follow-up after other work, not passed. Do not call it pristine or uninstall the user's fonts.
- Resolve preferences at interface boundaries: explicit cookie choice (including None), then saved cookie choice, then legacy browser environment variable, then no cookies. Direct core calls must not load saved user preferences.

- The adopted Microsoft conditions are AudioScribe-authored project wording, based on reviewed VS Community 2022 sections 4, 7, 10, 13, 14 and Python?s Windows notice. Implementation does not guarantee legal sufficiency or clear unrelated release requirements. Do not reopen compiler/redistribution research for this decision. See packaging/BUILD-AGREEMENT.md for the separate app-only candidate and pending review.

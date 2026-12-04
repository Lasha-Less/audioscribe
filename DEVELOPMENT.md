# Minimal formatting and linting

Developer tooling only. Ruff is not a runtime or Windows-build dependency and
this document is not included in the packaged user guide.

Run these commands from the repository root using the existing Windows `.venv`:

```powershell
.\.venv\Scripts\python.exe -m pip install ruff==0.17.6
.\.venv\Scripts\python.exe -m ruff --version
.\.venv\Scripts\python.exe -m ruff check --no-cache audioscribe/ tests/
```

`ruff.toml` targets Python 3.14 and enables only E4, E7, E9 and F. Formatter
settings remain at Ruff's defaults. Linting and format checking do not edit files;
do not add `--fix` to the verification command.

Check formatting on explicitly selected Python files. Replace these example paths
with the files selected for the change:

```powershell
.\.venv\Scripts\python.exe -m ruff format --check --no-cache .\audioscribe\core\new_module.py .\tests\test_new_module.py
```

Use the formatter for new Python files. To format only the selected files,
omit `--check` from the command. For existing files, include formatting in
the same change when the diff is small and easy to review. Give larger
formatting changes their own review. A passing lint check does not imply
that a file passes the formatter check.

Keep original upstream documents, resources, generated inventories, build/research
outputs, packaged guides and release records outside formatting changes. Hooks,
CI, type checking and dependency scanning remain follow-ups in `BACKLOG.md`.

Ruff references: [configuration](https://docs.astral.sh/ruff/configuration/) and
[formatter/check mode](https://docs.astral.sh/ruff/formatter/).

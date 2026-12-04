# AudioScribe development backlog

## Guidelines-review follow-ups - 2026-12-03

These are deferred improvements, not unresolved defects blocking the approved
20261203-rc1 artifact. Work in a separately agreed slice; preserve current
behavior and original evidence. Do not add a framework merely to satisfy a
principle mechanically.

Reference: Coding_guidelines_1.docx, reviewed from
`C:\Users\lasha\OneDrive\Documents\WORK\Projects\Coding guidelines\Coding_guidelines_1.docx`.
Apply its guidance where feasible, particularly sections 1.1/1.2 (KISS/YAGNI),
2.1/2.2 (judicious DRY/SOLID), 2.4 (tooling), and 3.4/3.5 (safe errors/dependencies).
Explain material exceptions briefly. This local reference is not a build input.

### Narrow exception handling and improve sanitized development diagnostics

- Status: deferred; define the exact boundaries before changing behavior.
- Context: `audioscribe/core/jobs.py` metadata/download handling and
  `audioscribe/gui.py` worker boundary currently catch broad exceptions.
- Justification: best-effort metadata, partial results and GUI worker isolation
  justify recovery, but unexpected programming errors can become hard to find.
- Smallest alternative: narrow expected exception cases and make unexpected
  development failures observable using safe error context. Preserve result
  contracts, partial success and the final GUI recovery boundary where needed.
  Never log cookie contents or raw authentication diagnostics.
- Avoid: a logging/observability framework, broad rewrites or secret-bearing logs.

### Retire historical build entry points

- Status: deferred until references and historical rerun requirements are checked.
- Context: `scripts/build_app_only_candidate.py` overlaps production orchestration
  in `scripts/app_only_packaging.py`; older packaging experiments remain retained.
- Justification: historic evidence explains the duplication, but multiple usable
  entry points can drift and confuse maintenance.
- Smallest alternative: identify the production command clearly, mark historical
  paths inactive, then remove redundant entry points only after a reference audit.
  Retain needed records and original working artifacts.
- Avoid: unifying old/new policies into a generic build framework or reopening
  completed redistribution investigations.

### Introduce automated quality and dependency checks incrementally

- Status: minimal formatter/linter configuration and developer instructions are
  implemented in C5_SL10_IMP with Ruff 0.17.6; see DEVELOPMENT.md. Bulk formatting,
  hooks, CI, type checking and dependency scanning remain deferred.
- Justification: Ruff provides shared formatting and linting commands. Type
  checking and dependency scanning recommended by guidelines 2.4/3.5 remain
  deferred. Version pins and SHA-256 checks support reproducibility.
- Smallest alternative: add focused type checking at important boundaries and
  dependency vulnerability scanning with a documented review/update policy.
  Add a small CI or pre-commit workflow where useful and inexpensive.
- Keep scope limited: exclude original upstream documents, generated inventories
  and build/research outputs from automatic rewriting. Adopt checks progressively
  rather than reformatting the entire codebase or requiring a strict global type
  conversion. A confirmed relevant vulnerability requires its own risk decision.
- Do not describe the existing release as vulnerability-free or tooling-compliant.

## Deferred verification

Exact private Inter loading measurement remains deferred and non-blocking under
the owner's existing decision. It is not marked measured or passed. Do not
investigate it until the owner resumes that follow-up. The unidentified Windows
security warning likewise remains deferred; no cause or resolution is inferred.

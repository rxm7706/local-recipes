---
type: epic
title: "django-herald passes the lint gate"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# django-herald passes the lint gate

## Description

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (django-herald lint clean): the
operator's ruling "Gate all, clean herald (Recommended)". One `fix` story, no CAP, no flag. Story 37.1's review found
that no gate lints the `django-*` portal packages. Steward Story 93.1 puts the nine under `lint-types`, each with its own
`[tool.ruff]` table, and lists the ones not yet clean; this epic cleans django-herald and takes it off that list
first. Epics 29, 30 and 37, which shipped the files it touches, are `done`, so the fix opens this epic.
**HARD boundaries:**
- Lint-only edits inside `src/shared/packages/django-herald/src/django_herald_portal/` and the one `django-herald`
  entry in `scripts/lint_types.py`. No other `django-*` package and no other line of `lint_types.py` changes.
- No blanket ignore: the package's `[tool.ruff]` table stays as steward 93.1 lands it, and no file-level `ruff: noqa`
  or new `noqa` is added. The generated migration is never hand-edited.
- With herald installed, the portal behaves exactly as before: Story 30.2's tests and Story 37.1's guard and
  import-boundary tests pass unedited.

## Outcome

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (django-herald lint clean): the operator's ruling "Gate all, clean herald (Recommended)".

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).

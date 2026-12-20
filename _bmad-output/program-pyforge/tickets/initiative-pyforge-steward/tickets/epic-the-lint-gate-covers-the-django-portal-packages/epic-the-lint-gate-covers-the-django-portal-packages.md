---
type: epic
title: "The lint gate covers the django portal packages, and its not-yet-clean list only shrinks (feature under CAP-153)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153]
sources: []
companions: []
after: []
status: done
risk: low
---

# The lint gate covers the django portal packages, and its not-yet-clean list only shrinks (feature under STEWRD-CAP-153)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (django portal packages under lint-types) and the
operator's ruling "Gate all, clean herald (Recommended)". Herald Story 37.1's review found that no gate lints the nine
`src/shared/packages/django-*` portal packages: `lint-types` globs only `pyforge-*`, and `platform-ci-local` lints only
`src/platform`. None of the nine declares a `[tool.ruff]` table, so a hand run falls back to ruff's own default rule
set (215 findings on `2b5e0d649b`), and that verdict would move with any ruff release. The same tasks, CI lane and
`pr-preflight` leg now cover more packages, which is `spec-pyforge-steward` STEWRD-CAP-153 as built (Story 66.1), so no CAP is
minted; a new epic because Epic 66 is `done`. **HARD boundaries:**
- ruff and ruff format only. `mypy` stays over the ten `pyforge-*` packages; mypy over the django packages is out of
  scope for this effort.
- No finding is fixed here and no django-* source line changes. Each station's own fix story cleans its package and
  removes its entry, herald's Story 38.1 first (minted `blocked` on this story in herald's ledger).
- The ten `pyforge-*` tables, `target-version-check`, `src/platform` and its `platform-ci` lane do not change, and no
  task, CI lane or `pr-preflight` leg is added.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (django portal packages under lint-types) and the operator's ruling "Gate all, clean herald (Recommended)".

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 93` (ledger key `epic-93`: done).

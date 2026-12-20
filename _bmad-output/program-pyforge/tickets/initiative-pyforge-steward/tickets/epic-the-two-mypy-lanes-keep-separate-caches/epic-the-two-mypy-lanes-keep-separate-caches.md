---
type: epic
title: "The two `mypy` lanes keep separate caches (fix under spec-pyforge-steward CAP-159; no CAP)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The two `mypy` lanes keep separate caches (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)

## Description

Minted 2026-10-16 from the station Dream's Realization log entry of the same date. Since atlas Story 31.1 the
preflight runs the `mypy` task in `pyforge-guild` and in `pyforge-foundry-full` at the same time, and CI's
`lint-types` job runs both in one checkout; both wrote `<package>/.mypy_cache`, though STEWRD-CAP-159 says concurrent lanes
share no mutable state. Measured, the shared cache never changed a verdict, but each lane rewrote the other's entries.
It closes `DW-atlas-retro-2026-10-15-2` (steward Story 103.5's review, nit 5). It is a new epic because Epic 104, the
last STEWRD-CAP-159 fix, is `done`, and it is Epic 106 because Epic 105 is Story 105.1's (#2242, the `tree:docs-site`
mutex, merged `94a77d724d`). **HARD boundaries:**
- A fix: no CAP, no FR, no flag. The lane list, every verdict and CI's two steps are unchanged.
- The change is in `scripts/lint_types.py`, the task both lanes run; the preflight runner (`preflight.py`) does not
  change.
- No `pixi.toml`, `pixi.lock` or `.gitignore` change: `.mypy_cache/` is already ignored at any depth. The one workflow
  edit is Story 98.1's rule: `pyforge-station-tests.yml`'s steward job runs when `.gitignore`, which the new meta test
  reads, changes.

## Outcome

Minted 2026-10-16 from the station Dream's Realization log entry of the same date.

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 106` (ledger key `epic-106`: done).

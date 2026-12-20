---
type: epic
title: "The CFE-rebuild guard reads a SHA field whatever type YAML gives it (spec-pyforge-mason CAP-16)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# The CFE-rebuild guard reads a SHA field whatever type YAML gives it (spec-pyforge-mason MASON-CAP-16)

## Description

Minted 2026-10-09 from the station Dream's entry of the same name, on the operator's ruling of that day ("yes mint both
stories and keep going"). `scripts/cfe_rebuild_guard_check.py` is MASON-CAP-16's detector. Its own epics are done: Epic 6
(Story 6.2, clauses (a) to (c)) and Epic 12 (Story 12.4, clause (d)). Story 27.1 added clause (b') under MASON-CAP-16. A fix
story on a done epic breaks the ledger detectors, so this new epic carries the fix.
**HARD boundaries:**
- 28.1 touches only `scripts/cfe_rebuild_guard_check.py` and `tests/scripts/test_cfe_rebuild_guard_check.py`.
- The guard is repo tooling, not the CFE surface: no `retro(cfe):` commit and no CFE `CHANGELOG.md` entry.
- No `src/shared/packages/pyforge-mason/`, `campaign-state.yaml`, `pixi.toml`, `pixi.lock` or `recipes/**` file
  changes.
- 28.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-10-09 from the station Dream's entry of the same name, on the operator's ruling of that day ("yes mint both stories and keep going").

## Requirements

- MASON-CAP-16: the anti-atlas guard, parallel-run form: divergence and the endgame enforced by a detector, not by discipline

## Done when

- Every story of this epic is done and requirements MASON-CAP-16 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 28` (ledger key `epic-28`: done).

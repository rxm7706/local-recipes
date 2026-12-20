---
type: epic
title: "The CFE regression lane runs when what its tests load changes (fix under spec-pyforge-steward CAP-159; no CAP)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The CFE regression lane runs when what its tests load changes (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)

## Description

Minted and fixed 2026-10-14 from the station Dream's Realization log entry of the same date. `cfe-regression-net`
fired on the skill tree and the pixi files only, while the conda-forge-expert meta tests load five repo-root scripts by
path, so doctor Story 45.1's change to `scripts/fleet_picture.py` broke three of them unseen. **HARD boundaries:**
- A fix: no CAP, no FR, no flag. The registry row `cfe-regression-net` (`docs/governance/ci-surfaces.yaml`) and the
  job's gates are unchanged.
- The filter grows by repo-root scripts the tests load by path; data the tests read stays out (a recipe PR must not
  run the lane).
- The guard lives in steward's suite, reading the CFE tests as data; no file under `.claude/skills/conda-forge-expert/`
  changes.

## Outcome

Minted and fixed 2026-10-14 from the station Dream's Realization log entry of the same date.

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 104` (ledger key `epic-104`: done).

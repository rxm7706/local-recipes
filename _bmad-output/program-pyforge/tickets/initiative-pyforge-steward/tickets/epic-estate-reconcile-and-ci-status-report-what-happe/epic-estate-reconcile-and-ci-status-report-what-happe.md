---
type: epic
title: "`estate reconcile` and `ci status` report what happened (fixes under spec-pyforge-steward CAP-167 and CAP-166; no CAP)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-166, STEWRD-CAP-167]
sources: []
companions: []
after: []
status: done
risk: low
---

# `estate reconcile` and `ci status` report what happened (fixes under spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-166; no CAP)

## Description

Minted 2026-10-17 from the station Dream's Realization log entry of the same date (reconcile's env matrix never
regenerates, and a retired row reads paused by the master). Two open deferred-work rows, each found by an independent
review that day outside its own story, show two steward reports saying less than what happened.
`DW-steward-103-3-2`: `estate reconcile`'s `env-matrix` generator passes the Dream positionally, so it exits 2, writes
nothing, and the run reads green, because only `generate-bmad-suite`'s exit is acted on.
`DW-steward-101-1-2`: `ci status` reads retirement from `kind`, but the registry records it in `state`, so a retired
row whose workflow still reads the master would carry `paused_by_master: true`.
Each is a defect against a shipped CAP, so no CAP is minted. It is a new epic because Epic 103, the last epic of
STEWRD-CAP-166 and STEWRD-CAP-167 fixes, is `done`. *(Revised at review, 2026-10-17: the BMAD-estate catalog generator ran with
`sys.executable`, the `pyforge-steward` env, which has no `pyforge.scribe`, so it always exited 1. Once a failed
generator reds the run, no reconcile could exit 0 in its own env. The orchestrator ruled it fixed inside this story:
the generator runs in `pyforge-guild`, as the checks do.)*
**HARD boundaries:**
- A fix: no CAP, no FR, no flag (`spec-feature-flag-governance` Q1), no `SPEC.md` change.
- In `estate reconcile`, these do not change: `generate-bmad-suite`'s early stop and report, the existing gating and
  warn checks and their order, the exit codes, and the spec-surface reconcile. The journal's `reconcile` block
  changes only additively: a `label` on every generator row, an `error` on a failed one, and one more check row.
- `scripts/pixi_env_matrix.py`'s interface does not change; only its usage docstring does.
- `ci status`'s envelope, verdicts and schema do not change, and no consumer of it (doctor, herald, marshal) changes.
- No test or verification runs a bare `pyforge steward estate reconcile`, which rewrites the latest tracked journal
  (`DW-steward-103-3-1`). The generator's argv is proved against a scratch copy of the script.
- The one workflow edit is Story 98.1's rule: `pyforge-station-tests.yml`'s steward job runs when
  `scripts/pixi_env_matrix.py`, which the new test reads, changes.

## Outcome

Minted 2026-10-17 from the station Dream's Realization log entry of the same date (reconcile's env matrix never regenerates, and a retired row reads paused by the master).

## Requirements

- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-166, STEWRD-CAP-167 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 108` (ledger key `epic-108`: done).

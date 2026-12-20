---
type: epic
title: "A killed `platform-ci-local` run never blocks the next one (fix under CAP-152)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-152]
sources: []
companions: []
after: []
status: done
risk: low
---

# A killed `platform-ci-local` run never blocks the next one (fix under STEWRD-CAP-152)

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (platform-ci-local lock outlives its run) and the
operator's ruling "yes mint the platform-ci-local lock fix story". Story 63.7's machine-wide lock is held on a file
descriptor that every command the script starts inherits, PostgreSQL and Redis included. Both detach into a session of
their own, so when a run is killed they outlive it and keep the lock. The next run then waits its full 7200 s bound for
nobody and exits 2. A defect against STEWRD-CAP-152 (Story 63.7, Epic 63), so no CAP is minted; a new epic because Epic 63 is
`done`. **HARD boundaries:** the fix lives in `scripts/platform-ci-local.sh`, and marshal's verification command, its
kill path and its gate do not change; the lock stays one machine-wide `flock`, held by the run's own shell; a run never
signals, stops or reuses a process it cannot prove a dead run started; Story 63.7's overrides, stage flags, step names,
summary and exit codes stay.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (platform-ci-local lock outlives its run) and the operator's ruling "yes mint the platform-ci-local lock fix story".

## Requirements

- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-152 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 89` (ledger key `epic-89`: done).

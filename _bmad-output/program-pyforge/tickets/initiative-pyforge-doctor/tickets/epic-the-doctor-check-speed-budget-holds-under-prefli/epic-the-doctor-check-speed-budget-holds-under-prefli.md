---
type: epic
title: "The doctor check speed budget holds under preflight load (spec-pyforge-doctor CAP-1, NFR-4)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-1]
sources: []
companions: []
after: []
status: done
risk: low
---

# The doctor check speed budget holds under preflight load (spec-pyforge-doctor DOCTOR-CAP-1, NFR-4)

## Description

Minted 2026-10-12 from the station Dream's entry of the same date (the speed budget under preflight load), on the
operator's ask "yes, chain the doctor budget test fix too". The five-second budget test runs `doctor check` on the
live repo root and judges the median wall time. Local `pr-preflight` failed it on three branches (medians 7.26 s,
5.19 s, 5.76 s). It passes alone. `doctor check` is single-threaded and CPU-bound (2.75 s CPU against 2.73 s wall when
idle), and about 95% of that is its own `env_hygiene` scan. So the budget measures doctor's work, and the clock is
what fails: preflight's parallel lanes stretch wall time 2-2.7x. A test-only fix under DOCTOR-CAP-1 and NFR-4, so no CAP is
minted and no flag is added.
**HARD boundaries:**
- The 5.0 s budget, the warm-up, the median of five and the non-vacuous findings guard do not change.
- The test stays real and unmocked against the live repo root, and stays in `pyforge-doctor-test`'s serial segment.
- `doctor check`'s behaviour does not change. The scan's growth is a deferral row.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date (the speed budget under preflight load), on the operator's ask "yes, chain the doctor budget test fix too".

## Requirements

- DOCTOR-CAP-1: An operator or Marshal can run `doctor check --env --engines` for a fast, tri-state pre-flight

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-1 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 44` (ledger key `epic-44`: done).

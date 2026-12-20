---
type: epic
title: "The dispatch landing pays its own surface tax (spec-pyforge-marshal CAP-261)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-261, MARSHL-CAP-264]
sources: []
companions: []
after: []
status: done
risk: low
---

# The dispatch landing pays its own surface tax (spec-pyforge-marshal MARSHL-CAP-261)

## Description

Minted 2026-09-20 (morning) from the station Dream's entry of the same name (operator ruling 08:40Z after seven
autonomous landings in twelve hours each left `main` red on `spec-surface` until a human named the paths — "we need a
permanent fix, it's causing churn and rerun"). A new epic because Epic 51 is `done` (a done key never moves). The cause is
mechanical: bmad-loop pays the tax through the S-13.7 guard `harness_bmadloop::render_policy_toml` appends to every loop's
verify commands (MARSHL-CAP-239); `marshal factory dispatch` never got it — `dispatch_verify` runs only the station's
`verify_commands`, the `harness_bmadbuild` prompt says nothing about memlogs, and nothing in the dispatch path runs
`deferred_work_intake`. **HARD boundaries:** never a bare `--write-baseline`; never a stamp for a Spec whose drift includes
files the branch did not change; the loop path stays byte-identical; no new gate or verdict owner; the supervisor never
trusts a self-report — the reconcile is derived from `git diff`.

## Outcome

Minted 2026-09-20 (morning) from the station Dream's entry of the same name (operator ruling 08:40Z after seven autonomous landings in twelve hours each left `main` red on `spec-surface` until a human named the paths — "we need a permanent fix, it's causing churn and rerun").

## Requirements

- MARSHL-CAP-261: the dispatch landing pays its own surface tax
- MARSHL-CAP-264: the dispatch supervisor entrypoint reaches the coverage floor

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-261, MARSHL-CAP-264 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 53` (ledger key `epic-53`: done).

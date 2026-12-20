---
type: epic
title: "Every station CI job takes one pytest worker per vCPU (spec-pyforge-steward CAP-175)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every station CI job takes one pytest worker per vCPU (spec-pyforge-steward STEWRD-CAP-175)

## Description

Minted 2026-12-04 from the station Dream's entry of the same date on the operator ruling of that day ("fix the other station CI jobs to use all vCPUs too"). With psutil installed, `-n auto` counts physical cores, two on a 4-vCPU runner, so every CI job that runs a station suite under xdist used half its vCPUs. mason Story 51.1 measured the effect: the full CFE net took 93 s on two workers and 52 s on four (runs 47406463950 and 47409776619).
**HARD boundaries:**
- No task, `run:` line, trigger, path filter or shard count moves. The local preflight keeps sizing each lane through `PYTEST_XDIST_AUTO_NUM_WORKERS`.
- A job that gets slower or fails with four workers keeps two, and the story spec names it.
- No flag (a chore), and no capability text of `spec-pyforge-steward` moves.

## Outcome

Minted 2026-12-04 from the station Dream's entry of the same date on the operator ruling of that day ("fix the other station CI jobs to use all vCPUs too").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 160` (ledger key `epic-160`: done).

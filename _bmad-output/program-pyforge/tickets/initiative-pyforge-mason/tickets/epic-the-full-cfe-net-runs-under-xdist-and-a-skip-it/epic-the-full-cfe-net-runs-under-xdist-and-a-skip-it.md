---
type: epic
title: "The full CFE net runs under xdist, and a skip it does not expect fails it (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-mason
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The full CFE net runs under xdist, and a skip it does not expect fails it (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-12-04 from the station Dream's entry of the same date on the operator rulings of 2026-12-03 ("do all the steps", on the four-step plan to cut the `cfe-regression-net` job by 80%) and 2026-12-04 ("env audit landed, start the CFE speed-up"). Steward Epic 159 moved the net into `cfe` and dropped its disk step; the suite is still one pytest process.
**HARD boundaries:**
- The same tests run, pass and skip; no test is deleted, skipped or re-marked to gain time.
- No flag, and no capability text of `spec-pyforge-mason` moves. The `conda-forge-expert` retro and CHANGELOG entry close the story.

## Outcome

Minted 2026-12-04 from the station Dream's entry of the same date on the operator rulings of 2026-12-03 ("do all the steps", on the four-step plan to cut the `cfe-regression-net` job by 80%) and 2026-12-04 ("env audit landed, start the CFE speed-up").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 51` (ledger key `epic-51`: done).
- Decision: 2026-12-18 (mason Story 52.2, `tickets.py status` `undeclared_after`): Story 51.1 waits on Story 48.1, so this Epic waits on Epic 48 in the initiative's `tickets.toml`, with `needs` naming both Stories.

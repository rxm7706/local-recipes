---
type: epic
title: "Herald's site builds run side by side, each worker in its own copy of docs-site (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's site builds run side by side, each worker in its own copy of docs-site (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approved", on the root-cause breakdown and plan steward's Dream entry of 2026-11-26 records). Herald's live half is the critical path of a full preflight because its site builds run one after another in one worker.
**HARD boundaries:**
- No two Astro builds run at once in one tree, and no test's build writes the real `docs-site/`.
- No test is deleted, skipped or re-marked; the coverage reports and floors are the same. No flag, and no capability text of `spec-pyforge-herald` moves.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approved", on the root-cause breakdown and plan steward's Dream entry of 2026-11-26 records).

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 59` (ledger key `epic-59`: done).

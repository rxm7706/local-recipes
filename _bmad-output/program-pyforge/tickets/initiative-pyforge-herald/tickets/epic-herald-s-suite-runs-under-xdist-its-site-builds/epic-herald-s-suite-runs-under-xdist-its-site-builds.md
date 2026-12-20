---
type: epic
title: "Herald's suite runs under xdist, its site builds in one worker (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's suite runs under xdist, its site builds in one worker (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records). Herald's two halves each run as one pytest process; the live half is the longest lane of a full preflight and the critical path of a PR's CI.
**HARD boundaries:**
- No two Astro builds run at once in one `docs-site/` tree.
- No test is deleted, skipped or re-marked; the coverage reports and floors are the same. No flag, and no capability text of `spec-pyforge-herald` moves.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records).

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 58` (ledger key `epic-58`: done).

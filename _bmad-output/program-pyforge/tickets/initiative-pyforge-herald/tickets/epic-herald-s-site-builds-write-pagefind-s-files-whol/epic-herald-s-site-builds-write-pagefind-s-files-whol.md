---
type: epic
title: "Herald's site builds write Pagefind's files whole under load (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's site builds write Pagefind's files whole under load (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of that day ("Do this task here: Root-cause herald's two-builds Pagefind flake"). Pagefind 1.5.2's service mode can answer before its writes reach disk, and Starlight then kills it, so a build under load can leave a Pagefind file empty.
**HARD boundaries:**
- No test changes; nothing in the lock moves but Pagefind's packages.
- No flag, and no capability text of `spec-pyforge-herald` moves.

## Outcome

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of that day ("Do this task here: Root-cause herald's two-builds Pagefind flake").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 64` (ledger key `epic-64`: done).

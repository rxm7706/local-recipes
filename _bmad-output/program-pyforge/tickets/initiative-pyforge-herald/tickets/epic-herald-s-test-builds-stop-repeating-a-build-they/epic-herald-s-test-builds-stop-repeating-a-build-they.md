---
type: epic
title: "Herald's test builds stop repeating a build they already made (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's test builds stop repeating a build they already made (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's test builds stop repeating a build they already made", on the operator ruling of that day ("Yes, mint them"). A profile of `pyforge-herald-live-test` alone made 49 Astro builds of the docs site, 18 of them distinct, and the builds with the steps they run took about 1,050 of the run's 1,510 CPU-seconds.

**HARD boundaries:**
- A cached build is copied, never shared: each test reads its own copy, so no test reads another test's output.
- A build whose key cannot be computed builds as before; the Pages build does not change.
- No assertion is removed or weakened; no test is skipped or re-marked. No flag, and no capability text of `spec-pyforge-herald` moves.

## Outcome

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's test builds stop repeating a build they already made", on the operator ruling of that day ("Yes, mint them").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 72` (ledger key `epic-72`: done).

---
type: epic
title: "Herald's tests stop recompiling what node loads (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's tests stop recompiling what node loads (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's tests start node with a compile cache", on the operator ruling of that day ("Yes, mint both"). Steward Story 117.55's profile found `node` subprocesses using 268.1 of `pyforge-herald-live-test`'s 328.1 recorded CPU-seconds: 516 short module evaluations (109.9) and the Astro builds (about 158). Timed by hand, loading and type-stripping a module is most of a call's cost, and node's own compile cache cuts a `pages.mts` call from 0.183 to 0.083 CPU-seconds while each case keeps its own fresh process.

**HARD boundaries:**
- Each case still runs in a fresh node process; no module state is shared between cases.
- Each worker's cache lives one run; the Pages build, the docs-site modules and every call site's arguments do not change.
- No assertion is removed or weakened; no test is skipped or re-marked. No flag, and no capability text of `spec-pyforge-herald` moves.

## Outcome

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's tests start node with a compile cache", on the operator ruling of that day ("Yes, mint both").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 73` (ledger key `epic-73`: done).

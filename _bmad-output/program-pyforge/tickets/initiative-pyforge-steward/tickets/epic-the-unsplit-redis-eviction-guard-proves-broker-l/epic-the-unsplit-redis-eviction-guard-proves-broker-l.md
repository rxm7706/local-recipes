---
type: epic
title: "The unsplit-Redis eviction guard proves broker loss on every run (fix under unifying CAP-11)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The unsplit-Redis eviction guard proves broker loss on every run (fix under unifying STEWRD-CAP-11)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (eviction guard flake) and the operator's ruling "Mint
steward fix story (Recommended)". Story 49.5's regression guard runs cache-eviction pressure on one shared Redis and
asserts the broker loses state, which proves the split survival test is not vacuous. Redis's `allkeys-lru` evicts from a
sample, so the guard's single fill sometimes leaves both broker keys standing: 8 of 60 runs failed on `27af54f73b`, and
the guard refused warden 16.1's and herald 37.1's landings on 2026-10-11. A defect against `spec-pyforge-unifying-strategy`
STEWRD-CAP-11 (Story 49.5, Epic 49), so no CAP is minted; a new epic because Epic 49 is `done`. **HARD boundaries:** test-only,
in `src/platform/tests/test_redis_cache_eviction_broker_survival.py`; the chart's Redis split, its eviction policies, the
platform's Redis settings and `platform-ci-local` do not change; the split test and its helpers do not change; the guard
is never skipped, marked `xfail` or rerun.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (eviction guard flake) and the operator's ruling "Mint steward fix story (Recommended)".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 92` (ledger key `epic-92`: done).

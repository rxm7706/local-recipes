---
type: epic
title: "The preflight answers in under a minute (spec-pyforge-steward CAP-159)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight answers in under a minute (spec-pyforge-steward STEWRD-CAP-159)

## Description

Minted 2026-09-27 from the station Dream's entry of the same name. `pr-preflight` — which STEWRD-CAP-154's `pre-push` hook runs on
every push — ran its 28 leaf lanes one at a time: 622.8 s on a 16-core laptop for a marshal-only branch, 250.4 s of it
station suites CI would not run for that diff, and marshal's unit suite twice (the coverage gate re-ran it under coverage).
A new epic because Epic 70 is `done`. **HARD boundaries:** never weaken what is checked — a lane is skipped only where CI's
own rule, read from `.github/workflows/`, skips it, and a lane whose rule cannot be evaluated, or that has no CI
counterpart, runs; verdicts stay each lane's exit code, never a pipe; concurrent lanes share no mutable state
(`.pixi/bld`, pytest temp dirs and cache, coverage data files, scribe's Postgres on 5433); `PYFORGE_PREFLIGHT_SKIP=1`
stays the one journaled opt-out, not the speed-up; the not-covered list (container, atlas's Chromium/DuckDB/WASM,
herald's browser check, scribe's Postgres) does not grow; the budget check never changes `pr-preflight`'s verdict.

## Outcome

Minted 2026-09-27 from the station Dream's entry of the same name.

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute
- CORE-CAP-8: the floor is enforced where the build happens.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 71` (ledger key `epic-71`: done).

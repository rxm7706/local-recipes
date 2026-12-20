---
type: epic
title: "Scribe's suite is an oracle a second root can run (spec-pyforge-scribe CAP-28, CAP-31; relay of spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-28, SCRIBE-CAP-31]
sources: []
companions: []
after: []
status: done
risk: low
---

# Scribe's suite is an oracle a second root can run (spec-pyforge-scribe SCRIBE-CAP-28, SCRIBE-CAP-31; relay of spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date. Scribe's suite has no live-tree
split, four unit modules find the repository by counting parents, the Postgres-bound tests carry no marker, seven
tests of the "extra unavailable" branches skip in the only environment the suite runs in, and the package's own
metadata disagrees with the estate (a psycopg past the estate cap, a 3.12 floor). Two `fix` stories, tests and
metadata, with comments and docstrings the only edits under `src/`. **HARD boundaries:** every pixi command is
`--frozen` (steward-station regenerates `pixi.lock` once for every manifest); the pixi task split, its CI job and
the trigger map are steward-station's; no runtime behaviour moves.

## Outcome

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date.

## Requirements

- SCRIBE-CAP-28: `scribe capture` and `scribe recall` run from the session default environment
- SCRIBE-CAP-31: the local Postgres cluster starts from any checkout
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-28, SCRIBE-CAP-31 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 33` (ledger key `epic-33`: done).

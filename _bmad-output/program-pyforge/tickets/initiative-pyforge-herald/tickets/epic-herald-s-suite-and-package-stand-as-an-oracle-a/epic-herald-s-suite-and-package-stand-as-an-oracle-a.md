---
type: epic
title: "Herald's suite and package stand as an oracle a second root can run (relay of spec-pyforge-steward:CAP-175; no herald CAP)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-38]
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's suite and package stand as an oracle a second root can run (relay of spec-pyforge-steward:STEWRD-CAP-175; no herald CAP)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10. Herald's tests bind to A's tree with no way to run the half that does not, its landing record types A's
forge slug, and its package `pixi.toml` states a Python floor of 3.12 against a 3.14 `pyproject.toml`. Story 52.1
marks herald's live-tree readers with `live_tree`, the convention steward Story 117.4 set
(`spec-pyforge-steward:STEWRD-CAP-175`, relayed; no herald CAP or FR, as doctor Story 55.4). Story 52.2 makes the landing record
name this checkout's forge through core's slug table and sets one Python floor (a fix under spec-pyforge-herald
HERALD-CAP-38). **HARD boundaries:**
- Markers and one marker registration in Story 52.1; no test logic changes except the one named, only on request.
- Herald reads this checkout's identity (`roots.this` in `docs/governance/guild-roster.json`) through
  `pyforge.core.cutover_root.forge_slug_for`, never `root_of_record()`: only ruling 2's three consumers follow the root
  of record (second addendum, ruling 5). A roster without `roots.this` is a named refusal before any POST, never a
  fallback to A's slug.
- No new behaviour beyond that refusal and no new kill switch (ruling 5); `pixi.lock` is re-locked once for every
  station by steward-station, not here.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of 2026-11-10.

## Requirements

- HERALD-CAP-38: Webhook endpoint.
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements HERALD-CAP-38 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 52` (ledger key `epic-52`: done).
- Decision: 2026-12-19 (herald Story 75.2, `undeclared_after`, rulings (dr) and (ec)): Story 52.2's wait on Story 50.3 (`archive-v6/epics.md:2508`) closes a loop between this Epic and Epic 50, whose Stories 50.2, 50.3 and 50.4 wait on Stories 52.1 and 52.2 and none waits on itself; it leaves the machine-read `after` of entry 52.2 and stays as a note on it, and this Epic declares no wait on Epic 50.

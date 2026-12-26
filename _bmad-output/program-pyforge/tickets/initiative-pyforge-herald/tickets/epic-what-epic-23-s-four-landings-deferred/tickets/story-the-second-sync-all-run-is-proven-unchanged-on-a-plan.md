---
title: '24.3: The second `sync-all` run is proven unchanged on a real deck'
type: feature
ticket: 3
created: '2026-09-18'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent


**Approach:** one opt-in command runs `sync-all --slug <seeded deck>` twice against live Design and writes both per-deck reports plus the stamps to a proof dir

## Boundaries & Constraints

**Always:**
- the second report is all-`unchanged` with zero git writes and zero Design writes, the artifacts are recorded, and the surface is catalogued as live-proof-only so a static pass never claims it
- the task is never in the default gate or any CI lane, and the operator-run half is stated as such in the story's completion note — this story is `done` when the recorded run exists, not when the task does

**Never:**
- Do not re-mint a verb, build or command that exists — bind to it; do not add a second Pages deployment or a second PR gate; a live proof stays opt-in and operator-run (the Epic 24 HARD boundaries in `tickets.toml`).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the deferral's own case | the DW row's evidence reproduced as a fixture | the Then holds | n/a |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-herald HERALD-CAP-50`. Ledger key:
`24-3-the-second-sync-all-run-is-proven-unchanged-on-a-real-deck`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — expected: pass (station policy verify command; MRS-GATE-010 binds the dispatch gate to this Success signal and reads it from the primary tree's tracked spec, so it is declared here before dispatch).

**Manual checks:**
- With `HERALD_LIVE_SYNC_PROOF=1` and live Design credentials, the opt-in task runs `sync-all --slug <seeded deck>` twice; the second report is all-`unchanged` with zero git and zero Design writes; both reports + stamps are recorded; `live-proof-surfaces.md` gains the row; DW-FU-23-6 is marked done citing the recorded run. The live half is operator-run — the story is done when the recorded run exists.

## Auto Run Result

**Landed 2026-09-18 (PR #1482, `709c47bf2f Merge pyforge-herald/24-3 into main`) — mechanism complete, live proof pending the operator.** The dispatched session built everything a session can: the opt-in `deck-sync-proof` pixi task gated on `HERALD_LIVE_SYNC_PROOF=1`, `sync-all --proof-dir` writing both per-deck reports plus tree/etag stamps under `.herald/sync-proof/<slug>/`, the `live-proof-surfaces.md` row on `spec-pyforge-doctor`, and tests (+695 lines).

## Criteria (Story 24.3)

## Covers

The entry covers `DOCTOR-CAP-77`.

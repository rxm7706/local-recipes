---
id: 2
type: story
title: "steward's plans and entries pass v7's ticket trace"
parent: epic-steward-s-converted-history-and-the-guild-initia
covers: [STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200, STEWRD-REQ-73]
okrs: []
invariants: []
created: '2026-12-18'
story: 166-2-steward-s-plans-and-entries-pass-v7-s-ticket-trace
spec: spec-pyforge-steward
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: ['166.1']
refined: true
hitl: false
risk: low
---

# steward's plans and entries pass v7's ticket trace

## Description

Every epic, entry and plan of steward's initiative is changed until `tickets.py trace` reports a cover for each id that an archived v6 coverage map or a done Story's plan proves, and no plan misses an id its ticket covers. Each id with no such proof goes to the operator with a proposal (ruling (dj)); the Story writes no `Parked:` or `Dropped:` line.

## Requirements

- **STEWRD-CAP-200 — Cover restored:** WHEN an archived v6 coverage map or a done Story's plan proves an uncovered id's cover, the build session shall restore that cover.
- **STEWRD-CAP-200 — Evidence cited:** WHEN the build session restores a cover, the plan shall cite the evidence, naming its file and line.
- **STEWRD-CAP-200 — Rest to the operator:** IF no evidence proves an uncovered id's cover, THEN the build session shall list the id with a proposal, writing no `Parked:` or `Dropped:` line.
- **STEWRD-CAP-195 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for steward's initiative as before the Story.
- **STEWRD-CAP-194 — Epic covers true:** WHEN an epic declares an id that no entry covers, the build session shall align the epic's `covers` with its v6 coverage evidence.
- **STEWRD-CAP-200 — Plans name ids:** WHEN a plan misses an id its ticket covers, the build session shall add that id to the plan's body.
- **STEWRD-CAP-200 — After declared:** WHEN an entry waits on a story of another epic, the build session shall declare that epic in its own epic's `after`.
- **STEWRD-CAP-200 — Order settled:** WHEN an epic waits on an epic later in build order, the build session shall reorder them and record the decision in the epic's Notes.
- **STEWRD-CAP-200 — Lines untouched:** WHILE the Story is built, the build session shall leave every requirement line of steward's initiative ticket unchanged.
- **STEWRD-CAP-200 — Status unchanged:** WHEN the Story is done, `tickets.py status` shall count the tickets of every other epic by status as it did before the Story.
- **STEWRD-CAP-200 — Plans kept:** WHILE the Story is built, the build session shall leave each other plan's `status` and `baseline_revision` unchanged.
- **STEWRD-CAP-200 — Rewrite fails:** IF a fix cannot clear a gap without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes an entry's `covers` or an epic's `after`, the build session shall record the value before and after in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the trace's rules, doctor's source and its baseline unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave steward's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-steward-test` and `pyforge-steward-live-test` shall exit 0 in the `pyforge-steward` environment.

## Invariants & Boundaries

- Must not change: an id, a requirement line, an archive copy, a dated Dream entry, steward's code, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Covers restored | `tickets.py trace initiative-pyforge-steward` | each id a v6 map or a done plan proves is covered; each other uncovered id is in the proposals list | read the plan and the proposals file |
| Ids kept | the trace before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Plans name ids | `tickets.py trace`, key `plan_coverage` | no plan misses an id | read the trace output |
| Order | `tickets.py status initiative-pyforge-steward` | no `undeclared_after`, no `order_conflict` | read the status output |
| Lines untouched | the initiative ticket's Requirements section | no diff | `git diff` against the Story's start |
| Status unchanged | `tickets.py status`, key `counts` | the same counts apart from Epic 166 | compare the two outputs |
| Checker untouched | `_bmad/method/scripts/tickets.py`, doctor's source and baseline | no diff | `git diff --stat` |
| Suites pass | steward's two suites | exit 0 | `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` |

Verify: `pixi run -e pyforge-guild ticket-trace-check` reports no finding for `pyforge-steward` beyond the ids listed for the operator, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md, the FR Coverage Map and each Story's FR/AD line
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)', on `docs/dreams/pyforge-steward.md`. A trace lane restores each cover that an archived v6 coverage map or a done Story proves; the ids left go to the operator in one batch, each with a proposal to cover or drop it.
- Decision: 2026-12-18 — operator rulings (dq), (dr) and (dw) on the same Dream: a cover may rest on the PRD's *Shipped by Epic N* line or on the archived coverage map read through the `←` arrows (the ids are still listed for the operator); when two done epics wait on each other through single Stories and no Story waits on itself, the wait that closes the loop becomes a note on its entry; a retired capability stays covered by the Story that marked it.
- Counted 2026-12-19 at `1e16303b39` (the lane's base): doctor's `ticket-trace` source reports 401 gaps for steward: 113 uncovered ids, 20 epic ids no entry covers, 71 plan-missing ids (two of them, `STEWRD-CAP-159` on 71.15 and `STEWRD-CAP-189` on 164.16, are not in doctor's baseline), 184 undeclared waits and 13 order conflicts.
- Assumption: this Story changes the `covers`, `after` and body of done plans and entries because the trace reads them, as Epic 166's HARD boundaries allow; it changes no `status` and no `baseline_revision`.
- Decision: 2026-12-19 — operator rulings (ed), (ef) and (eg), recorded on `docs/dreams/pyforge-steward.md`: `STEWRD-REQ-74` keeps its one clause and takes a `Dropped: STEWRD-REQ-74` Notes line on the initiative; `ACCEL-CAP-1` is covered by Epic 10 / Story 10.1, and the 14 covers restored on the FR Coverage Map stay; among Epics 121 to 124 every wait in the smaller direction becomes a note on its entry naming its archived Deps line, done or open (an open Story's note says to check that wait by hand before it starts), and the order 121, 123, 124, 122 stands.

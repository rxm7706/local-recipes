---
id: 2
type: story
title: "Doctor's plans and entries pass the coverage trace"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [DOCTOR-CAP-105, STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 84-2-doctor-s-plans-and-entries-pass-the-coverage-trace
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: ['83.11', '83.12']
refined: true
hitl: false
risk: low
---

# Doctor's plans and entries pass the coverage trace

## Description

Every epic, entry and plan of doctor's initiative is changed until `tickets.py trace` reports a cover for each id that an archived v6 coverage map or a done Story's plan proves, and no plan misses an id its ticket covers. Each id with no such proof goes to the operator with a proposal (ruling (dj)); the Story writes no `Parked:` or `Dropped:` line.

## Requirements

- **STEWRD-CAP-200 — Cover restored:** WHEN an archived v6 coverage map or a done Story's plan proves an uncovered id's cover, the build session shall restore that cover.
- **STEWRD-CAP-200 — Evidence cited:** WHEN the build session restores a cover, the plan shall cite the evidence, naming its file and line.
- **STEWRD-CAP-200 — Rest to the operator:** IF no evidence proves an uncovered id's cover, THEN the build session shall list the id with a proposal, writing no `Parked:` or `Dropped:` line.
- **STEWRD-CAP-200 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for doctor's initiative as before the Story.
- **STEWRD-CAP-200 — Epic covers true:** WHEN an epic declares an id that no entry covers, the build session shall align the epic's `covers` with its v6 coverage evidence.
- **STEWRD-CAP-200 — Plans name ids:** WHEN a plan misses an id its ticket covers, the build session shall add that id to the plan's body.
- **STEWRD-CAP-200 — After declared:** WHEN an entry waits on a story of another epic, the build session shall declare that epic in its own epic's `after`.
- **STEWRD-CAP-200 — Order settled:** WHEN an epic waits on an epic later in build order, the build session shall reorder them and record the decision in the epic's Notes.
- **STEWRD-CAP-200 — Lines untouched:** WHILE the Story is built, the build session shall leave every requirement line of doctor's initiative ticket unchanged.
- **STEWRD-CAP-200 — Status unchanged:** WHEN the Story is done, `tickets.py status` shall count the tickets of every other epic by status as it did before the Story.
- **STEWRD-CAP-200 — Plans kept:** WHILE the Story is built, the build session shall leave each other plan's `status` and `baseline_revision` unchanged.
- **STEWRD-CAP-200 — Rewrite fails:** IF a fix cannot clear a gap without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes an entry's `covers` or an epic's `after`, the build session shall record the value before and after in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the trace's rules, doctor's source and its baseline unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave doctor's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-doctor-test` and `pyforge-doctor-live-test` shall exit 0 in the `pyforge-doctor` environment.

## Invariants & Boundaries

- Must not change: an id, a requirement line, an archive copy, a dated Dream entry, doctor's code, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Covers restored | `tickets.py trace initiative-pyforge-doctor` | each id a v6 map or a done plan proves is covered; each other uncovered id is in the proposals list | read the plan and the proposals file |
| Ids kept | the trace before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Plans name ids | `tickets.py trace`, key `plan_coverage` | no plan misses an id | read the trace output |
| Order | `tickets.py status initiative-pyforge-doctor` | no `undeclared_after`, no `order_conflict` | read the status output |
| Lines untouched | the initiative ticket's Requirements section | no diff | `git diff` against the Story's start |
| Status unchanged | `tickets.py status`, key `counts` | the same counts apart from Epic 84 | compare the two outputs |
| Checker untouched | `_bmad/method/scripts/tickets.py`, doctor's source and baseline | no diff | `git diff --stat` |
| Suites pass | doctor's two suites | exit 0 | `pixi run -e pyforge-doctor pyforge-doctor-test` and `pixi run -e pyforge-doctor pyforge-doctor-live-test` |

Verify: `pixi run -e pyforge-guild ticket-trace-check` reports no finding for `pyforge-doctor` beyond the ids listed for the operator, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md, the FR Coverage Map and each Story's FR/AD line
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)', on `docs/dreams/pyforge-steward.md`. A trace lane restores each cover that an archived v6 coverage map or a done Story proves; the ids left go to the operator in one batch, each with a proposal to cover or drop it.
- Counted 2026-12-19 at `ff891140a7`: doctor's `ticket-trace` source reports 170 gaps for doctor: 78 uncovered ids, 30 epic ids no entry covers, 17 plan-missing ids, 43 undeclared waits and 2 order conflicts. `tickets.py trace` declares 147 ids.
- Assumption: this Story changes the `covers`, `after` and body of done plans and entries because the trace reads them, as Epic 84's HARD boundaries allow; it changes no `status` and no `baseline_revision`.
- Assumption: the entry's verify says the trace baseline holds no row for doctor's initiative; this lane leaves `ticket-trace-baseline.json` alone, as its brief says, and the lead removes each row whose gap closed.

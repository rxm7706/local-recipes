---
id: 2
type: story
title: "mason's plans and entries pass the ticket trace"
parent: epic-mason-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 52-2-mason-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-mason
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/**"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: [1]
refined: true
hitl: false
risk: low
---

# mason's plans and entries pass the ticket trace

## Description

Every epic, entry and plan of mason's initiative is changed until `tickets.py trace` reports a cover for each id that an archived v6 coverage map or a done Story's plan proves, and no plan misses an id its ticket covers. Each id with no such proof goes to the operator with a proposal (ruling (dj)); the Story writes no `Parked:` or `Dropped:` line.

## Requirements

- **STEWRD-CAP-200 — Cover restored:** WHEN an archived v6 coverage map or a done Story's plan proves an uncovered id's cover, the build session shall restore that cover.
- **STEWRD-CAP-200 — Evidence cited:** WHEN the build session restores a cover, the plan shall cite the evidence, naming its file and line.
- **STEWRD-CAP-200 — Rest to the operator:** IF no evidence proves an uncovered id's cover, THEN the build session shall list the id with a proposal, writing no `Parked:` or `Dropped:` line.
- **STEWRD-CAP-200 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for mason's initiative as before the Story.
- **STEWRD-CAP-200 — Epic covers true:** WHEN an epic declares an id that no entry covers, the build session shall align the epic's `covers` with its v6 coverage evidence.
- **STEWRD-CAP-200 — Plans name ids:** WHEN a plan misses an id its ticket covers, the build session shall add that id to the plan's body.
- **STEWRD-CAP-200 — After declared:** WHEN an entry waits on a story of another epic, the build session shall declare that epic in its own epic's `after`.
- **STEWRD-CAP-200 — Order settled:** WHEN an epic waits on an epic later in build order, the build session shall reorder them and record the decision in the epic's Notes.
- **STEWRD-CAP-200 — Lines untouched:** WHILE the Story is built, the build session shall leave every requirement line of mason's initiative ticket unchanged.
- **STEWRD-CAP-200 — Status unchanged:** WHEN the Story is done, `tickets.py status` shall count the tickets of every other epic by status as it did before the Story.
- **STEWRD-CAP-200 — Plans kept:** WHILE the Story is built, the build session shall leave each other plan's `status` and `baseline_revision` unchanged.
- **STEWRD-CAP-200 — Rewrite fails:** IF a fix cannot clear a gap without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes an entry's `covers` or an epic's `after`, the build session shall record the value before and after in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the trace's rules, doctor's source and its baseline unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave mason's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-mason-test` and `pyforge-mason-live-test` shall exit 0 in the `pyforge-mason` environment.

## Invariants & Boundaries

- Must not change: an id, a requirement line, an archive copy, a dated Dream entry, mason's code, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Covers restored | `tickets.py trace initiative-pyforge-mason` | each id a v6 map or a done plan proves is covered; each other uncovered id is in the proposals list | read the plan and the proposals file |
| Ids kept | the trace before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Plans name ids | `tickets.py trace`, key `plan_coverage` | no plan misses an id | read the trace output |
| Order | `tickets.py status initiative-pyforge-mason` | no `undeclared_after`, no `order_conflict` | read the status output |
| Lines untouched | the initiative ticket's Requirements section | no diff | `git diff` against the Story's start |
| Status unchanged | `tickets.py status`, key `counts` | the same counts apart from Epic 52 | compare the two outputs |
| Checker untouched | `_bmad/method/scripts/tickets.py`, doctor's source and baseline | no diff | `git diff --stat` |
| Suites pass | mason's two suites | exit 0 | `pixi run -e pyforge-mason pyforge-mason-test` and `pixi run -e pyforge-mason pyforge-mason-live-test` |

Verify: `pixi run -e pyforge-guild ticket-trace-check` reports no finding for `pyforge-mason` beyond the ids listed for the operator, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md, the FR Coverage Map and each Story's FR/AD line
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)', on `docs/dreams/pyforge-steward.md`. A trace lane restores each cover that an archived v6 coverage map or a done Story proves; the ids left go to the operator in one batch, each with a proposal to cover or drop it.
- Counted 2026-12-18 at `fb48204411` (after Story 52.1): doctor's `ticket-trace` source reports 142 gaps for mason: 23 uncovered ids, 51 epic ids no entry covers, 53 plan-missing ids, 13 undeclared waits and 2 order conflicts. The ids of the 5-id plan of Story 1.1 that the trace marks `legacy_done` are not counted.
- Assumption: this Story changes the `covers`, `after` and body of done plans and entries because the trace reads them, as Epic 52's HARD boundaries allow; it changes no `status` and no `baseline_revision`.

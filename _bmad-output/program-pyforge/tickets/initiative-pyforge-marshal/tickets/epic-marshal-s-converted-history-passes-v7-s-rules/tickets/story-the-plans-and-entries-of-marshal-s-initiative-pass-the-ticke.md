---
id: 2
type: story
title: "the plans and entries of marshal's initiative pass the ticket trace"
parent: epic-marshal-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 140-2-the-plans-and-entries-of-marshal-s-initiative-pass-the-ticket-trace
spec: spec-pyforge-marshal
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: ['140.1', '139.2', '139.6']
refined: true
hitl: false
risk: low
---

# the plans and entries of marshal's initiative pass the ticket trace

## Description

Every epic, entry and plan of marshal's initiative is changed until `tickets.py trace` reports a cover for each id that an archived v6 coverage map or a done Story's plan proves, and no plan misses an id its ticket covers. Each id with no such proof goes to the operator with a proposal (ruling (dj)); the Story writes no `Parked:` or `Dropped:` line.

## Requirements

- **STEWRD-CAP-200 — Cover restored:** WHEN an archived v6 coverage map or a done Story's plan proves an uncovered id's cover, the build session shall restore that cover.
- **STEWRD-CAP-200 — Evidence cited:** WHEN the build session restores a cover, the plan shall cite the evidence, naming its file and line.
- **STEWRD-CAP-200 — Rest to the operator:** IF no evidence proves an uncovered id's cover, THEN the build session shall list the id with a proposal, writing no `Parked:` or `Dropped:` line.
- **STEWRD-CAP-200 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for marshal's initiative as before the Story.
- **STEWRD-CAP-200 — Epic covers true:** WHEN an epic declares an id that no entry covers, the build session shall align the epic's `covers` with its v6 coverage evidence.
- **STEWRD-CAP-200 — Plans name ids:** WHEN a plan misses an id its ticket covers, the build session shall add that id to the plan's body.
- **STEWRD-CAP-200 — After declared:** WHEN an entry waits on a story of another epic, the build session shall declare that epic in its own epic's `after`.
- **STEWRD-CAP-200 — Order settled:** WHEN an epic waits on an epic later in build order, the build session shall reorder them and record the decision in the epic's Notes.
- **STEWRD-CAP-200 — Lines untouched:** WHILE the Story is built, the build session shall leave every requirement line of marshal's initiative ticket unchanged.
- **STEWRD-CAP-200 — Status unchanged:** WHEN the Story is done, `tickets.py status` shall count the tickets of every other epic by status as it did before the Story.
- **STEWRD-CAP-200 — Plans kept:** WHILE the Story is built, the build session shall leave each other plan's `status` and `baseline_revision` unchanged.
- **STEWRD-CAP-200 — Rewrite fails:** IF a fix cannot clear a gap without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes an entry's `covers` or an epic's `after`, the build session shall record the value before and after in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the trace's rules, doctor's source and its baseline unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave marshal's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-marshal-test` and `pyforge-marshal-live-test` shall exit 0 in the `pyforge-marshal` environment.

## Invariants & Boundaries

- Must not change: an id, a requirement line, an archive copy, a dated Dream entry, marshal's code, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Covers restored | `tickets.py trace initiative-pyforge-marshal` | each id a v6 map or a done plan proves is covered; each other uncovered id is in the proposals list | read the plan and the proposals file |
| Ids kept | the trace before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Plans name ids | `tickets.py trace`, key `plan_coverage` | no plan misses an id | read the trace output |
| Order | `tickets.py status initiative-pyforge-marshal` | no `undeclared_after`, no `order_conflict` | read the status output |
| Lines untouched | the initiative ticket's Requirements section | no diff | `git diff` against the Story's start |
| Status unchanged | `tickets.py status`, key `counts` | the same counts apart from Epic 140 | compare the two outputs |
| Checker untouched | `_bmad/method/scripts/tickets.py`, doctor's source and baseline | no diff | `git diff --stat` |
| Suites pass | marshal's two suites | exit 0 | `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` |

Verify: `pixi run -e pyforge-guild ticket-trace-check` reports no finding for `pyforge-marshal` beyond the ids listed for the operator, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md, the FR Coverage Map and each Story's FR/AD line
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)', on `docs/dreams/pyforge-steward.md`. A trace lane restores each cover that an archived v6 coverage map or a done Story proves; the ids left go to the operator in one batch, each with a proposal to cover or drop it.
- Counted 2026-12-19 at `e05a1a8692` (before this Story): doctor's `ticket-trace` source reports 623 gaps for marshal: 463 uncovered ids, 6 epic ids no entry covers, 126 undeclared waits, 12 order conflicts, 10 plan-missing ids and 6 plan-missing context paths (this Story's own plan).
- Assumption: this Story changes the `covers`, `after` and body of done plans and entries because the trace reads them, as Epic 140's HARD boundaries allow; it changes no `status` and no `baseline_revision`.
- Decision: 2026-12-19 — operator rulings (dz), (ea), (eb) and (ec), recorded on `docs/dreams/pyforge-steward.md` by the lead, rule the ids this Story left for the operator: (dz) the 63 group B ids are covered as proposed; (ea) `MARSHL-REQ-141` is covered by Epic 7, `MARSHL-CAP-93`, `-94` and `-95` go on one `Dropped:` Notes line of the initiative and the 22 shipped capabilities of group D on one `Parked:` line, each id named; (eb) the seven covers restored on a bare `CAP-n` stay; (ec) ruling (dr) extends to loops of done epics, so Story 6.5's wait on Story 2.1 stays a note. The `Parked:` and `Dropped:` lines and the ruled covers are written under those rulings, and the plan names each.

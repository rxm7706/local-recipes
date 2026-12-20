---
id: 2
type: story
title: "atlas's plans and entries pass the ticket trace"
parent: epic-atlas-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 58-2-atlas-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-atlas
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/tickets/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/*.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: [1]
refined: true
hitl: false
risk: low
---

# atlas's plans and entries pass the ticket trace

## Description

Every epic, entry and plan of atlas's initiative is rewritten until `tickets.py trace` reports nothing on it. A cover is restored only on evidence; an id without evidence goes to the operator as a proposal.

## Requirements

- **STEWRD-CAP-200 — Trace clean:** WHEN the Story is done, `tickets.py trace` shall report no dangling cover, no covers drift and no plan with a missing id for atlas's initiative.
- **STEWRD-CAP-200 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for atlas's initiative as before the Story.
- **STEWRD-CAP-200 — Cover on evidence:** WHEN the build session restores a cover, the plan shall cite the archived coverage map or the done Story's plan that proves it.
- **STEWRD-CAP-200 — No proof:** IF an uncovered id has no such evidence, THEN the build session shall list it in the proposals file with a proposal.
- **STEWRD-CAP-200 — Operator rules:** WHILE the Story is built, the build session shall not write a `Parked` or `Dropped` line.
- **STEWRD-CAP-200 — Through the agent:** WHEN the build session changes an epic's or an entry's declared cover, order or prerequisite, `bmad-agent-po` shall make the change.
- **STEWRD-CAP-200 — Lint stays clean:** WHEN the build session adds a line to a ticket, the specification linter shall report no finding on that line.
- **STEWRD-CAP-200 — Statuses kept:** WHILE the Story is built, the build session shall leave every other plan's `status` and every plan's `baseline_revision` unchanged.
- **STEWRD-CAP-200 — Same tickets:** WHEN the Story is done, `tickets.py status` shall count the same tickets by status as before the Story.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the trace's rules and doctor's `ticket-trace` source unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class and by file in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-atlas-test` and `pyforge-atlas-live-test` shall exit 0 in the `pyforge-atlas` environment.

## Invariants & Boundaries

- Must not change: an id, an archive copy, a dated Dream entry, atlas's code, a `Parked` or `Dropped` line, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Trace clean | `tickets.py trace` on atlas's initiative | no gap the Story may clear | the Story's plan lists each gap left, with its proposal |
| Ids kept | `tickets.py trace` before and after | the same declared ids | diff of the two outputs' declared ids is empty |
| Cover on evidence | each restored cover | the archived map or done plan it cites | read the plan |
| No proof | each id left uncovered | one row in the proposals file | read the proposals file |
| Statuses kept | every plan other than this Story's | no `status` or `baseline_revision` change | `git diff 9bab3a0565 -- '*-plan.md'` |
| Same tickets | `tickets.py status` before and after | the same counts by status | diff of the two outputs |
| Checker untouched | the trace's rules, doctor's source | no diff | `git diff --stat 9bab3a0565 -- _bmad/method/scripts src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py` |
| Suites pass | atlas's two suites | exit 0 | `pixi run -e pyforge-atlas pyforge-atlas-test` and `pixi run -e pyforge-atlas pyforge-atlas-live-test` |

Verify: `pixi run -e pyforge-guild ticket-trace-check` reports only the gaps the plan lists for the operator, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)'. A trace lane restores each cover that an archived v6 coverage map or a done Story proves; the ids left go to the operator in one batch per station, each with a proposal to cover or drop it.
- Counted 2026-12-18 at `7978755c61`: `tickets.py trace` reports 161 gaps for atlas: 95 uncovered, 3 epic-uncovered, 4 plan-missing-id (two of them new, from Story 54.2: ATLAS-CAP-8 and ATLAS-CAP-69), 48 undeclared-after and 11 order-conflict.
- Assumption: a gap in a done plan clears by adding the missing id to that plan's body only, without a change to its `status` or `baseline_revision`.

---
id: 2
type: story
title: "warden's plans and entries pass the ticket trace"
parent: epic-warden-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 39-2-warden-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-warden
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: [1]
refined: true
hitl: false
risk: low
---

# warden's plans and entries pass the ticket trace

## Description

Every epic, entry and plan of warden's initiative is rewritten until v7's coverage trace and doctor's `ticket-trace` source report nothing on it, except the ids the operator rules on. A cover is restored only where the archived v6 epics or a done Story's plan proves it; every other uncovered id goes to the operator with a proposal (operator ruling 2026-12-18 (dj)).

## Requirements

- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting gaps by class in the plan.
- **STEWRD-CAP-200 — Plans name ids:** WHEN the Story is done, each plan of warden's initiative shall name every id its ticket covers.
- **STEWRD-CAP-200 — Plans carry context:** WHEN the Story is done, each plan shall carry every context path its ticket declares.
- **STEWRD-CAP-200 — Covers by evidence:** WHEN the build session restores a cover, the plan shall cite the archived Story line or done plan that proves it.
- **STEWRD-CAP-200 — No proof, no cover:** IF no evidence proves a cover for an uncovered id, THEN the build session shall propose it to the operator in one batch.
- **STEWRD-CAP-200 — Operator rules drops:** WHILE the Story is built, the build session shall write no `Parked:` or `Dropped:` line.
- **STEWRD-CAP-200 — Epics covered:** WHEN the Story is done, one of an epic's entries shall cover each id that epic covers.
- **STEWRD-CAP-200 — Afters declared:** WHEN an entry waits on another epic's entry, the initiative's breakdown shall declare that epic in the waiting epic's `after`.
- **STEWRD-CAP-200 — Order follows waits:** WHEN the Story is done, the build order shall place each awaited epic before the epic waiting on it.
- **STEWRD-CAP-200 — Mutual wait:** IF two epics wait on each other, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — Ids kept:** WHEN the Story is done, `tickets.py trace` shall declare the same ids for warden's initiative as before the Story.
- **STEWRD-CAP-200 — Statuses kept:** WHILE the Story is built, the build session shall leave every other plan's `status` unchanged.
- **STEWRD-CAP-200 — Baselines kept:** WHILE the Story is built, the build session shall leave every plan's `baseline_revision` unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Lint stays zero:** WHEN the Story is done, the specification linter shall report no finding on the files doctor's `spec-lint` source reads for warden.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-warden-test` and `pyforge-warden-live-test` shall exit 0 in the `pyforge-warden` environment.

## Invariants & Boundaries

- Must not change: a requirement id, a requirement line, another plan's `status`, any plan's `baseline_revision`, an archive copy, a dated Dream entry, warden's code, or the rules of the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Trace | `tickets.py trace initiative-pyforge-warden` | no plan missing an id or a context path; no dangling cover or covers drift; uncovered ids only those proposed | read its JSON |
| Doctor | `pixi run -e pyforge-guild ticket-trace-check` | warden's classes at 0, but the proposed ids | read its output |
| Ids kept | the declared ids before and after | the same 79 | diff the two lists |
| Evidence | each restored cover | an archived Story line or done plan cited in the plan | read the plan |
| Proposals | each id without proof | one row: id, text, proposal, reason | read the proposals file |
| Statuses kept | `tickets.py status` before and after | the same counts by status, this Epic's two Stories aside | compare the counts |
| Suites pass | warden's two suites | exit 0 | `pixi run -e pyforge-warden pyforge-warden-test` and `pyforge-warden-live-test` |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md, the `**FR/AD:**` line of each Story

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (dj), 'Restore, then I rule drops (Recommended)': a cover is restored only on evidence, and every other uncovered id goes to the operator in one batch with a proposal.
- Decision: 2026-12-18 — operator ruling (dq), 'Accept, CAP-10 to Epic 5 (Recommended)': the 12 ids the build proposed are covered as proposed, `WARDEN-CAP-10` by Epic 5.
- Decision: 2026-12-18 — operator ruling (dr), 'Later wait becomes a note (Recommended)': Story 26.2's wait on 25.4 (`archive-v6/epics.md:1485`) leaves its machine-read `after` and Epic 26's declaration, and stays a note on the entry.
- Assumption: an archived Story's `**FR/AD:**` line that names an absorbed Spec's capability names the warden capability that `docs/foundry/capability-id-map.yaml` lists it under (`cited_as`).

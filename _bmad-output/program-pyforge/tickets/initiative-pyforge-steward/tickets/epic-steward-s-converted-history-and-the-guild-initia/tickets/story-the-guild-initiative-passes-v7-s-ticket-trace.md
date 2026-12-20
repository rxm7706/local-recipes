---
id: 4
type: story
title: "the guild initiative passes v7's ticket trace"
parent: epic-steward-s-converted-history-and-the-guild-initia
covers: [STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
spec: spec-pyforge-steward
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/tickets.toml", "src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/epic-the-charter-s-constants-have-one-home/epic-the-charter-s-constants-have-one-home.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/epic-the-coverage-gate-rule-is-enforced/epic-the-coverage-gate-rule-is-enforced.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/epic-the-feature-flag-rule-is-enforced/epic-the-feature-flag-rule-is-enforced.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/epic-the-one-chain-rule-is-enforced/epic-the-one-chain-rule-is-enforced.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
after: [3]
refined: true
hitl: false
risk: low
---

# the guild initiative passes v7's ticket trace

## Description

Each of the 30 capabilities of `initiative-pyforge-guild` is shown covered, by a ticket whose text names the work that enforces it, until `tickets.py trace` reports nothing on the initiative. The initiative has no epic, and v7 writes no cover across initiatives, so the Story first waits for the operator's answer to what covers a guild capability.

## Requirements

- **STEWRD-CAP-195 — Answer first:** IF the operator has not answered what covers a guild capability, THEN the build session shall stop and record the question in the plan.
- **STEWRD-CAP-200 — No cover to pass:** WHILE the Story is built, the build session shall write no cover that the evidence does not support.
- **STEWRD-CAP-200 — Unenforced capability:** IF a governance capability has no enforcing mechanism yet, THEN the build session shall list it for the operator and leave it uncovered.
- **STEWRD-CAP-200 — Trace clean:** WHEN the Story is done, `tickets.py trace` shall report no uncovered id, dangling cover or covers drift on the guild initiative, and exit 0.
- **STEWRD-CAP-194 — Named work:** WHEN the Story is done, each of the 30 ids shall be covered by a ticket whose text names the work that enforces it.
- **STEWRD-CAP-194 — Test:** WHEN a cover's ticket names no enforcing work, a steward test shall fail.
- **STEWRD-CAP-195 — Status exits zero:** WHEN the Story is done, `tickets.py status` on the program shall exit 0.
- **STEWRD-CAP-200 — Stations untouched:** WHILE the Story is built, the build session shall leave each station ticket's status and cover unchanged.
- **STEWRD-CAP-200 — Doctor source:** WHEN the Story is done, doctor's `ticket-trace` source shall report no finding for the guild initiative.
- **STEWRD-CAP-200 — Ids kept:** WHILE the Story is built, the build session shall keep the 30 declared ids and mint, split or renumber no id.
- **STEWRD-CAP-200 — Rules unchanged:** WHILE the Story is built, the build session shall leave the rules of the four Specs unchanged.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting counts of `tickets.py trace`, by class, in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-steward-test` and `pyforge-steward-live-test` shall exit 0 in the `pyforge-steward` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every cover, THEN `bmad-agent-po` shall split the remaining covers into batches, each a ticket of Epic 166.

## Invariants & Boundaries

- Must not change: a requirement line's id, a station ticket's status or cover, an archive copy, a dated Dream entry, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Answer first | the Dream's rulings and the operator's chat | an answer to what covers a guild capability, or the question recorded as open | read the plan |
| Trace clean | `tickets.py trace` on the guild initiative | no uncovered id, no dangling cover, no covers drift; exit 0 | run it |
| Named work | each guild id's cover | the covering ticket's text names the station Story, module or check that enforces the rule | read the plan's table |
| Test | a cover whose ticket names no enforcing work | the steward test fails | `pixi run -e pyforge-steward pytest <the test>` |
| Stations untouched | the station tickets | the same status and cover as before | `git diff` over the stations' ticket folders |
| Doctor source | doctor's `ticket-trace` source for the guild | no finding | `pixi run -e pyforge-guild ticket-trace-check` |
| Suites pass | steward's two suites | exit 0 | `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` |

Verify: `tickets.py trace` on the guild initiative exits 0 with no finding, and `pixi run -e pyforge-steward pyforge-steward-test` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- needs: doctor:83.11
- Decision: 2026-12-19 — operator rulings (dx), 'Guild epics per Spec (Recommended)', and (dy), 'Dropped (Recommended)', recorded on `docs/dreams/pyforge-steward.md`: the guild gets one epic for each Spec, each entry naming the station Story that built the mechanism, with a plan that cites that Story's plan as evidence; 22 ids are covered, `GLDCHR-CAP-1`, `-2`, `-4`, `-5`, `-6`, `-7` and `-8` are named on one `Parked:` Notes line of the initiative, and `CHNSTN-CAP-4` on one `Dropped:` line.
- Decision: 2026-12-19 — minting epics and entries is allowed here; STEWRD-CAP-200 forbids minting requirement ids only, and no requirement line changed, so no decision entry went on the memlog (a `Surface reconcile` event did).

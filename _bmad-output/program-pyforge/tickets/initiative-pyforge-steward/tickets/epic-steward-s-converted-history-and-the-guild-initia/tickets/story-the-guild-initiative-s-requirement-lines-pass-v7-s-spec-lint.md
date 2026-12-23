---
id: 3
type: story
title: "the guild initiative's requirement lines pass v7's spec lint"
parent: epic-steward-s-converted-history-and-the-guild-initia
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
spec: spec-pyforge-steward
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - docs/dreams/pyforge-charter.md
  - docs/dreams/coverage-gate-independence.md
  - docs/dreams/feature-flag-governance.md
  - docs/dreams/one-chain-per-station.md
  - docs/dreams/pyforge-steward.md
after: ['165.9']
refined: true
hitl: false
risk: low
---

# the guild initiative's requirement lines pass v7's spec lint

## Description

Each of the 30 capability lines of `initiative-pyforge-guild` is rewritten until v7's specification linter reports nothing on the files doctor's `spec-lint` source reads for the guild. The initiative has no station, package or environment, so steward carries the Story and runs its suites.

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for the guild.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same 30 ids for the guild initiative as before the Story.
- **STEWRD-CAP-200 — Id map:** WHILE the Story is built, the build session shall leave each row of the capability id map unchanged.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in the guild's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Owner named:** WHEN `bmad-agent-po` records a decision for a line, the decision shall name the guild Dream that owns the rule.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability that the old line stated.
- **STEWRD-CAP-200 — Nothing dropped:** WHEN a sentence leaves a requirement line, the build session shall keep that sentence verbatim in the guild's capabilities companion.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Where it stands:** WHEN a sentence leaves a requirement line, the plan shall name the companion section where the sentence now stands.
- **STEWRD-CAP-200 — Rule unchanged:** IF a rewrite cannot clear a finding without changing what the rule requires, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Doctor sources steady:** WHEN the Story is done, each doctor source that enforces a governance rule shall report what it reported before the Story.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-steward-test` and `pyforge-steward-live-test` shall exit 0 in the `pyforge-steward` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 166.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, the rule a line states, the linter or the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for the guild | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `guild` warn |
| Ids kept and traced | `tickets.py trace` on the guild initiative before and after | the same 30 declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on the guild's memlog, naming the line's id and its owner Dream, written before the line | read the memlog and `git log -p` on the ticket |
| Nothing dropped | each former line text | the text stands byte for byte under its `## <id>` heading in the companion | a script compares the two, run in the plan |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Doctor sources steady | doctor's capability, ledger and chain sources for the guild | the same verdicts as at the start | the plan sets the two outputs side by side |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | steward's two suites | exit 0 | `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for the guild, and `pixi run -e pyforge-steward pyforge-steward-test` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dl) and (dm). A capability line becomes one intent clause; its former text, intent and `Success:` clause, moves byte for byte into `capabilities-pyforge-guild/capabilities-pyforge-guild.md` under `## <id>`, and each decision names that section.
- Counted 2026-12-19 at `1a4bfcfc60`: doctor's source reports 60 findings for the guild in 1 file, `ears-missing-pattern` 30 and `ste-sentence-length` 30, one of each on each of the 30 capability lines (lines 40 to 69 of the initiative ticket).
- The four owner Dreams are those of the ticket's `owner-dream` mapping: `GLDCHR` is `docs/dreams/pyforge-charter.md`, `GATCOV` is `docs/dreams/coverage-gate-independence.md`, `FTFLAG` is `docs/dreams/feature-flag-governance.md`, `CHNSTN` is `docs/dreams/one-chain-per-station.md`.
- The guild holds no brief, PRD or spine, and `chain-currency-sweep-check` names the eight stations only, so no chain-currency reconcile applies to this Story.

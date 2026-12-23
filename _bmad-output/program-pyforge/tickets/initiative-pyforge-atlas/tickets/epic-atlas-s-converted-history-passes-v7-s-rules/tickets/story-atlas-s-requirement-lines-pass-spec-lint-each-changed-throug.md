---
id: 1
type: story
title: "atlas's requirement lines pass spec lint, each changed through bmad-agent-po"
parent: epic-atlas-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 58-1-atlas-s-requirement-lines-pass-spec-lint-each-changed-through-bmad-agent-po
spec: spec-pyforge-atlas
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/capabilities-pyforge-atlas/capabilities-pyforge-atlas.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-basilisk-the-ot-identity-sources-and-the/epic-basilisk-the-ot-identity-sources-and-the.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-every-atlas-requirement-derives-from-a-capabilit/epic-every-atlas-requirement-derives-from-a-capabilit.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-every-pre-rule-atlas-runtime-capability-sits-beh/epic-every-pre-rule-atlas-runtime-capability-sits-beh.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/prd-pyforge-atlas-2026-07-17.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/architecture-pyforge-atlas-2026-07-17.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# atlas's requirement lines pass spec lint, each changed through bmad-agent-po

## Description

Every requirement line of atlas's initiative is rewritten until v7's specification linter reports nothing on the files doctor's `spec-lint` source reads for atlas. The pilot Story of warden set its batch size; the operator's rulings (dl) and (dm) of 2026-12-18 set how a requirement line longer than one clause and a capability line are rewritten.

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for atlas.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for atlas's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in atlas's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — PRD keeps the detail:** WHEN the build session rewrites a requirement line derived from the PRD, the PRD's `FR-n` text shall stay unchanged.
- **STEWRD-CAP-200 — Companion:** WHEN the build session rewrites a capability line, the build session shall move its former text, byte for byte, into the initiative's capabilities companion.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session moves a capability's text, that line's memlog decision shall name the companion's section.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave atlas's product code, report schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date atlas's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-atlas-test` and `pyforge-atlas-live-test` shall exit 0 in the `pyforge-atlas` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 58.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report atlas's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, atlas's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for atlas | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-atlas` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-atlas` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on atlas's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | atlas's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check` exits 0 |
| PRD keeps the detail | `FR-n` text of the PRD before and after | the same text | `git diff 9bab3a0565 -- <the PRD>` shows only the currency reconciliation section and the `updated:` stamp |
| Companion | each capability's former text | one `## ATLAS-CAP-n` section holding that text byte for byte, and the memlog decision names it | a script compares each former line with its section; read the memlog |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff 7978755c61 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names atlas's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | atlas's two suites | exit 0 | `pixi run -e pyforge-atlas pyforge-atlas-test` and `pixi run -e pyforge-atlas pyforge-atlas-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-atlas`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dg), 'One PR, subagent lanes (Recommended)', (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)'. The lead reads them as: this Story is built in atlas's lane of the one pull request, a requirement line derived from the PRD becomes one EARS clause with the detail kept at the PRD's `FR-n`, and a capability line becomes one intent clause with its former text in the capabilities companion.
- Counted 2026-12-18 at `7978755c61`: doctor's source reports 237 findings for atlas in 5 files: 228 on the initiative ticket (`ears-missing-pattern` 151, `ste-sentence-length` 73, `ste-vague-qualifier` 4), eight on three open Epics' requirement lines and 1 on the Requirements line of Epic 58's own ticket. The initiative ticket holds 78 requirement lines that repeat the PRD's `FR-n` headings and 73 capability lines of 28 to 688 words.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.

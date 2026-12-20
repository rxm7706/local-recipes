---
id: 4
type: story
title: "scribe recall reads each initiative's capabilities companion"
parent: epic-scribe-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
spec: spec-pyforge-scribe
difficulty: 'low'
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py", "src/shared/packages/pyforge-scribe/tests/unit/test_compile.py", "src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py
  - src/shared/packages/pyforge-scribe/tests/unit/test_compile.py
  - src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# scribe recall reads each initiative's capabilities companion

## Description

The compile reads the brief, the PRD and the architecture of each initiative as pointers, and no `capabilities-<slug>` folder. Since operator ruling (dm) of 2026-12-18 each capability line's former text, its intent and its `Success:` clause, lives only in the initiative's capabilities companion, so `scribe recall` finds no capability's `Success:` text. This Story makes the compile read the companion as the Spec's own text, one `kind=doc` node for each `## <id>` section.

## Requirements

- **STEWRD-CAP-200 — Section nodes:** WHEN an initiative ticket's `status` is not `done` or `dropped`, the compile shall write one `kind=doc` node for each `## <id>` section of its capabilities companion.
- **STEWRD-CAP-200 — Success text:** WHEN a section holds a `Success:` clause, the section's node shall carry that clause in its `text`.
- **STEWRD-CAP-200 — Whole section:** WHEN a section starts past the first 20,000 characters of the companion, its node shall still hold that section's text.
- **STEWRD-CAP-200 — Cited by file:** WHEN the compile writes a section's node, the node shall cite the companion's repo-relative path.
- **STEWRD-CAP-200 — No companion:** IF an initiative has no capabilities companion, THEN the compile shall write the same nodes it wrote before the Story.
- **STEWRD-CAP-200 — Closed initiative:** IF an initiative ticket's `status` is `done` or `dropped`, THEN the compile shall write no node for its capabilities companion.
- **STEWRD-CAP-200 — Pointers kept:** WHILE the compile reads a brief, a PRD or an architecture, the compile shall write a pointer node without the body.
- **STEWRD-CAP-200 — Real tree:** WHEN the Story is done, `scribe recall` shall return a section of a station's companion for a phrase that only that companion holds.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-scribe-test` and `pyforge-scribe-live-test` shall exit 0 in the `pyforge-scribe` environment.

## Invariants & Boundaries

- Must not change: the initiative ticket's own node, the pointer nodes of `SCRIBE-CAP-20`, any node id the compile wrote before the Story, scribe's exit codes and its public contract.
- Must not change: a requirement line, a companion's text, an archive copy or a dated Dream entry; a capability line's wording is the operator's through `bmad-agent-po` (see Notes).

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Section nodes | a fixture initiative with a companion of three sections | one `doc` node for each section, each titled with its id | the new compile test, red before the change |
| Success text | a section with a `Success:` clause | the node's `text` holds the clause | the same test |
| Whole section | a section that starts after the file's first 20,000 characters | the node's `text` holds its marker | the same test |
| Cited by file | each section's node | the citation is the companion's path | the same test |
| No companion | the fixture's marshal initiative, which has none | no node cites a `capabilities-` path | the same test |
| Closed initiative | a `done` initiative holding a companion | no node cites it | the closed-initiative test |
| Pointers kept | the fixture's PRD | still a pointer without its body | the existing pointer tests, unchanged |
| Real tree | `scribe recall` for a phrase of a companion | a section of that companion is cited | `pixi run -e pyforge-guild scribe recall "<phrase>" --mode planning` after a compile |
| Suites pass | scribe's two suites | exit 0 | `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` |

Verify: a compile over the fixture tree writes a node for each section of the fixture's capabilities companion, and `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements (`SCRIBE-CAP-13`, `SCRIBE-CAP-20`)
- companion — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, sections `## SCRIBE-CAP-13` and `## SCRIBE-CAP-20`
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals", ruling (dm)

## Notes

- ruling (dm): the companion keeps a capability's former text
- Decision: 2026-12-19 — the companion is read like the initiative ticket, as the Spec's own text (`SCRIBE-CAP-13`: one `kind=doc` node, body kept), and not as a pointer (`SCRIBE-CAP-20`: a pointer never carries a body). One node for each `## <id>` section, because the 20,000-character bound of a doc node would cut the file (79,457 characters for scribe) after its first sections.
- Open question: `SCRIBE-CAP-13`'s line names the initiative ticket and not its companion. Whether the line gains the companion goes through `bmad-agent-po`, its decision first on the memlog; this Story changes no requirement line. Owner: the lead, for the operator.

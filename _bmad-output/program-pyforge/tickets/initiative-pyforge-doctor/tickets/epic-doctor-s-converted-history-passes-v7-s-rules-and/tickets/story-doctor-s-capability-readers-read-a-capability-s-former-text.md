---
id: 6
type: story
title: "doctor's capability readers read a capability's former text from its initiative's capabilities companion"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/tickets.toml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_readers_v7.py
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: medium
---

# doctor's capability readers read a capability's former text from its initiative's capabilities companion

## Description

A capability line of an initiative ticket becomes one intent clause, and its former `<intent>. Success: <success>` text moves into the initiative's capabilities companion (operator ruling 2026-12-18 (dm)). This Story teaches doctor's capability readers, `capability_ledger` and `one_chain` for intent and success and `capability_effect` for the capability's `verified:` records, to read them from that companion, so no rule leaves the live tree.

## Requirements

- **STEWRD-CAP-200 — Companion read:** WHEN a capabilities companion holds a section for a capability, `capability_ledger` shall read that capability's intent and success from it.
- **STEWRD-CAP-200 — Companion read, chain:** WHEN a capabilities companion holds a section for a capability, `one_chain` shall read that capability's intent and success from it.
- **STEWRD-CAP-200 — Line read:** WHEN an initiative has no companion, each reader shall read a capability's intent and success from the capability line.
- **STEWRD-CAP-200 — Section missing:** WHEN a companion holds no section for a capability, each reader shall read that capability's intent and success from its line.
- **STEWRD-CAP-200 — Records from the companion:** WHEN a companion section follows its paragraph with `verified:` lines, `capability_effect` shall read the capability's last `verified:` line from them.
- **STEWRD-CAP-200 — Records from the line:** WHEN an initiative has no companion section for a capability, `capability_effect` shall read the capability's `verified:` line from the line's indented sub-lines.
- **STEWRD-CAP-200 — Section is the record:** WHEN a companion section exists for a capability, `capability_effect` shall read no `verified:` line from the capability's own line.
- **STEWRD-CAP-200 — Split at Success:** WHEN a section holds `<intent>. Success: <success>`, each reader shall take the text before `Success:` as intent and the text after it as success.
- **STEWRD-CAP-200 — Through the adapter:** WHEN a reader needs a companion's text, the store adapter shall find, parse and return it.
- **STEWRD-CAP-200 — Unreadable companion:** IF a companion cannot be read, THEN the store adapter shall raise `StoreUnavailable` naming its path.
- **STEWRD-CAP-200 — Unreadable, read:** IF a companion cannot be read, THEN `capability_effect` shall give no row for that initiative's capabilities.
- **STEWRD-CAP-200 — First section wins:** WHEN a companion holds two sections for one id, the store adapter shall return the first.
- **STEWRD-CAP-200 — Today unchanged:** WHILE no initiative has a companion, `capability-ledger` and `fr-without-cap` shall report the same findings as before the Story.
- **STEWRD-CAP-200 — Red first:** WHEN the build adds a test for a reader, the build session shall run that test red before the change.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-doctor-test` and `pyforge-doctor-live-test` shall exit 0 in the `pyforge-doctor` environment.

## Invariants & Boundaries

- Must not change: an initiative ticket, a companion, a ledger row, a capability id, or any other doctor source.
- A companion's path is `<initiative folder>/capabilities-<slug>/capabilities-<slug>.md`, where `<slug>` is the folder's name without `initiative-`.
- A section is a `## <PREFIX>-CAP-n` heading, the paragraph under it, and, after one blank line, the capability's `verified:` list items.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Companion read | a one-clause capability line and a companion section holding `<intent>. Success: <success>` | `capability_ledger` and `one_chain` each read that intent and success | `pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py` exits 0, each test shown red first |
| Line read | an initiative with no companion | the readers return what they returned before | the same test file, and the findings of the real tree before and after |
| Section missing | a companion with no section for the capability | the line's text is read | the same test file |
| Records | a section with `verified:` list items after its paragraph | `capability_effect` reads the last one; a capability with no section reads its sub-lines | the same test file |
| Adapter | the companion's path and its sections | the adapter returns each id's text and the lines after it; an unreadable file raises `StoreUnavailable` | the same test file |
| Today unchanged | the real tree, which has no companion | `capability-ledger`, `capability-effect` and `fr-without-cap` report what they reported before | `--json` output compared before and after, and the two pixi tasks exit 0 |
| Suites pass | doctor's two suites | exit 0 | `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` and `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` |

Verify: `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` exits 0, and `pixi run --frozen -e pyforge-guild capability-ledger-check`, `capability-effect-check` and `fr-without-cap-check` print the lines they printed before.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md, section Requirements
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements (STEWRD-CAP-200)
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator releases the 21 Stories held until the merge, and rules on the move's follow-ups"

## Notes

- ruling (dm): the companion keeps a capability's former text verbatim
- Assumption: a companion section's text is its first paragraph; later paragraphs under the heading are notes and are not read.
- Assumption: no initiative has a companion today, so no reader's output on the real tree changes; the rewrite lanes add the companions.
- Decision: 2026-12-18 — the lead's word after the review: a capability's `verified:` records move into its companion section with its former text (after one blank line, as list items), and `capability_effect` reads them there.

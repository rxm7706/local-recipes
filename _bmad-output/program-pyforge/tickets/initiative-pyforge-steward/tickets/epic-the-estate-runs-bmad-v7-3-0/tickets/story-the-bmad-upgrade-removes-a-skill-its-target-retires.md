---
id: 1
type: story
title: "the BMAD upgrade removes a skill its target retires"
parent: epic-the-estate-runs-bmad-v7-3-0
covers: [STEWRD-CAP-209, STEWRD-REQ-76]
after: []
refined: true
hitl: false
risk: medium
---

# the BMAD upgrade removes a skill its target retires

## Description

WHEN a target release retires a skill, the upgrade's apply removes the skill's folder, its harness links and its lock row, and then runs its lock check.

## Requirements

- **STEWRD-CAP-209 — folder:** WHEN the target retires a skill, the apply shall delete the skill's folder under `.agents/skills/`.
- **STEWRD-CAP-209 — links:** WHEN the target retires a skill, the apply shall delete the skill's link in each harness folder.
- **STEWRD-CAP-209 — lock:** WHEN the target retires a skill, the apply shall delete the skill's row in `skills-lock.json`.
- **STEWRD-CAP-209 — report:** The apply's report shall name each skill it removed.
- **STEWRD-CAP-209 — kept:** IF the target keeps a skill, THEN the apply shall leave the skill unchanged.

## Invariants & Boundaries

- Must not change: the pre-flight's report, the `--restore` and `--update` forms, or a skill on the estate's own list.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| retired | a target whose `retired.toml` removes a planted skill | no folder, no link, no lock row; the report names it | unit test, red with the removal reverted |
| kept | a skill the target keeps | its folder, links and lock row are unchanged | unit test |
| lock check | the apply after the remove step | `lock-check` is `ok` | unit test on the apply's steps |

Verify: a test plants a retired skill and fails with the removal reverted; after the remove step the folder, the links and the lock row are gone and a kept skill is untouched; both steward suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/epic-the-estate-runs-bmad-v7-3-0.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-22

---
id: 1
type: story
title: "a story cover sits in its epic and a mint runs the linter"
parent: epic-a-story-cover-sits-in-its-epic-and-a-mint-runs-the-linter
covers: [DOCTOR-CAP-119, DOCTOR-CAP-120]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # two detectors; neither has an entry point a switch could gate
surface: ["scripts/story_covers_check.py", "scripts/mint_lint_check.py", "tests/scripts/test_story_covers_check.py", "tests/scripts/test_mint_lint_check.py", "_bmad/custom/bmad-agent-po.toml"]
---

# a story cover sits in its epic and a mint runs the linter

## Description

A cover check names each Story cover that the Story's own initiative declares and that Story's epic does not cover. A mint check fails a tree whose Product Owner facts do not require the specification linter on the initiative ticket before a requirement line is written.

## Requirements

- **DOCTOR-CAP-119 — gap:** IF a Story covers a declared id its epic lacks, THEN the cover check shall name the Story and the id.
- **DOCTOR-CAP-119 — other initiative:** The cover check shall not judge a cover of an id the Story's own initiative does not declare.
- **DOCTOR-CAP-119 — blind:** IF the cover check cannot read the planning store, THEN it shall exit 2.
- **DOCTOR-CAP-120 — facts:** IF the Product Owner facts omit the specification linter before a requirement line, THEN the mint check shall exit 1.
- **DOCTOR-CAP-120 — blind:** IF the mint check cannot read the Product Owner facts, THEN it shall exit 2.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`. Doctor's `ticket-trace` source keeps relaying that script.
- Not in this Story: a ruff ban on `subprocess`, and a new rule for a stale cheat sheet.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| planted cover | a fixture Story covers an id its initiative declares and its epic does not | exit 1 naming the Story and the id | unit test |
| other initiative | a fixture Story covers an id its initiative does not declare | exit 0 | unit test |
| missing facts | Product Owner facts without the linter sentence | exit 1 | unit test |
| blind | a tree the check cannot read | exit 2 | unit test |
| live | this branch's tree | both checks exit 0 | run |

Verify: a planted Story cover outside its epic fails story-covers-check; Product Owner facts without the linter run fail mint-lint-check; both exit 2 when they cannot judge; this tree exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-story-cover-sits-in-its-epic-and-a-mint-runs-the-linter/epic-a-story-cover-sits-in-its-epic-and-a-mint-runs-the-linter.md

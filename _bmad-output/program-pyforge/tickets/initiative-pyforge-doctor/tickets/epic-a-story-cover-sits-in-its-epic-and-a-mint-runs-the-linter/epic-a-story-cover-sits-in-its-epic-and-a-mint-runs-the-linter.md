---
type: epic
title: "A Story cover sits in its epic, and a mint runs the linter (DOCTOR-CAP-119, DOCTOR-CAP-120)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-119, DOCTOR-CAP-120]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
status: in-progress
risk: medium
refined: true
surface: ["scripts/story_covers_check.py", "scripts/mint_lint_check.py", "tests/scripts/test_story_covers_check.py", "tests/scripts/test_mint_lint_check.py", "_bmad/custom/bmad-agent-po.toml"]
---

# A Story cover sits in its epic, and a mint runs the linter (DOCTOR-CAP-119, DOCTOR-CAP-120)

## Description

Minted 2026-12-28 from the station Dream's entry of that date, "A Story's covers sit inside its epic's covers, and a mint runs the specification linter first". The Epic 33 retrospective found a Story cover its epic did not hold, and a requirement line the specification linter named only after it was written.

## Outcome

A pull request fails when a Story covers an id its own initiative declares and its epic does not, and when the Product Owner's facts omit the linter run that comes before a requirement line.

## Requirements

- DOCTOR-CAP-119: Doctor shall name each Story cover that its own initiative declares and its epic does not cover.
- DOCTOR-CAP-120: WHEN a requirement line is about to be written, the Product Owner shall run Doctor's specification linter on the initiative ticket first.

## Done when

- Story 92.1 is done, and DOCTOR-CAP-119 and DOCTOR-CAP-120 hold.

## Boundaries

- Non-goal: editing `_bmad/method/scripts/tickets.py`.
- Non-goal: judging a Story cover of an id another initiative declares.
- Non-goal: a ruff ban on `subprocess`, and a new rule for a stale cheat sheet.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-28

---
title: "a story cover sits in its epic and a mint runs the linter"
ticket: 1
status: built
---

# 92.1 result

DOCTOR-CAP-119 and DOCTOR-CAP-120. Built 2026-12-28. Review stays in another session, so this status is `built`.

## Proof

- Cover check judges a Story cover only when its own initiative declares the id and the epic's covers lack it: `scripts/story_covers_check.py:132`. The store is found through `pyforge.core.planning_store`: `scripts/story_covers_check.py:101`.
- A planted cover the epic lacks exits 1 and names the Story and the id: `tests/scripts/test_story_covers_check.py:65`. A cover of another initiative is not judged: `tests/scripts/test_story_covers_check.py:77`. A tree with no store exits 2: `tests/scripts/test_story_covers_check.py:87`.
- Mint check exits 1 when no Product Owner fact holds the linter sentence: `scripts/mint_lint_check.py:68`. Missing facts exit 2: `scripts/mint_lint_check.py:64`. The required fact is `_bmad/custom/bmad-agent-po.toml:15`.
- Facts without the linter run exit 1: `tests/scripts/test_mint_lint_check.py:37`. Missing facts exit 2: `tests/scripts/test_mint_lint_check.py:48`.
- Live tree: `story-covers-check` exit 0, `mint-lint-check` exit 0. `_bmad/method/scripts/tickets.py` is unchanged.
- `tests/scripts/test_story_covers_check.py`, `tests/scripts/test_mint_lint_check.py`, `tests/scripts/test_planning_store_has_one_resolver.py` and `tests/scripts/test_docs_detectors.py`: 24 passed, 1 skipped, exit 0.
- `flag-gate-check`, `ticket-trace-check`, `spec-lint-check`, `chain-completeness-check`, `story-status-check`, `spec-surface-check` and `lint-types` each exit 0.

## Review

Not started. A later session reviews this Story.

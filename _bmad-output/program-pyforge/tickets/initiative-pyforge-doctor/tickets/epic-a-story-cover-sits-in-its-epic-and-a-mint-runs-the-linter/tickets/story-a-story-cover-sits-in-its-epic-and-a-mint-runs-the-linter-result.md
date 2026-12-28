---
title: "a story cover sits in its epic and a mint runs the linter"
ticket: 1
status: done
---

# 92.1 result

DOCTOR-CAP-119 and DOCTOR-CAP-120. Built 2026-12-28. Independent review failed the live REQ form; the cover check now declares that form. The operator accepted that one review and declined a second. Status is `done`.

## Proof

- Cover check judges a Story cover only when its own initiative declares the id and the epic's covers lack it: `scripts/story_covers_check.py:132`. The store is found through `pyforge.core.planning_store`: `scripts/story_covers_check.py:101`. A declared id is either `- PREFIX-CAP-n:` or the live REQ form `- PREFIX-REQ-n (FR-n):`: `scripts/story_covers_check.py:39`.
- A planted CAP cover the epic lacks exits 1 and names the Story and the id: `tests/scripts/test_story_covers_check.py:65`. A planted REQ cover in the live form the epic lacks exits 1 and names the Story and the id: `tests/scripts/test_story_covers_check.py:77`. A cover of another initiative is not judged: `tests/scripts/test_story_covers_check.py:98`. A tree with no store exits 2: `tests/scripts/test_story_covers_check.py:108`.
- Mint check exits 1 when no Product Owner fact holds the linter sentence: `scripts/mint_lint_check.py:71`. Missing facts exit 2: `scripts/mint_lint_check.py:67`. The required fact is `_bmad/custom/bmad-agent-po.toml:15`.
- Facts without the linter run exit 1: `tests/scripts/test_mint_lint_check.py:37`. Missing facts exit 2: `tests/scripts/test_mint_lint_check.py:48`.
- Live tree: `story-covers-check` exit 0, `mint-lint-check` exit 0. `_bmad/method/scripts/tickets.py` is unchanged.
- `tests/scripts/test_story_covers_check.py` and `tests/scripts/test_mint_lint_check.py`: 10 passed, exit 0. `tests/scripts/test_planning_store_has_one_resolver.py` and `tests/scripts/test_docs_detectors.py`: 22 passed, exit 0.
- `flag-gate-check`, `ticket-trace-check`, `spec-lint-check`, `chain-completeness-check`, `story-status-check`, `spec-surface-check` and `lint-types` each exit 0.

## Review

Independent review of HEAD `fd8a85b62`, 2026-12-28: DOCTOR-CAP-119 gap clause FAIL; the other four clauses PASS. `DECLARED` required a colon right after the number, so a live requirement line of the form `- PREFIX-REQ-n (FR-n):` was never declared. A planted REQ gap then exited 0. The operator accepted that review and declined a second review.

The fix accepts an optional parenthetical before the colon. The new test plants that live form and fails when the epic lacks that cover. After the fix, `tests/scripts/test_story_covers_check.py` exits 0 and live `story-covers-check` exits 0.

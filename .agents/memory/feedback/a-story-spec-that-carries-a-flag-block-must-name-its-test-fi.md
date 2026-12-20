---
name: "a-story-spec-that-carries-a-flag-block-must-name-its-test-fi"
description: "Name a flagged story's Verification test files from the repo root; run flag_gate_check --spec once it reaches built"
metadata:
  type: feedback
---

A story spec that carries a `flag:` block must name its test files in `## Verification` by their repo-root path (src/shared/packages/<pkg>/tests/...). The flag gate judges a story only once it reads `built` or `done` (`scripts/flag_gate_check.py`, `LANDED_STORY_STATUSES`), so a wrong path passes every check before then. The story is its plan, or its story file while it has no plan.

**Why:** `scripts/flag_gate_check.py` resolves each named test file against the repository root (`_read_test`) and reds `flag-test-file-missing` (or `flag-test-not-two-state` when no named test runs the key in both states), but only for a `built` or `done` story (`_landed`; doctor Story 83.6 added `built`). A package-relative path (one that starts at the package's own tests folder) passes every check while the story is `in-progress`, including dispatch's pre-launch flag consult, then reds `detectors-ci` once the story is judged. Atlas Story 37.5 on 2026-10-23 lost a ~25-minute full preflight to it.

**How to apply:** write Verification paths from the repo root and include the test that builds both flag states. After the build reaches `built`, run `python scripts/flag_gate_check.py --spec <plan-or-story-path>` (exit 0 is pass or warn, 1 red, 2 could not judge) before the full preflight. A plan's status moves only through `_bmad/method/scripts/tickets.py`, never by hand.

Enforcement: detector — flag_gate_check

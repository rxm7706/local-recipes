---
title: "classify a ticket-tree Story result file as a run result"
ticket: 1
status: built
interactive: false
review: medium
baseline_revision: "446b59909f174d17fe6052c6aea2297a22d8bcaa"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-121 — result file | `factory.py` `_has_result_sibling` + sibling guard in `classify()` (Story 93.1 fix: `story-canary-result.md` with sibling → `tracked:run-result`; `story-read-a-result.md` without sibling → `tracked:ticket`) | `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py::test_ticket_tree_story_result_needs_sibling_to_classify_as_run_result` | both assertions green |
| DOCTOR-CAP-121 — story file | story-leaf row in `TICKET_TREE_SHAPES` unchanged; `test_ticket_tree_story_result_plan_and_story_leaf_classify` creates sibling and confirms `story-canary.md` → `tracked:ticket` | same test | `tracked:ticket` |
| DOCTOR-CAP-121 — plan | plan row in `TICKET_TREE_SHAPES` unchanged | `test_ticket_tree_story_result_plan_and_story_leaf_classify` | `tracked:plan` |
| S-13.7 spec-surface reconcile | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md:6` (`Surface reconcile` names `doctor/pyforge-doctor` and every governed path) | `python scripts/spec_surface_reconcile.py` (exit code read directly) | exit 0, `OK: every tracked file governed or allowlisted; no drift.` |
| Station suites | — | `pixi run -e pyforge-doctor pyforge-doctor-test`; `pixi run -e pyforge-doctor pyforge-doctor-live-test` | 3683 passed; 1771 passed (+ 4 live meta) |

## Review

Independent review FAIL (Story 93.1): the original implementation added only a `TICKET_TREE_SHAPES` row `{_LEAF}-result.md → tracked:run-result` before the story-leaf row. Because `_LEAF = (?:story|spike|bug)-[a-z0-9-]+` is greedy, `story-read-a-result.md` matched the result row (with `_LEAF` = `story-read-a`, suffix `-result.md`), producing `tracked:run-result` instead of `tracked:ticket`. The claim that "story files whose slugs end in `-result` remain leaf tickets" was therefore false for the original diff.

Fix applied: `_has_result_sibling(path)` added to both `factory.py` and `bmad_drift_check.py`. The `classify()` ticket-tree loop skips a `tracked:run-result` match inside `tickets/<epic>/tickets/` when the sibling ticket (stem without `-result`) does not exist beside the file, falling through to the story-leaf row.

Pass 1 (requirements): `story-canary-result.md` with sibling `story-canary.md` → `tracked:run-result` ✓; `story-read-a-result.md` with no sibling → `tracked:ticket` ✓; `story-canary-plan.md` → `tracked:plan` ✓.

Pass 2 (regressions): `test_reference_ticket_tree_rows_equal_factorys` passes (pattern tables unchanged); `test_reference_classify_matches_factory_over_a_ticket_tree` passes (kit-built tree has real siblings); all 3472 unit tests pass; all 54 script classify tests pass. `test_every_ticket_tree_row_names_a_real_writer` unaffected; no change to `tickets.py`.

No confirmed findings remain open.

- Verdict: PASS

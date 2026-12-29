---
title: "classify a ticket-tree Story result file as a run result"
ticket: "93.1"
status: built
interactive: false
review: medium
baseline_revision: "446b59909f174d17fe6052c6aea2297a22d8bcaa"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-121 — result file | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1392-1396` (`TICKET_TREE_SHAPES` row before the story-leaf rule) | `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py::test_ticket_tree_story_result_plan_and_story_leaf_classify[...story-canary-result.md-tracked:run-result]` | `tracked:run-result` |
| DOCTOR-CAP-121 — story file | `factory.py:1398` (story-leaf rule unchanged) | same parametrize case `[...story-canary.md-tracked:ticket]` | `tracked:ticket` |
| DOCTOR-CAP-121 — plan | `factory.py:1377-1381` (plan rule unchanged) | same parametrize case `[...story-canary-plan.md-tracked:plan]` | `tracked:plan` |
| S-13.7 spec-surface reconcile | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md:6` (`Surface reconcile` names `doctor/pyforge-doctor` and every governed path) | `python scripts/spec_surface_reconcile.py` (exit code read directly) | exit 0, `OK: every tracked file governed or allowlisted; no drift.` |
| Station suites | — | `pixi run -e pyforge-doctor pyforge-doctor-test`; `pixi run -e pyforge-doctor pyforge-doctor-live-test` | 3683 passed; 1771 passed (+ 4 live meta) |

## Review

Executed `medium` as two inline passes on the diff since `baseline_revision` (including the meta writer-token row and memlog reconcile line).

Pass 1 (requirements): the new `TICKET_TREE_SHAPES` row matches the story ordering invariant (result before leaf); spike/bug leaves inherit the same `-result.md` suffix via `_LEAF`.

Pass 2 (callers/regressions): `test_every_ticket_tree_row_names_a_real_writer` stays aligned; no change to `tickets.py`; story files whose slugs end in `-result` remain leaf tickets (`story-read-a-result.md`), not result files.

No confirmed findings remain open.

- Verdict: PASS
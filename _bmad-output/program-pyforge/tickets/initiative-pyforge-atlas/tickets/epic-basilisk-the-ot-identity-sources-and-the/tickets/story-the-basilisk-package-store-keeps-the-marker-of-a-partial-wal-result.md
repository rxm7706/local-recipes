---
title: "the Basilisk package store keeps the marker of a partial walk"
ticket: 4
status: in-progress
interactive: true
review: none
deferred: []
---

# 36.4 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-74, ATLAS-CAP-66 — a run that is not due keeps the marker of a partial walk and asks nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:934` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_basilisk.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partial_walk`, written first and run on the code as it stood | red: `1 failed, 52 passed`, the marker gone; with the fix it passes |
| any other marker on a young store is cleared as before | the same line: only a reason that begins `partial catalog walk` is kept | `test_basilisk.py::test_a_run_inside_the_cadence_still_clears_a_marker_the_operator_answered_by_hand` | passes before and after: it holds what must not change |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-35-6-2` | `pyforge steward preflight prove-row DW-atlas-35-6-2 --station atlas --per-hunk` | @@PROVE1@@ |
| both halves of atlas's suite | the three Stories of this change together | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | @@SUITES@@ |

## Notes

- The fix is in the Basilisk store and not in the save it inherits. For the other stores of that class a marker on a young store means somebody refreshed the file by hand, since their failed refresh writes nothing, and clearing it is right.
- If the operator replaces a partial catalog by hand, its marker now stays until the next refresh. It errs towards calling good data stale.
- No request left the machine: the tests use a stand-in for the HTTP call, and one that fails the test when it is asked.

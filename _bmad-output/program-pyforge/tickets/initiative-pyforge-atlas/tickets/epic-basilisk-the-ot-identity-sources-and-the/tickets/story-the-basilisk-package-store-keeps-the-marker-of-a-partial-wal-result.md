---
title: "the Basilisk package store keeps the marker of a partial walk"
ticket: 4
status: done
interactive: true
review: none
deferred: []
---

# 36.4 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-74, ATLAS-CAP-66 — a run that is not due keeps the marker of a partial walk and asks nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:944` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_basilisk.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partial_walk`, written first and run on the code as it stood | red: `1 failed, 52 passed`, the marker gone; with the fix it passes |
| a run that wrote nothing is named after the partial reason, and does not replace it | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:954` | `test_basilisk.py::test_a_run_that_writes_nothing_keeps_the_partial_reason_first` | red on the first fix (`2 failed, 54 passed`, with the next row); passes now |
| a whole catalog is not held partial by a walk it outlived | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:760` | `test_basilisk.py::test_a_whole_store_is_not_held_partial_by_a_walk_it_outlived` | red on the first fix; passes now |
| a partial store is walked again once the request's cadence has passed | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:944` and the lines after it | `test_basilisk.py::test_a_partial_store_is_walked_again_when_the_requests_cadence_has_passed` | passes, and fails on each of two broken copies: one that never asks whether the store is due, one that uses the store's own cadence |
| any other marker on a young store is cleared as before | the same lines: only the reason of a partial catalog that was written is kept | `test_basilisk.py::test_a_run_inside_the_cadence_still_clears_a_marker_the_operator_answered_by_hand` | passes before and after: it holds what must not change |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-35-6-2` | `pyforge steward preflight prove-row DW-atlas-35-6-2 --station atlas --per-hunk` | exit 0: three code hunks, all pinned |
| both halves of atlas's suite | the three Stories of this change together | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3100 passed, 19 skipped` and `59 passed, 5 skipped`; `390 passed`, `166 passed` and `103 passed` |

## Notes

- The fix is in the Basilisk store and not in the save it inherits. A marker whose refresh wrote nothing, on a young store, means that somebody refreshed the file by hand, and clearing it is right. Two other stores write a partial result, the project board and the staged pull requests, and `_HonestPagination` in `identity_sources.py` already keeps their marker.
- If the operator replaces a partial catalog by hand, its marker now stays until the next refresh. It errs towards calling good data stale.
- No request left the machine: the tests use a stand-in for the HTTP call, and one that fails the test when it is asked.

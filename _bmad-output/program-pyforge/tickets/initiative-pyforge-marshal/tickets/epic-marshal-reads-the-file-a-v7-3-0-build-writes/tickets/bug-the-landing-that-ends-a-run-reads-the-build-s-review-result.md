---
title: "the landing that ends a run reads the build's review"
ticket: 7
status: in-review
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_ticket_refusals.py`; `RUN` is `.pixi/envs/pyforge-marshal/bin/python -m pytest T -q -p no:cacheprovider`.
`H` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py`, `G` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`. The lead wrote this bug.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| MARSHL-REQ-267: a failed review, or one with no verdict the gate can read, is refused before any call of the forge | `G:1657`, `H:783`, `H:686` | `RUN`: T `:164`, 14 cases, a plan and a result file each | exit 0 |
| MARSHL-REQ-267: the landing goes on for a review that passed, `review: none`, no `review` key, and an earlier build's log | `H:686` | `RUN`: T `:187`, 5 cases | exit 0; `25 passed` in the file |
| MARSHL-REQ-267: red before the change | | `RUN` on `3a0b9a7f` with the new tests | exit 1, `14 failed, 11 passed` |
| MARSHL-CAP-314: the relaunch's gate reads as it did | `H`, `evaluate_land_only_spec_gate` | the test files of marshal whose names hold `land`, `harness_done` or `spec_block`, and `test_dispatch_reads_the_v7_3_0_result_file.py` | exit 0, `1370 passed` |
| MARSHL-CAP-314: the run as a whole | `G:1657` | the closure check's probe: the real supervisor and landing, real git, a recording forge, each other command stubbed to exit 0 | `FAIL` and no verdict: `refused`, no forge call (8 cases); `PASS`: `landed` (4); `blocked`: `blocked` (4). On `3a0b9a7f` the 8 landed |

### Not run or not verified

- No v7.3.0 build was dispatched: the tests and the probe write the files themselves.
- A run whose landing is refused ends `stopped_externally`, as each refused landing does; that word was not changed.
- The supervisor pushes the run's own branch before the landing, so a refused build is on the remote as a branch.

---
title: "the orphan check treats oracle-map and contract as conventional folders"
ticket: 1
status: built
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 98.1 result

Covers `REQ-01`, `REQ-02` and `REQ-03`.

BUG-04 does not apply: on `b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1` the steward search timed out and judged nothing.

`T` is `src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py`. Each pytest command ran as `pixi run --frozen -e pyforge-doctor python -m pytest T::… -q` from this worktree. Scratch copies of the hygiene sweep sit in `/home/rxm7706/.cache/pyforge-preflight-tmp/w4-98-1/`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| BUG-01 — folders | `_CONVENTIONAL_DIRECTORIES` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/hygiene_definitions.py:202-203` holds `oracle-map` and `contract` | `T::test_is_orphan_file_false_for_oracle_map_and_contract_even_unreferenced` (`T:131`) | before the set grew: `1 failed`, exit 1, `is_orphan_file('oracle-map/CAP-1.yaml', has_inbound_references=False)` was `True`. After: `1 passed`, exit 0 |
| BUG-02 — finish | the same set; `_check_orphan_files` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:433` skips a conventional file before the grep | steward `_check_orphan_files` timed in `pyforge-doctor` | walked 2387 files; pending 117 (was 468); elapsed 15.87 s, inside the 30 s `run_git` limit at `cli_bridge.py:75` |
| BUG-03 — judge | the same | `pixi run --frozen -e pyforge-guild bmad-output-hygiene-check` | before: exit 0, 468 `steward` `orphan-file-unevaluable` lines, each `git grep -a timed out after 30.0s`, 242 of them under `oracle-map/` and 109 under `contract/`. After: exit 0, 0 unevaluable lines, 0 timeout lines, 2 steward `orphan-file` warnings (the check judged the files it walked) |
| BUG-04 — no-change proof | — | the before sweep above | steward did not finish and judge, so this row is unused |

### Gates

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — exit 0, `3729 passed in 57.22s`
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` — exit 0, `1803 passed in 69.31s` then `4 passed in 24.21s`
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` — exit 0, `72 passed in 87.86s`

### Not run or not verified

- The ticket was not edited. Spec-surface was not stamped. No memlog decision was written. The lead combines the landing PR.

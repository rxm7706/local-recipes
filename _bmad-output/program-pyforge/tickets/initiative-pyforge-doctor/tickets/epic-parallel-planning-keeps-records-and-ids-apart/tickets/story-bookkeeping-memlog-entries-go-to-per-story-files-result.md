---
title: "bookkeeping memlog entries go to per-Story files"
ticket: "1"
status: built
interactive: false
review: none
baseline_revision: "3b215e49888ecb7612d44718a1552ac8d56aa0c4"
---

# bookkeeping memlog entries go to per-Story files — result

DOCTOR-CAP-123. WHILE `pyforge.doctor.parallel_planning` is on, a bookkeeping write goes to `story-<slug>-bookkeeping.md` beside the Story file. A reader of an initiative memlog merges those files with `.memlog.md`. WHILE the flag is off, or cannot be read, bookkeeping still appends to the shared memlog.

## Rulings

Ruling: the per-Story file is `story-<slug>-bookkeeping.md` beside the Story ticket — the name is stable, the factory shape sits before the story leaf, and two Stories never share a file — cost if wrong: a later Story would rename the shape and every reader.

Ruling: bookkeeping is an `(event)` line whose text starts with `Surface reconcile` or matches `Story N.M landed` — that is the estate classifier in `scripts/fleet_scan.py` — cost if wrong: a differently worded bookkeeping line would still rewrite the shared memlog.

Ruling: a reader merges whenever per-Story files exist, independent of the write flag — a line already on disk must not vanish when the flag is off — cost if wrong: a flag-off reader would drop a line another branch already wrote.

Ruling: writes stay in `scripts/memlog.py` and the doctor package only classifies and merges — NFR-1 keeps `pyforge.doctor` read-only and AD-5 confines subprocess to `cli_bridge.py` — cost if wrong: a later Story would move the writer back into the package and fail those meta guards.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-123 files | `scripts/memlog.py:212-242` writes bookkeeping to `bookkeeping_path` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py:105` | Red with write routing reverted: exit 1, written path was `.memlog.md`. Green after restore: exit 0 |
| DOCTOR-CAP-123 merge | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/memlog_bookkeeping.py:61-78`; readers `chain.py:1928-1936`, `chain.py:1970`, `status_body_consistency.py:1329-1331` | `src/shared/packages/pyforge-doctor/tests/unit/test_memlog_bookkeeping.py:45` | Red with per-Story files skipped: exit 1, reconcile line missing from merged text. Green: exit 0 |
| DOCTOR-CAP-123 branches | `scripts/memlog.py:237-240` writes each Story its own file | `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py:129` | Red with write routing reverted: exit 1, `CONFLICT (content)` on `initiative/.memlog.md`. Green: exit 0, merge of the fixture branches succeeded |
| DOCTOR-CAP-123 flag | `scripts/memlog.py:237` gates the per-Story write; `parallel_planning.py:10-12` reads the flag with `default=False` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py:118`; `src/shared/packages/pyforge-doctor/tests/unit/test_parallel_planning_flag.py:19` | Red with the flag ignored: exit 1, write went to the per-Story file. Green: exit 0. Two-state test names the key with `flag_states` |
| Flag inventory | `src/platform/config/flags.json:1803-1817`; overlays `src/platform/config/flag-overlays.json`; contract `contract.md:176` | `src/shared/packages/pyforge-core/tests/unit/test_flags.py`; `pixi run --frozen -e pyforge-guild platform-ci-local -- --test` | core flags 4 passed, exit 0. platform-ci-local RESULT: PASS, exit 0 |
| Must not change `_bmad/method/scripts/tickets.py` | no edit | `git diff --name-only -- _bmad/method/scripts/tickets.py` | empty; blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` matches `origin/main` |

### Red runs

- Original collection, before the modules existed: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_memlog_bookkeeping.py src/shared/packages/pyforge-doctor/tests/unit/test_parallel_planning_flag.py -q`. Log `red-tests.txt`: `ModuleNotFoundError` for `pyforge.doctor.memlog_bookkeeping` and `pyforge.doctor.parallel_planning`. The saved log did not record the exit code.
- Write routing reverted (`if False and` in `scripts/memlog.py` `write_bookkeeping`): `test_a_bookkeeping_write_goes_to_a_per_story_file` and `test_two_branches_that_append_bookkeeping_merge_cleanly` exit 1.
- Flag ignored (`if entry_is_bookkeeping(tag, body):` with no flag check): `test_the_flag_off_still_appends_bookkeeping_to_the_shared_memlog` exit 1.
- Reader skipped per-Story files (`for path in ():`): `test_a_reader_merges_per_story_files_with_the_memlog` exit 1.

### Green runs

- Focused restore: package merge/classifier plus live write/flag/branches plus the two-state flag test: exit 0, 8 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3748 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1819 passed then 4 passed.
- Steward `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`: exit 0, 72 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild platform-ci-local -- --test`: exit 0, RESULT: PASS.
- This session does not stamp spec-surface: `pyforge.doctor.narrowed_docs_checks` is on.

## Review

Build session; `review: none`. Independent review is a later session.

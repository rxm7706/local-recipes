---
title: "the ledger checks see a Story whose status sits in a result file"
ticket: 1
status: in-review
---

# 88.1 result

DOCTOR-CAP-115 and DOCTOR-REQ-44, for the reader of plan statuses at a revision and for `home-path-citations`. The specification linter's half of DOCTOR-CAP-115 is Story 88.2 and is not touched here.

In the table, `S/` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/` and `T/` is `src/shared/packages/pyforge-doctor/tests/unit/`. "Before" is each test run against the sources of `dab3ff93`, in one run of the four test modules: `8 failed, 167 passed`, exit 1. "After" is the same command with the change: `175 passed`, exit 0.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-REQ-44: a result-only Story is returned as one with a plan is | `S/store.py:103` the two suffixes, `:716` the path test, `:835` one pathspec for each suffix in the one `git grep` | `T/test_sources_plan_status.py:378`, at `HEAD` and in the working tree | before: `assert {} == {'doctor': {'5-1': ('done', ...-result.md)}}`; after: passed |
| DOCTOR-CAP-115: `ledger-regression` reports a result file whose `done` reads otherwise at HEAD | the same reader; `S/ledger.py` changes in its docstring only | `T/test_sources_plan_status.py:387` | before: `assert [] == ['done-key-regressed']`; after: passed, and the finding's remedy names the result file |
| the same, on this repository's own files | the same | in a scratch clone at `dab3ff93`, the `status` of steward 172.1's result file set from `done` to `in-progress` and committed, then `python -m pyforge.doctor.sources ledger-regression --base dab3ff93 --head HEAD` with the sources of `dab3ff93` and with the changed ones | before: "no tracked plan un-finishes a story", exit 0; after: "done-key-regressed: fail -- pyforge-steward: 1 plan(s) moved out of `done`", exit 2 |
| DOCTOR-CAP-115: `ledger-direction` takes a done result file at the base ref as landing evidence | the same reader | `T/test_sources_plan_status.py:402` | before: a `done-but-unmerged` WARN with `base_evidence` `absent-at-base`; after: OK |
| DOCTOR-CAP-115: marshal's durability check fails a result file that left `done` in the working tree | the same reader | `T/test_sources_plan_status.py:414` | before: `assert [] == [<DoctorStatus.FAIL: 'fail'>]`; after: passed |
| each result-only Story of the live tree is returned | the same reader, against `pyforge.core.ticket_tree`, which joins a file by its `ticket` key | `T/test_live_sources_ledger.py:52` (key, status and path, working tree) and `:64` (path, at `HEAD`) | before: each expected Story read `None`; after: passed. Read by hand at `dab3ff93`: 2,355 rows before and 2,360 after, the five more being scribe 47.3, steward 170.4, 172.1, 172.2 and 172.3, each `done` |
| a Story file whose slug ends in `-result` is no result file (this Story's own file is one) | `S/store.py:870` leaves out a `-result.md` file that names no `ticket` | `T/test_sources_store.py:514` | before: the result file was not returned; with the reader changed and line 870's test removed in a scratch copy: the Story file came back as a second row and the test failed; after: passed |
| `home-path-citations` exempts a done result file as it exempts a done plan | `S/home_path_citations.py:225`, the suffixes of `S/store.py:103` | `T/test_sources_home_path_citations.py:365`; `:384` holds that a result file at `built` is still judged | before: the done result file's two citations were two FAILs; after: both counted as `done-plan`. The `:384` case passed before and after |
| the cost of the second pathspec | `S/store.py:835` | the grep run from the shell three times with one pathspec and three times with two, on an idle machine | user time 0.35 to 0.36 s at `HEAD` with either form, and 0.25 to 0.29 s in the working tree with either |

What was not changed: the `ledger-regression`, `ledger-direction` and `marshal-durability` messages still say "plan" for either file, and the description of the `home-path-citations-check` task in `pixi.toml` still lists "a plan at done".

## Review

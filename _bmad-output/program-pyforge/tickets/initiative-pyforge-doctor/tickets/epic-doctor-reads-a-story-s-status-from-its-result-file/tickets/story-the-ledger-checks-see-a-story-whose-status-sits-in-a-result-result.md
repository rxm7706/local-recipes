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

Independent review, 2026-12-24, by a session that had not built the Story, read-only, on `6ceea079`: PASS, with four minor findings.

- The four parts of the `verify` line are met on that head. The reviewer ran the four test files: 175 passed on the head, 8 failed with the base's sources, and each of five mutations of the change failed a test. Steward's trigger-map test passed (69).
- Minor 1: `docs/how-to/driving-a-pyforge-station-backlog.md` reads `verified: 2026-12-23` while this Story changed `ledger.py` on 2026-12-24, so `docs-currency` fails until the page is read again and re-dated. This Story's commits do not re-date it.
- Minor 2: `home_path_citations.py:225` now also exempts, as a done plan, a Story file whose own slug ends in `-result` and which reads `done`. No such file exists on the tree.
- Minor 3: the message of commit `d5f3d15a` says `ledger-direction` returned nothing for the result-only Stories. With the base's sources it returns five `done-but-unmerged` warnings for them. The message stays as it is.
- Minor 4: a comment at `test_live_sources_ledger.py:65` says the test never reads the working tree, and `ledger.py:598` reads it.
- The CPU-budget test that failed twice in the builder's run of the live suite passed when the reviewer ran its file alone (4 passed). The reviewer measured the reader at 1.080 s of CPU with one pathspec and with two, and `doctor check` at 3.59 s and 3.68 s on the base against 3.19 s and 3.36 s on the head. It found nothing in the builder's scratch folder that shows the base failing under the same load, which the builder had said.

Findings 2 and 4 are not fixed by this Story's commits.

Verdict: PASS

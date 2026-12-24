---
title: "spec-lint reads a result-only Story's status"
ticket: 2
status: in-review
baseline_revision: "79ff00f530b043477607db9c8a2f9aabda21c6fc"
---

# 88.2 result

DOCTOR-CAP-115, for the specification linter. The copy under `bmad_spec_lint/` is not changed: `sources/spec_lint.py`, Doctor's code beside it, supplies the status.

In the table, `S/` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/` and `T/` is `src/shared/packages/pyforge-doctor/tests/unit/`. "Before" is the new tests run against the sources of the `baseline_revision` above, which differ from `deb12ec2` only by the fix for the first review finding below. Each `pytest` command ran as `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/<module> -q`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a done Story with a result file and no plan is skipped as a done Story with a plan is | `S/store.py:638` names the tickets whose result file reads `done` or `dropped`; `S/spec_lint.py:101` leaves them out of the files handed to the linter and `:142` lists them under `files_skipped` | `T/test_sources_spec_lint.py:146` (what the linter is handed) and `:418` (the packaged linter), each for `done` and `dropped` | before: `4 failed, 28 passed`, exit 1; the run with the packaged linter reported `pyforge-atlas: 1 lint findings (ste-vague-qualifier 1)`. After: `32 passed`, exit 0 |
| a Story whose result file reads `in-review`, `built` or `blocked` is still linted | the same | `T/test_sources_spec_lint.py:432` | passed before and after |
| a result file at `built` or `blocked` is not linted as a spec | `S/store.py:619`, `lint_tickets`, hands the linter the initiative, epic, story, spike and bug files only. This held before this Story; see below | `T/test_sources_spec_lint.py:443` | passed before and after. With the source made to hand over each result file (a pytest plugin outside the tree), `6 failed, 26 passed`, exit 1, both of these cases among them |
| a Story file whose slug ends in `-result` is judged by the join, not by its name | `S/store.py:638` reads the joined file's name, never the Story's | `T/test_sources_spec_lint.py:146`, its second entry | with a pytest plugin that keeps every `-result.md` name from the linter, `2 failed, 30 passed`, exit 1 |
| the digest test of the linter's copy passes with the copy unchanged | no file under `bmad_spec_lint/` changed | `T/test_sources_store.py` with `-k byte_for_byte`; `git diff --stat deb12ec2 -- src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint` | `1 passed, 68 deselected`; the diff is empty |
| `spec-lint` exits 0 on the live tree | the same | `python -m pyforge.doctor.sources spec-lint --fail-unevaluable` in `pyforge-guild` | exit 0, one OK row for each of the nine initiatives. scribe 47.3 and steward 170.4, 172.1, 172.2 and 172.3 are now listed as skipped: scribe reads 9 files where it read 10, steward 25 where it read 29 |

A result file was never among the files the source handed the linter: core's join reads a file that names a `ticket` and has no leaf `type` as that ticket's plan, and `lint_tickets` hands over the ticket's own file. So no test of that half fails on the sources this Story started from. The copy run on its own over a folder does lint a result file at `built` or `blocked`, and a finished result-only Story, because it skips by name and by plan status only. Nothing here changes that: `docs/reference/bmad-v7-agent-card.md:48` gives that command for a check by hand, and `spec-lint` does not use it.

The linter is no longer given a finished result-only Story, so it does not read that file's frontmatter. On a fixture whose Story frontmatter is not valid YAML, `spec-lint` reports `spec-lint-unavailable` when the Story has a done plan and `spec-lint` when it has a done result file; `ticket-trace` on the second fixture reports `ticket-trace-unavailable` and names the file.

The description of the `spec-lint-check` task in `pixi.toml` still says every story ticket is handed over whatever its status, and `docs/how-to/pixi-tasks.md` repeats it. It is not changed here: an edit of `pixi.toml` makes the authored pages that cite it stale, and the Story does not need one.

## The two findings of Story 88.1's review

These answer minor findings 2 and 4 of the review in Story 88.1's result file, which is not edited.

- Finding 2: `home-path-citations` exempted a done Story file whose slug ends in `-result`. `S/home_path_citations.py:232` now exempts a `-result.md` file only when it names a `ticket`. `T/test_sources_home_path_citations.py`, `test_a_done_story_file_whose_slug_ends_in_result_is_judged`, failed on the sources of `deb12ec2` with `1 failed, 81 deselected` (exit 1) and passes after.
- Finding 4: the docstring at `T/test_live_sources_ledger.py:65` said `ledger-regression` never reads the working tree. It reads the epic ids from it, and the docstring now says so.

## Checks

Each verdict is the command's exit code, in this worktree.

- `pyforge-doctor-test`: exit 0, 3517 passed. Only a docstring of `S/store.py` changed after this run.
- Steward's `test_station_tests_trigger_map.py`: exit 0, 69 passed. No test file changed after this run.
- `lint-types` in `pyforge-guild`: exit 0. An earlier run exited 1 on one mypy error in `S/home_path_citations.py`, which was then fixed.
- `pyforge-doctor-live-test`: not green. Its main step ran to the end six times: once it passed with 1662 tests, and five times one test failed, `test_live_sources_ticket_trace.py::test_the_source_reads_a_report_for_each_initiative_of_this_repository`, with `timed out waiting for ticket store` in the log. That file run alone passed both times (1 passed). The `ticket-trace` source runs four `tickets.py` calls at a time, and each command takes an exclusive lock on the store with a 30 s wait. A sample taken over one full run of the step saw no other test of this worktree start `tickets.py`, and nothing this Story adds starts it. Other worktrees were loading the machine (load average up to 70 on 16 cores). The suite was not run on the sources of `deb12ec2`, so it is not shown that the test fails there.
- The task's second step, the speed-budget file, runs only when the main step passes, so it ran inside the task once: 1 failed, 3 passed, on the five-second CPU budget. Run alone it failed at load 24 (median 6.19 s of CPU) and passed at load 11 (4 passed). The budget is unchanged.
- Not run: the full `pr-preflight`, `spec_surface_check.py` and the roadmap regeneration.

## Review

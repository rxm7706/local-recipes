---
title: "spec-lint reads a result-only Story's status"
ticket: 2
status: in-review
baseline_revision: "79ff00f530b043477607db9c8a2f9aabda21c6fc"
---

# 88.2 result

DOCTOR-CAP-115, for the specification linter. `sources/spec_lint.py`, Doctor's code beside the copy under `bmad_spec_lint/`, supplies the status. `git diff deb12ec2 -- src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint` prints nothing.

In the table, `S/` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/` and `T/` is `src/shared/packages/pyforge-doctor/tests/unit/`. "Before" is the new tests run against the Doctor package's `src/` tree at the `baseline_revision` above, exported with `git archive` and put first on `PYTHONPATH`. That baseline is one commit after `deb12ec2`, the commit that answers the two findings below (`git log --oneline deb12ec2..79ff00f5`). Each `pytest` command ran as `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/<module> -q -p no:cacheprovider`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a done Story with a result file and no plan is skipped as a done Story with a plan is | `S/store.py:638` names the tickets whose result file reads `done` or `dropped`; `S/spec_lint.py:102` leaves them out of the files handed to the linter and `:142` lists them under `files_skipped` | `T/test_sources_spec_lint.py:146` (what the linter is handed) and `:418` (the packaged linter), each for `done` and `dropped` | before: `4 failed, 28 passed`, exit 1; the run with the packaged linter reported `pyforge-atlas: 1 lint findings (ste-vague-qualifier 1)`. After: `32 passed`, exit 0 |
| a Story whose result file reads `in-review`, `built` or `blocked` is still linted | the same | `T/test_sources_spec_lint.py:432` | passed before and after |
| a result file at `built` or `blocked` is not linted as a spec | `S/store.py:619`, `lint_tickets`, returns the initiative, epic, story, spike and bug files. This held before this Story; see below | `T/test_sources_spec_lint.py:443` | passed before and after. With the source made to hand over each result file (a pytest plugin outside the tree), `6 failed, 26 passed`, exit 1, both of these cases among them |
| a Story file whose slug ends in `-result` is judged by the join, not by its name | `S/store.py:648` tests the name of the file core's join gave the Story (`row.plan`), not the Story file's | `T/test_sources_spec_lint.py:146`, its second entry | with a pytest plugin that keeps every `-result.md` name from the linter, `2 failed, 30 passed`, exit 1 |
| the digest test of the linter's copy passes with the copy unchanged | the `git diff` above prints nothing | `T/test_sources_store.py` with `-k byte_for_byte` | `1 passed, 68 deselected`, exit 0 |
| `spec-lint` exits 0 on the live tree | the same | `python -m pyforge.doctor.sources spec-lint --fail-unevaluable` in `pyforge-guild` | exit 0, one OK row for each of the nine initiatives. scribe 47.3 and steward 170.4, 172.1, 172.2 and 172.3 are now listed as skipped: scribe reads 9 files where it read 10, steward 25 where it read 29 |

### Result files and the files handed over

A result file that names a `ticket` and has no leaf `type` is not among the files the source hands the linter, on this head and on `79ff00f5`: core's join (`pyforge.core.ticket_tree`, `_read_folder`) reads it as that ticket's plan, and `lint_tickets` returns the ticket's own file. On the live tree `lint_tickets` returned 752 files over the nine initiatives in both cases. One of them is named `-result.md`, and it is Story 88.1's Story file, whose slug ends in `-result`. So `T/test_sources_spec_lint.py:443` passes on `79ff00f5` too.

### What the copy skips

This was read from a run of the copy itself, `python src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py`, over fixture files in a scratch folder, once given the folder and once given each file by name.

- Both ways, it skipped a file whose own frontmatter `status` or `tracker_status` reads `done` or `dropped`.
- Both ways, it skipped a file whose plan reads `done` or `dropped`.
- Both ways, it skipped a file whose `template` is `prfaq`, `pitch`, `narrative`, `brief` or `brand-identity`.
- Given the folder, it also left out by name `plan.md`, names ending `-plan.md` or `-retrospective.md`, names starting `plan-` or `review-`, names starting `.` and a file in a folder starting `.`, without listing them under `files_skipped`. Given by name, those files were linted, apart from the plan files reading `done` or `dropped`, which it skipped on their own `status`.

A result file that reads `done` or `dropped` does not make the copy skip its Story file: beside one, the Story file was linted. The result file itself was skipped on its own `status`, and a result file reading `built`, `blocked` or `in-review` was linted. The run did not try a status written in another case, or a ticket with both a plan and a result file.

`docs/reference/bmad-v7-agent-card.md:48` gives a command that runs the copy over `<paths>`, for a check by hand. `spec-lint` does not run that command: it names each ticket file (`S/spec_lint.py`, `_argv`). So a run by hand over a folder lints a finished result-only Story, and this Story does not change that.

### A finished result-only Story's frontmatter

The source drops a finished result-only Story before the linter runs (`S/spec_lint.py:102`), so the linter is not given that file. On a fixture whose Story frontmatter is not valid YAML, `spec-lint` reports `spec-lint-unavailable` when the Story has a done plan and an OK `spec-lint` row when it has a done result file. `ticket-trace` on the second fixture reports `ticket-trace-unavailable` and names the file. Those `unavailable` rows were WARN, as that run did not pass `--fail-unevaluable`.

## The task description

The description of the `spec-lint-check` task in `pixi.toml` said every epic and story ticket is handed over whatever its status. It now says that a story, spike or bug ticket whose result file reads `done` or `dropped` is not handed to the linter and is listed as skipped. It does not say that the linter reads a plan only, because the linter also reads the ticket file's own `status`. `docs/how-to/pixi-tasks.md` is regenerated from it with `pixi run --frozen -e pyforge-guild docs-pixi-tasks`; the same task with `-- --check` then printed `current`.

These also say what the description said, and are left as they are. They are in `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/`:

- `prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md`, lines 1101-1102 and 1880.
- `capabilities-pyforge-doctor/capabilities-pyforge-doctor.md:437`, the DOCTOR-CAP-106 block, which says the source filters no ticket by status. It is capability text, which this correction does not edit.

## The two findings of Story 88.1's review

These answer minor findings 2 and 4 of the review in Story 88.1's result file, which this branch has not edited since `deb12ec2`.

- Finding 2: `home-path-citations` exempted a done Story file whose slug ends in `-result`. `S/home_path_citations.py:232` now exempts a done `-result.md` file when it names a `ticket`, and judges one that names none. `T/test_sources_home_path_citations.py`, `test_a_done_story_file_whose_slug_ends_in_result_is_judged`, run against the Doctor package's `src/` tree at `deb12ec2`, gave `1 failed, 81 deselected` (exit 1). It passes on this head.
- Finding 4: the docstring at `T/test_live_sources_ledger.py:65` said `ledger-regression` never reads the working tree. It reads the epic ids from it (`S/ledger.py:598`, `epic_ids`), and the docstring now says so.

## Checks

Each verdict is the command's exit code, in this worktree, on 2026-12-24. A line that does not name a commit was run with the files of `6033b648` outside this one. The red ones are first.

- `detectors-ci` (`pixi run --frozen -e pyforge-guild detectors-ci`): exit 1 on `bd294d2a`. The failing row is `docs-currency`, with the 14 findings listed below; 57 rows passed and `platform-policy-suite` was unmeasured, its environment not being installed here. The `ticket-trace` row passed while carrying a `ticket-trace-unavailable` WARN for the guild initiative, `timed out waiting for ticket store`. Run alone on that commit with `--fail-unevaluable`, as the blocking step runs it, `ticket-trace` exited 0 with an OK row for each of the nine initiatives.
- `docs-currency` alone (`python -m pyforge.doctor.sources docs-currency --json` in `pyforge-guild`): exit 2, 14 findings, listed below.
- The live `ticket-trace` test run alone (`test_live_sources_ticket_trace.py` with `-k test_the_source_reads_a_report_for_each_initiative_of_this_repository`): exit 1, at a load average of 47 to 54 on 16 cores, with `timed out waiting for ticket store` for marshal and atlas.
- `pyforge-doctor-test`: exit 0, 3517 passed.
- `test_sources_spec_lint.py` and `test_sources_home_path_citations.py`: exit 0, 114 passed.
- Steward's `test_station_tests_trigger_map.py`: exit 0, 69 passed.
- `lint-types` in `pyforge-guild`: exit 0.
- `scripts-lib-test` in `pyforge-guild`: exit 0, 1754 passed, 3 skipped.

`pyforge-doctor-live-test` is not green, and the session that wrote this section did not run it whole. The builder's logs hold six runs of its main step: one passed with 1662 tests, and in five one test failed, the `ticket-trace` test above, with `timed out waiting for ticket store`. That test's file run alone passed twice in the builder's logs. The review report says the reviewer ran that one test once on `32017cd4`, at a load of 39.7 to 42.9, and it passed in 66 s. Run alone for this section it failed once at a load average of 47 to 54, as listed above, and passed once at 22 to 28 (1 passed in 17.6 s). This change starts no ticket script: a spy on `subprocess.Popen` counted no `tickets.py` start in a live `spec-lint` run or in `test_sources_spec_lint.py`, `git diff deb12ec2` shows no change to `ticket_trace.py` or `tickets.py`, and no line that diff adds under the package's `src/` names `run_argv`, `subprocess`, `Popen` or `tickets.py`. No run on the sources of `deb12ec2` is recorded, so it is not shown that the test fails there.

The live task's second step, the speed-budget file, runs when the main step passes (the task joins the two with `&&`). In the builder's one run that reached it, 1 test failed and 3 passed, on the 5.0 s CPU budget. In the builder's logs that file run alone failed once (median 6.19 s of CPU) and passed once (4 passed). `git diff deb12ec2` does not touch the file.

Not run: the full `pr-preflight`, the roadmap regeneration, and `spec_surface_check.py` by hand (`detectors-ci` runs a `spec-surface` row).

### Pages `docs-currency` lists

No `verified:` date was moved. The lead re-reads and re-dates these pages.

This Story made these stale:

- `docs/how-to/run-and-understand-detectors.md`, whose source `sources/spec_lint.py` this Story changed.
- Nine pages that cite `pixi.toml` and were not listed before its description was edited: `docs/tutorials/getting-started.md`, `docs/tutorials/onboard-a-machine.md`, `docs/tutorials/local-platform-development.md`, `docs/how-to/ai-engine-operations.md`, `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md`, `docs/how-to/host-nebari.md`, `docs/how-to/run-herald-live-backend-locally.md`, `docs/how-to/troubleshooting-recipe-builds.md` and `docs/how-to/run-and-read-pr-preflight.md`.
- `docs/how-to/presentation-deck.md`, which cites `pixi.toml` too and was already listed for `docs/foundry/capability-id-map.yaml`.

It also lists two pages for other reasons:

- `docs/how-to/driving-a-pyforge-station-backlog.md`, for `sources/ledger.py`, which Story 88.1 changed.
- `docs/explanation/the-tier-model-and-data-flow.md`, for `docs/foundry/capability-id-map.yaml`, last changed by `dab3ff93`.

And one generated page that this Story makes stale by its own status:

- `docs/reference/roadmap.md`. The second review rendered `scripts/docs_roadmap.py` in memory: with Story 88.2 started and Story 88.1 not, the page is not current, because the row of doctor Epic 88 moves from Next to Now; with neither started it is current. The page is regenerated at integration, not here.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `32017cd4`: FAIL. It found the code sound (the `verify` line met; reverting the change and mutating it fail tests; the linter's copy unchanged and its digest test passing; both fixes for Story 88.1's review holding) and, in its words, "the record and one gate" not: this file left out that the Story turns `docs-currency` red, said the copy skips on two grounds where it skips on more, and claimed an observation of the ticket-store lock that the builder's own sample contradicts.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `850c5177`: FAIL, on one false sentence, with two minor findings. It found that no source or test file changed in the commits that answered the first review, that the new description of the task `spec-lint-check` is true of the copy, that the four grounds on which the copy skips a file match the code, and that the first review's findings are answered but for one: this file listed `docs/reference/roadmap.md` among pages stale "for other reasons", while the Story's own status makes it stale. The minor findings: a test docstring said the linter reads a status from a plan only, and one row of the table above cited line 101 where the code is at line 102.

Verdict: FAIL

The lead corrected the three in the commit that adds these lines: the sentence on the roadmap, the docstring at `test_sources_spec_lint.py:149`, and the line number. A third review reads that commit.

Third independent review, 2026-12-24, by another session, read-only, on `75b6db51`: FAIL, on one sentence. It found no behaviour changed and the three corrections true. The sentence: the Checks section said the commits after `6033b648` change this file alone, and the commit under review also changed a docstring in `test_sources_spec_lint.py`. Two minor findings: the line above gave the first review's verdict in fewer words than the review used, and the corrected docstring's first line was 167 characters long.

Verdict: FAIL

The sentence is removed, the first review's words are quoted, and the docstring is wrapped, in the commit that adds these lines. A fourth review reads that commit.

Fourth independent review, 2026-12-24, by another session, read-only, on `b512d025`: PASS, with two minor findings, both on the wording of this section. The paragraph on the third review says "the line above" of the first review's verdict, which stands several paragraphs higher; and the paragraph after it says a sentence was removed, where the clause after its semicolon was removed and the rest of the sentence stands. The review found the test file's code unchanged, the docstring's words the same as before, and the third review's three findings answered.

Neither wording is corrected.

Verdict: PASS


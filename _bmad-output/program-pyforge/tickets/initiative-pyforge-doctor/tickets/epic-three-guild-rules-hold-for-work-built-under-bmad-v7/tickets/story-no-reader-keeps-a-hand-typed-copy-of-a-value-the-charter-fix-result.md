---
title: "no reader keeps a hand-typed copy of a value the Charter fixes"
ticket: 1
status: done
baseline_revision: "54b200ad"
deferred:
  - summary: "Five literals outside the test folders hold the eight station names and more beside them, and the roster scan of doctor Story 89.1 does not read such a literal."
    evidence: >-
      2026-12-24, an `ast` pass over the tracked `*.py` files outside the test folders and `archive/`, for a tuple, list
      or set, a dict's keys, or a string that is no docstring, holding all eight station names and at least one entry
      more. `src/platform/mcp_host/app.py:79` (`DEFAULT_STATIONS`, with `flags`),
      `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py:59` (`DEFAULT_TIER`, with five more
      environments), `scripts/fleet_scan.py:2921` (`PROGRAM_DREAM`, a dict, with `presenton-pixi-image`),
      `scripts/cap_citation_rewrite.py:84` (`OWNER_WORDS`, with seven more words) and
      `scripts/bmad_v7_fold_guild.py:78` (`OTHER_SPEC_WORD`, a pattern that names `vocabulary` before the stations).
      `git grep -w` for those five names over the test folders finds one file,
      `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py`, and it does not compare the value with the
      roster. The pass also printed `src/shared/packages/pyforge-core/src/pyforge/core/exit_domains.py:33`, whose own
      test, `src/shared/packages/pyforge-core/tests/unit/test_exit_domains_match_the_guild_roster.py`, holds it to the
      roster. A tuple of five stations is at `scripts/fleet_scan.py:686`; this pass did not look for fewer than eight.
    location: src/platform/mcp_host/app.py:79
    severity: low
  - summary: "The mcp-host image copies django_pyforge without pyforge.core, and `mcp_host.app` cannot be imported without it."
    evidence: >-
      2026-12-24, found while deciding whether `django_pyforge/events/constants.py` may import core. The runtime stage of
      `src/platform/compose/mcp-host/Containerfile:18-28` copies the environment, `mcp_host`, `django_pyforge` and
      `django_marshal_portal`. The environment holds pyforge-core as an editable `.pth` naming the checkout's
      `src/shared/packages/pyforge-core/src`, a path the runtime stage does not copy. With those three packages copied to a
      scratch folder and the two `.pth` paths taken off `sys.path`, the `mcp-host` environment's Python raised
      `ModuleNotFoundError: No module named 'pyforge.core'` on `import mcp_host.app`; the import is
      `src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py:12`, reached from `mcp_auth.py:26`. The
      image itself was not built or run.
    location: src/platform/compose/mcp-host/Containerfile:21
    severity: medium
  - summary: "`scripts/worktree_sweep.py` reads DELETE for a closed-PR branch that names no station when the first station by name holding its Story key reads done and another holder does not."
    evidence: >-
      2026-12-24. When `station_of` finds no station in a branch name, `ledger_status_for_branch`
      (`scripts/worktree_sweep.py:922`) returns the status of the first station in `STATIONS` order that holds the key
      (`scripts/worktree_sweep.py:929-931`), and `verdict_for_remote_branch` reads DELETE for a closed pull request when
      that status is done (`scripts/worktree_sweep.py:1063-1066`). A scratch script over this tree's tickets found 17 of
      1152 keys where the first holder is done and another holder is not: 22-3, 22-4, 29-2, 33-2, 39-2, 40-1, 44-1,
      44-2, 44-4, 44-5, 44-6, 44-8, 44-9, 44-10, 44-11, 49-1 and 87-2. The holders that are not done read blocked,
      backlog, in-review and, for 87-2, dropped. For each of the 17, a made branch `<key>-planted` with a closed pull
      request and the ancestor test stubbed to false read DELETE; the script of `54b200ad`, loaded the same way, gave
      the same 17 keys and the same verdict. Under `--remote --execute` a DELETE row's branch is deleted on origin after
      `write_and_push_archive_twin` returns no error (`scripts/worktree_sweep.py:1375-1386`), so a wrong DELETE removes
      the branch; the function's docstring says a tag or `origin/main` then holds the tip (read, not run). None of the
      32 local and remote-tracking branch names in this clone names no station and carries one of the 17 keys; branches
      that exist only on GitHub were not listed. A fix would have to decide what a branch that names no station reads
      when the stations that hold its key disagree, and whether a dropped Story counts as not done.
    location: scripts/worktree_sweep.py:929
    severity: high
---

# 89.1 result

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`, the scan. It lives in Doctor's live-tree half. "The tree as it stood" is `54b200ad`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a scan of tracked Python for a literal equal to a roster list fails on the tree as it stood and names each of the eight copies | `T:140` finds the copies in one file, `T:151` compares them with the table `KEPT` (`T:39`) | the first version of `T`, its table empty, before any other file changed: `pixi run --frozen -e pyforge-doctor python -m pytest T -q` | `1 failed`, exit 1, 59 findings, the eight copies among them |
| the same, with the finished scan | the same | a scratch script that gives `problems` the `*.py` files of `54b200ad`, once with an empty table and once with the finished one | empty table: 59 findings. Finished table: 10 findings, which are seven of the eight, `scripts/chain_currency_sweep_check.py:50`, marshal's `core/spec_deps.py:45` and doctor's fallback. The eighth, django-pyforge's `events/constants.py`, is a kept copy |
| it passes after | the readers listed below | `T` | `25 passed`, exit 0 |
| each copy that stays is held to the roster by a test that fails when the copy is changed | `KEPT`: 39 files, 55 copies | a scratch script that renames one name in each kept copy in turn, in memory, and runs the scan on that file; and `T:217` on a made-up file for each list | `55 kept copies changed one at a time, 0 not reported` |
| doctor's fallback holds the roster's four guild Dreams | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:113`, held by its row in `KEPT` | the finished scan over `54b200ad` | `chain.py: KEPT names 1 of the roster's guild_dreams and the file holds 0`; `T` passes on this branch |
| the suites of each package touched exit 0 | doctor, steward and marshal; core and the testing kit, whose tests read the workflow | see Checks | in the first fix round, on a tree that held the image gate, doctor's package half, steward's two suites, core and the testing kit exited 0; marshal exited 0 before the first review; the second fix round ran no whole suite, and neither fix round ran doctor's live-tree half whole |

### Where each reader takes the list

- From `docs/governance/guild-roster.json`: `scripts/coverage_gate.py`, `scripts/chain_currency_sweep_check.py`.
- From `pyforge.core.roster`: `scripts/worktree_sweep.py` (sorted by name) and `docs-site/scripts/verify_claims.py`, which both put core's `src/` on the path already; steward's `frames.py`, `preflight_budget.py` and `workspace.py`; marshal's `dispatch_verify.py` and `core/spec_deps.py`.
- Kept in django-pyforge's `events/constants.py`: its `pyproject.toml` declares no dependency on pyforge-core, and the mcp-host image copies `django_pyforge` without core's source (`src/platform/compose/mcp-host/Containerfile:21`).

`chain_currency_sweep_check.py` and `core/spec_deps.py` were not among the eight. The first spells the names as `pyforge-<name>`, the second as one string joined by `|`.

Marshal's `test_coverage_gate_slugs_match_the_script` read the literal out of `coverage_gate.py`. It now runs the script for its `STATIONS`.

### The order each reader has now

The first independent review of this Story failed it. `scripts/worktree_sweep.py` had taken the roster's order, and `ledger_status_for_branch` gives a branch that names no station the status of the first station that holds its Story key; the review found five such branch names that read DELETE and had read INSPECT at `54b200ad`. `STATIONS` is now the roster's names sorted (`scripts/worktree_sweep.py:123`), and `tests/scripts/test_worktree_sweep.py:227` holds the order for each pair of stations, with the key held in different states.

- Red on `d402ec08`: `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_worktree_sweep.py -q -k first_station_by_name` printed `AssertionError: ('atlas', 'herald', 'blocked', 'done')`, DELETE where INSPECT was expected, `1 failed, 104 deselected`, exit 1.
- The same test against the script of `54b200ad`, loaded by a scratch script: `1 passed`, exit 0.
- After the change, the whole file: `105 passed`, exit 0.

A scratch script (`compare_sweep.py`) loaded the script of `54b200ad` and this branch's, both over this tree's tickets. The station maps came in the same order with the same content, `flat_ledger` (1152 keys) and `live_dispatch_branches` were equal, and for 32256 made branch names and 32 local and remote-tracking ones `station_of`, `story_key_of`, the ledger status and the verdict for a closed, merged, open and absent pull request did not differ (the ancestor test stubbed to false, with no branch checked out, none live and no protected prefix passed in). Branches that exist only on GitHub were not compared.

Each reader this Story changed, from a second scratch script (`compare_readers.py`) and `git grep`:

| Reader | Order against `54b200ad` | What depends on it |
| --- | --- | --- |
| `coverage_gate.STATIONS`, `chain_currency_sweep_check.STATIONS`, `frames.STATION_TOKENS` | the same values in the same order | a caller gets an equal tuple |
| `preflight_budget.STATION_TEST_TASKS`, `dispatch_verify._COVERAGE_GATE_STATION_SLUGS` | a frozenset before and after, equal | membership. `preflight_budget` no longer defines `STATION_TOKENS`; `git grep -w STATION_TOKENS` shows no importer of it from that module |
| `chain._CONSTITUTIVE_FALLBACK` | a frozenset before and after; this Story changes it from one name to four | membership, and two messages that print it through `sorted()` |
| `verify_claims.STATIONS` | differs: roster order | membership tests and the default of one parameter; the station sections are taken in the dossier's order. `--emit -` gave the same 2712 characters with the old file and the new |
| `spec_deps._STATION_NAMES` | differs: roster order | an alternation in one pattern. No name starts another, and `parse_deps_field` returned the same for 16143 lines (those of the planning files where a name stands before an id, and made ones), with no station and with each of the eight |
| the pattern in steward's `workspace.py` | differs: roster order | two alternations; the two functions that use them returned the same for 312 branch names |
| `worktree_sweep.STATIONS` | the same again | the first station that holds a key |

The order is the base's, so the base's rule stands, with its fault. On this tree, for 17 of 1152 keys the first station by name that holds the key is done while another holder is not, and a branch that names no station, with a closed pull request and no earlier rule to keep it, reads DELETE on such a key. This Story does not change that; the second fix round filed it as `DW-doctor-89-1-3`.

### The other kept copies

- core's `roster.py`, the recorded copy;
- `chain.py`'s two fallbacks, for a roster that cannot be read;
- `scripts/bmad_v7_convert.py`, `bmad_v7_fold.py` (two copies) and `bmad_v7_verify.py`, the move tools the closure check set aside;
- 33 test files, where the list is the test's expected value or part of a roster written into a made-up tree. They stay typed, and the table holds them. Which of them could import core was not checked.

### What shapes the scan reads

The lists are the roster's top-level lists of two or more strings, eleven today. Each case below was tried with the station list in reverse order (`T:211`).

| Read | Not read |
| --- | --- |
| a tuple, a list, a set, a `frozenset({...})` | the list with one name missing |
| the keys of a dict | the list with one name more |
| one string split at run time on spaces or on commas | two halves joined with `+` |
| one string of names joined by `\|` | `dict(name=...)` keywords |
| the names as `pyforge-<name>` | a list of pairs |
| the whole list with a second tuple added to it | the members of a class |

A string's words are its runs of letters, digits, `_` and `-`, and it is read when the names are all of them. Each pattern form below was tried, `N` standing for the station names joined by `|`.

- Read: `N`, `(N)`, `^(?:N)$`, `(N)/`, `/(N)/`, `(N).*`, `(?=N)`, the `pyforge-` names in a group, and an f-string whose literal part holds `(N)`.
- Not read: `-(N)`, `(N)-`, `-(N)-(\d+)-(\d+)` (the form in steward's `workspace.py`), `\b(?:N)\b`, `(N)\s+`, `(N)\d`, `(?<![\w-])(N)`, `(?P<station>N)`, `(?i:N)`, `pyforge-(?:N)`, `dispatch/(N)`, `(N)\.md`, `(N){2}`, and an f-string that joins the names at run time.

So a hand-typed copy inside the `-(N)-...` forms that `workspace.py` and `worktree_sweep.py` build would not be reported; one inside the `(N)/` form would.

It reads files that git tracks and whose name ends in `.py`. It does not read other languages, or the two tracked Python scripts with no suffix, `scripts/bmad-loop-worktree` and `scripts/container-gates`; the scan's `problems`, called on the text of those two, returned nothing.

### What runs the scan, and what that costs

The workflow `.github/workflows/pyforge-station-tests.yml` lists `**/*.py` under both `on.pull_request.paths` and `on.push.paths`, `doctor_live_paths` holds `'*.py'`, and steward's trigger map declares that input. Before the declaration that test failed (exit 1), naming the scan.

Of the 3527 tracked `*.py` files, 157 match no `on.push.paths` entry of `54b200ad` as steward's local matcher reads it, and the same 157 match no `on.pull_request.paths` entry of it; 149 of them are under a `tests/` folder. Run through the `changes` step, as a push and as a pull request, each of the 157 fires `doctor_live` and no other station job. A scratch script (`cost.py`), run in the second fix round, printed these figures.

For a change to one of the 155 of them that the same matcher finds under `**/*.py`, the new trigger costs:

- on a pull request, the `changes` job and `doctor-live-test`, Doctor's whole live-tree half, in two shards for a diff of one such file;
- on a push to main, those two and `guild-container`, which builds the image with docker and with podman. That job's `if:` reads no output of `changes` (`.github/workflows/pyforge-station-tests.yml:2003`), so it builds unless a pause variable is set;
- on a push to main, the new run also cancels a run in progress on main (`.github/workflows/pyforge-station-tests.yml:193-195`; read in the workflow, not run).

Two of the 157, `build-locally.py` and `test-recipes.py` at the repository root, do not match `**/*.py` as steward's local matcher reads it: `_glob_to_regex` (`src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py:299`) keeps the `/` of `**/` as a character the path must hold. The `changes` step fires `doctor_live` for both. Whether GitHub starts the workflow for a change to one of those two alone was not checked. Steward's trigger-map test matches `on.pull_request.paths` against one representative file for each read (`src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2680`), and it passes.

### A gate on the image job, built and reverted

The first fix round added a gate (`a5cd8f08`, `33c9d28b`): the `changes` step wrote `guild_image`, and `guild-container` did not build on a push that the step judged to change nothing but Python under `tests/` folders. The second independent review failed the Story on it, and the two commits are reverted (`d9c6d7c9`, `96c0280f`). `git diff d402ec08 HEAD` over the workflow, `test_station_tests_trigger_map.py` and `test_station_tests_shard_counts.py` prints nothing. `docs/reference/github-workflows.md` was regenerated after the revert and did not change.

The gate read `HEAD~1...HEAD`, and a push can hold several commits. The second review showed this by running the step in made repositories. Its script, run again in the second fix round on the workflow of `6f742929`, printed `guild_image` false for a two-commit push (a script, then a test file) and for a three-commit push (`pixi.lock`, a package source file, then a test file). The message of commit `6f742929` says the gate "reads one push's own diff". That is false: it read the last commit's diff.

The station outputs of the `changes` step take the same base on a push (`.github/workflows/pyforge-station-tests.yml:276`; the same text is at line 274 of `54b200ad`): in the two-commit case `core` also read false, though the first commit edits a script. Narrowing when the image job builds is a change to steward's workflow (`docs/governance/ci-surfaces.yaml` names `pyforge-steward` as owner of `station-tests.guild-container`) and belongs in a Story of its own.

### The deferred-work row

The row `DW-doctor-89-1` said four literals outside the test folders hold the eight names and more. There are five: `scripts/bmad_v7_fold_guild.py:78` was missing (a scratch `ast` pass over 1625 files, strings included, prints those five and core's `exit_domains.py:33`). The `deferred:` entry above is corrected. The intake script appends blocks and matches one by a fingerprint of its summary and location, so the two rows this branch had added to the ledger were taken out and written again by `python scripts/deferred_work_intake.py --fix --project doctor` (exit 0, `ingested 2 spec-frontmatter deferral(s)`, ids `DW-doctor-89-1` and `DW-doctor-89-1-2`). `git diff d402ec08` over the ledger shows the first row's text and fingerprint changed, the second row as it was, and a third row added.

`DW-doctor-89-1-3` (severity high) records the sweep's first-station fallback: `ledger_status_for_branch` (`scripts/worktree_sweep.py:922`) gives a branch that names no station the first holder's status, so a closed-PR branch reads DELETE on 17 of 1152 keys although another holder is not done. A scratch script (`keys.py`) printed the same 17 keys and the DELETE verdict for this head and for the script of `54b200ad`. The second fix round filed it with the same intake command (exit 0, `ingested 1 spec-frontmatter deferral(s)`).

## Checks

Each verdict is the command's exit code, in this worktree, on 2026-12-24.

### Second fix round

Run one at a time at head `c441b88e`; the commits after it change this file. None was red.

- Steward's `test_station_tests_trigger_map.py`, alone: exit 0, 69 passed.
- `tests/scripts/test_worktree_sweep.py`: exit 0, 105 passed.
- The scan, alone: exit 0, 25 passed.
- `tests/scripts/test_station_tests_shard_counts.py`: exit 0, 5 passed.
- `deferred-work-check`: exit 0.
- `lint-types`: exit 0.
- `scripts/ci_surface_gates.py --check`: exit 0.
- `docs-github-workflows`: exit 0, the page unchanged; `-- --check`: exit 0.

No whole suite, `detectors-ci`, `spec-surface` run or `docs-currency` run was made in this round.

### First fix round

These ran on a tree that held the image gate. The red ones are first.

- `detectors-ci`: exit 1, on three rows. `ticket-trace`: steward Story 173.1's record does not name STEWRD-CAP-15; this branch changes no file of steward's initiative. `spec-surface` and `docs-currency`: below.
- `scripts-lib-test`: exit 1, 1 failed, 1755 passed, 3 skipped. The failed test runs `ticket-trace` and stops on the same steward line.
- `deferred-work-check`: exit 0.
- `lint-types`: exit 0.
- The scan, alone: exit 0, 25 passed. Steward's `test_station_tests_trigger_map.py`, alone: exit 0, 70 passed.
- `pyforge-doctor-test`: exit 0, 3517 passed.
- `pyforge-steward-test`: exit 0 (3023 passed, 3 skipped; 33 passed). `pyforge-steward-live-test`: exit 0 (2624 passed, 4 skipped; 75 passed).
- `pyforge-core-test`: exit 0 (648 passed, 1 skipped; 2306 passed).
- `pyforge-testing-kit-test`: exit 0 (220 passed; 58 passed).
- Herald's `test_built_site_tests_install_first.py`, `test_one_generator.py` and `test_verify_claims_emit.py`: exit 0, 49 passed, 28 skipped.
- `pyforge-doctor-scripts-test` in `pyforge-ci`: exit 0, 2638 passed, 134 skipped.
- `scripts/ci_surface_gates.py --check` and `--render --dry-run` (which named no file to render): exit 0.
- `docs-github-workflows -- --check`: exit 0.

In that round `spec-surface` named four files of this Story: `scripts/coverage_gate.py` for `coverage-gate-independence` (fail), and, as `drift-presumed` warnings, `scripts/chain_currency_sweep_check.py` and the scan for `pyforge-doctor`, and `preflight_budget.py` for `pyforge-core`. Its other failing lines named mason and warden files this Story did not change.

In that round `docs-currency` listed five authored pages for a file this Story changed: `docs/how-to/manage-worktrees-with-bmad.md` (`worktree_sweep.py`, `workspace.py`), `docs/how-to/recipe-testing-and-builds.md` (the workflow), `docs/how-to/reconcile-spec-surface.md` and `docs/how-to/run-a-deferral-burn-down.md` (`chain.py`), and `docs/how-to/work-from-a-fresh-clone.md` (`workspace.py`). Its one stale generated page was `docs/reference/roadmap.md`, which this branch does not regenerate.

Marshal's two suites exited 0 before the first review and were not run again: neither fix round changes a file of marshal's. `pyforge-doctor-live-test` was not run whole in either fix round. Before the first review it exited 1 on the ticket-store lock (1 failed, 1679 passed), and the failing file passed alone.

Not run: the full `pr-preflight`; `src/platform/tests` (no file under `src/platform/` or `django-pyforge` changed); the rest of herald's suites; the suites of atlas, mason, scribe and warden; the workflow itself on GitHub; an image build.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `d402ec08`: FAIL, on one major finding. `scripts/worktree_sweep.py` read the station list in the roster's order where it had been typed in alphabetical order, and the script takes the first station that holds a Story key, so five branches that read INSPECT at the base read DELETE. Three minor findings: a count one short, a sentence that said more than the scan reads, and a path filter that also starts container image builds.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `6f742929`: FAIL. It found the delete verdicts the base's again (263,379 made branch names, none differing), the new test red without the sort, and no other reader depending on order. It failed the Story on a gate the round had added to the station-tests workflow at the lead's request: the gate decided whether to build an image from the last commit's diff, where a push can hold several commits, so a push that changed a lock, a package and then a test built no image.

Verdict: FAIL

Third independent review, 2026-12-24, by another session, read-only, on `8c6f5927`: PASS, with one minor finding, a citation two lines off, corrected in `3a6e54e4`. The gate's two commits were reverted, and the review found the workflow and the two test files equal to what they were before it, nothing of the gate left, the sweep's fix standing, and the row `DW-doctor-89-1-3` true: for 17 of 1,152 Story keys the first station by name reads `done` while another holder does not, at the base as well as now.

Narrowing the image job's trigger, and the workflow step's reading of the last commit alone on a push of several, are steward's to change in a Story of their own.

Verdict: PASS

---
title: "the compiled skill and the seed template say what the code does"
ticket: 3
status: in-review
---

# 142.3 result

The paths are short. `SKILL.md` and `contracts` are `SKILL.md` and `references/full-cli-contracts.md` in `.agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/`. `P` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/` and `F` is its `seed/templates/files/`. `T` is `src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py` and `U` is `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py`. The scripts named without a folder (`named.py`, `planted.py`, `reverted.py`, `old_text.py`, `probe_land.py`, `below.py`, `compare_sigs.py`, `verb_writes.py`, `write_table.py`) are in this lane's scratch folder, outside the repository. "Before" is the text at 465ce534; "at the review" is the text at 47b65a11; "at the second review" is the text at 97186aee.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-313: the skill gives both causes of the park and the condition that ends it, as `PARKED_REASON` gives them | `SKILL.md:128`, `contracts:134` | T `:340`, against `T:134`, which reads `PARKED_CODE` and `PARKED_REASON`; T `:424`, `:432` | before: 4 facts missing in `SKILL.md` and 4 in `contracts`; now: 0 and 0 |
| the skill calls parked the verbs the parser marks `[parked]` | `SKILL.md:128`, `contracts:134` | T `:340`, against `T:126`; T `:472` | exit 0; `planted.py` names each of six planted lists |
| MARSHL-CAP-313: the skill says a session's result is in the plan or the result file | `SKILL.md:125`, `contracts:57` | read against `P` `core/dispatch.py:239` and `core/dispatch_harness_done.py:381`; `git grep -n "worktree plan's frontmatter" -- .agents/skills/pyforge-marshal/0.1.5` | exit 1, no line |
| the skill names the verbs it left out | `SKILL.md:131` to `:134`, `contracts:207` to `:303` | T `:349`, against `T:118`, which reads the parser; T `:478` | before: 14 verbs with no row and 14 with no paragraph; now: 0 and 0 |
| a verb or a sub-verb the parser has not is named | `T:191`, `:209` | T `:510`; `planted.py` | exit 0; each of seven planted names is reported |
| the cited lines land on the names they cite | `SKILL.md:36`, `:175`, `:255`, `:256` | T `:297`, T `:521`, T `:387`; `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py:124` | before: 4 citations named, `pyproject.toml:L53` twice and `L57` twice; now: none |
| the body fits skill-check's limits | `SKILL.md` | T `:361`; T's `body_size` | exit 0; 395 lines of 500, 4284 tokens of 5000 |
| the source commit is in this repository | `metadata.json:9`, `provenance-map.json:6` | `git cat-file -e 07080201fade6557def889ec5a8af91ed36ad666^{commit}`; `git log -1 --format=%H -- src/shared/packages/pyforge-marshal/src` | exit 0; the same commit when the row was written, and marshal Story 142.5 changed the source after it. The commit named before, `ea2538589c`: `could not get object info` |
| the extract at that source against `provenance-map.json` | `provenance-map.json` | `skf-extract-public-api.py --mode full` with the brief, then `compare_sigs.py` | exit 0; 167 exports in both, the same lines; one signature differs in the blanks around `=` (`run_preflight`) |
| the seed templates name the result file beside the plan | `F` `dream-first-workflow.md.j2:7`, `tiers.md.j2:4` | U `:147` | before: exit 1, 2 failed; now: passed |
| the seed templates name the skill that writes the spec and what marshal runs | `F` `dream-first-workflow.md.j2:3`, `:11`, `portability-contract.md.j2:5` | U `:155`, `:167`; `git grep -n "docs/dreams" -- src/shared/packages/pyforge-marshal/src ':(exclude)*/seed/*'` | before: exit 1, 3 failed; now: passed; the search prints `cli/challenge.py:84` and `core/dispatch_reverify.py:98` |
| no seed template names a station of this repository | `F` `tiers.md.j2:3`, `portability-contract.md.j2:17` | U `:159` | at the review: exit 1, `Herald` in both; now: passed |
| the README's verb table says which factory verbs are parked | `src/shared/packages/pyforge-marshal/README.md:44` | read against `marshal factory --help` | `spin`, `attach` and `resume` start `[parked]` |
| marshal's two suites | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | at e53dbc73, one after the other: exit 0, 14581 passed, 17 skipped, then 27 passed, 4 skipped; exit 0, 757 passed. NOT VERIFIED at the head: not run after the review |

The writes of each verb the skill describes, read from the code: a branch created, moved or deleted, a merge, a push, a pull request, a commit, a session started. The number beside a verb is the line of its paragraph in `contracts`. "The same" is the verb of the row above.

| Verb | Write | File:line, under `P` |
| --- | --- | --- |
| `status`, `homes`, `check` (`:7`, `:20`, `:24`) | none | no such call in `cli/status.py`, `core/status.py` and `cli/check.py`; `cli/init.py` has three, in `run_init` and `run_teardown` |
| `seed init` (`:28`) | a repository, by `git init`, in a folder that has none; no commit | `seed/verbs/init.py:327` |
| `seed check`, `adopt`, `update`, `accept`, `kit`, `explain`, `version` (`:28` to `:41`) | none; `update` clones the repository into a temporary folder | `seed/engine/copier.py:243` |
| `factory dispatch`, the launch (`:48`) | creates the worktree and the story branch from `origin/main` | `cli/dispatch.py:1766` |
| the same | starts the build session | `cli/dispatch.py:4001` |
| the same | starts the detached supervisor | `cli/dispatch.py:4129` |
| the same | with its switches on, starts a paid `readiness` review session first (`:164`) | `cli/dispatch.py:3798`, `cli/challenge.py:722`, `adapters/challenge_harness.py:280` |
| the same | a file that is `built`: no session; the calling process verifies and lands it | `cli/dispatch.py:3704`, `:1476` |
| the supervisor of a dispatch (`:63`) | commits on the story branch: the checkpoint of an idle session | `dispatch_supervisor/__main__.py:2865`, `core/worktree_checkpoint.py:63` |
| the same | commits what a finished session left, or a blocked one, or a repair session | `dispatch_supervisor/__main__.py:1745`, `:1002`, `:266` |
| the same | commits ruff's fixes, `environment.yaml`, a repeated frontmatter key | `core/dispatch_ruff_format.py:234`, `core/dispatch_environment_yaml.py:77`, `core/dispatch_spec_frontmatter.py:411` |
| the same | commits the follow-up bullets (`:95`) and the `retro(cfe):` files, both in the verification | `dispatch_verify.py:577`, `core/dispatch_cfe_commit.py:249` |
| the same | pushes the story branch before it verifies | `dispatch_supervisor/__main__.py:2284` |
| the same | with `verify_fix_loop` on, starts one repair session | `dispatch_supervisor/__main__.py:1469` |
| the same | after a repair session, commits memlog lines and surface stamps on the story branch | `dispatch_supervisor/__main__.py:1609`, `:1179`, `dispatch_land.py:783`, `:849`, `:917` |
| the same | with `preserve_refs` on, makes a snapshot commit and a `preserve/` tag, and pushes the tag | `core/dispatch_preserve.py:116`, `:141`, `dispatch_supervisor/__main__.py:439` |
| the landing of a dispatch (`:75`) | commits a follow-up review row on the story branch | `dispatch_land.py:1497` |
| the same | pushes the story branch | `dispatch_land.py:1840` |
| the same | opens or updates the pull request, labels it, makes it a draft or ready, notes a CI pause in it | `dispatch_land.py:1900`, `:1910`, `:1938`, `:1918`, `:2111`, `:2155`, `:138` |
| the same | commits memlog lines and surface stamps on the story branch and pushes it | `dispatch_land.py:783`, `:849`, `:917`, `:941` |
| the same | merges the pull request; deletes the branch where `landing_branch_retirement` is on | `dispatch_land.py:2205`, `:1613` |
| the same | marks the file `done`: a commit pushed to `origin/main` | `dispatch_land_finalize/__main__.py:561`, `dispatch_land.py:1326` |
| the same | fast-forwards the primary checkout | `dispatch_land_finalize/__main__.py:584`, `cli/land.py:1560` |
| the same | the `deferred-work-ledger.md`: a commit pushed to `origin/main` | `dispatch_land_finalize/__main__.py:412` |
| the landing after a refused merge (`:88`) | merges `origin/main` into the story branch, pushes it, merges the pull request | `dispatch_land_heal.py:396`, `:422`, `:433` |
| the same | or merges the story branch into the local `main`, pushes `main`, closes the pull request, deletes the local branch | `dispatch_land_heal.py:459`, `:464`, `:469`, `:475` |
| `factory dispatch-attach`, `dispatch-resume` (`:153`) | start the supervisor again, with the writes of the supervisor and the landing | `cli/dispatch.py:4193`, `:4451`, `:4538` |
| `factory checkpoint` (`:160`) | one local commit in the dispatch worktree, or in the loop home | `cli/checkpoint.py:58`, `:89` |
| `factory drain`, `factory dispatch --stories` (`:121`, `:115`) | the launch of a dispatch for each story, with the writes above | `cli/dispatch.py:6359` |
| `factory drain` alone | a review session for an open follow-up review row, by the same call; the rows join the backlog at `:5874` | `cli/dispatch.py:6359` |
| the same | starts the campaign supervisor | `cli/dispatch.py:7107`, `:6742` |
| `factory spin`, `attach`, `resume` (`:134`) | none: they refuse while parked | `cli/spin.py:1123` |
| `factory challenge` (`:164`) | starts a paid review session; `--audit` one for each review; no commit | `cli/challenge.py:722`, `:1032`, `adapters/challenge_harness.py:280` |
| `factory challenge resolve` (`:164`) | none | `cli/challenge.py:1096` |
| `context`, its six sub-verbs (`:192`) | none | no such call in `cli/context.py`, `cli/context_bootstrap.py`, `adapters/scribe_cli.py` and `adapters/substrate_store.py` |
| `deploy land-story` (`:207`) | one merge commit, which becomes the tip of the local `main`; no pull request, no push | `cli/deploy.py:1228`, `adapters/vcs_git.py:1396` |
| `deploy batch-pr` (`:207`) | opens or updates the pull request and labels it | `cli/deploy.py:2012`, `:2016`, `:2057` |
| `deploy reconcile-completions` (`:207`) | for each mark, a commit pushed to `origin/main` | `cli/deploy.py:2270` |
| `init` (`:214`) | creates the worktree and, where there is none, the branch `loop/<slug>` from the local `main` | `cli/init.py:760` |
| `preflight` (`:218`) | none | as `homes`; `adapters/mcp_stdio_probe.py:365` starts an MCP server, no session |
| `refresh` (`:224`) | fast-forwards `loop/<slug>` and pushes the branch it moved | `cli/refresh.py:342`, `:392` |
| `teardown` (`:228`) | removes the worktree and deletes the local `loop/<slug>` branch | `cli/init.py:2771`, `:2791` |
| `retire --execute` (`:236`) | deletes the listed local branches | `cli/retire.py:516` |
| `gate evaluate` (`:241`) | none | no such call in `cli/gate.py` |
| `land` (`:251`) | opens or updates the pull request and labels it; no push of the loop branch | `cli/land.py:960`, `:963`, `:994` |
| the same | merges the pull request | `cli/land.py:1130` |
| the same | commits the promoted deferred work in the root checkout; no push | `cli/land.py:1375` |
| the same | for each mark, a commit pushed to `origin/main` | `cli/land.py:1426` |
| the same | fast-forwards the loop home | `cli/land.py:1560` |
| `watch` (`:260`) | none; `git fetch origin` | `cli/watch.py:638` |
| `config` (`:264`) | none | no such call in `cli/config.py` |
| `adapters smoke` (`:268`) | creates a worktree and a branch, starts one model session, removes both | `cli/adapters.py:1880`, `:2101`, `:1939`, `:1943` |
| `adapters sync`, `conform`, `probe`, `matrix`, `models`, `entry-files` (`:268`) | none | the four calls of `cli/adapters.py` are those of `smoke` |
| `upstream`, `login`, `benchmark` (`:279`, `:285`, `:291`) | none | no such call in `cli/upstream.py`, `cli/login.py`, `adapters/oidc_pkce.py` and `cli/benchmark.py` |
| `preserve tag` (`:297`) | a snapshot commit that no branch holds, and one local tag | `cli/preserve.py:108`, `:126` |
| `preserve push` (`:297`) | pushes the tags | `cli/preserve.py:263` |
| `preserve list`, `retire` (`:297`) | none | the three calls of `cli/preserve.py` are those of `tag` and `push`; none in `cli/preserve_retirements.py` |

- `write_table.py` stops where a cited line does not hold the call. `verb_writes.py` reads the syntax tree of each module under `P`, but the parked loop supervisor (`supervisor/`) and the two adapters that hold the git and the forge commands, and prints each such call with the function it is in; it printed 100 lines, and the "no such call" rows are read from them.
- Not in the table: run records, files written in a checkout, links, and a `git fetch` of `origin/main` (`cli/dispatch.py:1165`, `:4900`, `:5371`, `cli/refresh.py:528`, `cli/land.py:1555`, `dispatch_land.py:208`, `:1285`, `:1712`, `:2238`, `dispatch_supervisor/__main__.py:235`, `:2782`, `dispatch_land_finalize/__main__.py:161`, `:492`). A landing also makes and removes a throwaway worktree for its merge preview (`dispatch_land.py:255`, `:282`).

What the second review and this list corrected:

| Point | Text at the second review | Text now |
| --- | --- | --- |
| finding 1, `deploy land-story` | "merges a pull request" | `SKILL.md:131`, `contracts:207` |
| finding 2, the ledger commit of a landing | "writes no feed or ledger" | `SKILL.md:125`, `contracts:84`, `.agents/skills/pyforge-marshal/skill-brief.yaml:110` |
| the fast-forward of the primary checkout | not said | `contracts:81` |
| the memlog lines and the stamps | not said | `contracts:76` |
| `dispatch-attach`, `dispatch-resume` | "re-spawn its supervision" | `SKILL.md:127`, `contracts:153` |
| after a refused merge: the push of `main`, the closed pull request | not said | `contracts:88` |
| the supervisor's commits, its early push, its repair session, the pushed tag | not said | `contracts:63` |
| `factory checkpoint` | "never on a loop-home run" | `SKILL.md:127`, `contracts:160` |
| `factory drain`: the review sessions, more than one story for a station, what `--once` leaves out | "one story per station" | `contracts:124` to `:129` |
| `init`, `refresh`, `land`, `seed init` | the new branch, the push that follows a fast-forward, the loop branch and the ledger commit that are not pushed, `git init`: not said | `contracts:215`, `:225`, `:252`, `:255`, `:29` |

The points of the first review, with the code read for each:

| Point | Text | Code, under `P` |
| --- | --- | --- |
| F1, `land` keeps the loop branch | `contracts:253`, `SKILL.md:133` | `cli/land.py:362`, `:487`, `:1072`, `:1091`, `:1135`, `:1198` |
| F1, `retire` | `contracts:236` | `cli/retire.py:307` |
| F2, F4, `teardown` | `contracts:228`, `SKILL.md:132` | `cli/init.py:2697`, `core/teardown_preserve.py:47`, `cli/deploy.py:365` |
| F3, `gate evaluate` | `contracts:241` | `core/gate.py:923`; `git grep -n "classify_review_tier(" -- src/shared/packages/pyforge-marshal/src` prints one call, `cli/gate.py:773`, and the definition; the record at `cli/gate.py:1213`; `.agents/skills/bmad-agent-dev/customize.toml:96` |
| F5, `factory dispatch` on a file that is built | `contracts:103` | `core/dispatch_harness_done.py:195`, `:259`, `dispatch_land.py:1379`; `probe_land.py` |
| F6, the verdict line | `contracts:109` | the rule of Story 142.5; see the last list |
| F7, `preflight` | `contracts:218`, `SKILL.md:132` | `cli/init.py:1758`, `:1913` |
| F8, `watch` | `contracts:260` | `cli/watch.py:638` |
| F9, `preserve push --pending` | `contracts:297` | `list_pending_preserve_refs` in `src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py:815` |
| F10, `adapters` | `contracts:268`, `SKILL.md:134` | `cli/adapters.py:2309` |
| `login --pkce` | `contracts:285` | `adapters/oidc_pkce.py:156`, `:202` |

`probe_land.py` calls `should_take_harness_done_land_only` and `ticket_landability_findings` with each status. It printed:

```text
built | lands without a session: True | landing refused: [] | after a follow-up review: []
done | lands without a session: True | landing refused: ['MRS-DISP-072'] | after a follow-up review: []
in-review | lands without a session: False | landing refused: [] | after a follow-up review: []
ready-for-dev | lands without a session: False | landing refused: ['MRS-DISP-072'] | after a follow-up review: ['MRS-DISP-072']
followup_review_recommended: true | last run was one: False | lands without a session: False
followup_review_recommended: true | last run was one: True | lands without a session: True
```

Red runs, `.pixi/envs/pyforge-marshal/bin/python -m pytest <file> -q -p no:cacheprovider`, with the tests written and the text as it stood:

| File | Text | Exit | Failed | Last line |
| --- | --- | --- | --- | --- |
| T | before | 1 | `test_every_src_citation_of_the_active_skill_resolves`, `test_the_active_skill_describes_the_loop_homes_as_parked`, `test_the_active_skill_describes_every_verb_of_the_parser` | 3 failed, 17 passed |
| U | before | 1 | `test_a_template_that_names_the_plan_names_the_result_file_beside_it` (2), `test_no_instruction_template_names_the_spec_skill_v7_retired` (2), `test_the_dream_first_template_says_what_marshal_runs_and_who_writes_the_spec` | 5 failed, 23 passed |
| T and U | at the review | 1 | `test_no_template_names_a_station_the_seeded_repository_has_not` | 1 failed, 66 passed |

The checks T got after the review, each taken out in memory by `reverted.py`:

| Taken out | Exit | Last line |
| --- | --- | --- |
| nothing | 0 | 40 passed |
| a named verb or sub-verb the parser has not | 1 | 7 failed, 33 passed |
| a list or a head of parked verbs that is not the parser's | 1 | 6 failed, 34 passed |
| a line of a fenced block that calls a verb parked | 1 | 2 failed, 38 passed |
| a cited range that starts or ends on a blank line | 1 | 1 failed, 39 passed |

`planted.py` puts a fault into the skill's text of the tree, in memory, and runs T's checks on it: nothing for the tree, and one report for each of 14 faults, among them a row for a verb `frobnicate`, a paragraph that names `preserve purge`, `drain` in the lists of parked verbs, `resume` left out of them, and a citation of the blank line `cli/init.py:114`.

`old_text.py` runs T's helpers as they are now on the skill of 465ce534, read with `git show`, and on the skill of the tree. It printed:

```text
465ce534 {'park SKILL.md': 4, 'park contracts': 4, 'park lists': 0, 'verbs': 28, 'citations': 4, 'stale': 0}
tree {'park SKILL.md': 0, 'park contracts': 0, 'park lists': 0, 'verbs': 0, 'citations': 0, 'stale': 0}
```

Green runs, the same pytest command:

| File | At | Exit | Last line |
| --- | --- | --- | --- |
| T | 2dffc4d0 | 0 | 40 passed |
| `tests/meta/test_skf_domain_skill.py` | 2dffc4d0 | 0 | 10 passed |
| `tests/meta/test_public_contract.py` | 2dffc4d0 | 0 | 33 passed |
| U | edccff9a | 0 | 29 passed |
| `tests/unit/test_seed_templates_manifest.py` | edccff9a | 0 | 27 passed |
| `tests/unit -k seed` | d514ec71 | 0 | 2201 passed, 8734 deselected |

`git diff --stat edccff9a 2dffc4d0` names four files: this result file, `SKILL.md`, `contracts` and `skill-brief.yaml`.

Gates, each `pixi run --frozen -e pyforge-guild <task>` unless another command is given:

| Command | At | Exit |
| --- | --- | --- |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources ticket-trace` | the head | 2, one finding: 2 ids that the result file of 142.5 does not name (`MARSHL-CAP-314`, `MARSHL-REQ-267`); 142.3 is not in it |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources deferred-work` | the head | 0 |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources home-path-citations` | the head | 2, one finding: a home path at line 83 of the result file of 142.5; 142.3 is not in it |
| `lint-types` | 2dffc4d0 | 0 |
| `skill-lock-check` | 2dffc4d0 | 0 |
| `python scripts/v6_planning_path_check.py` | 2dffc4d0 | 0 |
| `bmad-estate-check` | edccff9a | 0 |
| `python scripts/deferred_work_check.py` | edccff9a | 0 |
| `docs-currency-check` | edccff9a | 2, three pages: `docs/reference/roadmap.md`, `docs/reference/station-cheat-sheet.md`, `docs/how-to/monitor-the-fleet.md` |
| `llms-full-check` | edccff9a | 1, one finding: `markdown-it-py` is not in the catalog; `pixi.toml` and the catalog are not in this Story's commits |
| `.pixi/envs/pyforge-steward/bin/python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider` | edccff9a | 0, 72 passed |
| `.pixi/envs/pyforge-marshal/bin/marshal seed check --repo-root . --format json`, before the first template change and after the last | edccff9a | 0 and 0; `cmp` of the two reports exits 0 |

`docs-currency` page this Story makes stale: `docs/reference/roadmap.md`, whose generator reads the ticket tree. Whether it was stale at 465ce534 was not checked.

Not run or not verified:

- Marshal's two suites after the review: the lead holds whole suites while another session's gate runs.
- `contracts:110` gives the rule of Story 142.5 on a line below the last review section. It is merged into this branch since, and `tests/unit/test_land_gate_reads_markdown.py` holds the rule.
- No test holds the sentences about writes. They were read against the code, and no verb that writes, pushes, merges or starts a session was run.
- `detectors-ci`, the full `pr-preflight` and `spec_surface_check.py`: the lane brief leaves them to the lead. The files of the skill, the three templates, `README.md` and `docs/foundry/tier3-readers.toml` changed, and their surface stamps are not written.
- `skf-update-skill` was not run. The skill, its reference, its brief, `metadata.json` and `provenance-map.json` were edited by hand at version 0.1.5.
- `teardown`, `retire --execute`, `land`, `adapters`, `upstream`, `login`, `benchmark` and `preserve` were not run.
- No repository was seeded with the changed templates by hand; `tests/unit -k seed` is what ran them.

## Review

Four rounds by one independent reviewer, who did not build the Story. The reports are in the scratch folder `review-142-3` of this effort.

- Round 1 ended with FAIL (code). The second part of this file answers it.
- Round 2, on `97186aee`, ended with FAIL (code) for two sentences on what `land-story` and a landing write. The builder then listed the writes of each verb from the code: the table above.
- Round 3, on `a7c86804`, ended with FAIL (code) for one sentence, on the branch `land-story` merges, with four minor points. The lead corrected all five and moved the one citation Story 142.5 displaced.
- Round 4, on `f234d4fe`, read these corrections and passed, with six minor points: three numbers in this file, the row on follow-up reviews in the table, the source commit `SKILL.md` names, and the condition of the commits after a repair session. The lead corrected them after that round; the pass does not cover those last edits.

| Finding of round 3 | What the lead did |
| --- | --- |
| 1, `land-story` merges the loop branch | `SKILL.md:131`, `contracts:207` |
| 2, the commits after a repair session | `contracts:69`, and a row in the table |
| 3, two cited lines that hold no call | the row cites the call, `cli/dispatch.py:6359` |
| 4, `checkpoint` and a run with no recorded session | `SKILL.md:127`, `contracts:160` |
| 5, the fast-forward moves the branch that is checked out | `contracts:81` |

- Verdict: PASS

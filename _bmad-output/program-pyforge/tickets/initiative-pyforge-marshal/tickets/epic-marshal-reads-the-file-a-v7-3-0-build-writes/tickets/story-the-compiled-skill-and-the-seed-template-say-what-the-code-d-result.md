---
title: "the compiled skill and the seed template say what the code does"
ticket: 3
status: in-review
---

# 142.3 result

The paths are short. `SKILL.md` and `contracts` are `SKILL.md` and `references/full-cli-contracts.md` in `.agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/`. `P` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/` and `F` is its `seed/templates/files/`. `T` is `src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py` and `U` is `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py`. The scripts named without a folder (`named.py`, `planted.py`, `reverted.py`, `old_text.py`, `probe_land.py`, `below.py`, `compare_sigs.py`) are in this lane's scratch folder, outside the repository. "Before" is the text at 465ce534; "at the review" is the text at 47b65a11.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-313: the skill gives both causes of the park and the condition that ends it, as `PARKED_REASON` gives them | `SKILL.md:128`, `contracts:102` | T `:340`, against `T:134`, which reads `PARKED_CODE` and `PARKED_REASON`; T `:424`, `:432` | before: 4 facts missing in `SKILL.md` and 4 in `contracts`; now: 0 and 0 |
| the skill calls parked the verbs the parser marks `[parked]` | `SKILL.md:128`, `contracts:102` | T `:340`, against `T:126`; T `:472` | exit 0; `planted.py` names each of six planted lists |
| MARSHL-CAP-313: the skill says a session's result is in the plan or the result file | `SKILL.md:125`, `contracts:58` | read against `P` `core/dispatch.py:239` and `core/dispatch_harness_done.py:381`; `git grep -n "worktree plan's frontmatter" -- .agents/skills/pyforge-marshal/0.1.5` | exit 1, no line |
| the skill names the verbs it left out | `SKILL.md:131` to `:134`, `contracts:164` to `:258` | T `:349`, against `T:118`, which reads the parser; T `:478` | before: 14 verbs with no row and 14 with no paragraph; now: 0 and 0 |
| a verb or a sub-verb the parser has not is named | `T:191`, `:209` | T `:510`; `planted.py` | exit 0; each of seven planted names is reported |
| the cited lines land on the names they cite | `SKILL.md:36`, `:175`, `:255`, `:256` | T `:297`, T `:521`, T `:387`; `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py:124` | before: 4 citations named, `pyproject.toml:L53` twice and `L57` twice; now: none |
| the body fits skill-check's limits | `SKILL.md` | T `:361`; T's `body_size` | exit 0; 395 lines of 500, 4216 tokens of 5000 |
| the source commit is in this repository | `metadata.json:9`, `provenance-map.json:6` | `git cat-file -e 07080201fade6557def889ec5a8af91ed36ad666^{commit}`; `git log -1 --format=%H -- src/shared/packages/pyforge-marshal/src` | exit 0; the same commit. The commit named before, `ea2538589c`: `could not get object info` |
| the extract at that source against `provenance-map.json` | `provenance-map.json` | `skf-extract-public-api.py --mode full` with the brief, then `compare_sigs.py` | exit 0; 167 exports in both, the same lines; one signature differs in the blanks around `=` (`run_preflight`) |
| the seed templates name the result file beside the plan | `F` `dream-first-workflow.md.j2:7`, `tiers.md.j2:4` | U `:147` | before: exit 1, 2 failed; now: passed |
| the seed templates name the skill that writes the spec and what marshal runs | `F` `dream-first-workflow.md.j2:3`, `:11`, `portability-contract.md.j2:5` | U `:155`, `:167`; `git grep -n "docs/dreams" -- src/shared/packages/pyforge-marshal/src ':(exclude)*/seed/*'` | before: exit 1, 3 failed; now: passed; the search prints `cli/challenge.py:84` and `core/dispatch_reverify.py:98` |
| no seed template names a station of this repository | `F` `tiers.md.j2:3`, `portability-contract.md.j2:17` | U `:159` | at the review: exit 1, `Herald` in both; now: passed |
| the README's verb table says which factory verbs are parked | `src/shared/packages/pyforge-marshal/README.md:44` | read against `marshal factory --help` | `spin`, `attach` and `resume` start `[parked]` |
| marshal's two suites | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | at e53dbc73, one after the other: exit 0, 14581 passed, 17 skipped, then 27 passed, 4 skipped; exit 0, 757 passed. NOT VERIFIED at the head: not run after the review |

What a verb deletes, pushes, merges, commits or starts, corrected after the review. The third column is the code read for the sentence:

| Point | Text | Code, under `P` |
| --- | --- | --- |
| F1, `land` | `contracts:207`, `SKILL.md:133` | `cli/land.py:362`, `:487`, `:1072`, `:1091`, `:1135`, `:1173`, `:1198`, `:1520`; the mark at `:1426` |
| F1, `retire` | `contracts:194` | `cli/retire.py:307` |
| F2, F4, `teardown` | `contracts:184`, `SKILL.md:132` | `cli/init.py:2697`, `core/teardown_preserve.py:47`, `cli/deploy.py:365` |
| F3, `gate evaluate` | `contracts:197` | `core/gate.py:923`; `git grep -n "classify_review_tier(" -- src/shared/packages/pyforge-marshal/src` prints one call, `cli/gate.py:773`, and the definition; the record at `cli/gate.py:1213`; `.agents/skills/bmad-agent-dev/customize.toml:96` |
| F5, `factory dispatch` on a file that is built | `contracts:73` | `core/dispatch_harness_done.py:195`, `:259`, `dispatch_land.py:1379`; `probe_land.py` |
| F6, the verdict line | `contracts:79` | the rule of Story 142.5; see the last list |
| F7, `preflight` | `contracts:174`, `SKILL.md:132` | `cli/init.py:1758`, `:1913` |
| F8, `watch` | `contracts:215` | `cli/watch.py:638` |
| F9, `preserve push --pending` | `contracts:252` | `list_pending_preserve_refs` in `src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py:815` |
| F10, `adapters` | `contracts:223`, `SKILL.md:134` | `cli/adapters.py:2309` |
| the landing of a dispatch | `contracts:60`, `SKILL.md:125` | `dispatch_land.py:1840`, `:1900`, `:2060`, `:2205`, `:1291` |
| `deploy reconcile-completions` | `contracts:164`, `SKILL.md:131` | `cli/deploy.py:2270` |
| `refresh` pushes `loop/<slug>` | `SKILL.md:132` | `cli/refresh.py:392` |
| `login --pkce` | `contracts:240` | `adapters/oidc_pkce.py:156`, `:202` |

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

Green runs, the same pytest command, at edccff9a (`tests/unit -k seed` at d514ec71):

| File | Exit | Last line |
| --- | --- | --- |
| T | 0 | 40 passed |
| U | 0 | 29 passed |
| `tests/meta/test_skf_domain_skill.py` | 0 | 10 passed |
| `tests/unit/test_seed_templates_manifest.py` | 0 | 27 passed |
| `tests/meta/test_public_contract.py` | 0 | 33 passed |
| `tests/unit -k seed` | 0 | 2201 passed, 8734 deselected |

Gates after the review, each `pixi run --frozen -e pyforge-guild <task>` unless another command is given:

| Command | Exit |
| --- | --- |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources ticket-trace` | 2, one finding: 2 ids that the result file of 142.5 does not name (`MARSHL-CAP-314`, `MARSHL-REQ-267`); 142.3 is not in it |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources deferred-work` | 0 |
| `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources home-path-citations` | 2, one finding: a home path at line 83 of the result file of 142.5; 142.3 is not in it |
| `lint-types` | 0 |
| `skill-lock-check` | 0 |
| `bmad-estate-check` | 0 |
| `python scripts/v6_planning_path_check.py` | 0 |
| `python scripts/deferred_work_check.py` | 0 |
| `docs-currency-check` | 2, three pages: `docs/reference/roadmap.md`, `docs/reference/station-cheat-sheet.md`, `docs/how-to/monitor-the-fleet.md` |
| `llms-full-check` | 1, one finding: `markdown-it-py` is not in the catalog; `pixi.toml` and the catalog are not in this Story's commits |
| `.pixi/envs/pyforge-steward/bin/python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider` | 0, 72 passed |
| `.pixi/envs/pyforge-marshal/bin/marshal seed check --repo-root . --format json`, before the first template change and at the head | 0 and 0; `cmp` of the two reports exits 0 |

`docs-currency` page this Story makes stale: `docs/reference/roadmap.md`, whose generator reads the ticket tree. Whether it was stale at 465ce534 was not checked.

Not run or not verified:

- Marshal's two suites after the review: the lead holds whole suites while another session's gate runs.
- `contracts:80` says that a line below the last review section that is a verdict, or looks like one, refuses the file, as the lead gave the rule of Story 142.5. The code of this branch does not hold it: `below.py` gives `evaluate_land_only_spec_gate` a file whose review section ends with `Verdict: PASS` and that has `Verdict: FAIL` under a later `## Notes`, and prints `FAIL below permitted`. The sentence is true once the fix round of Story 142.5 is merged.
- No test holds the sentences of the second table. They were read against the code.
- `detectors-ci`, the full `pr-preflight` and `spec_surface_check.py`: the lane brief leaves them to the lead. The files of the skill, the three templates, `README.md` and `docs/foundry/tier3-readers.toml` changed, and their surface stamps are not written.
- `skf-update-skill` was not run. The skill, its reference, its brief, `metadata.json` and `provenance-map.json` were edited by hand at version 0.1.5.
- `teardown`, `retire --execute`, `land`, `adapters`, `upstream`, `login`, `benchmark` and `preserve` were not run.
- No repository was seeded with the changed templates by hand; `tests/unit -k seed` is what ran them.

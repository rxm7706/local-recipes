---
title: "the compiled skill and the seed template say what the code does"
ticket: 3
status: in-review
---

# 142.3 result

The paths are short. `SKILL.md` and `contracts` are `SKILL.md` and `references/full-cli-contracts.md` in `.agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/`. `F` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/`. `T` is `src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py` and `U` is `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py`. The scratch folder is `/home/rxm7706/.cache/pyforge-w46/marshal-142-3/`. "Before" is the text at 465ce534.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-313: the skill gives both causes of the park and the condition that ends it, as `PARKED_REASON` gives them | `SKILL.md:128`, `contracts:94` | T `:260`, against `T:100`, which reads `PARKED_CODE` and `PARKED_REASON`; T `:335`, `:345` | before: 4 facts missing in `SKILL.md` and 5 in `contracts`; now: 0 and 0 |
| MARSHL-CAP-313: the skill says a session's result is in the plan or the result file | `SKILL.md:125`, `contracts:58` | read against `core/dispatch.py:239` and `core/dispatch_harness_done.py:381`; `git grep -n "worktree plan's frontmatter" -- .agents/skills/pyforge-marshal/0.1.5` | exit 1, no line |
| the skill names the verbs it left out | `SKILL.md:132`, `:133`, `:134`, `contracts:162` to `:236` | T `:267`, against `pyforge.marshal.cli.main.top_level_verbs()`; T `:353` | before: 14 verbs with no row and 14 with no paragraph; now: 0 and 0 |
| the cited lines land on the names they cite | `SKILL.md:36`, `:175`, `:255`, `:256` | T `:217`, T `:372`; `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py:124` | before: 4 citations named, `pyproject.toml:L53` twice and `L57` twice; now: none |
| the body fits skill-check's limits | `SKILL.md` | T `:279`; `named.py` | exit 0; 395 lines of 500, 4140 tokens of 5000 |
| the source commit is in this repository | `metadata.json:9`, `provenance-map.json:6` | `git cat-file -e a3cd7cb463064843c86f4e07e9c2f307ea4f068f^{commit}` | exit 0; the commit named before, `ea2538589c`: `could not get object info` |
| the extract at that source against `provenance-map.json` | `provenance-map.json` | `skf-extract-public-api.py --mode full` with the brief, then `compare_sigs.py` | exit 0; 167 exports in both, the same lines; one signature differs in the blanks around `=` (`run_preflight`) |
| the seed templates name the result file beside the plan | `F` `dream-first-workflow.md.j2:7`, `tiers.md.j2:4` | U `:145` | before: exit 1, 2 failed; now: passed |
| the seed templates name the skill that writes the spec and what marshal runs | `F` `dream-first-workflow.md.j2:3`, `:11`, `portability-contract.md.j2:5` | U `:153`, `:157`; `git grep -n "docs/dreams" -- src/shared/packages/pyforge-marshal/src ':(exclude)*/seed/*'` | before: exit 1, 3 failed; now: passed; the search prints `cli/challenge.py:84` and `core/dispatch_reverify.py:98` |
| the README's verb table says which factory verbs are parked | `src/shared/packages/pyforge-marshal/README.md:44` | read against `marshal factory --help` | `spin`, `attach` and `resume` start `[parked]` |
| marshal's two suites | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | at e53dbc73, one after the other: exit 0, 14581 passed, 17 skipped, then 27 passed, 4 skipped; exit 0, 757 passed. NOT VERIFIED at the head: not run after the last change of `contracts:70` to `:75` |

Red runs, `~/.cache/pyforge-w46/when-quiet-ends.sh .pixi/envs/pyforge-marshal/bin/python -m pytest <file> -q -p no:cacheprovider`, with the tests written and the text as it stood:

| File | Exit | Failed | Last line |
| --- | --- | --- | --- |
| T | 1 | `test_every_src_citation_of_the_active_skill_resolves`, `test_the_active_skill_describes_the_loop_homes_as_parked`, `test_the_active_skill_describes_every_verb_of_the_parser` | 3 failed, 17 passed |
| U | 1 | `test_a_template_that_names_the_plan_names_the_result_file_beside_it` (2), `test_no_instruction_template_names_the_spec_skill_v7_retired` (2), `test_the_dream_first_template_says_what_marshal_runs_and_who_writes_the_spec` | 5 failed, 23 passed |

After that red run T's check of a TOML citation was changed to look at each line of a range. `old_text.py` runs T's helpers as they are now on the skill of 465ce534, read with `git show`, and on the skill of the tree. It printed:

```text
465ce534 {'park SKILL.md': 4, 'park contracts': 5, 'verbs': 28, 'citations': 4, 'stale': 0}
tree {'park SKILL.md': 0, 'park contracts': 0, 'verbs': 0, 'citations': 0, 'stale': 0}
```

Green runs, the same command:

| File | Exit | Last line |
| --- | --- | --- |
| T | 0 | 20 passed |
| U | 0 | 28 passed |
| `tests/meta/test_skf_domain_skill.py` | 0 | 10 passed |
| `tests/unit/test_seed_templates_manifest.py` | 0 | 27 passed |
| `tests/meta/test_public_contract.py` | 0 | 33 passed |
| `tests/unit -k seed` | 0 | 2200 passed, 8734 deselected |

Gates, each `pixi run --frozen -e pyforge-guild <task>` unless another command is given:

| Command | Exit |
| --- | --- |
| `ticket-trace-check` | 2, one finding: 4 ids that the result files of 142.4 (`MARSHL-REQ-270`, `MARSHL-CAP-314`) and 142.5 (`MARSHL-REQ-267`, `MARSHL-CAP-314`) do not name; 142.3 is not in it |
| `python scripts/deferred_work_check.py` | 2, one finding: a bullet under `## Follow-ups` of the result file of 142.4 has no row in the ledger |
| `docs-currency-check` | 2, four pages: `docs/reference/roadmap.md`, `docs/reference/github-workflows.md`, `docs/reference/station-cheat-sheet.md`, `docs/how-to/monitor-the-fleet.md` (its stale source is `cli/status.py`). `git diff --name-only 465ce534 HEAD` lists no file that `docs_github_workflows.py` or `docs_station_cli.py` reads, and not `cli/status.py` |
| `llms-full-check` | 1, one finding: `markdown-it-py` is not in the catalog. `git diff --quiet 465ce534 -- pixi.toml docs/reference/library-llms-full.md` exits 0 |
| `lint-types` | 0 |
| `skill-lock-check` | 0 |
| `bmad-estate-check` | 0 |
| `python scripts/v6_planning_path_check.py` | 0 |
| `.pixi/envs/pyforge-steward/bin/python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider` | 0, 72 passed |
| `marshal seed check --repo-root . --format json`, before and after the template change | 0 and 0; `cmp` of the two reports exits 0 |

`docs-currency` page this Story makes stale: `docs/reference/roadmap.md`, whose generator reads the ticket tree. Whether it was stale at 465ce534 was not checked.

Not run or not verified:

- Marshal's two suites after the last change of `contracts:70` to `:75`. T and `tests/meta/test_skf_domain_skill.py` ran after it: exit 0, 30 passed.
- `contracts:73` says that no verdict line may stand below the last review section, as the lead gave the rule of Story 142.5. The code of this branch does not hold it: `below.py` in the scratch folder gives `evaluate_land_only_spec_gate` a file whose review section ends with `Verdict: PASS` and that has `Verdict: FAIL` under a later `## Notes`, and prints `FAIL below permitted`.
- `detectors-ci`, the full `pr-preflight` and `spec_surface_check.py`: the lane brief leaves them to the lead. The files of the skill, the three templates, `README.md` and `docs/foundry/tier3-readers.toml` changed, and their surface stamps are not written.
- `skf-update-skill` was not run. The skill, its reference, its brief, `metadata.json` and `provenance-map.json` were edited by hand at version 0.1.5.
- What the new verb paragraphs say was read in the code and in `--help`. `teardown`, `retire --execute`, `adapters`, `upstream`, `login`, `benchmark` and `preserve` were not run.
- No repository was seeded with the changed templates by hand; `tests/unit -k seed` is what ran them.

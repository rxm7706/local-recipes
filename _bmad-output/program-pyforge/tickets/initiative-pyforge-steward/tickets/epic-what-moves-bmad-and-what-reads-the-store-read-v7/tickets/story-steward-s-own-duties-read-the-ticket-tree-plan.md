---
title: "165.5: steward's own duties read the ticket tree"
type: chore
ticket: 5
created: '2026-12-12'
status: done
story: 165-5-steward-s-own-duties-read-the-ticket-tree
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/data/sprint-ledger-query.schema.json", "src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/marketplace_pages.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/five_tier.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/keys.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite_advance.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py", "src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py", "src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py", ".github/workflows/pyforge-station-tests.yml", "pixi.toml", ".dockerignore", "scripts/v6_planning_path_baseline.toml", ".agents/skills/bmad-sprint-ledger-query/SKILL.md", ".agents/skills/pyforge-steward/0.1.7/pyforge-steward/SKILL.md", ".agents/skills/pyforge-steward/0.1.7/pyforge-steward/provenance-map.json", "docs/foundry/marketplace/site/skills/mason/environment.html", "docs/foundry/marketplace/site/skills/mason/package.html", "docs/foundry/marketplace/site/skills/warden/scan.html", "src/shared/packages/pyforge-steward/README.md", "src/shared/packages/pyforge-steward/measures/measures.yaml", "src/shared/packages/pyforge-steward/pixi.toml", "src/shared/packages/pyforge-steward/src/pyforge/steward/fresh_clone.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py", "src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py", "src/shared/packages/pyforge-steward/tests/unit/test_dashboard_admin_and_htmx.py", "src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py", "src/shared/packages/pyforge-steward/tests/unit/test_keys_http_bridge.py", "src/shared/packages/pyforge-steward/tests/unit/test_marketplace_pages.py", "src/shared/packages/pyforge-steward/tests/unit/test_pages_duty.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_install_class_playbook.py", "src/shared/packages/pyforge-steward/tests/unit/test_steward_names_one_skill_root.py", "src/shared/packages/pyforge-steward/tests/unit/test_story_52_1_consume_sidecar.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_advance.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_fetchers_fail_open.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - scripts/v6_planning_path_check.py
  - scripts/bmad_v7_verify.py
warnings: []
deferred:
  - summary: >-
      Core's TicketRow carries no `after` and no description, so the ledger query reads each epic's `[[entry]]` table itself beside `ticket_tree.read_statuses`.
    evidence: |-
      2026-12-16, steward Story 165.5 build: `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` `TicketRow` (ref, title, type, v6_key, status, story, plan); `sprint_ledger_query.py` `_breakdowns` reads the tables with tomllib. A core Story gives TicketRow `after` (marshal 139.5's hand-back asks for `notes` too).
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:66
    severity: low
  - summary: >-
      Core's ticket tree runs the installed tickets.py at the root it is handed with bytecode on, leaving `_bmad/method/scripts/__pycache__/` in a live tree.
    evidence: |-
      2026-12-16, steward Story 165.5 build: a steward live run left `_bmad/method/scripts/__pycache__/frontmatter.cpython-314.pyc`, which failed `tests/unit/test_bmad_v7_conversion.py::test_two_runs_on_one_input_differ_in_no_byte`. Corrected 2026-12-16, fix lane `v7-w2-steward-g-fix2` (the first text blamed `tests/unit/test_sprint_ledger_query.py`): the writer is not found. `ticket_tree.read_statuses` starts no process, so the ledger query's live test never ran the script and its PYTHONDONTWRITEBYTECODE setenv was inert (the whole file leaves no `__pycache__` in `_bmad` with the line or without it). What was seen: `tests/unit/test_bmad_v7_conversion.py` run alone leaves `_bmad/method/scripts/__pycache__/`, and a bisect of its 64 tests puts the first write at the fifth, `test_a_superseded_story_spec_with_a_done_successor_is_one_done_ticket_whose_plan_is_the_successor`, which leaves it alone too; the process inside it that imports the live `frontmatter.py` is not pinned. Core's `ticket_tree._run` (`uv run` of the script, no `-B`) can write the same file for any caller that reaches it, so the core `-B` fix of the lead's decision (c) stands.
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:342
    severity: low
  - summary: >-
      Steward's capability meta-tests still read v6-form ids: the oracle map and contract name `STEWRD-CAP-n`, read back as `CAP-n`; the steward Spec's SPEC.md is read from its archived copy.
    evidence: |-
      2026-12-16, steward Story 165.5 build: `tests/meta/test_cap_citations.py`, `test_oracle_map.py`, `test_public_contract.py` (`_unprefixed`, `STEWARD_SPEC_MD`). Still red there: `cutover_ledger.py:132` cites `daf:CAP-1` (no live declaration), `skill_forge.py` and the fold's tests cite ids no oracle-map row allows, and the re-key check pairs lines of 165.3 and 164.13. Story 165.13 and the oracle-map rows (texts for the lead).
    location: src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py:184
    severity: medium
  - summary: >-
      Trigger-map reds that belong to other lanes remain.
    evidence: |-
      2026-12-16, steward Story 165.5 build, `tests/meta/test_station_tests_trigger_map.py` at the final commit: marshal's package half reads `_bmad/config.toml`, `_bmad/custom/config.toml`, `_bmad/scripts/render_skill.py` and the scribe initiative (marshal); 16 marshal and 1 steward (`unit/test_upgrade_prove_landed_v7_tree.py`, Story 165.2) root handoffs undeclared; core's handoff declares steward's measure catalog at its v6 path (core, or Story 165.11); herald_live's planning row names the regenerate-not-fold case list at its v6 path (Story 165.7); doctor_live reads `skills-lock.json` unfired (doctor). Each was red at `cf970d93ac`.
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2625
    severity: medium
  - summary: >-
      The ledger query's Work Passport id comes from the ticket's reference, so the six steward Stories the conversion
      renumbered get ids that differ from the ones their v6 numbers gave, and reading 1 of this plan is false for them.
    evidence: |-
      2026-12-16, review of steward Story 165.5, read again in the fix lane `v7-w2-steward-g-fix2`:
      `src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py:1067` builds
      `uuid5(NAMESPACE_DNS, "pyforge:<station>:<row.ref>")`, and a ref is `<epic id>.<entry id>`. In
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-bmad-suite-channel-is-a-governed-product/tickets/tickets.toml`
      the entries with `v6_key` 12-4 to 12-9 carry the note "v6 Story 12.4 sits under v6 Epic 15" (to 12.9), so their refs are 15.5 to 15.10
      and their passport ids are not the ones a v6 ledger row `12-4-...` to `12-9-...` would have given. Reading 1 says a
      ref "is the v6 story number"; it is not for these six. A later Story decides whether the id is minted from the
      `v6_key`'s number where an entry has one, or the six keep new ids.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py:1067
    severity: low
  - summary: >-
      The Pages fleet input counts done, in-progress, backlog and blocked only, so the `built` and `dropped` buckets
      the ledger query now keeps reach no board.
    evidence: |-
      2026-12-16, review of steward Story 165.5, read again in the fix lane `v7-w2-steward-g-fix2`:
      `src/shared/packages/pyforge-steward/src/pyforge/steward/pages.py:45` is
      `_FLEET_STATION_COUNTS = ("done", "in_progress", "backlog", "blocked")` (herald 42.1's `COUNT_KEYS` plus `done`),
      while `StationProgress` in `src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py` has
      `built` and `dropped` fields since this Story. A Story that gives herald's board the two counts adds them here
      and in herald's key list.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/pages.py:45
    severity: low
  - summary: >-
      The ledger query's estate-total lines (the Markdown line, the summary line and the herald facts) are pinned by no
      test, so a swap of built and dropped in them reads green
    evidence: >-
      2026-12-12, the narrow re-review of Story 165.5's fix. Seven mutants of `sprint_ledger_query.py` lines 464 and 465
      (the Markdown `Built` and `Dropped` totals), 516 (the summary's `Built` and `Dropped`) and 693 and 694 (the herald
      facts `stories_built_total` and `stories_dropped_total`) stay green against `tests/unit/test_sprint_ledger_query.py`.
      A later steward Story that touches the test file pins them; no Story is named.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py:464
    severity: low
---

# 165.5: steward's own duties read the ticket tree

<intent-contract>

## Intent

**Problem:** steward's duties read the v6 store (`planning-artifacts/`, the ledger yaml, `epics.md`, the Spec
folders) and skill paths under a harness folder. On the converted and folded tree the ledger query finds no station,
the companions' readers fail, the reconcile appends to a memlog that no longer exists, and the guard of Story 165.4
names 85 steward files, workflow files and `pixi.toml` in its baseline.

**Approach:** the ledger query answers from the ticket tree: a `ticket-tree` source reads each initiative through
`pyforge.core.planning_store` and `pyforge.core.ticket_tree.read_statuses`, and the `after` and text of each entry from
the epic's `[[entry]]` table; `built` and `dropped` are their own counts in every output shape and never done or a met
prerequisite. Each other reader takes its path from the resolver (companions under the initiative's
`pyforge-steward/` folder; the deferred-work ledger in the initiative; the reconcile's line on the initiative memlog,
naming the Spec's slug). The skill root comes from one place, `pyforge.steward.skill_tree.CANONICAL`
(`.agents/skills`); the harness folders are named only in `skill_tree.py`, which refuses writes into them. The
trigger map and the station-tests workflow filter on the program tree. Each steward-lane baseline entry of the steward
package, the workflows and `pixi.toml` is removed or carries a written reason.

Ledger key: `165-5-steward-s-own-duties-read-the-ticket-tree`. Type / Effort / Deps: chore / L / S-165.4, S-164.9,
S-164.10, marshal:S-139.1. Flag: none (`type: chore`).

### Readings this Story makes

1. **The ledger query's stations** are the initiatives of `planning_store.initiatives()` that hold an epic, labelled as
   before (`pyforge-<station>`, and `guild`). A story is a ticket of `read_statuses`; its id is the ticket's `ref`
   (`<epic id>.<entry id>`, the v6 story number the conversion kept), its deps the entry's `after`, its effort, FR/AD
   and tracker aliases read from the entry's `description` (which carries the v6 block). `planned` (no file yet) reads
   as `backlog`. An epic's status is rolled up from its stories (all done or dropped: `done`; none started:
   `backlog`; else `in-progress`), since an epic ticket carries none. Core's `TicketRow` carries no `after`, so the
   source reads the epic tables itself (a `deferred:` entry names core).
2. **`built` and `dropped`** get a bucket each in `StationProgress` and `EstateSummary` and a column or line in every
   counting shape (markdown, summary, json, herald-facts, static-dossier); the per-story shapes (table, sync-matrix,
   atlas-dataset, jira-csv, github-json) carry the status on the row, and Jira maps it to its own name, never `Done`.
3. **"The same counts as the verifier"** is read as: per station, the story total equals the `[[entry]]` tables of the
   initiative's epic breakdowns and the epic count its `[[epic]]` tables, the two counts `bmad_v7_verify.py` reports
   as `entries` and `epics`; a live test counts them with `tomllib` apart from the query.
4. **"No steward module names a skill path under a harness folder"** is read with the lead's decision (1) of Story
   165.4: `skill_tree.py` names the two harness folders to refuse a write into them, and is the one module that does,
   with a written reason in the baseline; every other module takes them from it.
5. **The baseline** for this Story: no entry of `src/shared/packages/pyforge-steward/`, `.github/workflows/` or
   `pixi.toml` without a written reason; the conversion and fold scripts and the locked upstream skills carry "must
   name the v6 store or a harness folder to do its work" (the lead's decision 2 of Story 165.4).

## Boundaries & Constraints

**Always:** each new test red first, its log in the lane's scratch folder; the store reached through the resolver.

**Never:** edit a `SPEC.md`, memlog, initiative ticket, companion, ledger or `tickets.toml`; touch another lane's
baseline group; weaken, skip or delete a test.

## Acceptance Criteria

**Given** the Story's Given in `archive-v6/epics.md` (`### Story 165.5:`), read again at build
**When** each module reaches the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree` and the
skill root from one place
**Then** `steward ledger-query` answers done, running and next from the ticket tree, with the verifier's counts per
station, in each output shape; a fixture tree with one `built` and one `dropped` plan gives a `built` count of 1 in
each shape, a done count that leaves both out, and a next list that does not free a ticket waiting on the `built` one;
no steward module names a skill path under a harness folder; the guard's baseline names no file of the steward
package, `.github/workflows` or `pixi.toml` without a written reason; both halves of steward's suite pass but for the
ids failing at the start commit; `test_station_tests_trigger_map.py` fails when a planning path of the program tree
triggers no station job

**Commands (each verdict read from its exit code):**

- Both halves of steward's suite in `pyforge-steward`, each pytest call by hand: no failing id that did not fail at
  `cf970d93ac`.
- `pixi run --frozen -e pyforge-guild v6-planning-path-check` exits 0; `lint-types`, `skill-lock-check` and
  `steward-share-tree-test` exit 0; the two cross-station ratchets name no file of this Story.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-197 (FR-71); amends STEWRD-CAP-146 to STEWRD-CAP-150, STEWRD-CAP-175 and STEWRD-CAP-181 (texts for the lead).
- Branch `v7-w2-steward-g`, start commit `cf970d93ac`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec text, companions, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-steward-g` from `cf970d93ac`; status `in-review`. The lead's separate review judges it.

**What changed:**

- The ledger query answers from the ticket tree (`fed7ddbf2d`): a `ticket-tree` source reads each initiative through
  `pyforge.core.planning_store` and `ticket_tree.read_statuses`, and each entry's `after` and description from its
  epic's `tickets.toml`; `built` and `dropped` are their own counts in every counting shape and the schema, a `built`
  dependency is never met, and Jira names them apart from `Done`.
- The estate reconcile writes `Surface reconcile <date> (<spec slug>): ...` on the initiative memlog (`230a7c9d86`); the
  row prover matches a deferred-work ledger in an initiative of the program tree (`fac35b1bd0`, `ecd8554745`).
- The skill root comes from `skill_tree` in every module (`3ad115b579`); `test_steward_names_one_skill_root.py` holds
  every other steward module to naming no harness skill path, read through the v6 guard's `python_findings`.
- The companions are found where the fold left them, through the resolver (`ad42625db7`); the capability meta-tests
  read the archived SPEC.md and the guild's CHAIN-STANDARD.md and read the companions' `STEWRD-CAP-n` back as `CAP-n`
  until Story 165.13; the marketplace site is re-rendered (the tool-matrix link moved).
- The trigger map's planning glob and edits are the program tree, and doctor's and steward's live halves fire on it
  (`5f2d42d229`); the v6 planning glob leaves the trigger paths; the chain-standard entry names the guild initiative.
- Steward's README, package manifest comment, measure-catalog companion, the workspace comment, the ledger-query task
  description and skill name the program tree (`516bb59ea2`); the steward skill at 0.1.7 is re-anchored to `cli.py`
  (`7ed521d33c`); the dashboard and Pages fleet-status fixtures are kit stores (`f00f8ecaba`); the live test wrote
  PYTHONDONTWRITEBYTECODE for the tree's bytecode (`3e25c3ab0f`; withdrawn, see the fix after review below).
- The baseline (`bcd1b4553a`, `f00f8ecaba`): 23 steward-lane entries pruned; every remaining entry of the steward
  package, `.github/workflows` and `pixi.toml` carries a reason; the conversion and fold scripts and the locked
  upstream skills carry the lead's reason. No other lane changed.

**Each Then:** ledger query from the ticket tree with the converted store's counts per station
(`test_sprint_ledger_query.py::test_engine_counts_agree_with_the_converted_stores_counts_over_the_live_tree`); built and
dropped apart in every shape (`::test_a_built_and_a_dropped_plan_count_apart_from_done_in_every_shape[*]`, ten
shapes); a ticket waiting on a built or a dropped one is not free (`::test_a_ticket_waiting_on_a_built_or_a_dropped_one_is_not_free_to_start`, renamed in the fix after review below);
no module names a harness skill path (`test_steward_names_one_skill_root.py`, three tests); the baseline
(`v6-planning-path-check` exit 0, every entry in the three areas with a reason); the trigger map fails when a
program-tree planning path fires no live half
(`test_station_tests_trigger_map.py::test_a_planning_only_edit_runs_live_halves_and_no_split_package_half[*]` and
`::test_dropping_the_planning_glob_from_marshals_list_fails_the_meta_test`). Red logs: `lane-steward-g/b2/red/`
under the wave's work root (`165-5-trigger-map-program-tree-red.log`); the red logs of the ledger query, the
reconcile, the row prover and the one-skill-root test were lost with `/tmp` on 2026-12-13 (the review re-proves red by
reverting each fix).

**Bar** (operator ruling (p), relative to `cf970d93ac`; each verdict from its exit code, logs under
`lane-steward-g/b2/final165c/`): package half 2833 passed, 4 skipped, exit 0 (the start's one failing id,
`test_upgrade_native_path_spot_checks::test_catalog_argv_cited_in_tracked_install_matrix`, repaired); preflight
concurrency 33 passed; live half 2298 passed, 18 failed, 4 skipped (99 failing at the start); preflight scope and
scratch 74 passed. Each of the 18 fails at `cf970d93ac` too (run there by id, `start-st3.log`): the capability
meta-tests' content findings (Story 165.13 and oracle-map rows), the capability-ledger and cutover case-list tests
(Story 165.7), `test_no_station_assumes_local_recipes` (marshal), the trigger map's other-lane findings, and
`test_bmad_v7_conversion.py::test_two_runs_on_one_input_differ_in_no_byte`, which fails at the start too whenever
Python writes bytecode (it passes with PYTHONDONTWRITEBYTECODE set). `v6-planning-path-check`, `lint-types`,
`skill-lock-check`, `steward-share-tree-test` and the core ratchet exit 0; `test-ci-meta` keeps the start's 8 failing
ids; the resolver guard keeps the start's one (the fold scripts, named on the wave by `aede6f8050`).

### Fix after review, 2026-12-16

The separate review sent the build back (F1, F2, six deferrals); the lead's decision on it: F1 is covered by the wave
close, which regenerates every generated page once, so no page is regenerated here; F2 and DEFERs 2 and 3 are fixed now
in lane `v7-w2-steward-g-fix2`, cut from `276c76e7f7`; DEFERs 4 and 5 are low and recorded in `deferred:` above; DEFER 6
(the oracle-map row) is the lead's at the close; DEFER 1 was fixed by 165.4's fix lane. Status stays `in-review`.

- **F2, the ledger query's tests could not tell `built`, `dropped` and done apart** (`6efaee6737`). The fixture
  `_BUILT_ROWS` in `tests/unit/test_sprint_ledger_query.py` now holds 2 done, 1 built, 3 dropped and 4 backlog; the
  shape check reads the three counts of every shape (`_counted`), where it read `built` and done; the ticket test,
  renamed `test_a_ticket_waiting_on_a_built_or_a_dropped_one_is_not_free_to_start`, adds a ticket waiting on a
  dropped one (`next` reads `waits on 1.4`) and one waiting on a done and a dropped one (`waits on 1.5`). The review's
  five mutants of `sprint_ledger_query.py` were each run on a scratch copy of steward's `src` (the worktree is
  untouched), first against the old tests (all five green: they survive) and then against the new ones:

  | line | mutant | the old tests | the new tests |
  |---|---|---|---|
  | 478 | the Markdown Built column prints dropped | green | red: `...in_every_shape[markdown]` |
  | 523 | the summary line swaps built and dropped | green | red: `...in_every_shape[summary]` |
  | 702 | the herald built fact reads dropped | green | red: `...in_every_shape[herald-facts]` |
  | 869 | the dossier Built card shows `total_done` | green | red: `...in_every_shape[static-dossier]` |
  | 1206 | `_done_ids` counts dropped as met | green | red: `test_a_ticket_waiting_on_a_built_or_a_dropped_one_is_not_free_to_start` (`1.9` reads `ready`) |

  The control (no mutation, same scratch copy) is green. Logs: `lane-steward-g-fix2/red/before-old-tests/` and
  `lane-steward-g-fix2/red/after-new-tests/` in the wave's work root.
- **DEFER 2, the inert setenv** (`825aed3ba7`). `read_statuses` starts no process, so the live count test's
  `PYTHONDONTWRITEBYTECODE` reached nothing; the line and its comment are removed. The first deferral's text (that this
  test left the stray `_bmad/method/scripts/__pycache__/`) was wrong and is corrected in `deferred:` above: the whole
  test file leaves no `__pycache__` in `_bmad` with the line or without it (logs `green/defer2-A-*.log`,
  `defer2-B-*.log`), and the writer of the stray file is not found (what was seen is in the deferral). No test could be
  red first for a removed no-op; the two runs are the evidence.
- **DEFER 3, the skill's filter line** (`9eb595354c`). `.agents/skills/bmad-sprint-ledger-query/SKILL.md` now says
  `--station <initiative>` (`pyforge-<station>` or `guild`), not a folder under `_bmad-output/projects/`, and its
  `--status` list is the engine's `KNOWN_STATUSES` (it gains `built`, `dropped` and `draft`). The skill is on the
  estate's list (`docs/governance/estate-skills.toml`), not in `skills-lock.json`, so the lock does not hash it;
  `skill-lock-check` stays at exit 0. The new test
  `test_the_skills_filter_line_names_every_known_status_and_a_station_initiative` was red on the old line (the three
  statuses missing) and is green.
- **Texts for the lead** (replacing the build's hand-back wording for `contract.md:106`): the JSON keys are
  `summary.stations.<label>.built` and `.dropped` and `summary.total_built` and `summary.total_dropped` (not
  `station_progress` or `estate_summary`); the herald facts and the Markdown and summary columns are as the hand-back
  said.
- **Bar** on the fix's last commit against `276c76e7f7`: in the hand-back of the fix lane.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`ae0581c74c514f596`). The first, on lane `v7-w2-steward-g`
(`cf970d93ac..276c76e7f7`), sent the Story back on two findings and six deferrals. F1: three generated pages were made
stale (`docs/how-to/pixi-tasks.md`, `docs/reference/station-cheat-sheet.md` and `docs/reference/github-workflows.md`; each
`--check` exits 0 at `cf970d93ac` and 1 at `276c76e7f7`). F2: the ledger query's tests could not tell built, dropped and
done apart (`_BUILT_ROWS` gave 1, 1 and 1, and five mutants of `sprint_ledger_query.py`, at lines 478, 523, 702, 869 and
1206, survived). The lead session had F2 and the review's DEFERs 2 and 3 fixed on a fix lane (`v7-w2-steward-g-fix2`, fix
session `a6a2865a74af46bcf`, `276c76e7f7..373f362ec7`). The narrow re-review passed it, so `review_loop_iteration` is 2.

Measures, as the reviewers took them. First round: the counts equal an independent count on the real tree (2276 estate
stories, 1 dropped, 0 built); reconcile and row prover refuse v6-only input; the reverts go red (ledger query 53,
reconcile 1, row prover 79, skill root, marketplace 3) and so do the trigger-map mutants; 48 files are in the Surface; the
site pages regenerate byte-identical; 86 anchors are right; the 61 baseline entries of steward's package, the workflows and
`pixi.toml` all carry a reason. Under `-e pyforge-steward` the package half went from 1 failing id to 0 and the live half
from 98 to 17, none new; `test-ci-meta` 8, `tests/scripts` 7, the ratchets the same, and `lint-types`, `skill-lock-check`
and the v6 guard at 0. Re-review: five mutants the review named go red on the named tests, and four of its own; the counts
differ in all ten shapes; the skill-line test is red on the old line and on a dropped `draft`; `skill-lock-check` is ok; the
plan's text is true and the DEFER 2 writer claim is confirmed.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions (a) to (d) are accepted: (a) the capability meta-tests keep reading the archived `SPEC.md` and the
   unprefixing helper until Story 165.13; (b) the guild image ships the program tree, in Story 165.8; (c) core's ticket tree
   runs `tickets.py` with `-B`, test first, in the wave's integration change (not landed at this close: the entry on
   `ticket_tree.py:342` stays); (d) Story 164.11 is built next on the same lane from `276c76e7f7`.
2. F1 is covered by the wave close, which regenerates every generated page once, since several lanes stale the same pages
   and a regeneration in each lane only conflicts; no page is regenerated here.
3. F2 and DEFERs 2 and 3 are fixed now. DEFERs 4 and 5 are entries of this plan. DEFER 6, the oracle-map row, is written at
   this close: the row of STEWRD-CAP-197 takes this Story's modules and tests, and the row of STEWRD-CAP-195 names the two
   fold tests (`unit/test_bmad_v7_fold.py`, `unit/test_bmad_v7_fold_guild.py`) that Stories 164.4 and 164.10 built.
4. The re-review's DEFER 1, the skill line that named `guild` for `--station`, was applied at landing by the lead session's
   commit `7f9be42a31`; its DEFER 2 is the entry added above. The entry about the guild image's `.dockerignore` is closed by
   steward Story 165.8 on the wave (the file now says the planning store ships) and leaves the plan. Four entries of the
   build that carried no `location` and `severity` now have them, read at this close.
5. Two contract rows take the swap of `.claude/skills/` for `.agents/skills/` that the build proposed: the row of the
   ledger-query skill's documented engine API and the row of the CFE HTTP delegate `_http.py` that `keys.py` loads (`keys.py`
   takes its skill root from `skill_tree.CANONICAL`, read at this close).
6. Left for the lead session, since no kept file of the builder gives their sentences: the amended wording of STEWRD-CAP-146,
   STEWRD-CAP-148, STEWRD-CAP-150, STEWRD-CAP-175 and STEWRD-CAP-181 and the last cell of the contract row of
   `steward ledger-query` (the build's hand-back message; the plan's fix section names the JSON keys `summary.stations.<label>.built`,
   `.dropped`, `summary.total_built` and `summary.total_dropped`), the three `.claude/skills/` lines of the steward product
   requirements document and the adoption-register rows the hand-back lists, followed by the regeneration of
   `docs/reference/bmad-estate-llms-full.md`.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-g-fix2`, 20 picks, `00161bd3ae` (the plan, ready for
development) to `45bd79ff84` (the last format fix), then the lead session's commit `7f9be42a31` and a repair commit. At landing the
Story's 22 steward test files read 666 passed and 10 failed, all known (seven trigger-map ratchet ids, the oracle map's module naming,
two `test_cap_citations` ids in the v6 form: Story 165.13); the citation check and the v6 guard were clean.

Stays open: seven deferral entries (two medium, five low); the three stale generated pages of F1 (the wave close's single
regeneration); the lead session's texts of decision 6. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written by the build session of lane `steward-g`.
- 2026-12-16: built; Surface extended with the files outside it (see Result); moved to `in-review`.
- 2026-12-16: fix after review (F2, DEFERs 2 and 3 fixed; DEFERs 4 and 5 recorded) by lane `v7-w2-steward-g-fix2`; stays `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by
  the second; `review_loop_iteration` is 2). One entry is added and the closed `.dockerignore` entry removed; four entries
  gain a location and a severity; the Result's last part holds the reviews, the lead session's decisions and what stays
  open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-70` (FR-71). Restored on the evidence of `archive-v6/epics.md` line 12041, the archived Story 165.5's `**FR/AD:**` field: spec-pyforge-steward CAP-197; FR-71; amends spec-pyforge-steward CAP-146 to CAP-150 (the ledger query reads plan statuses, not ledgers), CA

---
title: '164.11: Every filter and surface that named a skill path names the real tree'
type: chore
ticket: 11
created: '2026-12-16'
status: done
story: 164-11-every-filter-and-surface-that-named-a-skill-path-names-the-real-tree
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: [".github/workflows/cfe-regression-net.yml", ".github/workflows/pyforge-pip-install.yml", ".github/workflows/marshal-local-recipes-seed-oracle.yml", ".github/workflows/pages.yml", ".github/workflows/sync-pypi-mappings.yml", ".github/actions/sync-pypi-mappings/action.yml", ".scripts/build_steps.sh", "scripts/spec_surface_allowlist.txt", "scripts/cfe_rebuild_guard_check.py", "scripts/mason_cfe_surface_check.py", "scripts/commit_msg_hook.py", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py", "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/branch_diff_guard.py", "src/shared/packages/pyforge-testing-kit/tests/unit/test_cfe_surface.py", "src/shared/packages/pyforge-testing-kit/tests/unit/test_branch_diff_guard.py", "tests/scripts/test_cfe_rebuild_guard_check.py", "tests/scripts/test_mason_cfe_surface_check.py", "tests/scripts/test_commit_msg_hook.py", "tests/scripts/test_recipe_copy_step.py", "tests/scripts/test_cfe_matchers_take_the_kits_surface.py", "tests/scripts/test_spec_surface_allowlist_skill_lines.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/meta/test_cfe_regression_net_paths.py", "src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-every-skill-is-a-real-folder-under-agents-skills-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-a-guard-names-every-reference-to-a-v6-planning-p-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-steward-s-own-duties-read-the-ticket-tree-plan.md
  - scripts/v6_planning_path_check.py
warnings: []
deferred:
  - summary: >-
      The Azure osx and win pipelines run the recipe walker on the checkout itself, with no copy step, so it raises on
      the recipe files under `src/` and, since the move, under `.agents/skills/`.
    evidence: |-
      2026-12-16, found by the build of steward Story 164.11. `.azure-pipelines/azure-pipelines-osx.yml` runs
      `run_osx_build.sh`, which calls `build_all.py` (`.ci_support/build_all.py`, line 123); its `check_recipes_in_correct_dir`
      walks the checkout root and raises on the first `meta.yaml` or `recipe.yaml` outside `recipes/<name>/` (1,991
      under `src/` before this Story, and 27 under `.agents/skills/` since Story 164.9). `.scripts/run_win_build.bat`
      (line 101) does the same. Only `.scripts/build_steps.sh`, the Linux path, copies with exclusions (this Story
      added `.agents`). Outside the Surface; whether those pipelines run at all is not read here.
    location: .scripts/run_osx_build.sh:123
    severity: low
  - summary: >-
      The harness-link entries of the pip-install workflow's two path filters are held by no test, so a change that drops
      `.claude/skills/pyforge-*` and `.claude/skills/bmad-agent-*` from either filter reads green
    evidence: >-
      2026-12-12, the separate review of Story 164.11. `.github/workflows/pyforge-pip-install.yml` lists the two link
      entries in its `push` filter (lines 49 and 50) and in its `pull_request` filter (lines 74 and 75); the review named
      lines 49 and 74. `test_skill_path_filters.py` holds that no filter names a path below a link, not that a link entry
      is kept. No owner is named.
    location: .github/workflows/pyforge-pip-install.yml:49
    severity: low
  - summary: >-
      Three `pixi.toml` task descriptions still name `.claude/skills/` paths: the skills-catalog generator's, the mason
      conda-forge-expert surface detector's and the failure-catalog derivation's
    evidence: >-
      2026-12-12, the separate review of Story 164.11. `pixi.toml` lines 1492, 1780 and 1965 read `.claude/skills/*/`,
      `.claude/skills/conda-forge-expert/**` and `.claude/skills/conda-forge-expert/config/failure-catalog.yaml`. The
      review named steward Story 164.12 as the owner; that Story is `done` on the execution branch and left these lines,
      so no open Story is named.
    location: pixi.toml:1492
    severity: low
---

<intent-contract>

## Intent

**Problem:** git matches no path below a link, so after Story 164.9 a filter, surface glob, prefix matcher or copy rule keyed on
`.claude/skills/<skill>/...` no longer sees a change to a skill's content.

**Approach:** the filters name `.agents/skills` and keep the harness link; the four conda-forge-expert matchers steward's lane
owns take the surface from the testing kit's `cfe_surface.py`, which also names the folder's path before the move so a
reader of history (a guard over `base..HEAD`, the landed-retro scan) still reads a commit made before it; the recipe
copy step excludes `.agents`; the allowlist covers Devin's links and an unclaimed skill; a new test holds that no
workflow filter, policy file, surface or allowlist names a path below a harness link. The surface globs and policy
lines live in the program store, which this lane does not commit: they are handed to the lead as one patch.

### Readings this Story makes

- Start: `276c76e7f7` (the folded wave tip `789b56a144` plus steward 165.4 and 165.5, both in review).
- Story 164.9 already took the `on.paths` lists and the eight live-path arrays of `pyforge-station-tests.yml`, the kit's
  `cfe_surface.py` prefixes and the trigger map's read through a link (its plan, round 2). This Story takes what is left.
- The program store is not committed by a lane (the converted-store rules); the surface globs of steward's, the unifying
  strategy's and mason's Specs (now in `initiative-pyforge-steward.md` and `initiative-pyforge-mason.md`) and the policy
  lines of steward, mason, atlas and warden are handed back as a patch the lead applies with `git apply`.
- A harness folder or a harness link named in a filter is kept (a changed link still fires); a path below a link is not.

### The Given, read again on the start tree

- Policy lines naming `.claude/skills`: steward 41 (two of them comments), mason 22, marshal 17 (two comments), doctor 14,
  atlas 4, herald 2, scribe 2, warden 1 (the Story read 39, 22, 15, 14, 4, 2, 2, 1).
- Surface globs: steward's two (`.../conda-forge-expert/scripts/bmad_suite_metapackage.py`, `.../scripts/_http.py`),
  the unifying strategy's nine (`pyforge-*`, eight `bmad-agent-*`), mason's two; marshal's seven and scribe's one are
  their Stories'.
- Workflows: `cfe-regression-net.yml` and `pyforge-pip-install.yml` name paths below a link; the seed oracle names
  `.claude/**` and not `.agents/skills`; `pyforge-station-tests.yml` is done (Story 164.9). `pages.yml` and
  `sync-pypi-mappings.yml` name the folder in comments only.
- The four matchers key on `.claude/skills/conda-forge-expert/`, except the kit's (Story 164.9).
- The recipe copy step excludes `.claude` and `src`, not `.agents`: 27 recipe files sit under `.agents/skills/`.
- `spec_surface_check.py` reads the v6 `SPEC.md` glob, which the fold emptied; its Then waits on doctor's Story 83.4.

## Boundaries & Constraints

**Always:** each new test red first, its log in the lane's scratch folder; one concern per commit.

**Ask First:** none (the lead decides the store patch).

**Never:** commit a file under `_bmad-output/` but this plan; edit `scripts/v6_planning_path_check.py`, a `SPEC.md`, a
memlog, a ledger, the spec-surface baseline, the id map or a Dream; change marshal's `dispatch_cfe_commit.py` (Story
139.21), herald's, scribe's or doctor's lines; push, merge or run `pr-preflight` or `detectors-ci`.

</intent-contract>

## Acceptance Criteria

From the v6 epics file (`archive-v6/epics.md`, Story 164.11), unchanged:

**Then** with a fixture commit that changes one file of an estate skill and one of a locked skill, the trigger-map test
holds that the owning station's job and the conda-forge-expert net fire, and it fails on a planted filter that names
`.claude/skills/`; `git diff --quiet HEAD -- .agents/skills` exits 1 on that commit; each of the four matchers returns
true in its test for a changed path under `.agents/skills/conda-forge-expert/`, and a planted
`.claude/skills/conda-forge-expert/` prefix fails; `pixi run -e pyforge-guild cfe-rebuild-guard-check` exits 0 on the
tree and 1 on its planted fixtures as today; once scribe's Story 44.7 has dropped scribe's glob and the scoped stamps are
made by the route doctor's Story 83.4 leaves, spec-surface reports no ungoverned file among `skills-lock.json`, the
module set, the harness folders' links and the skills under `.agents/skills/`, no stale allowlist line, and no drift
failure on a file of steward's, the unifying strategy's or mason's surface; the recipe walker over what the copy step
copies exits 0; the scoped `pr-preflight` on the fixture commit selects the lanes the workflows select.

## Binding

- Capability: STEWRD-CAP-191 (as amended 2026-12-07), STEWRD-CAP-175 (the trigger map); FR-65; works with
  `spec-pyforge-mason`, `spec-pyforge-testing-charter` and `spec-pyforge-unifying-strategy`; no AD moves.
- Bar: operator ruling (p), 'One bar', read on the converted tree: no new failing id against the start commit.
- Spec surface, ledger key and `done`: the lead session's.

## Verification

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py src/shared/packages/pyforge-steward/tests/meta/test_cfe_regression_net_paths.py -q` and the trigger-map test's new cases.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_commit_msg_hook.py tests/scripts/test_recipe_copy_step.py -q`; `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_cfe_rebuild_guard_check.py tests/scripts/test_mason_cfe_surface_check.py -q`.
- `pixi run --frozen -e pyforge-guild cfe-rebuild-guard-check` and `mason-cfe-surface-check` exit 0.
- Both halves of steward's suite, the scripts lane, the kit's package half and the two ratchets against the start ids;
  `lint-types`, `skill-lock-check`, `steward-share-tree-test` exit 0; `v6-planning-path-check` exits 0.

## Result

Built on `v7-w2-steward-g` from `276c76e7f7` (plan commits `c259435cfe`, `2d66e6ce9c`); the code is `a3127dceb7` to
`cab2f7109d`, twelve commits, one concern each. Red logs: `/home/rxm7706/.cache/pyforge-wave2-work/lane-steward-g/b3/red/`.

**What changed.**
- The testing kit's `cfe_surface.py` names the skill's folder before the move (`CFE_PRE_MOVE_PREFIX`,
  `CFE_CHANGELOG_PATHS`, `is_cfe_commit_path`, `changelog_paths`); `branch_diff_guard.unsanctioned_commits` accepts a
  skill's changelog at either path, so a `retro(cfe):` commit made before the move still sanctions a branch that merges
  it (the review of Story 164.9's deferral). The kit's `CFE_SURFACE_PREFIXES` and files are unchanged.
- `scripts/cfe_rebuild_guard_check.py`, `scripts/mason_cfe_surface_check.py` and `scripts/commit_msg_hook.py` load
  `cfe_surface.py` from the tree and name no skill folder of their own; the two history readers take both folders and
  both changelog paths. The hook loads the kit only when it judges a subject: the session hook and marshal's dispatch
  load it into trees without the kit, and its attribution rule never waits on it (found by the bar: 35 pre-shell hook
  tests went red on the first version; fixed with a red-first test).
- `cfe-regression-net.yml` and `pyforge-pip-install.yml` filter on the real folders and keep the harness links (the
  net names the kit's two links); the seed oracle adds `.agents/skills/**` beside `.claude/**`; `pages.yml`,
  `sync-pypi-mappings.yml` and `build_steps.sh` lose their skill paths in comments; the sync action's default names the
  real folder (Story 164.12's deferral). `pyforge-station-tests.yml` is unchanged (Story 164.9 had done it).
- The copy step excludes `.agents`. The allowlist gains `.devin/skills/**` and `.agents/skills/**`.
- `scripts/v6_planning_path_baseline.toml`: ten entries cleared, three added (the three new tests that must name a
  harness folder: `src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py`,
  `tests/scripts/test_cfe_matchers_take_the_kits_surface.py` and
  `tests/scripts/test_spec_surface_allowlist_skill_lines.py`), seven reasons rewritten (the four "waits on Story
  164.11" entries and the kit's and allowlist's).
- The program store is handed back as a patch (below), with the six `WAITING` entries it clears.

**Each Then, with its test (red log).**
- Fixture commit, estate skill plus locked skill, written through the links: `git diff --quiet HEAD -- .agents/skills`
  exits 1 and `-- .claude/skills` 0; mason's and steward's live halves and the CFE net fire; a planted filter naming
  `.claude/skills/` fails: `test_station_tests_trigger_map.py::test_an_estate_and_a_locked_skill_edit_fire_the_owners_and_the_cfe_net`
  and `::test_a_planted_filter_naming_the_harness_skill_folder_fails_the_skill_edit` (`filters-red.log`).
- The four matchers: the kit, `tests/unit/test_cfe_surface.py` (`.agents/...` true; a planted old prefix fails its
  first case) and `test_branch_diff_guard.py::test_unsanctioned_commits_accepts_a_retro_made_before_the_skill_moved`
  (`kit-guard-either-changelog-red.log`, `kit-cfe-surface-red.log`); the scripts,
  `tests/scripts/test_cfe_matchers_take_the_kits_surface.py` (a planted skill folder in a script fails) and each
  script's `test_the_matcher_takes_the_kits_surface_on_the_real_tree` / `test_conventional_subject_cfe_changelog_is_clean`
  (`matchers-red.log`, `commit-hook-without-kit-red.log`).
- `cfe-rebuild-guard-check`: exits 2 on the tree at start and at the end, on Story 165.11's line (its campaign state
  is read at the v6 path). With the state read where the fold put it, the check exits 0 at the start commit and at the
  end (`rg-start.log`, `rg-after.log`); its planted-fixture tests pass, and a retro landed before the move still counts.
- spec-surface: not checkable here; `scripts/spec_surface_check.py` reads the v6 `SPEC.md` glob, which the fold
  emptied (doctor's Story 83.4). The allowlist lines are held by
  `tests/scripts/test_spec_surface_allowlist_skill_lines.py` (`allowlist-lines-red.log`).
- The recipe walker over what the copy step copies exits 0: `tests/scripts/test_recipe_copy_step.py`, which compiles
  `check_recipes_in_correct_dir` from `build_all.py` (`recipe-copy-step-red.log`: `RuntimeError: recipe
  .agents/skills/conda-forge-expert/examples/rust-cli/recipe.yaml in wrong directory`).
- The scoped `pr-preflight` selects the lanes the workflows select on the fixture commit:
  `test_preflight_selection.py::test_selection_equals_the_lanes_the_workflows_own_rules_select[estate+locked-skill]`,
  `::test_cfe_only_branch_selects_the_lanes_station_tests_reads` and
  `::test_a_skill_edit_selects_the_cfe_net_and_a_planted_harness_filter_does_not` (`filters-red.log`).
- No workflow filter, policy, surface or allowlist line names a path below a harness link:
  `tests/meta/test_skill_path_filters.py` (`filters-red.log`), with a shrink-only `WAITING` list of store files.

**Bar (operator ruling (p)), start `276c76e7f7` against final `cab2f7109d`; failing or erroring ids.**
- Steward package half: 0 and 0 (2,833 passed, 4 skipped; 33 passed; 74 passed). Live half: 18 and 17, no new id;
  `test_estate_realize::test_a_module_set_with_no_one_bmad_ref_...` passes at the end (its start failure was
  `ModuleNotFoundError: pin_policy_lib`, an import that rides on worker order; not this Story's repair). The 17 are
  those 165.5 left (trigger map 7, oracle map, cap citations, capability ledger, cutover case list, one exemption).
- `test_oracle_map::test_every_steward_test_module_is_named` was red at start and now names
  `meta/test_skill_path_filters.py` too: oracle-map.md is in the store, so the row is a text for the lead.
- Trigger map: the same 7 ids at start and end; no failure line names a file of this Story (a first version did:
  steward's live half read `.devin/skills` and the allowlist, which its array does not list; the allowlist check moved
  to the scripts lane, which runs on every pull request, and Devin's links are named from Claude's).
- Core ratchet 0 and 0. Scripts lane (`tests/scripts`, pyforge-ci) 7 and 7; `scripts-lib-test` 8 and 8 (among them the
  rebuild guard's two live-repo tests, Story 165.11); the kit's package half 0 and 0 (210 cases); marshal's
  `test_dispatch_cfe_commit.py` 7 and 4 (three `branch_diff_guard` agreements repaired by the either-path changelog;
  the four left are its mirror, marshal's Story 139.21, named red by the And).
- `lint-types`, `skill-lock-check`, `steward-share-tree-test`, `mason-cfe-surface-check` and `v6-planning-path-check`
  exit 0; `cfe-rebuild-guard-check` exits 2 at start and end (Story 165.11). The fix lane's guard
  (`v7-w2-steward-g-fix`, `b2527aa885`), run read-only on this tree, names no file of this Story (only its own four
  team-memory files).

**Handed to the lead.**
- The store patch, `/home/rxm7706/.cache/pyforge-wave2-work/lane-steward-g/b4/lead-store-164-11.patch` (`git apply`;
  it replaces the first patch, `b3/lead-store-164-11.patch`, which reddened five ids of marshal's live half: see Fix
  after review; checked to apply on `dc368b94b6`, and with it applied the filter test passes, the policies parse,
  `tickets.py status` reads both initiatives and marshal's live half fails the same ids as without it): steward's
  policy (36 lines re-pointed, one dropped, and `.agents/skills/**` beside each of its four `.claude/skills/**`),
  mason's (22), atlas's (4) and warden's (1); `pyforge-steward`'s surface (two globs re-pointed; `skills-lock.json`,
  `docs/governance/bmad-module-set.toml`, `scripts/skill_lock_check.py` and `scripts/skill_tree_move.py` added),
  `pyforge-unifying-strategy`'s (nine globs) and `pyforge-mason`'s (two); the six `WAITING` entries of
  `test_skill_path_filters.py` that it clears; and marshal's `test_policy_globs_follow_the_store.py` lists (39 skill-path
  lines of steward's Story that the policies no longer carry, and two `NOT_YET_MATCHING` entries).
- Marshal's, doctor's, herald's and scribe's store lines stay in `WAITING` with their Stories (139.21, 83.14, 74.5,
  44.11).

### Fix after review, 2026-12-16

A separate review of `276c76e7f7..dc368b94b6` sent the Story back with three findings. The fix is one test commit,
`a4c81557eb`, this plan, and a longer store patch; no source file changes.

**S1: the store patch reddened marshal's live half.** With the first patch applied in a clone at `dc368b94b6`,
marshal's `tests/meta/test_policy_globs_follow_the_store.py` had five ids red that the unpatched tree passes:
`test_every_glob_of_a_station_policy_follows_the_store[mason]` and `[steward]`, and
`test_the_lists_only_shrink[atlas]`, `[mason]` and `[steward]` (the test's list of skill-path lines of other stations
went stale as the patch re-pointed them, and three re-pointed globs name no tracked file). The sentence of the Result
that said marshal's three live policy tests pass was wrong, and is corrected above. The second patch,
`/home/rxm7706/.cache/pyforge-wave2-work/lane-steward-g/b4/lead-store-164-11.patch` (the first stays in `b3/`), is the
first plus an edit of `src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py`, which
lands with it as one commit (the edit means nothing without the policy change, so it is not a lane commit):

- It deletes the 39 `steward:S-164.11` entries of `SKILL_PATH_LINES_OF_OTHER_STATIONS` (the dict held 40 with that
  owner; the review counted 41) and keeps `("steward", ".claude/skills/**")`, the one harness-link line of a policy
  that the patch keeps.
- `.agents/skills/export-skill-result-*.json` of mason's and steward's policies goes to `NOT_YET_MATCHING` with a new
  reason, `_TRANSIENT`: a per-machine output of `skf-export-skill`, gitignored (`.gitignore:823`, scribe Story 42.4);
  files do come there and none is tracked.
- `.agents/skills/conda-forge-expert/tests/unit/test_provenance_hook.py`, in steward's epic 134 surface, is dropped
  from steward's policy instead: `2335c039dd` retired the hook and its test (CFE 8.106.1), no file is to come, and a
  listing would be a permanent `_GONE`.

Proved in a clone at `dc368b94b6` with the second patch applied (`git apply` checks and applies; the clone's tree
equals the patch's own): marshal's whole live half (`-m "live_tree and not slow"`, `pyforge-marshal`'s interpreter, the
clone's sources first on `PYTHONPATH`) is 25 failed, 31 errors, 548 passed, and its 56 failing ids equal the unpatched
run's, id for id; the first patch with the old marshal test is 11 red in that test file (the 6 plus the 5). The four
policies parse; `tickets.py status` exits 0 on the steward and mason initiatives, with the unpatched output byte for
byte; `test_skill_path_filters.py` passes (15 passed, with and without the patch). Logs: `b4/`.

**S2: no test held mason's old-folder retro rule.** `scripts/mason_cfe_surface_check.py`'s `is_retro_exception` reads
the changelog at `path in CFE_CHANGELOG_PATHS`; reverting it to `path == CFE_CHANGELOG` left all 25 tests green. The new
`tests/scripts/test_mason_cfe_surface_check.py::test_a_retro_commit_made_before_the_move_is_sanctioned_at_the_old_changelog`
commits `CFE_CHANGELOG_PATHS[1]` and the old folder's `SKILL.md` under a `retro(cfe):` subject with a mason file and
expects `m.scan` to return no finding. Red against that mutant: 1 failed, 25 passed
(`b4/mason-retro-mutant-red.log`, an `unsanctioned-cfe-touch` for the old `CHANGELOG.md` and `SKILL.md`); green on the
script as built: 26 passed.

**S3: the baseline count.** The Result said four keys were added to `scripts/v6_planning_path_baseline.toml`; three
were, and it now names them.

Bar at the final commit against `dc368b94b6` (failing ids, each read from its exit code): `tests/scripts` in
`pyforge-ci` 7 and 7; `scripts-lib-test` 8 and 8; the core ratchet 0 and 0 (18 passed); the trigger-map ratchet 7 and
7; `mason-cfe-surface-check` and `lint-types` exit 0. No id differs.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`ab092a9bbaf186432`). The first, on lane `v7-w2-steward-g`
(`276c76e7f7..dc368b94b6`), sent the Story back on three findings. S1: the store patch reddened five ids of marshal's live
half (`test_every_glob_of_a_station_policy_follows_the_store[mason]` and `[steward]`, and `test_the_lists_only_shrink[atlas]`,
`[mason]` and `[steward]`), the reviewer's own extension of the patch leaving only the six ids that fail without it. S2: no
test held mason's retro rule at the skill's old changelog (reverting `is_retro_exception`'s `path in CFE_CHANGELOG_PATHS`
left 25 tests passing). S3: the Result counted four added baseline keys where three were added. The lead session had a fix
session (`a4c3ded8a569cf1c7`, same lane, `dc368b94b6..bd6f9919b3`) make S2 and S3 and extend the store patch for S1. The
narrow re-review passed it, so `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: 26 mutants, 22 killed. Narrow re-review: marshal's live half has 56
failing ids with the second patch and the same 56 without it, the five ids of S1 among the green ones; the 39 deleted
entries are right, since the dict holds 40 entries owned by `steward:S-164.11` and one stays; the `_TRANSIENT` reason is
true (`.gitignore:823`, `skf-export-skill` writes beside the skills, none is tracked); the dropped provenance-hook glob is
dead (`2335c039dd`, CFE 8.106.1); the S2 test is red on the mutant; the S3 text is true. The review file records no other
suite counts; the build's own bar stays in the Result above.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions 1 to 3 are accepted, subject to the review: the program store's lines (the four policies, the
   surface globs of steward's, the unifying strategy's and mason's Specs, the `WAITING` entries and marshal's glob test) are
   applied by the lead session as one patch at landing; the kit keeps `CFE_SURFACE_PREFIXES` and names the old folder only
   for history readers, with marshal's mirror (Story 139.21) following; the allowlist check lives in the scripts lane.
2. The fix for S1 extends the store patch with the edit of marshal's test, which lands with the patch as one commit. The
   two `export-skill-result-*.json` globs go to `NOT_YET_MATCHING` under the reason `_TRANSIENT`, and the dead
   provenance-hook glob is dropped from steward's policy.
3. The patch landed as one commit by the lead session, `50057526cf`: the policies of steward, mason, atlas and warden, the
   surface lines of two initiative tickets, marshal's `test_policy_globs_follow_the_store.py` and the six `WAITING` entries
   it clears. The lead session read marshal's policy-glob test red on the same 6 ids before and after, the filter test at
   15 passed, the policies parsing, and `tickets.py status` and `trace` at exit 0 on steward, mason, atlas and warden. One
   baseline conflict at landing: the wave had pruned the `deferred_work_promote.py` entry and the lane had dropped the
   `commit_msg_hook.py` entry, so both lines left the baseline.
4. The review's deferrals about marshal's mirror and mason's `test_portal_last_diagnose.py` are closed on the wave and are
   no entries: marshal Story 139.21 landed the mirror's two changelog paths (`core/dispatch_cfe_commit.py:44-46`), and
   steward Story 165.6 moved the portal test to the kit's `CFE_GIT_PATHSPECS` (line 159, no `.claude/skills` left in the
   file), both read at this close. The review's other two low deferrals are the two entries added above.
5. The steward oracle map takes the Story's text in the row of STEWRD-CAP-191 and names `meta/test_skill_path_filters.py`,
   which the build left as text for the lead; it is written at this close.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-g`, 17 picks, `5c0ce38c93` (the plan, ready for dev) to
`6b15efbf45` (the plan's record of the fix), then the lead session's store commit `50057526cf`. The lead session read the
citation check, the v6 guard and the fold script's repair clean at landing.

Stays open: three deferral entries (the Azure pipelines' walker, the pip-install link entries, the three task
descriptions; all low); the `WAITING` list of `test_skill_path_filters.py`, which still names doctor Story 83.14, herald
Story 74.5, scribe Story 44.11 and marshal Story 139.21 (now `done`) for their policy and ticket lines, the lead session's
to move; the Then's spec-surface clause (no ungoverned file among the skill files, no stale allowlist line), which is read
after scribe Story 44.7 and the lead session's one scoped stamp. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session (draft, then ready-for-dev); in-progress when the build began on `c259435cfe`.
- 2026-12-16: in-review. Built on `a3127dceb7` to `cab2f7109d`; the Result holds the bar, the store patch for the lead
  and one deferral (the Azure pipelines' walker).
- 2026-12-16: fix after the separate review (S1 to S3): a second store patch, one test commit and this part of the Result;
  `status` stays `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by
  the second; `review_loop_iteration` is 2). Two low deferrals of the review are added; the Result's last part holds the
  reviews, the lead session's decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-64` (FR-65). Restored on the evidence of `archive-v6/epics.md` line 11872, the archived Story 164.11's `**FR/AD:**` field: spec-pyforge-steward CAP-191 (as amended 2026-12-07); FR-65; works with spec-pyforge-steward CAP-175 (the trigger map), and with `spec-pyfo

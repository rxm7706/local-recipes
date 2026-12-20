---
title: '165.11: the readers no other Story owned read the v7 store'
type: chore
ticket: 11
created: '2026-12-16'
status: done
story: 165-11-the-readers-no-other-story-owned-read-the-v7-store
spec: spec-pyforge-steward
difficulty: 'large'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py", "src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py", "docs/reference/bmad-estate-llms-full.md", "src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py", "src/shared/packages/pyforge-steward/tests/unit/test_pages.py", "scripts/cfe_rebuild_guard_check.py", "tests/scripts/test_cfe_rebuild_guard_check.py", "src/shared/packages/pyforge-mason/tests/unit/test_cfe_rebuild_guard_merges.py", "scripts/pages_fleet_status.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/pages.py", "src/shared/packages/pyforge-steward/tests/unit/test_pages_duty.py", "docs-site/scripts/verify_claims.py", "scripts/spec_surface_allowlist.txt", ".github/workflows/lint-types.yml", ".github/workflows/pyforge-pip-install.yml", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py", "src/shared/packages/pyforge-core/src/pyforge/core/league_measure.py", "src/shared/packages/pyforge-core/tests/unit/test_league_measure_reads_the_tracked_catalog.py", "src/shared/packages/pyforge-core/tests/meta/test_cli_parity_matrix.py", "src/platform/platformapp/front_door/runtime_catalog.py", "src/platform/tests/", "scripts/bmad_loop_baseline_drift_check.py", "scripts/missing_preserve_check.py", "scripts/legacy_preserve_promote.py", "scripts/orphan_tip_archive.py", "scripts/normalize_deferred_ledgers.py", "scripts/pre_push_preflight.sh", "tests/scripts/", ".pre-commit-config.yaml", "evals/review-catches-planted-defect/driver.py", "scripts/bmad_drift_check.py", "docs/foundry/upstream-todos.yaml", "docs/how-to/", "docs/MAP.md", "docs/reference/test-charter.md", "docs/reference/github-workflows.md", "scripts/v6_planning_path_baseline.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - scripts/v6_planning_path_check.py
  - scripts/v6_planning_path_baseline.toml
warnings: []
---

# 165.11: the readers no other Story owned read the v7 store

<intent-contract>

## Intent

**Problem:** the review of the planning change found readers of a v6 planning path that no other Story of the move
names: a blocking detector (`cfe-rebuild-guard-check`, which exits 2 on the converted tree because it builds mason's
v6 Spec folder by literal), the platform's runtime catalog, the loop-baseline drift check, the preserve and
orphan-tip scripts, the deferral-ledger normaliser, two workflows, the pre-push hook, the eval driver, the drift
check's skill root, the upstream to-do list, the Pages fleet status (no `built` count, which herald Story 74.2 needs),
the docs site's claim verifier, the spec-surface allowlist's v6 store lines, two `pyforge-core` readers and the
pages that describe the v6 tiers by path. The guard of Story 165.4 keeps their files in its baseline.

**Approach:** each script reaches the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`
(loaded from the tree where the script runs without the package); the platform module, which may import no
`pyforge.*`, is handed the store's layout as data; each workflow and data file names the v7 path as data; each skill
path names `.agents/skills/`; `fleet-status.json` carries each station's `built` count apart from its done count; each
re-pointed file leaves the guard's baseline (`--prune`), and an entry that stays carries its written reason.

Ledger key: `165-11-the-readers-no-other-story-owned-read-the-v7-store`. Type / Effort / Deps: chore / L / S-164.3,
S-164.4, S-164.9, S-164.10, S-165.4, S-165.5, marshal:S-139.1, marshal:S-139.3, marshal:S-139.11. Flag: none.

### Living CAP citations

- STEWRD-CAP-197; FR-71. No capability of another station is minted or amended.

## Boundaries & Constraints

**Always:**
- Each new or restated test red first, its log in the lane's scratch folder; store paths from the resolver.
- `src/platform/` imports no `pyforge.*`.

**Never:**
- Never edit a companion, a memlog, an initiative ticket, the id map, a `tickets.toml`, `pyforge-station-tests.yml`,
  `test_station_tests_trigger_map.py`, `scripts/docs_skills_catalog.py` (doctor's), `scripts/harness_projection.py`
  (scribe's) or another lane's baseline group; never skip, xfail or delete a test; never regenerate a docs page.

## Acceptance Criteria

The Given / When / Then / And of `### Story 165.11:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`.

**Commands (each verdict read from its exit code):** `cfe-rebuild-guard-check` exits 0 on the tree and 1 on its
planted fixtures; the platform tests named and `test_import_gate.py` pass in `platform-ci-test`; each script's test
on a kit-built store; `lint-types` exits 0; both halves of steward's suite, the scripts lanes and the platform tests:
no failing id that did not fail at this Story's start (`f401373290`), the ids it repairs listed;
`v6-planning-path-check` names no file of this Story's surface.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-197; FR-71.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-i`, start commit `f401373290` (after 165.7).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built; status `in-review`.** A first build session built the part listed under *Built by the first session* and
stopped at `750dfe60fc`; a second session built the rest from there (`7a7cd2cb68` to `b70b5aebe4`). Start of this
Story: `f401373290` (the 165.7 tip; its bar runs are this Story's start). The `after` list's 165.5 read `in-review`
(landed, its fix lane pending); the launch messages sent the build anyway. Red logs: the first session's under
`~/.cache/pyforge-wave2-work/lane-steward-i/red/`, the second's under `~/.cache/pyforge-wave2-work/lane-steward-i/b2/`.

**Built by the first session** (commits after the plan's two):

- `ee8044c4e4` `cfe-rebuild-guard-check` reads `campaign-state.yaml` in the mason initiative through
  `planning_store` (loaded from the tree); `1698e19847` mason's guard-merge test plants its retro on
  `.agents/skills/conda-forge-expert`.
- `0fa8b9c075` `fleet-status.json`: each station row carries `built` apart from `done` (`pages._FLEET_STATION_COUNTS`).
- `d178fc6b13` `docs-site/scripts/verify_claims.py` counts stories, closed epics, open and blocked from
  `ticket_tree.read_statuses`.
- `5854dd55ed` the spec-surface allowlist's three v6 store reasons; `491d85c9f5` `lint-types.yml` fires on
  `docs/governance/bmad-estate-scripts.toml`, not `files-manifest.csv`; `175cd284d1` `pyforge-pip-install.yml`
  filters name steward's two install companions in the initiative.
- `d59b1d9ae7` the tracked-MCP test reads Devin's answer from Story 158.5's plan; `2feb54b712` `pyforge-core`'s
  league measure and parity matrix; `cdd519d6cd` `docs/foundry/upstream-todos.yaml`; `6f16364633` the eval driver.
- `bf5d9f0931`, `2fa19df3fb`, `d5986d68d6` scribe's estate catalog, its page and `catalog.py`'s line count;
  `f7a9fad767` the guard baseline's first 12 prunes.
- `scripts/bmad_drift_check.py`: its skill root already read `.agents/skills/conda-forge-expert` on the start commit.

**Built by the second session:**

- `7a7cd2cb68` the platform's runtime catalog. `src/platform/` imports no `pyforge.*`, so
  `runtime_catalog.py` holds the store's layout as data (`STORE_TICKETS`, `INITIATIVE_PREFIX`, `INITIATIVE_GLOB`,
  `ARCHIVED_SPECS`, `DEFERRED_LEDGER`, `STORY_TICKETS`, `initiative_dir`). The Specs home lists each Spec the fold
  archived in an initiative (`archive-v6/specs/spec-*` holding a `SPEC.md`), the guild's four among them, so the
  home keeps its names (`spec-one-chain-per-station`); the story-specs home lists steward's Story tickets and plans;
  backlog and open work list each initiative holding a deferral ledger, by initiative folder name. The programs
  homes still list `_bmad-output/projects/*`, each station's Tier-3 home (ruling (ae)), which names no v6 planning
  path. `tests/scripts/test_runtime_catalog_store_layout.py` builds a store with the testing kit (every path from
  `pyforge.core.planning_store`), reads the fold's `ARCHIVE` and `DEFERRED` from `scripts/bmad_v7_fold.py` and holds
  that the catalog lists what was built; a planted wrong `STORY_TICKETS` reds it. The four platform tests:
  `test_console_parity_homes.py` restates the Specs test on the v7 store and adds story-specs and backlog tests;
  `test_warden_fabric_rename.py` reads Stories 8.1 and 8.2's plans and the specs README in warden's initiative; the
  leak guard's warden-owned set (`test_warden_fleet_inventory.py`) adds warden's initiative and names the skills'
  real folders under `.agents/skills/`, and its two unused v6 constants go. `test_marshal_loop_homes_portal.py`
  reads no store path and needed no change.
- `30daec0e9f` `baseline-drift-check` reads the station's initiative through `ticket_tree.read_statuses`, by the
  v6 ledger key the run journal names (the entry's `v6_key`); its tests and fleet-picture's drift-attention test
  build the tree with the kit, and the v6 ledger fixture goes. The script needs no PyYAML now; its test keeps its
  place in `scripts-lib-test.txt`.
- `ea93cdaa84` `legacy_preserve_promote.py` and `orphan_tip_archive.py` default their manifest folder to
  `default_manifest_dir(repo)`: `preserve-manifests/` in marshal's initiative, from the resolver.
- `7e53409f04` `missing-preserve-check` reads each station's Tier-3 folder from `planning_store.execution_dir` on
  both planes; a test moves the resolver's answer and both planes follow it.
- `f8fe22f240` `normalize_deferred_ledgers.py` lists each initiative's ledger through the resolver and takes
  `main(argv)`; a new test runs it on a kit-built store (dry run, then `--write`). On this tree the dry run finds
  2486 entries, every one already with an id and a status.
- `14c11d2568` the pre-push hook (`scripts/pre_push_preflight.sh`, the script `.pre-commit-config.yaml`'s
  `pre-push-preflight` hook runs; the config file itself needed no change): a push of
  `refs/heads/bmad-v7-execution-2026-12-11`, and of nothing else, runs the `touched` scope; any other push runs
  `full`; a `PYFORGE_PREFLIGHT_SCOPE` the pusher set is kept. The procedure page
  (`docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`) states the choice in place of "Story 165.11 later
  makes the pre-push hook choose".
- `a45405228a` the pages: `manage-worktrees-with-bmad.md`, `monitor-the-fleet.md`, `reconcile-spec-surface.md`,
  `troubleshoot-bmad-agent-loops.md` (its Step 4 now reads the plan's `status:` and `tickets.py mark`; the v6
  ledger sync is named as not correcting a v7 status), `docs/MAP.md`'s Tier 2 row (the Tier 3 row stays true), the
  test charter's history line; `run-and-read-pr-preflight.md` states the hook's scope; `purge-preserved-refs.md`
  re-verified (it cites `legacy_preserve_promote.py`). `docs/reference/github-workflows.md` is generated and was not
  regenerated.
- `b70b5aebe4` the guard baseline: 16 entries pruned; `docs/reference/github-workflows.md` and
  `scripts/bmad_drift_check.py` keep entries with written reasons (the page follows the workflows at the lead's
  regeneration; the drift check's remaining v6 paths are the reference copy's shape rows, doctor Story 83.8's).

**Each Then, its test and its red run:**

- `cfe-rebuild-guard-check` exits 0 on the tree and 1 on its fixtures: the first session's
  `red/165-11-cfe-guard-red.log`.
- The four platform tests and the import gate pass in `platform-ci-test` (127 passed, 1 skipped: the leak guard's
  live scan skips with no `.warden/fleet-target.toml`; with `test_import_gate.py`, `tests/meta/test_no_pyforge_import.py`
  (lint-imports) and `test_story_52_1_mybmad_sidecar.py`): red at the start (`b2/start-platform/`: 3 failed) and
  red on the old module (`b2/red-platform/`: 4 failed; `b2/red-platform-rename/`: the import fails); ruff, ruff
  format and mypy on the four files exit 0. The layout test: `b2/165-11-catalog-layout-red.log` (2 failed),
  `-planted.log` (1), `-green.log`.
- Each script's test exits 0 on a kit-built store: drift check `b2/165-11-loop-drift-red.log` (2 failed on the old
  script) and fleet-picture's `b2/165-11-fleet-drift-red.log` (1); manifests `b2/165-11-preserve-manifests-red.log`
  (2); missing-preserve `b2/165-11-missing-preserve-red.log` (1); normaliser `b2/165-11-normalize-ledgers-red.log`
  (1, no ledger found on the old script).
- `lint-types` exits 0 with no `files-manifest.csv`: the first session's `red/165-11-lint-types-workflow-red.log`;
  `lint-types` exit 0 on `b70b5aebe4`.
- One `built` story yields `built: 1` outside `done`: the first session's `red/165-11-fleet-built-red.log` and
  `red/165-11-fleet-script-red.log`.
- A planted push of the execution branch runs the `touched` scope the page states, and a planted push of another
  branch, or of the execution branch with another, runs `full`, in git's stdin form and pre-commit's:
  `tests/scripts/test_pre_push_preflight_scope.py`, red `b2/165-11-pre-push-red.log` (5 failed).
- The guard of Story 165.4 lists no file of this Story's surface: `v6-planning-path-check` exit 0; the entries that
  stay for surface files carry written reasons (`pyforge-pip-install.yml`, `spec_surface_allowlist.txt`,
  `test_lint_types_bmad_scripts.py`, `github-workflows.md`, `bmad_drift_check.py`).

**The bar** (start = `f401373290`'s runs, final = `b70b5aebe4`; ids compared from junit files): steward package
half 0 → 0 (and its second call 0 → 0); live half 15 → 15, none new; core-excl ratchet 0 → 0; trigger map 7 → 7,
none new; one line names a file of this Story, `test_league_measure_reads_the_tracked_catalog.py`: the core job's declaration
of the v6 `measure-catalog.md` path in `pyforge-station-tests.yml`, the same at both ends (the lead session's change of that
workflow repairs it; the separate review corrected this sentence); scripts lane 3 → 3, none new; scripts-lib-test 13 → 9 (repaired
`test_cfe_rebuild_guard_check`'s two live ids, `test_bmad_estate_check` and `test_docs_bmad_estate`); herald 17 → 16
(repaired `test_one_generator::test_the_measurer_moved_beside_the_generator`); core 5 → 2 (repaired the parity
matrix and both league-measure ids); platform 3 → 0 (repaired `test_catalog_pages_scan_tracked_files`,
`test_warden_planning_artifacts_still_resolve` (restated as `test_warden_planning_records_still_resolve`),
`test_leak_guard_scan_roots_exist`). `lint-types` 0; `v6-planning-path-check` 0; `ad_citation_check.py` 0;
the resolver guard 0. Not run: mason's and scribe's suites in their own environments (this session touched neither).

**Texts for the lead:**

1. `.github/workflows/pyforge-station-tests.yml`: the core job's declaration for
   `test_league_measure_reads_the_tracked_catalog.py` names
   `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/measure-catalog.md`;
   proposed `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/measure-catalog.md`.
2. Surface reconcile lines (by the spec-surface baseline's governor of each file), on each Spec's initiative
   memlog: `spec-pyforge-steward` (`pages.py`, `test_pages.py`, `test_pages_duty.py`,
   `test_lint_types_bmad_scripts.py`, `test_tracked_mcp_configs.py`, `lint-types.yml`, `pyforge-pip-install.yml`,
   `spec_surface_allowlist.txt`, `evals/review-catches-planted-defect/driver.py`, `docs/foundry/upstream-todos.yaml`,
   `scripts/pre_push_preflight.sh`); `spec-pyforge-unifying-strategy` (`runtime_catalog.py`,
   `test_console_parity_homes.py`, `test_warden_fabric_rename.py`, `test_warden_fleet_inventory.py`);
   `spec-pyforge-marshal` (`scripts/bmad_loop_baseline_drift_check.py`, `scripts/missing_preserve_check.py`);
   `spec-pyforge-mason` (`scripts/cfe_rebuild_guard_check.py`, `tests/scripts/test_cfe_rebuild_guard_check.py`,
   `test_cfe_rebuild_guard_merges.py`); `spec-pyforge-herald` (`docs-site/scripts/verify_claims.py`,
   `test_verify_claims_emit.py`); `spec-pyforge-scribe` (`catalog.py`, `test_catalog_bmad_estate.py`,
   `docs/reference/bmad-estate-llms-full.md`); `spec-pyforge-core` (`league_measure.py`, its live test,
   `test_cli_parity_matrix.py`); `spec-pyforge-doctor` (`docs/MAP.md`, `docs/how-to/manage-worktrees-with-bmad.md`,
   `monitor-the-fleet.md`, `reconcile-spec-surface.md`, `troubleshoot-bmad-agent-loops.md`,
   `run-and-read-pr-preflight.md`, `purge-preserved-refs.md`, `build-a-story-on-the-bmad-v7-execution-branch.md`).
   The rest are allowlisted (`tests/**`, the three one-off scripts, the guard baseline, the test charter).
3. Generated pages for the wave-close regeneration: `docs/reference/github-workflows.md` (its
   `pyforge-pip-install.yml` filters), and the pages `docs-currency` stales through the sources changed here.

**Decisions for the lead:**

- Keep an explicit `PYFORGE_PREFLIGHT_SCOPE` on a push of another branch (built: kept; recommended, since the
  journaled `PYFORGE_PREFLIGHT_SKIP` already lets a push past any red), or force `full` there.
- The execution branch is named in the hook as data (`refs/heads/bmad-v7-execution-2026-12-11`); the move's merge
  makes the `touched` branch moot (recommended: the merge's Story drops the line with the freeze line).
- The Specs home lists the Specs the fold archived, by their v6 names (recommended: keep, the names the console
  has always shown), or lists the nine initiatives instead.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`aedbba8cd66eb8b5f`), and no send-back. The first, on lane `v7-w2-steward-i`
(`f401373290..841a9d6737`), passed the Story with seven deferrals; the lead session asked it to judge whether the pusher-set
preflight scope is a hole in the merge bar. The fix session (`aff26f3c4c4a994ea`, lane `v7-w2-steward-m`,
`813c6a9906..f868b54817`, nine commits) closed the deferrals and the plan's own entry, and the narrow re-review passed the fixes
with no deferral. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. Platform imports are clean; platform 3 → 0 failed (127 passed, 1 skipped); the
layout-drift test reds on five catalog plants and on a resolver plant; the pre-push scope test passes (6); of 6 mutants of the
hook 5 were killed and the prefix match survived (the fix adds the test for it); the five scripts' mutants are killed;
`normalize_deferred_ledgers.py` on this tree reads 8 ledgers and 2486 entries and has 0 to add; the other readers (the
conda-forge-expert guard, the fleet status's `built`, `verify_claims.py`, scribe's catalog page) are right; the guard is 0 with
3 surface entries reasoned and 16 pruned. Suites against the start: steward package half 2853 passed, 0 failed; live half 14 =
14 (one flaky id passed); platform 3 → 0; core 5 → 2; herald 17 → 16; `tests/scripts` 3 = 3; scripts-lib 12 or 13 → 9; core
ratchet 18; trigger map 7 = 7. Re-review: 8 mutants killed; `tests/scripts` the known 3; a garbage scope is journaled and then
refused. The fix session's bar against the start: `tests/scripts` 3 = 3, core package half 0, core live half 2 = 2, ratchets the
same, `lint-types` 0, citation 0, guard 0, repair 0.

On the merge bar, the review found a pusher-set scope is not a hole: `preflight_receipt_check.py` needs a
`pyforge/preflight-full` receipt on the pull request's head. To drop the execution branch at the move's merge is one constant,
`execution_branch` in `scripts/pre_push_preflight.sh` (line 153; it is also named in `planning_freeze_check.py`, `AGENTS.md` and
the page), and the unset case must set `full`, not delete the block.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's three decisions are accepted: a `PYFORGE_PREFLIGHT_SCOPE` the pusher set is kept on a push of another branch (the
   fix adds that a scope below the push's default is journaled like a skip, `5ee402879b`); the hook names the execution branch as
   data, and the move's merge drops it with the freeze line; the console's Specs home lists the archived Specs by their v6 names.
2. The estate page's regeneration stays (the lead session asked for `bmad-estate-check` at exit 0); the rest of the Story was
   built by a second session from `750dfe60fc`.
3. The review's deferrals and the plan's own entry are closed by the fix session, not entered: the unjournaled non-full scope
   and the untested exact-branch match (`pre_push_preflight.sh`), the page's (bu) line against its line 116, the drift check's
   untested `except` path, the conda-forge-expert guard's docstring, the stale `upstream-todos.yaml` anchors of G121 and G93 (and
   two upstream drafts), the core catalog test that could not fail, and the ingest README's link, whose guard entry now gives its
   reason. The multi-ref form of the pre-commit hook sees the first ref only; the page documents it, and it is no entry.
4. The core job's declaration of the v6 `measure-catalog.md` path in `pyforge-station-tests.yml` is the lead session's change;
   read at this close, the file no longer names `measure-catalog` or `league_measure`.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-i`, 27 picks, `11dd1b8355` (the plan, ready for dev) to
`813c6a9906` (the plan in review); then the fix lane `v7-w2-steward-m`, 9 picks, `a83b9333f3` to `9fd5273552`. The lead session's
`docs/reference/github-workflows.md` regeneration (its `pyforge-pip-install.yml` filters) is the wave close's.

Stays open: no deferral entry; the wave close's regeneration of the generated pages. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session of lane `steward-i`.
- 2026-12-16: partly built by lane `steward-i`; status stays `in-progress` (the Result lists what is not built).
- 2026-12-16: the rest built by a second build session of lane `steward-i`; status `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass with fix-now work, and the narrow re-review
  of the fixes, which passed; `review_loop_iteration` is 2). The plan's one entry is removed as closed, the bar's false
  sentence on the trigger map is corrected, and the Result's last part holds the reviews, the decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-70` (FR-71). Restored on the evidence of `archive-v6/epics.md` line 12131, the archived Story 165.11's `**FR/AD:**` field: spec-pyforge-steward CAP-197; FR-71; no capability of another station's Spec is minted or amended (each file's governing Spec takes a `Surf

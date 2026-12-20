---
title: "165.3: Module provisioning, the suite's pipeline-truth and the session check read the v7 install record"
type: chore
ticket: 3
created: '2026-12-12'
status: done
story: 165-3-module-provisioning-the-suite-s-pipeline-truth-and-the-session-check-read-the-v7-install-record
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/session.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/catalog.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_list_modules.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py", "src/shared/packages/pyforge-steward/tests/unit/test_session.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_catalog.py", "docs/how-to/bootstrap-a-machine-with-steward.md", ".claude/hooks/session-start.sh", "docs/reference/station-cheat-sheet.md", "docs/foundry/frames/browse.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-nothing-writes-a-real-folder-into-a-harness-fold.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-the-installed-bmad-skills-come-from-one-module-s-plan.md
  - docs/governance/bmad-module-set.toml
  - scripts/skill_lock_check.py
warnings: []
deferred:
  - summary: >-
      Pipeline-truth's playbook and install-matrix paths still name the v6 planning store, so the plugin-path stage
      never finds the playbook on the converted tree.
    evidence: |-
      2026-12-12, steward Story 165.3 build. `src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py`
      lines 96 to 101 set `INSTALL_CLASS_PLAYBOOK_REL` and `INSTALL_MATRIX_REL` under
      `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/`, which Story 164.3's
      conversion moved; `_plugin_path_documented` (line 522) reads the first, and
      `src/shared/packages/pyforge-steward/src/pyforge/steward/fresh_clone.py` imports both. The paths are store
      paths, so their reader moves through `pyforge.core.planning_store`, which is the ticket-tree Story's work, not
      the install record's. Closes with Story 165.5 (steward's own duties read the ticket tree) or the guard of
      Story 165.4 naming it.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py:96
    severity: medium
  - summary: >-
      The 6.x provisioning path (install-class backends, the conda `*-install` installers, `merge-config.py`) is
      kept for a tree with no module set, which the estate no longer has.
    evidence: |-
      2026-12-12, steward Story 165.3 build. `provision_module` in
      `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py` (line 1247) and the plugin writer keep
      the 6.x route, reached only when `_is_v7_tree` (line 1852) finds no `docs/governance/bmad-module-set.toml`.
      Kept so the 6.x fixtures of the provisioning tests stand and nothing outside the Story's When is removed.
      Retiring it removes `_SUPPORTED_MODULES` (line 452) and its tests, and the contract's `merge-config.py` row.
      Closes when the lead names a Story that retires it, or rules it stays as the fallback.
      2026-12-12, the lead session's decision on the separate review of Story 165.3: keep the 6.x path until a named
      Story after the cutover. `provision_module` is at line 1248 on the wave's branch.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1248
    severity: low
  - summary: >-
      The Manticore Studio how-to still installs with the 6.x installer's `--custom-source` form.
    evidence: |-
      2026-12-12, steward Story 165.3 build. `docs/how-to/manticore-studio.md` line 42 runs
      `bmad-method install --directory "$HOME/pyforge-studio" --custom-source https://github.com/bmad-code-org/bmad-manticore`.
      The Story's When names the catalog's hint; this page installs a second tree outside the repository and is on no
      file this Story touches. Closes with Story 165.11 (the readers no other Story owned) or the studio's own Story.
    location: docs/how-to/manticore-studio.md:42
    severity: low
  - summary: >-
      Steward's compiled skill still says the session check reads the Tier-3 feed.
    evidence: |-
      2026-12-12, steward Story 165.3 build. `.claude/skills/pyforge-steward/0.1.7/pyforge-steward/SKILL.md` line 328
      lists "the Tier-3 feed" among the session preconditions; the finding is `ticket-store` after this Story
      (`src/shared/packages/pyforge-steward/src/pyforge/steward/session.py`, `_ticket_store_finding`, line 369). The
      skill is Skill Forge's output and no compile may run in this build. Closes with Story 165.10 (steward's own
      skill and persona read v7).
      2026-12-12, at the close: Story 165.1 edited the compiled skill in place, and the line that says the session
      check reads the Tier-3 feed is line 335 on the wave's branch.
    location: .claude/skills/pyforge-steward/0.1.7/pyforge-steward/SKILL.md:335
    severity: low
  - summary: >-
      `steward estate` still reads the applied BMAD version from the 6.x manifest, so its BMAD table says `unknown` on
      the v7 tree.
    evidence: |-
      2026-12-12, steward Story 165.3 build. `src/shared/packages/pyforge-steward/src/pyforge/steward/estate.py`
      line 406 (`_bmad_table`) and line 577 read `_bmad/_config/manifest.yaml`, which the v7 tree does not have.
      `provision.applied_core_version` (this Story) reads the core module's record; the estate duty is outside this
      Story's Surface. Closes with Story 165.2 (estate realize judges a v7 tree) or Story 165.11.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate.py:406
    severity: medium
  - summary: >-
      A Skills CLI stopped at its timeout leaves any process it started running.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. `subprocess.run` kills only the direct child, so a CLI that
      spawned `git clone` leaves it running after the timeout. Remedy named by the review: `start_new_session=True`
      and `os.killpg`. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1910
    severity: low
  - summary: >-
      The Skills CLI runner passes no `stdin=DEVNULL`, and a CLI that could not be run still says it may have written.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. The note after a CLI that never started is the same may-have-
      written note as after one that stopped. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1908
    severity: low
  - summary: >-
      The TEA answer's pre-check names no file for a config that is not UTF-8, and a `config.toml` that is a folder
      passes it.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. A folder in place of the config passes the pre-check and
      fails after the lock is written, with exit 70. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:2103
    severity: low
  - summary: >-
      A harness or repository token read from the module set reaches the Skills CLI's argv unchecked.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. A token that starts with a dash is read by the CLI as an
      option. The fix session left it: harness ids are held to the seven by `skill-lock-check`, and the dash guard
      covers row and skill names only. Owner: steward (no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1884
    severity: low
  - summary: >-
      The no-plant guard of pipeline-truth's tests misses a manifest path joined with `+`.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. The guard reads string constants from the AST, so `"_config"
      + "/manifest.yaml"` as two constants joined at run time passes it. Owner: steward (the review's word; no Story
      is named).
    location: src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py:518
    severity: low
  - summary: >-
      A `source` that is not a string raises `TypeError` in the install-record reader.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. Found as already there before this Story. Owner: steward (the
      review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1690
    severity: low
  - summary: >-
      The catalog's prose output for the retired modules `bmb` and `cis` was left as it is.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. The review's own words are 'prose hint for bmb, cis'; it
      found the JSON `install_hint` of both, null on a v7 tree, right. Owner: steward (the review's word; no Story is
      named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/catalog.py:728
    severity: low
  - summary: >-
      Seven guard and fallback lines of the Story's code are pinned by no test.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.3. The review's lines on the lane, and where each is on the
      wave's branch: the refusal of a module table that is not a table (`provision.py:2002-2003`, now `:2003-2004`);
      the one-folder-name test of `skill_tree.py:90`; the `except RuntimeError` of the install hint
      (`provision.py:1867-1868`, now `:1868-1869`); the unreadable-ticket-file naming in `session.py:439` and `:442`;
      the missing-record `FileNotFoundError` of `provision_row` (about `provision.py:2087`, the line of mutant P35);
      and the bmad skill's owner lookup (`suite.py:754`, mutant U07). Owner: steward (the review's word; no Story is
      named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:2003
    severity: low
  - summary: >-
      A foreign link in a harness folder that resolves is still a note, not a refusal.
    evidence: |-
      2026-12-12, the fix session of Story 165.3, left as Story 164.13's design; the fix session of Story 164.7 may
      change it. Owner: steward (no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py:169
    severity: low
  - summary: >-
      The estate catalog's installer recipe still prints the 6.x `--custom-source` command, and the test that holds a
      hint to v7 misses a plain `bmad-method install --action update`.
    evidence: |-
      2026-12-12, the separate review of Story 165.3. Finding D10 of the first review, given as medium-low (the higher
      is written); the fix session closed its `catalog.py` part and left these two. Owner: steward Story 165.11 (the
      lead session's decision of 2026-12-12).
    location: recipes/pyforge-estate-catalog/pyforge_estate_catalog_install.py:27
    severity: medium
  - summary: >-
      The provision success message names no next step, such as the estate's `bmad-setup` task.
    evidence: |-
      2026-12-12, the separate review of Story 165.3. Finding D11 of the first review, low; the fix session left it.
      Owner: steward Story 165.11 (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:2159
    severity: low
  - summary: >-
      `--list-modules` merges the install record's module codes and the module set's row names in one namespace.
    evidence: |-
      2026-12-12, the separate review of Story 165.3. Finding D12 of the first review, low; the fix session left it.
      Owner: steward Story 165.11 (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1769
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the v7 tree there is no `_bmad/_config/manifest.yaml` and no Tier-3 sprint-status feed, and the 6.x installers are gone. Module provisioning still drives a 6.x conda installer by install class (and, since Story 164.13, refuses `--module tea`, `--module utility-skills` and `--plugin labs`, whose names the lock holds); the suite's pipeline-truth reads the applied core version from the manifest and judges TEA wired from the 6.x roster in `_bmad/custom/config.toml`; the catalog prints `bmad-method install --custom-source` as its install hint; and the session check's sixth finding looks for the Tier-3 feed and prints a `cp` of the ledger as its remedy.

**Approach:** steward reads the v7 install record, the lock and each installed module's `bmod.toml`, in one place in `provision.py`, by upstream's own reading (a `bmod.toml` with a `[bmod]` table is a module record; its skills are its `skills` list, else the folder that holds it; a skill whose `[skill] bmod` names a folder with no record, or a listed skill with no folder, is the partial install upstream warns of). `--list-modules` lists the record. On a tree with a module set, `--module <name>` and `--plugin labs --skill <name>` provision by the module set's row: a row whose skills the lock and the folders already hold is reported provisioned and the Skills CLI does not run (steward still makes a missing harness link and, for the tea row, writes TEA's `test_artifacts` answer where it does not hold); otherwise, on a committed tree, steward runs the Skills CLI the locked `bmad-method` carries for that row, for the seven harnesses, with telemetry off, then makes each missing harness link (`skill_tree.link_harnesses`), and the layout check of Story 164.9 holds the result. Pipeline-truth's applied core version and TEA's wired stage read the record. The catalog's hints name the Skills CLI. The session check's sixth finding reads the active station's tickets through `pyforge.core.ticket_tree`.

Ledger key: `165-3-module-provisioning-the-suite-s-pipeline-truth-and-the-session-check-read-the-v7-install-record`. Type / Effort / Deps: chore / M / S-164.2, S-164.6, S-164.13 (built, in review), marshal:S-139.1 (built, in review). Flag: none (a chore).

### Readings this Story makes

1. **What `--module tea`, `--module utility-skills` and `--plugin labs` do on v7.** The When decides it: "a module is provisioned by adding its row to the module set and installing by the route of Story 164.1, for the seven harnesses and into the real tree as Story 164.13 leaves `_install_tree`". On a tree with a module set, each of the three resolves to its row (`tea`, `utility`, `labs`; `utility-skills` is the 6.x name of the `utility` row) and is installed by the route of Story 164.1, the Skills CLI, which writes the locked names; steward's own writers still never write a locked name (Story 164.13's rule is not weakened: the 6.x writers are not called on such a tree). On this repository all three rows are installed, so each reports provisioned and runs nothing; a missing harness link, or for `tea` a `test_artifacts` answer that does not hold, is still written.
2. **Who adds the row.** A row needs a ref and the commit it resolved to, which steward cannot resolve offline, and the module set's own header says the file and the lock change together. So the row is added to `docs/governance/bmad-module-set.toml` by hand, as Story 164.1 added each, and `steward provision --module <row>` installs a row that is there; a name with no row is refused, naming the file and the fields a row holds. No flag is added. The lead may read the When as asking steward to write the row; the question is in the hand-back.
3. **A tree with no module set** (no v7 record) keeps the 6.x path unchanged, so the 6.x fixtures of the provisioning tests stand; the estate has no such tree. Retiring the 6.x path is left as a `deferred:` entry.
4. **What the session check's sixth finding reads.** `ticket_tree.read_statuses` on the active station's initiative (no process, so a session start needs neither `uv` nor its cache); the finding is named `ticket-store`, since it no longer reads a feed. A missing initiative or a `tickets.toml` that does not parse is the finding, with the store's own `tickets.py status` command as the remedy.
5. **TEA's `test_artifacts` answer** is the program folder, `{project-root}/` and the store root `pyforge.core.planning_store.store_root` gives, as Story 164.3's conversion wrote it into `_bmad/custom/config.toml` (judgment J22). Provisioning TEA on v7 holds that pin under `[modules.tea]` and changes no other key.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-196 and STEWRD-CAP-191; FR-70, FR-65. Amends, by the lead's render under the operator's approval, STEWRD-CAP-18 to STEWRD-CAP-21 and STEWRD-CAP-27 to STEWRD-CAP-29 where they name the 6.x installer or its manifest, and STEWRD-CAP-117's install hint. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red, on the untouched code, with the guard removed, or on a planted input; keep its log in the lane's scratch folder.
- Run every writer only on a fixture tree under `tmp_path`, with a fake Skills CLI; read every verdict from its exit code.
- Reach the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; no store literal in steward's source.

**Never:**
- Never run a real provisioning, install, setup, Skill Forge compile or the Skills CLI; never write under `.agents/skills/`, `_bmad/`, the lock or a module record of the worktree.
- Never weaken the lock rule of Story 164.13: no steward writer overwrites a locked name.
- Never edit a `SPEC.md`, memlog, ledger, `tickets.toml`, `contract.md`, `oracle-map.md`, the adoption register, `install-class-playbook.md` or `install-matrix.md`: the lead applies the rows handed back.
- Never touch `upgrade.py` (Story 165.1's lane), `pixi.toml`, `pixi.lock` or `environment.yaml`.

## Acceptance Criteria

**Given** module provisioning drives the 6.x installer by install class and stores TEA's `test_artifacts` answer as `{output_folder}/planning-artifacts`; pipeline-truth reads the applied core version from `_bmad/_config/manifest.yaml` and judges a member wired by its install class; the catalog prints `bmad-method install --custom-source` as its install hint; and the session check's sixth finding is the Tier-3 sprint-status feed, with a `cp` of the ledger as its remedy
**When** each reads the v7 install record (the lock and each installed module's `bmod.toml`), a module is provisioned by its row in the module set and the route of Story 164.1, for the seven harnesses and into the real tree, the catalog's hint names the Skills CLI, and the session check's sixth finding reads the store through `pyforge.core.ticket_tree`
**Then** `steward suite pipeline-truth --json` and `steward session check` exit as they do today on a tree with no `_bmad/_config/manifest.yaml`, and their tests plant no such file; `steward provision --list-modules` lists the installed modules from the record and names a module whose record and skills disagree; after a provisioning run in a fixture tree the layout check of Story 164.9 exits 0; a test fails when a hint or a remedy names a 6.x command; `contract.md` lists every flag that changes (none; the rows that change are handed to the lead)
**And** TEA's `test_artifacts` answer follows Story 164.3; both halves of steward's suite pass in `pyforge-steward` but for the ids failing at the start commit; the evidence names each other lane still red and the Story that repairs it

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts .pixi/envs/pyforge-steward/bin/python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py src/shared/packages/pyforge-steward/tests/unit/test_provision_list_modules.py src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py src/shared/packages/pyforge-steward/tests/unit/test_session.py src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py` exits 0.
- Both halves of steward's suite, each pytest call run by hand: no failing id that did not fail at `b04c01cc82`.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0; `skill-lock-check` and `bmad-override-check` exit as at the start; `tests/scripts/test_planning_store_has_one_resolver.py` passes.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-196 and STEWRD-CAP-191; FR-70, FR-65.
- Dream: `docs/dreams/pyforge-steward.md`, the entries from 2026-12-06 on, those that record Stories 164.1, 164.2, 164.6, 164.9 and 164.13 among them.
- Epic: Epic 165, wave 2 of the execution branch; this Story's branch is `v7-w2-steward-c`, cut from the provisional base `b04c01cc82`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, `SPEC.md` amendments, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-steward-c` from `b04c01cc82`; status `in-review`. The lead's separate review judges it.

**What changed:**

- `provision.py` reads the v7 install record (`read_install_record`, `install_record_states`, `applied_core_version`): the lock, the module set's rows and each `bmod.toml` under `.agents/skills/`, by upstream's reading. `--list-modules` lists the record and names a partial install. On a tree with a module set, `--module <name>` and `--plugin labs --skill <name>` resolve to the row (`utility-skills` is the 6.x name of `utility`) and `provision_row` installs it through the Skills CLI the locked `bmad-method` carries, for the module set's harnesses, with `DO_NOT_TRACK=1`, only on a committed tree, then makes the missing harness links; a row the lock already holds runs nothing. Provisioning TEA holds `[modules.tea] test_artifacts` at `{project-root}/` plus the store root. A tree with no module set keeps the 6.x path.
- `skill_tree.py`: the locked-name refusal names the lock, the module set's row and the command to run (Story 164.13's second finding).
- `suite.py`: the applied core version and the installer-tree and module wired stages read the install record; the 6.x manifest is not read.
- `session.py`: the sixth finding is `ticket-store`, read through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; `cli.py`'s `--project` help says so.
- `catalog.py`: the pointers, the installer note and the snapshot README name the Skills CLI; the pointers payload key `custom_source` is now `skills_cli_add`.
- `docs/how-to/bootstrap-a-machine-with-steward.md` names the `ticket-store` finding.

**Each Then, its test, its red log** (logs under the lane's scratch folder, `red/`):

- pipeline-truth and the session check exit as today on a tree with no 6.x manifest, and their tests plant none: `test_cli_pipeline_truth_json_exits_as_today_on_a_tree_with_no_6x_manifest`, `test_the_pipeline_truth_and_session_tests_plant_no_6x_manifest`, `test_session_check_exits_as_today_on_a_tree_with_no_6x_manifest` (`red/suite-red.log`, `red/plant-red.log`, `red/session-red.log`).
- `--list-modules` lists the record and names a disagreeing module: the seven `test_v7_*` tests of `test_provision_list_modules.py` (`red/record-reader-red.log`).
- the layout check exits 0 after a provisioning run in a fixture tree: `test_provisioning_a_module_by_its_row_writes_the_real_tree_and_makes_both_links`, `test_provisioning_tea_by_its_row_holds_the_store_answer_and_leaves_one_tree` and the restated one-tree tests (`red/v7-route-red.log`).
- a test fails when a hint or a remedy names a 6.x command: `test_no_hint_or_remedy_steward_prints_on_a_v7_tree_names_a_6x_command` and `test_the_6x_command_pattern_fires_on_each_6x_form` (`red/catalog-hint-red.log`); the restated catalog pointer tests (`red/catalog-pointers-red.log`).
- TEA's answer follows Story 164.3: `test_v7_tea_answer_is_held_with_every_other_line_kept` and the two restated assertions of `test_provision_module_installers.py` (`red/v7-unit-red.log`).
- Story 164.13's guards are each tested alone (`test_v7_*` guard tests, parametrized), each killed by its own mutation (`mut/m1.log` to `mut/m6.log`).

**Measured** (each verdict from its exit code, logs in the lane's scratch folder): at `b04c01cc82`, 95 failing ids (pkg1 1, pkg2 1, a 2.0 s load flake that passed alone, live1 93, live2 0). On the build, pkg1 fails only `test_upgrade_native_path_spot_checks::test_catalog_argv_cited_in_tracked_install_matrix` (as at the start), pkg2 and live2 pass, and live1 fails the same 93 ids as at the start; no new failing id. The two `test_skf_steward_skill` ids the first final run showed red (the `--project` help had taken a second line of `cli.py`, so the compiled skill's anchors moved) pass after the help went back to one line. `lint-types` exits 0; `skill-lock-check` exits 0 and `bmad-override-check` 2 (could-not-run: `_bmad/render/.gitignore` is missing), each as at the start; `tests/scripts/test_planning_store_has_one_resolver.py` passes.

**Not run:** no real provisioning, no Skills CLI, no `bmad setup`, no Skill Forge compile; every writer ran on a fixture tree under `tmp_path` with a fake Skills CLI. The Skills CLI argv is the installer's `src/skills-cli.js` `addArgv` form without two of its flags: the installer also passes `--metadata` (its JSON) and, when asked to copy, `--copy`; steward passes neither (read, not run).

**Fix after re-review, 2026-12-12** (a second fix session, on branch `v7-w2-steward-c` from `263400da62`; status stays `in-review`, and the lead runs the acceptance check):

- The re-review's finding F2: `provision.py`'s `SkillsCliDidNotFinish(RuntimeError)`, added by the first fix for D1, was not rooted at `pyforge.core.errors.PyforgeError`, and core's ratchet `src/shared/packages/pyforge-core/tests/meta/test_station_exclusions_only_shrink.py::test_unreparented_roots_equal_the_pins` named it.
- Red first (`-m live_tree`, exit 1, `1 failed, 17 passed`): `new entries outside the guard, not in _UNREPARENTED_ROOTS: ['pyforge-steward/src/pyforge/steward/provision.py::SkillsCliDidNotFinish', 'pyforge-steward/src/pyforge/steward/skill_tree.py::SkillWriteRefused']`.
- Fix, commit `89e3b0333b` ("Root SkillsCliDidNotFinish at PyforgeError so the station-roots ratchet does not name it"): `from pyforge.core.errors import PyforgeError` after the `atomic_write` import, and `class SkillsCliDidNotFinish(PyforgeError, RuntimeError):`. The MRO keeps every `RuntimeError` catch. No pin was added to the ratchet.
- Green (same command, exit 1, `1 failed, 17 passed`): `new entries outside the guard, not in _UNREPARENTED_ROOTS: ['pyforge-steward/src/pyforge/steward/skill_tree.py::SkillWriteRefused']`; no `provision.py` entry remains. `SkillWriteRefused` is Story 164.13's older class, fixed by the 164.7 fix lane, and `skill_tree.py` was not touched here.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0. The Story's provision tests (`-k "provision or skills_cli" -m "live_tree or not live_tree"` over steward's tests) exit 1 with `2 failed, 248 passed, 4903 deselected`: the two failures, `tests/meta/test_adoption_register.py::test_skill_routing_matches_ad2_for_every_currently_provisioned_row` and `tests/unit/test_provision_install_class_playbook.py::test_playbook_cites_install_matrix_and_lists_six_classes`, are two of the live half's 93 known ids (each reads a spec file under the old `_bmad-output/projects/` path, absent on this tree, and both are in the failing ids of the review's live half); no new failing id.

### Reviews and `done`, 2026-12-12 (the lead session)

Two separate reviews, by the same reviewer, each sent this Story back, and the second fix was accepted by the lead
session's own check, so `review_loop_iteration` is 2.

Round 1, on the lane's head `07cfadedb1`, sent it back on one finding, F1: the guard that the tests of pipeline-truth
and the session check plant no 6.x manifest searched for the literal path, so a path built in parts passed it. It
listed deferrals D1 to D13. Measures, as the reviewer took them: Thens (a) to (f) hold apart from F1 and D10; 60
mutants, 44 killed and 15 survived (all deferrals); the package half's first segment exit 1 with the same single id as
the base and its second exit 0; the live half's first segment exit 1 with the same 93 ids as the base and its second
exit 0; `lint-types` exit 0; the store guard 15 passed; the skill anchors 8 passed; `skill-lock-check` exit 0. The fix
session (17 commits) took F1, D1 to D10 and D13, each code change shown red first.

Round 2, on `263400da62`, cleared F1 and D1, D2, D3, D5, D6, D10 and D13 as asked (51 mutants, 44 killed; the package
half the same 1 id; the live half the same 93 ids; `lint-types` and `skill-lock-check` exit 0; the store guard 15 and
15; the skill anchors 8; the scope clean, the cheat sheet and `browse.yaml` being generator output whose `--check`
exits 0). It sent the Story back on F2 only: `SkillsCliDidNotFinish`, new in the fix for D1, was not rooted at
`PyforgeError`, and core's `test_unreparented_roots_equal_the_pins` named it. Its contract finding: rows 109 and 127
true word for word, and row 78 true in substance with three edits, made at this close.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words). From round 1: both renames stay (the session check's sixth finding
`ticket-store`, was `tier3-feed`, and the catalog pointers' key `skills_cli_add`, was `custom_source`; no reader of
either outside steward); the operator adds a module-set row by hand, with no new flag; the 6.x provisioning path stays
until a named Story after the cutover; the catalog's local-directory hint stays unrun, and the cutover proof runs it.
From round 2: the review budget of the operator's ruling (bx) was spent, so the two-line F2 fix went to a small fix
session and the lead session accepted it by its own mechanical check, with no third review: core's ratchet on the lane
(1 failed, 17 passed) names only Story 164.7's `SkillWriteRefused`, and the fix diff is the two lines. Contract rows
78, 109 and 127 of steward's contract take the builder's text, row 78 with the review's three edits (the parenthesis
about the crash with exit 70 dropped, the backslash added to the names that are not one folder name, and "stopped"
said to hold for the direct child only). The rest of finding D10, D11 and D12 go to steward Story 165.11.

The lane was landed by cherry-pick, 31 commits. One conflict, in the stamp of `docs/reference/station-cheat-sheet.md`,
took the lane's lines; the page is to be regenerated with `docs-station-cli` before the wave closes, with
`docs/reference/github-workflows.md`. The lane's eight steward test files pass on the wave's branch (466 passed, 1
skipped, exit 0).

Landed on the wave's branch as `458f768619` (the plan, `draft`) to `f73fc8b400` (the plan, with the second fix).

Stays open: seventeen deferrals in this plan, three medium (the plan and matrix paths of pipeline-truth, `steward estate`
reading the 6.x manifest, and the estate catalog's recipe) and fourteen low. Story 165.5 or 165.4 owns the first,
Story 165.2 or 165.11 the second and Story 165.11 the third; Story 165.10 owns the compiled skill's prose and Story
165.11 the Manticore how-to. The round-1 review found STEWRD-CAP-196 loose as the capability of the install-record reader and
asked the lead session to confirm it; no confirmation is in the lead session's notes. No real provisioning, Skills
CLI run, setup or compile was run by the build or the reviews; the cutover proof runs the catalog's local-directory
hint once (the builder names Story 165.9 or Story 165.12).

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-steward-c` from the Story's text in the archived v6 `epics.md`, released by ruling (cb). Status `draft`.
- 2026-12-12: built; `ready-for-dev`, `in-progress`, then `in-review` for the lead's separate review. The surface gains `cli.py` (the `--project` help) and `test_catalog.py` (the two pointer tests restated).
- 2026-12-12: the lead's separate review sent the Story back on one finding, F1 (the guard that pipeline-truth's and the session check's tests plant no 6.x manifest read source text, so a manifest path built in parts passed it), with deferrals D1 to D13.
- 2026-12-12: fix session on branch `v7-w2-steward-c` from `07cfadedb1`, one commit per item, each code change's test shown red first: F1 (the guard reads string constants from the AST, with a self-test fed the old helper); D1 (a Skills CLI that times out or cannot run is the same refusal, with the may-have-written note); D2 (TEA's answer is re-parsed and read back, every other key unchanged and the line ends kept, or the file is left as it is and named, before the Skills CLI runs); D3 (every wanted skill of a row is held to the write guard before the CLI runs; the CLI runs for the missing skills, and links are made for every wanted one); D4 (one test per untested guard branch); D5 (a skill or row name that starts with a dash is refused before any argv); D6 (an unreadable ticket file is the finding, naming it; a missing initiative folder's remedy names what to check, not a command on it); D7 (the locked-name refusal ends on its last line); D9 (the session duty's help and the session-start hook's comment name the planning store's tickets; the station cheat sheet regenerated); D10 (on a tree with a module set, the catalog's hint for a wielded module is its row of the module set, or none; `browse.yaml` re-rendered); D13 (one release-tag test for the lock-tag fallback); D8 (this plan's wording: a provisioned row can still write a missing harness link and TEA's answer; steward's argv leaves out the installer's `--metadata` and `--copy`, as `provision.py`'s comments now also say; line citations moved). Test-only commits pin what the review's surviving mutants showed untested (an unreadable lock, a partial module's probe detail, the hint's harness list, a row skill held only as a link, a codeless module's hint). D11 and D12 are not this session's. The surface gains `.claude/hooks/session-start.sh`, `docs/reference/station-cheat-sheet.md` and `docs/foundry/frames/browse.yaml`. Status stays `in-review`. The re-run bar: the Story's eight test files pass; both halves of steward's suite, compared id for id with the review's reports, fail only the package half's `test_upgrade_native_path_spot_checks.py::test_catalog_argv_cited_in_tracked_install_matrix` and the live half's same 93 ids; `pixi run --frozen -e pyforge-guild lint-types`, `skill-lock-check`, `test_skf_steward_skill.py` and `tests/scripts/test_planning_store_has_one_resolver.py` pass; the review's surviving mutants are re-run, each killed but P35 (`provision_row`'s no-record refusal, which every caller's `_is_v7_tree` check makes unreachable) and U07 (the owner of `bmad` pinned to the code `core-tools`, which every record upstream writes holds).
- 2026-12-12: second fix session on branch `v7-w2-steward-c` from `263400da62`, for the re-review's one finding F2: `SkillsCliDidNotFinish` is rooted at `PyforgeError` (commit `89e3b0333b`), shown red first against core's `test_unreparented_roots_equal_the_pins`; no pin added; `SkillWriteRefused` (`skill_tree.py`, Story 164.13) is the 164.7 fix lane's. Status stays `in-review`.
- 2026-12-12: `done`, closed by the lead session after two separate reviews (each sent the Story back; the second fix was accepted by the lead session's mechanical check, with no third review; `review_loop_iteration` is 2). The Result's last part holds the reviews, the lead session's decisions and what stays open; twelve deferrals are added from the reviews and the fix sessions, and two of the five the plan held are moved to where the code now is.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-64` (FR-65) and `STEWRD-REQ-69` (FR-70). Restored on the evidence of `archive-v6/epics.md` line 12011, the archived Story 165.3's `**FR/AD:**` field: spec-pyforge-steward CAP-196 and CAP-191; FR-70, FR-65; amends spec-pyforge-steward CAP-18 to CAP-21 and CAP-27 to CAP-29 where they name t

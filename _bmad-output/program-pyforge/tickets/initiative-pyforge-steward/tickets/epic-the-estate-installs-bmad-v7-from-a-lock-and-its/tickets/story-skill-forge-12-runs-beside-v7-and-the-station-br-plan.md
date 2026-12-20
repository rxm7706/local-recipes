---
title: "164.7: Skill Forge 12 runs beside v7, and the station briefs still validate"
type: chore
ticket: 7
created: '2026-12-12'
status: done
story: 164-7-skill-forge-12-runs-beside-v7-and-the-station-briefs-still-validate
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-nothing-writes-a-real-folder-into-a-harness-fold.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-v7-setup-runs-from-tracked-answers-the-v6-leftov-plan.md
  - docs/governance/estate-skills.toml
  - docs/governance/pin-policy.yaml
warnings: []
deferred:
  - summary: >-
      Two tracked files of `_bmad/skf/` differ from the Skill Forge 12.0.0 package `pixi.lock` pins: the tree's bytes
      are the estate's (mason Story 27.1's edits), and closing the difference needs a package or recipe change.
    evidence: |-
      2026-12-12, steward Story 164.7 build, on `b04c01cc82`. A sha256 compare of the eighteen Skill Forge folders
      (the sixteen `skf-*`, `shared`, `knowledge`) against the package's `src/` in the Guild environment
      (`.pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src`; the package is
      `bmad-module-skill-forge-12.0.0-h5585027_0.conda`, sha256
      `3f2b22feb8608e7b15978c12cb33acaedf2dcf561254c71f3b0685fec6bcbed6`, which `pixi.lock` pins and the
      environment's `conda-meta` record matches): the 441 files under `.agents/skills/` equal the package's 441; the
      same 441 paths under `_bmad/skf/` differ in two. `_bmad/skf/shared/scripts/schemas/skill-brief.v1.json`: the
      tree's `amendments` items require `action`, with seven values, `retro-mirror` among them; the package's require
      only `category`. `_bmad/skf/shared/scripts/skf-provenance-gap-dispatch.py`: the tree skips a `retro-mirror`
      amendment when it picks the dominant action. The tree side is newer: mason Story 27.1 made the edits
      (`11ba2820d5`, on Skill Forge 2.x) and steward Stories 100.9 and 100.10 carried them onto 12.0.0
      (`6aa2525f0b`); `module.yaml` and `module-help.csv` are equal. The skills run the tree's copies
      (`{project-root}/_bmad/skf/shared/scripts/...`: seven references to the brief validator, one to the dispatch
      script), not the laid `.agents/skills/shared/`; both validators exit 0 on the eight station briefs (no brief
      holds a `retro-mirror` amendment). A Skill Forge `update` would overwrite both. This answers the first half of
      Story 164.13's fifth deferral (which bytes are the estate's); its second half, that the package and the tree
      agree, moves here. Closes when the `recipes/bmad-module-skill-forge/recipe.yaml` build carries the two edits (a
      patch, a rebuild and an upload, or an upstream release that holds them) and the compare shows no difference, or
      when the operator rules the edits go. None of those is this Story's: the recipe, `pixi.lock` and `_bmad/skf/`
      are not its to change. Since the fix of 2026-12-12 the list is held:
      `test_the_module_tree_differs_from_the_package_in_exactly_the_estates_two_edited_files` in
      `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py` compares the 443 files the
      package's `src/` and `_bmad/skf/` both hold and fails on a third difference or when one of the two stops
      differing (where the Guild environment is installed; see the CI deferral).
    location: _bmad/skf/shared/scripts/skf-provenance-gap-dispatch.py:425
    severity: low
  - summary: >-
      No session has shown Skill Forge compiling, exporting or updating a skill into the one real tree: that needs an
      AI harness session, which no build session may start (the operator's).
    evidence: |-
      2026-12-12, steward Story 164.7 build. The named step that links a compiled skill is `link` in
      `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py`
      (`python -m pyforge.steward.skill_forge link <name>`), proven on a fixture tree only. The session the operator
      runs, on the v7 tree: compile one skill (`skf-quick-skill` or `skf-create-skill`); see a real folder
      `.agents/skills/<name>/` (`skills_output_folder` in `_bmad/skf/config.yaml`) and nothing new under
      `.claude/skills/` or `.devin/skills/`; add the name to `docs/governance/estate-skills.toml`; run the `link`
      step; `pixi run -e pyforge-guild skill-lock-check` exits 0. Then `skf-export-skill` on it writes its snippet in
      the format `_bmad/custom/skf-snippet-format.md` gives (the override the lookup test shows merged) and changes
      only the managed section of the instruction file; `skf-update-skill` keeps the folder real and its links.
      Carries the remainder of Story 164.13's first deferral (the compile seen on the v7 tree). Closes on that
      session's record.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:172
    severity: medium
  - summary: >-
      The eighteen-folder equality test, and since the fix of 2026-12-12 the two-file test beside it, skip in CI's
      steward live job, which installs only the `pyforge-steward` environment, so the packaged source they compare
      with is absent there.
    evidence: |-
      2026-12-12, steward Story 164.7 build. `test_the_eighteen_folders_equal_the_package_pixi_lock_pins` in
      `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py` skips with a reason when
      `.pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src` is absent; the job in
      `.github/workflows/pyforge-station-tests.yml` installs `pyforge-steward` alone. The pixi task
      `steward-share-tree-test` runs steward's Guild-environment tests by node id and is where this one belongs; its
      command is in `pixi.toml`, which is not this Story's. The fix of 2026-12-12 adds
      `test_the_module_tree_differs_from_the_package_in_exactly_the_estates_two_edited_files`, selected and skipped
      the same way. Closes when that task names both node ids.
    location: src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py:673
    severity: low
  - summary: >-
      `lay` also refuses on a ` D` line and on the `??` output of a first lay, where nothing would be lost.
    evidence: |-
      2026-12-12, the separate review of Story 164.7. In the narrow re-review of the fix, low: the dirty check of
      `lay` refuses on every line `git status --porcelain --untracked-files=all` prints over the paths it writes, so a
      deleted tracked file (` D`) and the `??` output of a first lay stop it too, though nothing is lost there. Owner:
      steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:161
    severity: low
  - summary: >-
      `link` reports `not linked` for a harness link whose target is right but spelled another way.
    evidence: |-
      2026-12-12, the separate review of Story 164.7. In the narrow re-review of the fix, low: `link` prints `not
      linked` and exits 1 for a right target spelled differently, and the estate's own links use the text of operator
      ruling (bd). Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:329
    severity: low
  - summary: >-
      No test pins `--untracked-files=all` in the dirty check of `lay`.
    evidence: |-
      2026-12-12, the separate review of Story 164.7. In the narrow re-review of the fix, low: the flag is at
      `skill_forge.py:142` and no test pins it; the test of the dirty refusal is the one named here. Owner: steward
      (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py:319
    severity: low
  - summary: >-
      Ruling (p), read literally ('both halves pass'), is not met on this Story's base: the same steward test ids are
      red at the start and at the end, and the plan maps none of them to the Story that repairs it.
    evidence: |-
      2026-12-12, the separate review of Story 164.7, finding 3 of the first round, given as low-medium (the higher is
      written). The 94 failing ids at the build (1 in the package half, 93 in the live half) come from the provisional
      converted store, which still holds v6 contract paths; by the Story texts, 165.5, 165.7 and 165.11 repair them,
      and the ids are not mapped one by one. At the fix's measure on the wave's branch the package half had the same 1
      failing id at both ends and the live half the same 97, none new. One of them names this Story's module,
      `test_fresh_clone_path_does_not_drive_module_skill_forge`, which reads the v6 path of the install-class
      playbook. Owner: steward Stories 165.5, 165.7 and 165.11 by their texts (the review's word).
    location: src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py:99
    severity: medium
  - summary: >-
      The `changes` filter of the lint-types workflow does not list `.agents/skills/**`.
    evidence: |-
      2026-12-12, the separate review of Story 164.7, finding 4 of the first round, second half, low. The fix took the
      first half (the node ids of the two equality tests belong to the pixi task `steward-share-tree-test`, a
      deferral above) and not this one. Owner: steward (the review's word; no Story is named).
    location: .github/workflows/lint-types.yml:86
    severity: low
  - summary: >-
      `verify` and `skf-tree` do not read a file's mode, and `skf-tree` passes when both commits hold no `_bmad/skf/`.
    evidence: |-
      2026-12-12, the separate review of Story 164.7, finding 6 of the first round, low. A file whose mode changed is
      equal to the check, and two commits that both hold no `_bmad/skf/` give 0 moved files and exit 0. The fix did
      not take it. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:280
    severity: low
  - summary: >-
      The lookup falls back to the skill's bundled `customize.toml`, so a missing v7 resolver does not fail 15 of the
      16 lookups.
    evidence: |-
      2026-12-12, the separate review of Story 164.7, finding 7 of the first round, low. With v7's resolver absent, 15
      skills still resolve through the bundled `customize.toml`; only `skf-export-skill`, which has an override file,
      fails. The fix did not take it. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:222
    severity: low
  - summary: >-
      The lookup's not-JSON, no-table and no-skills branches have no test.
    evidence: |-
      2026-12-12, the separate review of Story 164.7, finding 10 of the first round, low: mutants of those branches
      survive. They are at `skill_forge.py:249` (the output is not JSON), `:252` (no table of the key in the JSON) and
      `:261` (no Skill Forge skill to look up). The fix took the `link` refusals of the same finding (mutants M51 and
      M52) and not these. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:249
    severity: low
---

<intent-contract>

## Intent

**Problem:** Skill Forge 12 stays outside the Skills CLI lock (operator ruling 2026-12-07 (y), 'Outside, from conda
package (Recommended)'): its sixteen `skf-*` skill folders and the `shared` and `knowledge` folders beside them are
laid from the conda package `pixi.lock` pins, under `.agents/skills/` with their links in the harness folders (Story
164.13). On the tree this lane starts from, that lay step is reached only from the 6.x apply of the upgrade duty,
which v7 retires; no step lays or links a Skill Forge folder beside v7's installs, and no step makes the links of a
skill Skill Forge compiles. Nothing proves that each Skill Forge skill's customization lookup works against the
resolver v7 setup installs.

**Approach:** a new module, `pyforge.steward.skill_forge`, the estate step for Skill Forge beside v7, run as `python
-m pyforge.steward.skill_forge lay|verify|link NAME|lookup|skf-tree BEFORE AFTER` (exit 0 holds, 1 a finding or a
refusal, 2 cannot judge). `lay` calls the upgrade duty's own lay step (Stories 100.12 and 164.13: `refuse_write`
before each write, `link_harnesses` after) and then its verification, Story 100.12's check; `link` makes a compiled
skill's harness links; `lookup` runs each skill's lookup as its `SKILL.md` does, through Skill Forge's helper and
v7's resolver; `skf-tree` lists the tracked files of `_bmad/skf/` and its manifest that moved between two commits.
`upgrade.py`, `provision.py` and `cli.py` do not change: lanes b and c rewrite them. `skill_tree.py` changed once,
in the fix of 2026-12-12: its refusal is rooted at `PyforgeError` (see Result). Since that fix `lay` refuses,
with nothing written, uncommitted changes under the paths it writes, and a folder it refuses to write is a
finding; `link` that leaves a harness link reading another text is a finding; `SKILL_FORGE` is
`upgrade.SKILL_FORGE_MODULE`; both child processes go through `pyforge.core.process`.

Ledger key: `164-7-skill-forge-12-runs-beside-v7-and-the-station-briefs-still-validate`. Type / Effort / Deps: chore /
M / S-164.2 (done), S-164.13 (built, in review). Flag: none (a chore).

### Readings this Story makes

1. "the laying step ... runs beside v7's installs": the named step runs after v7 setup and the Skills CLI install,
   on the tree they leave, and lays and links only Skill Forge's folders; the fixture test builds that tree (a locked
   skill with its links, the lock, the module set, the estate's list) and holds the layout check to exit 0 after
   it. It is a module entry point, not a `steward` verb: the CLI and the v7 apply are lane b's (Story 165.1), whose
   apply already runs the lay step as its `skill-forge` step.
2. "against the installed `resolve_customization.py` or a copy of the 6.x script kept at a path setup does not own":
   the installed v7 resolver serves all sixteen lookups, so no copy of the 6.x script is kept. Had one been needed,
   it would go nowhere under `_bmad/scripts/`: v7 setup owns that path and overwrote the script there (Story 164.2,
   `ab72d73457`).
3. "a test resolves the customization of each of the sixteen skills": the lookup is the one each `SKILL.md` runs,
   `skf-resolve-customization.py --skill {skill-root} --project-root {project-root} --key workflow|agent --facts`,
   with the step's own interpreter where the skill uses `uv run`; a skill fails on a non-zero exit, on output that
   is not JSON or on JSON without its table, the three cases its `SKILL.md` reports as
   `customization_resolver_unavailable`.
4. "`_bmad/skf/` holds the same tracked files before and after setup and cleanup": setup is not run here. The check,
   `skf-tree`, is proven on a fixture repository; applied to Story 164.2's own commits it shows that setup's first
   run and the cleanup moved none of the 446 tracked files of `_bmad/skf/` and `skf-manifest.yaml`.

### Living CAP citations

spec-pyforge-steward STEWRD-CAP-193 (Skill Forge runs beside v7, and a station skill still validates), extending STEWRD-CAP-15
(custom-module awareness: the apply lays a custom module's folders from the packaged source) and resting on STEWRD-CAP-191
(the one real tree, the layout check); works with spec-pyforge-unifying-strategy:UNIFY-CAP-15.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red on the start commit's code or on a planted wrong input; read every verdict
  from its exit code.
- Exercise every laying step only on a fixture tree under `tmp_path`.

**Never:**
- Never run an installer, `bmad setup`, a provisioning or upgrade command, a Skill Forge compile, export or update,
  or the Skills CLI; never write under `.agents/skills/`, `.claude/skills/`, `_bmad/`, a skills lock or a module
  record.
- Never change `_bmad/skf/` or `_bmad/_config/skf-manifest.yaml` (read; held unchanged), `pixi.toml`, `pixi.lock`,
  `environment.yaml` or a recipe; never rebuild a station skill.
- Never edit a `SPEC.md`, a memlog, a ledger, `tickets.toml`, `contract.md`, `oracle-map.md` or the adoption
  register.

## Acceptance Criteria

The Story's Given / When / Then / And are in `archive-v6/epics.md`, `### Story 164.7:`, quoted below under
*Criteria from v6 epics.md*. Each Then and the And, with the test that holds it:

1. The sixteen lookups exit 0, and a failing one is named:
   `test_each_of_the_sixteen_skills_resolves_its_customization_on_the_tree_v7_setup_leaves` and
   `test_the_export_skills_lookup_merges_the_estates_override_through_the_resolver_v7_setup_installs` on this tree;
   the four `test_the_lookup_*` fixture tests name the failing skill (an override v7's resolver cannot parse, an
   override with no resolver to merge it, a `customize.toml` without one table) and `cannot judge` without the
   helper.
2. The eighteen folders equal the locked package under Story 100.12's check:
   `test_the_eighteen_folders_equal_the_package_pixi_lock_pins` on this tree; the lay step on the v7 fixture tree,
   `test_the_step_lays_the_folders_beside_v7s_installs_and_links_each` and its neighbours; since the fix of
   2026-12-12 `test_the_module_tree_differs_from_the_package_in_exactly_the_estates_two_edited_files` holds the
   two files `_bmad/skf/` keeps apart from the package.
3. The brief validator exits 0 on the eight station briefs: the station meta-test that already holds it,
   `test_every_station_brief_passes_the_brief_validator_and_names_its_active_version` in
   `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py`.
4. `_bmad/skf/` holds the same tracked files before and after setup and cleanup: the three `test_the_module_tree_*`
   fixture tests prove the check; that setup and cleanup moved nothing rests on Story 164.2's record, read with the
   check.
5. Skill Forge stays outside the lock and the estate's list names its folders:
   `test_skill_forge_stays_outside_the_lock_and_the_estates_list_names_its_eighteen_folders`; a compiled skill's
   links come from the named step, `test_a_compiled_skill_is_linked_by_the_named_step_and_the_layout_check_holds`
   and `test_the_named_step_refuses_what_is_not_a_compiled_skill_and_writes_nothing`, with (since the fix of
   2026-12-12) `test_the_named_step_refuses_a_locked_name_or_a_path_and_writes_nothing` and
   `test_the_named_step_reports_a_harness_link_it_left_pointing_elsewhere_as_a_finding`.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-193 (amended 2026-12-07 for rulings (y) and (bd)); extends STEWRD-CAP-15; FR-67;
  works with spec-pyforge-unifying-strategy:UNIFY-CAP-15; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.

## Verification

From the repository root:

```bash
PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pixi run --frozen -e pyforge-steward \
  python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py -m live_tree -q
pixi run --frozen -e pyforge-steward python -m pyforge.steward.skill_forge lookup      # 16 of 16, exit 0
pixi run --frozen -e pyforge-steward python -m pyforge.steward.skill_forge verify      # 18 equal, exit 0
pixi run --frozen -e pyforge-steward python -m pyforge.steward.skill_forge skf-tree 'ab72d73457^' e8f1c1f9bd  # exit 0
pixi run --frozen -e pyforge-guild lint-types
```

## Result

Built on lane `v7-w2-steward-d` from `b04c01cc82`; status `in-review`, for the separate review session.

**Given, read again at build (`b04c01cc82`):** `_bmad/skf/` holds 445 tracked files (408 in the rehearsal's clone);
the eighteen Skill Forge folders under `.agents/skills/` name `_bmad/skf/config.yaml`, `resolve_customization` or
`module-help.csv` in 44 files, 34 of them in the `skf-*` folders (31 at 3.0.0). Each skill reaches v7's resolver
through Skill Forge's own helper, `_bmad/skf/shared/scripts/skf-resolve-customization.py`, which runs
`_bmad/scripts/resolve_customization.py`; no copy of the 6.x script is needed or kept.

**Then, each with its proof:**
1. The sixteen lookups: `python -m pyforge.steward.skill_forge lookup` prints `16 of 16 lookups resolved` and exits
   0 on this tree; the sixteen also exit 0 through the harness link paths (`.claude/skills/<name>`), and two of them
   exit 0 in the `SKILL.md`'s own form (`uv run`, offline). Red first: with the module absent the test file fails to
   import; on a scratch copy of the tree, a planted unparsable `_bmad/custom/skf-campaign.toml` names `skf-campaign:
   exit 1: error: failed to parse ...`, and v7's resolver moved away names `skf-export-skill: exit 1: not found` (the
   one skill with a team override). Proven by test.
2. The eighteen folders equal the package: `verify` exits 0, 18 of 18 equal. Red first, on the scratch copy: the
   estate's edited schema planted in the laid `shared` names `mismatched: shared`; `knowledge` moved away names
   `missing: knowledge`. Proven by test where the Guild environment is installed; it skips in CI (deferral).
3. The brief validator: both copies (`_bmad/skf/shared/scripts/` and `.agents/skills/shared/scripts/`) exit 0 with
   `valid: true` on the eight station briefs; the station meta-test that holds it passes. Proven by the existing
   test.
4. `_bmad/skf/` across setup and cleanup: `skf-tree 'ab72d73457^' ab72d73457` (setup's first run, Story 164.2),
   `skf-tree ab72d73457 e8f1c1f9bd` (the cleanup with `--clean`) and `skf-tree 'ab72d73457^' e8f1c1f9bd` each print
   `0 tracked file(s) ... moved` and exit 0, over 446 tracked files; from `e8f1c1f9bd` to `b04c01cc82` it names
   `_bmad/skf/config.yaml` and `_bmad/_config/skf-manifest.yaml`, both changed by `f5964ff089` (Story 164.13's
   `skills_output_folder`), not by setup. The check is proven by test (a fixture whose cleanup removes, adds and
   changes files is named file by file); that setup and cleanup moved nothing rests on Story 164.2's commits, read by
   the check. Setup was not run here.

**And:** each station's `test_skf_*` meta-tests, in that station's environment: atlas 17 passed, doctor 7, herald
17, mason 9, scribe 5, steward 16, warden 7; marshal 8 passed and 1 failed,
`test_skf_domain_skill.py::test_does_not_add_loop_supervisor_ingest`, which names two sprint-change proposals the
conversion moved into `initiative-pyforge-marshal/` (`b04c01cc82`, the start commit), so it was red before this
Story; marshal Story 139.20, whose Then holds `test_skf_domain_skill.py` to exit 0, repairs it. No station skill was
rebuilt. Skill Forge stays outside the lock: `skill-lock-check` exits 0 and reads the eighteen folders as the
estate's, and the new test holds the estate's list to the eighteen names and the lock and the module set to none.

**The bar (ruling (p)):** both halves of steward's suite in `pyforge-steward`, at the start and at `de02bcad95`: the
same 94 failing or erroring ids (1 in the package half, 93 in the live-tree half), none new and none repaired; the 21
tests of the new file pass. The first final run named one new id,
`tests.meta.test_invariants::test_no_duty_module_calls_sys_exit` (`skill_forge.py:314` called `sys.exit`), fixed in
`de02bcad95`. `lint-types`, `skill-lock-check`, `steward-share-tree-test` and
`tests/scripts/test_planning_store_has_one_resolver.py` exit 0; `git status --porcelain` is empty.

### Fix after the lead's suite run, 2026-12-12

Built on lane `v7-w2-steward-f` from `f12de1779b` (the wave branch with this Story and Story 165.1 landed); status
stays `in-review`, for one narrow re-review.

**What the lead measured:** `pixi run --frozen -e pyforge-core pyforge-core-live-test` exits 1 on `f12de1779b`; two
of its ids are this Story's: `test_station_exclusions_only_shrink.py::test_unreparented_roots_equal_the_pins` names
`skill_forge.py::CannotJudge` and `skill_tree.py::SkillWriteRefused` (Story 164.13's, `bf344d90df`: a broken window in
the module this Story builds on), both rooted at `RuntimeError` alone; `::test_subprocess_files_equal_the_pins` names
`skill_forge.py`, whose two child processes ran through `subprocess.run`. Measured again here at the start: the same
five failing ids of that half (2279 tests), and no other steward file named by either ratchet.

**What changed** (one concern per commit):
1. Both classes are rooted at `PyforgeError` and keep `RuntimeError` (`class CannotJudge(PyforgeError,
   RuntimeError)`, the house form of `pyforge.core.errors`), so each `except` that caught them still does:
   `provision.py`'s `except (RuntimeError, FileNotFoundError)` around the plugin-skill install, and every `except`
   naming the class (`upgrade.py`, `skill_forge.main`). No pin grows.
2. The lookup's helper run and `skf_tree`'s `git ls-tree` go through `pyforge.core.process.PosixProcess().run`: the
   same argv, environment (the lookup's copy of the caller's with `PYTHONDONTWRITEBYTECODE=1`; `skf_tree` the
   caller's), output captured, the lookup's 300-second timeout and `skf_tree`'s none, the lookup's working directory
   and closed stdin. What differs: output is decoded as UTF-8 with replacement (it was the locale's, strict);
   `skf_tree`'s git now starts in the checkout it already names with `-C` (it started in the caller's folder) with
   stdin closed (it inherited it); a lookup that cannot launch or runs over its timeout still reads `the lookup did
   not finish: ...`, with `pyforge.core.process`'s wording after the colon; for `skf_tree` a git that cannot launch,
   or a `--repo-root` that is not a folder, is now `cannot judge` (exit 2): the first was an uncaught
   `FileNotFoundError` before, the second was already exit 2 through git's own refusal. `skill_forge.py` no longer
   imports `subprocess`.
3. One definition: `SKILL_FORGE` is `upgrade.SKILL_FORGE_MODULE` (Story 165.1's), the object itself. `skill_forge`
   imports `upgrade` and nothing in steward imports `skill_forge`, so this direction has no cycle; the other would
   (`upgrade` importing `skill_forge`, which imports `upgrade`).
4. `link` that leaves a harness link reading another text prints `not linked: N harness link(s) of
   .agents/skills/<name> do not read ../../.agents/skills/<name>; each is left as it is, named above` and exits 1;
   it printed `linked ... into the harness folders` and exited 0.
5. `lay` judges each folder with `skill_tree.refuse_write` before the lay step runs (the step's own judgement, called
   again, never copied); a refused folder is left as it is, its refusal is printed as `refused: ...`, and the run
   exits 1 even when the folder equals the packaged one. It was a note with exit 0.
6. `lay` refuses, with nothing written, uncommitted changes under the paths it writes (each folder and its two harness
   links: `git status --porcelain --untracked-files=all` over those paths), exit 1, as the upgrade duty's apply
   refuses a dirty tree (`upgrade.assert_clean_tree`). It is scoped to those paths, not the whole tree, on purpose:
   the step runs after v7 setup and the Skills CLI install, whose changes may not be committed yet, and the only
   bytes `lay` can lose are under the paths it writes. A checkout git cannot read is `cannot judge`.

**Each test, red first** (logs in the lane's scratch folder, `lane-steward-f/`; the red runs of the new tests ran
in a scratch clone of `f12de1779b` on disk, with this lane's environments):
- The two ratchet ids: red on `f12de1779b` (`start-core-live.log`, `start-xratchet-core.log`), green at the end.
- `test_skill_forge_has_one_definition_the_upgrade_duty_lays_and_verifies`: red on the start code (`is` fails: two
  dicts), `red-new-tests-on-start-code.log`.
- `test_the_named_step_reports_a_harness_link_it_left_pointing_elsewhere_as_a_finding`: red on the start code (exit
  0 and `linked ...`), same log.
- `test_the_step_reports_a_folder_it_refused_to_lay_as_a_finding`: red on the start code (exit 0), same log.
- `test_the_step_refuses_uncommitted_changes_under_the_folders_it_writes_and_writes_nothing`: red on the start code
  (did not raise: the edit was overwritten), same log.
- `test_the_named_step_refuses_a_locked_name_or_a_path_and_writes_nothing` (three cases): green on the start code,
  red under the review's mutants: M51 (`check_locked=()`) fails the locked-name case, `red-M51-locked-name.log`; M52
  (the name check fed a name with `/` and `..` replaced) fails both path cases, one by writing
  `.claude/escape` outside the harness folder, `red-M52-path-name.log`.
- `test_the_module_tree_differs_from_the_package_in_exactly_the_estates_two_edited_files`: compares the 443 files the
  package's `src/` and `_bmad/skf/` both hold; green on this tree; red on a scratch clone with a third file planted
  (`red-two-files-third-differs.log`) and with one of the two restored to the package's bytes
  (`red-two-files-one-stops-differing.log`). It is selected and skipped as the equality test is: it lives in the
  live-tree half and skips when the Guild environment's packaged source is absent, so CI's steward live job, which
  installs `pyforge-steward` alone, skips it (the deferral below names both node ids).

**The bar of the fix**, against `f12de1779b`, id for id from junit, each run through `pixi run --frozen -e <env>`;
measured on `7ebecf4800` (the fix's last code commit `41e98acbd7` plus the plan's first part; the commit that
records this paragraph touches only the plan):
- pyforge-core's live half (`-e pyforge-core pyforge-core-live-test`): 5 failing ids at the start, 3 at the end. The
  two ratchet ids pass; the other three fail at both ends and are other Stories'
  (`test_cli_parity_matrix.py::test_ci_generates_parity_matrix_and_every_verb_is_reachable`,
  `test_league_measure_reads_the_tracked_catalog.py::test_cite_on_allowed` and `::test_live_repo_catalog_has_eight_on_rows`);
  none new. The ratchet file alone: 18 passed.
- steward's package half (its two segments, each a pytest run in `-e pyforge-steward`): start 2 failing ids, end 1,
  `test_upgrade_native_path_spot_checks.py::test_catalog_argv_cited_in_tracked_install_matrix` at both ends; the
  wall-clock `test_preflight_concurrency.py::test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets`
  failed at the start under load and passed at the end (not this fix's). 2740 + 33 passed, 4 skipped, the same four.
- steward's live half (its two segments, likewise): the same 97 failing or erroring ids at both ends (48 failed, 49
  errors, none naming `skill_forge` but `test_fresh_clone_class_path.py::test_fresh_clone_path_does_not_drive_module_skill_forge`,
  red at both ends: it reads the v6 path
  `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-class-playbook.md`), none new; 2099 + 74 passed, 4 skipped, the same four. The 29 tests of `test_skill_forge_beside_v7.py` pass (21 before the fix).
- `test_station_tests_trigger_map.py` alone, with full assertion text: the same 8 failing ids at both ends, and no
  failure line names `skill_forge`, `skill_tree` or `test_skill_forge_beside_v7.py`; the assertion text differs only in
  the order sets print.
- `lint-types` (`-e pyforge-guild`) exits 0 on `41e98acbd7`; `skill-lock-check` exits 0; the store guard
  `tests/scripts/test_planning_store_has_one_resolver.py` passes (15); `python -m pyforge.steward.skill_forge lookup`
  prints `16 of 16 lookups resolved`, `verify` 18 of 18 equal, `skf-tree 'ab72d73457^' e8f1c1f9bd` 0 moved, each
  exit 0. No line of the compiled steward skill (`.agents/skills/pyforge-steward/`) anchors on these modules; nothing
  re-anchored. `git status --porcelain` is empty.

### Reviews and `done`, 2026-12-12 (the lead session)

Two separate reviews, so `review_loop_iteration` is 2. The first, on the lane's head `160b1b4b08`, passed this Story
with deferrals. The lead session's own run of the suites on the landed wave branch (`f12de1779b`) then found two ids of
pyforge-core's live half red on this Story's files and held its close; a fix session on the lane `v7-w2-steward-f`
took them, and a narrow re-review of the fix by the first reviewer passed it.

Round 1, as the reviewer measured it. `lookup` resolved 16 of 16, and each plant (an unparsable
`_bmad/custom/skf-campaign.toml`, a removed `customize.toml`, a resolver with its mode removed, the export override or
the resolver removed) failed naming the skill. `verify` found 18 of 18 folders equal; the package's sha256
`3f2b22fe...` matched `pixi.lock` and the conda record; 441 files were equal; five plants (a byte, a missing file, an
extra file, CRLF, a missing folder) were caught. The brief validator passed 8 of 8 station briefs, and four plants
failed it. `skf-tree` showed 0 moved files over 446 in three comparisons. The `test_skf_*` tests passed for atlas,
doctor, herald, mason, scribe, steward and warden; marshal's passed except
`meta/test_skf_domain_skill.py::test_does_not_add_loop_supervisor_ingest`, red at the base and marshal Story 139.20's.
Steward's package half: 2735 passed, 1 failed (the id red at the start), 4 skipped. Its live half: 2117 passed, 93
failed (the same ids as the builder's start), and the 21 new tests passed. `lint-types` and `skill-lock-check` exit 0,
the share-tree test passed (5), the store guard passed (15). Mutants: 55, 35 killed, 20 survived, 4 of them
equivalent. A trial merge with the lane of Story 165.1 was clean. Information: with v7's resolver absent, 15 of the 16
skills still resolve through their bundled `customize.toml`; only `skf-export-skill`, which has an override file, fails.

Round 2, the narrow re-review of the fix at `531e581f33`, as the reviewer measured it: core's ratchet file 18 passed
(both ratchet ids repaired); `skill_forge.py` imports no `subprocess`; 10 mutants, all 10 killed; the behaviour
changes break no caller; no suite shows a new red id, compared id for id (core's live half 3 failing ids at the start
and the end, steward's package half 1, steward's live half 97, the same ids, with 8 new tests green); `lint-types` and
`skill-lock-check` exit 0; the plan's text and the four contract rows are true. Its one correction: the `lay` exit-1
row's wording "with nothing written" holds for the dirty refusal only, since a refusal of one folder still lets the
other folders be laid. It gave three low deferrals (entries of this plan). Information: `git status` refreshes
`.git/index`.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. This Story's close was held after the lead session's suite run on `f12de1779b`. The fix session took the two ids of
   core's live half (`CannotJudge` and `SkillWriteRefused` rooted at `PyforgeError`, and the two child processes of
   `skill_forge.py` run through `pyforge.core.process`), the first review's deferrals 1, 5, 8 and 9, and the mutants M51
   and M52. The rule the lead session took from it: a steward Story's review also runs pyforge-core's live half, whose
   ratchets scan steward's source.
2. STEWRD-CAP-193's clause on a skill Skill Forge compiles on the v7 tree is written as open, not realized: only a fixture
   tree proves the `link` step, and compiling, exporting and updating a skill need a harness session the operator
   runs (the second deferral of this plan).
3. The deferrals the fix did not take (3, 6, 7 and 10 of the first review, and the lint-types half of 4) are entries
   of this plan, with the re-review's three.
4. The contract rows are the fix's rows (the entry point, exit codes 0, 1 and 2, and the row of what steward needs from
   the tree), with the exit-1 row's wording corrected as the re-review asked; oracle-map's STEWRD-CAP-193 row names
   `unit/test_skill_forge_beside_v7.py`.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-d`, 6 commits, `f836b0c09b` (the plan, `draft`) to
`f12de1779b` (the plan, `in-review`); the fix lane, 10 commits, `cbefdc4a42` to `47990e8e02`. The lead session ran
them on the wave's branch: the lane's files equal the wave's tip except `skill_tree.py`, which also holds Story 165.3's
landed lines, `test_skill_forge_beside_v7.py` passed (29), and core's ratchet file passed (18, exit 0).

Stays open: eleven deferrals in this plan, two medium (the compiled-skill proof, which is the operator's harness
session, and the steward test ids with no mapped repairing Story) and nine low. STEWRD-CAP-193's compiled-skill clause is
open until the operator's session records the compile, the `link` step, the export and the update.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-steward-d` from the Story's text in `archive-v6/epics.md`, released by ruling
  (cb), 'Release all 75 (Recommended)'. Status `draft` (`a8e30fe4e7`).
- 2026-12-12: design settled and built (`c82bd40851`); status `ready-for-dev`, then `in-progress` (`8768e1ab3c`).
- 2026-12-12: the trigger map declares the new test's root handoff (`a6044f7e1e`); the entry point leaves the exit
  code to `main()` (`de02bcad95`); status `in-review`.
- 2026-12-12: fix after the lead's suite run, on lane `v7-w2-steward-f` from `f12de1779b`: the two core ratchet
  ids, one Skill Forge definition, `lay` and `link` findings, two refusal tests and the two-file test (see
  Result); status stays `in-review`.
- 2026-12-12: the narrow re-review of the fix passed; the lead session closed the Story `done` with eleven
  deferrals and `review_loop_iteration: 2` (see "Reviews and `done`" in Result).

## Criteria from v6 epics.md (Story 164.7)

**Given** Skill Forge 12 ships a v6 `module.yaml` and its own installer, and v7 setup neither reads nor removes
`_bmad/skf/` (408 files in the rehearsal's clone); its skills name `_bmad/skf/config.yaml`, `resolve_customization`
and `module-help.csv` in 31 files (the snapshot's count at 3.0.0, read again at build); v7 setup overwrites
`_bmad/scripts/resolve_customization.py`; Story 100.12 lays the sixteen skill folders and the `shared` and
`knowledge` folders from the conda package the lock pins, a step that has run in unit tests only; Skill Forge beside
v7 was not rehearsed, nor was Skill Forge compiling, exporting or updating a skill into the one real tree of ruling
(bd)
**When** the lookup of each Skill Forge skill is run on the tree v7 setup leaves, against the installed
`resolve_customization.py` or a copy of the 6.x script kept at a path setup does not own; the laying step, which
Story 164.13 points at `.agents/skills/`, runs beside v7's installs; and the estate's skill list of Story 164.1 names
the Skill Forge folders
**Then** a test resolves the customization of each of the sixteen skills and exits 0, and names the skill whose
lookup fails; the sixteen skill folders and the two folders beside them equal the locked package under the check
Story 100.12 added; Skill Forge's brief validator exits 0 on each of the eight station briefs; `_bmad/skf/` holds the
same tracked files before and after setup and cleanup
**And** each station's `test_skf_*` meta-tests pass in that station's environment, or the Story names the ones that
wait on Stories 165.6 and 165.10 and on the other lanes' skill Stories; no station skill is rebuilt here; Skill Forge
stays outside the lock of ruling (c), laid from the conda package `pixi.lock` pins (operator ruling 2026-12-07 (y):
'Outside, from conda package (Recommended)'), and the lock check of Story 164.1 reads its folders as the estate's; by
ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the lookup test
passes, and its evidence names each other lane still red and the Story named to repair it

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-66` (FR-67). Restored on the evidence of `archive-v6/epics.md` line 11812, the archived Story 164.7's `**FR/AD:**` field: spec-pyforge-steward CAP-193; FR-67; extends spec-pyforge-steward CAP-15; works with spec-pyforge-unifying-strategy:CAP-15; no AD moves

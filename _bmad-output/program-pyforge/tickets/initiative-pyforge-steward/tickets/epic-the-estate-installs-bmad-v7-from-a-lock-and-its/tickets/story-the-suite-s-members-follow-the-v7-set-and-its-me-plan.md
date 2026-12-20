---
title: "164.6: The suite's members follow the v7 set, and its metapackage builds on v7"
type: chore
ticket: 6
created: '2026-12-11'
status: done
story: 164-6-the-suite-s-members-follow-the-v7-set-and-its-metapackage-builds-on-v7
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["recipes/bmad-suite/suite-members.yaml", "recipes/bmad-suite/recipe.yaml", "recipes/bmad-method/recipe.yaml", "recipes/bmad-method/build.sh", "recipes/bmad-method/build.bat", "recipes/bmad-method/collect_licenses.mjs", "recipes/bmad-method-test-architecture-enterprise/recipe.yaml", "recipes/bmad-method-test-architecture-enterprise/build.sh", "recipes/bmad-method-test-architecture-enterprise/build.bat", "recipes/bmad-method-test-architecture-enterprise/bmad_tea_install.py", "recipes/bmad-method-test-architecture-enterprise/collect_licenses.mjs", "recipes/bmad-manticore/recipe.yaml", "recipes/bmad-eval-quality/recipe.yaml", "pixi.toml", "pixi.lock", "environment.yaml", "docs/governance/pin-policy.yaml", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py", "src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py", "tests/durations/pyforge-steward-live.json", "docs/how-to/pixi-tasks.md", ".github/workflows/lint-types.yml", ".github/workflows/pyforge-station-tests.yml", "docs/reference/github-workflows.md", "src/shared/packages/pyforge-steward/catalog/.claude-plugin/marketplace.json", "docs/reference/bmad-estate-llms-full.md", "docs/foundry/sbom-gaps.md", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-matrix.md", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/adoption-register.md", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-class-playbook.md", "tests/packaging/test_bmad_suite_full_feature.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - .claude/skills/conda-forge-expert/SKILL.md
  - .claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py
  - .claude/skills/conda-forge-expert/scripts/build_bmad_suite.py
warnings: []
deferred:
  - summary: >-
      Steward's catalog still lists three members that left the suite's active set: its marketplace lists
      `bmad-builder`, `bmad-creative-intelligence-suite` and `bmad-utility-skills` beside TEA, because the catalog
      reads every module-class row of `SUITE_PACKAGES` and not the active ones.
    evidence: |-
      2026-12-11. Found building Story 164.6. After `steward catalog render`, the plugins of
      `src/shared/packages/pyforge-steward/catalog/.claude-plugin/marketplace.json` are TEA 4.10.3, bmad-builder
      2.2.2, bmad-creative-intelligence-suite 0.3.2 and bmad-utility-skills 2.0.0, and `steward catalog check`
      exits 0. `_wielded_module_names` (`catalog.py:213`) and the listing loop (`catalog.py:718`) read
      `SUITE_PACKAGES`. `catalog.py` is outside this Story's Surface; Story 165.3 lists it, for the catalog's
      install hint only. Closes when the catalog lists only active members, or a ruling keeps the three, with
      a test shown red first.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/catalog.py:213
    severity: medium
  - summary: >-
      The conda-forge-expert license checker does not know the SPDX identifier `BlueOak-1.0.0`, so
      `license-check` exits 1 on the `bmad-method` and TEA recipes, whose license expressions name it.
    evidence: |-
      2026-12-11. Found building Story 164.6. `pixi run -e cfe license-check recipes/bmad-method/recipe.yaml`
      and the same on `recipes/bmad-method-test-architecture-enterprise/recipe.yaml` exit 1, `[WARN] Not a
      standard SPDX identifier` and `Issues found: invalid SPDX license`. `BlueOak-1.0.0` is on the SPDX list;
      the conda-forge feedstock of bmad-method ships the same expression at 7.2.1, and `validate` (conda-smithy
      lint included) exits 0 on both recipes. The table at `license-checker.py:33` lists 26 identifiers. The
      script is on the conda-forge-expert surface, which a retro of its own changes. Closes when the checker
      accepts every identifier on the SPDX list, with a test shown red first.
    location: .claude/skills/conda-forge-expert/scripts/license-checker.py:33
    severity: low
  - summary: >-
      Skill Forge moved to 12.0.1 upstream and on conda-forge; the recipe here reads 12.0.0 and the suite's
      floor stays at 12.0.0.
    evidence: |-
      2026-12-11. Measured building Story 164.6: upstream's latest tag is v12.0.1 (2026-12-10) and npm's
      `latest` is 12.0.1; `pixi search` finds `bmad-module-skill-forge` 12.0.1 on conda-forge linux-64.
      `recipes/bmad-module-skill-forge/recipe.yaml:5` reads 12.0.0, and the generator keeps the suite's floor
      `>=12.0.0,<13`. Story 164.6 moves no member past what it names. Story 164.7 keeps Skill Forge 12 beside v7.
    location: recipes/bmad-module-skill-forge/recipe.yaml:5
    severity: low
  - summary: >-
      The how-to page on Herald's manticore studio cites `suite.py` as a source, so this Story's change to the
      roster leaves it stale, and the page still says the Guild's `bmad-method` is 6.12.2.
    evidence: |-
      2026-12-11. Found building Story 164.6. `python -m pyforge.doctor.sources docs-currency` reports
      `docs/how-to/manticore-studio.md: 1 stale source(s)`, `suite.py` touched 2026-12-11 against `verified:
      2026-11-29`. Nothing the page says of the studio probe moved: the studio-module branch of `probe_wired`
      (`suite.py:663` to `suite.py:694`) is unchanged and `bmad-manticore` stays active. Its prerequisites
      (line 25) and its flags section (line 79) name `bmad-method` 6.12.2, and `bmad-method --version` in
      `pyforge-guild` prints 7.2.1, the pin the wave's base already held, so re-stamping `verified:` would
      certify a false line. Its install command uses `--custom-source`, which Story 165.3 replaces in the
      catalog's hint. The page is outside this Story's Surface. Closes when the page is re-verified against the
      v7 installer and the Guild's lock.
    location: docs/how-to/manticore-studio.md:25
    severity: low
  - summary: >-
      The Guild's TEA conda package stays at 1.27.2 while the lock installs TEA's skills at v4.10.3, so the
      `tea-test-review` command finds no skill and marshal's TEA review lens cannot run.
    evidence: |-
      2026-12-11. Found by Story 164.6's review; read again building its round 2. `pyforge-guild` holds TEA
      1.27.2 (`pixi.toml:1006`, `>=1.27.2`), whose `share/bmad-method-test-architecture-enterprise/cli/lib/
      resolve-skill.js:11` looks for `bmad-testarch-test-review` under `_bmad/tea/workflows/testarch/`,
      `.claude/skills/`, `.agents/skills/` and `src/workflows/testarch/`; none exists, since the lock installs
      `bmad-tea-test-review` (`docs/governance/bmad-module-set.toml`, source `tea`). The review measured
      `pixi run -e pyforge-guild tea-test-review` (`pixi.toml:1360`, marshal's lens in
      `_bmad/custom/bmad-review.toml`) exiting 2 with "bmad-testarch-test-review skill not found"; the 4.10.3
      artifact's `resolve-skill.js` names `bmad-tea-test-review`, and the review measured its
      `cli/test-review.js` exiting 0 on the same tree. 1.27.2 also lacks the ten commands 4.x added, and its
      `bmad-tea-install` lays a v1 layout whose `bmad-tea` name equals the lock's skill. No workspace channel
      holds 4.10.3. Closes when TEA 4.10.3 is on a workspace channel (the operator's upload) and the Guild's
      and local-recipes' floors follow.
    location: pixi.toml:1006
    severity: medium
  - summary: >-
      `steward suite advance` can still advance a member that left the suite's active set, by name: it builds
      its report over all 13 roster rows.
    evidence: |-
      2026-12-11. Found by Story 164.6's review; read again building its round 2. `suite_advance.py:274` calls
      `build_pipeline_truth_report(repo, hooks=probe_hooks, baseline_id=baseline_id)` with the builder's default,
      every row of `SUITE_PACKAGES`, so a deprecated member resolves and advances. Story 164.6 moved the live
      pipeline-truth duty to the six active rows and left `suite advance` alone, outside its Surface. A question
      for Story 165.3: refuse a deprecated member, or keep advancing its recipe on request.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/suite_advance.py:274
    severity: low
  - summary: >-
      The live wired-predicates test and the adoption register's § 1 still read TEA as `wired` from the v6 module
      record under `_bmad/`, which Story 164.2's setup rewrites.
    evidence: |-
      2026-12-11. Found by Story 164.6's re-review. `test_live_repo_wired_predicates_ad9_and_five_name_and_studio`
      asserts `probe_wired(repo, roster["bmad-method-test-architecture-enterprise"]).value == "wired"`, and
      `test_wired_column_agrees_with_live_pipeline_truth_for_every_row` reads the same probe for the register's
      § 1 TEA row. The probe reads `[modules.tea]` from `_bmad/custom/config.toml` through
      `module_install_states` (`suite.py:739`). Round 2 made the creative suite's and the utility skills'
      expected values follow that record and left TEA's fixed. When Story 164.2 rewrites `_bmad/` the assertion
      and the § 1 row can turn red. Owner: Story 164.2 if its setup removes the record, else Story 165.3, which
      moves the pipeline truth to the v7 install record.
    location: src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py:424
    severity: medium
  - summary: >-
      The adoption register's § 4 test lets any Wired cell that starts with `was ` pass, so a wrong value can
      hide behind the mark for a member whose probe is still meaningful.
    evidence: |-
      2026-12-11. Found by Story 164.6's re-review. `_section_4_disagreements` skips each cell that starts with
      the historical mark; nothing limits the mark to the members whose probe reads the v6 module record (the
      creative suite and the utility skills). The re-review planted the labs row as `was unwired` while the live
      probe reads `wired`, and `test_section_4_holds_the_departed_members_and_each_wired_cell_is_live_or_marked`
      passed. Not a wrong verdict today: every unmarked cell agrees with the probe. A question for Story 165.3:
      allow the mark only for the members whose probe reads the v6 record.
    location: src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py:482
    severity: low
  - summary: >-
      Two weak spots in round 2's tests: the departed members' expected wired value is computed with the reader
      the probe itself calls, and the lock reader `_locked_skill_names` is written twice.
    evidence: |-
      2026-12-11. Found by Story 164.6's re-review. `test_live_repo_wired_predicates_ad9_and_five_name_and_studio`
      derives the creative suite's and the utility skills' expected value from `module_install_states`, the same
      function `probe_wired` calls, so it pins the installed-to-wired mapping and not the reader; other tests
      cover the reader. With the module record present, a probe mutated to always answer `wired` passes; with the
      record removed, both mutants fail and the real probe passes. `_locked_skill_names` is defined in both
      `tests/unit/test_provision_module_installers.py` and `tests/meta/test_adoption_register.py`. Owner: Story
      165.3, with the pipeline truth's move to the v7 install record.
    location: src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py:427
    severity: low
  - summary: >-
      `test_cis_skill_names_match_the_installed_share_when_present` reads a share tree that no environment
      carries any more, so it skips everywhere and can no longer fail.
    evidence: |-
      2026-12-11. Found by Story 164.6's re-review. The test reads `sys.prefix/share/bmad-creative-intelligence-suite`
      and skips when the folder is absent. It skipped in `pyforge-steward` before this Story; since the creative
      suite left the Guild (Story 164.6) no environment holds the folder. It is on no named-test list, so no
      lane depends on it. Owner: Story 165.3 (retire it with the creative suite's provisioning, or restate it).
    location: src/shared/packages/pyforge-steward/tests/unit/test_deferral_flatten.py:44
    severity: low
---

<intent-contract>

## Intent

**Problem:** The suite manifest `recipes/bmad-suite/suite-members.yaml` lists 13 active members, and the metapackage's generated run block names all 13 with `bmad-method >=6.12.4,<7`. The operator ruled that seven of them leave the suite's active set at the move: `bmad-dashboard` and `bmad-module-template` (the second 2026-12-06 Dream entry's ruling (b), its text written under (h)), `mybmad-dashboard`, `bmad-builder` and `bmad-creative-intelligence-suite` (ruling 2026-12-07 (aq), 'All four leave (Recommended)'), and `bmad-utility-skills` and `bmad-labs-skills` (ruling 2026-12-07 (ar), 'Leave the suite (Recommended)'). Upstream's latest of three members that stay are well past the recipes here (TEA 4.10.3, Manticore 4.0.0 and eval-quality 10.3.0 against 1.27.2, 3.1.0.dev0 and 4.3.0), and the `bmad-method` recipe reads 7.2.1 in the 6.x shape, so it does not build. Steward's `suite pipeline-truth` reports 13 members; the Guild environment pins nine member packages, six of which leave.

**Approach:** The manifest marks the seven `deprecated: true` and keeps their rows. The four moved recipes are bumped by the conda-forge-expert rules: the `bmad-method` mirror follows the conda-forge feedstock at 7.2.1, which builds from `bmad-code-org/bmad-installer`; TEA, Manticore and eval-quality move to their upstream tags. The generator rewrites the metapackage's run block from the lock and the recipes. `build-bmad-suite` builds the six members and the metapackage, whose own test passes with `bmad-method` 7.2.1. The Guild's six departed member pins go; the three that stay keep floors the workspace channels hold, since nothing is uploaded. The steward roster marks the same seven rows deprecated and `pipeline-truth` reports the six active members. A packaging test holds the manifest and the metapackage's run block together, and a steward test holds the roster to the manifest; each runs red first.

Ledger key: `164-6-the-suite-s-members-follow-the-v7-set-and-its-metapackage-builds-on-v7`. Type / Effort / Deps: chore / M / S-164.5 (done). Flag: none (a chore).

### Readings this Story makes

- **A recipe is its directory.** "`recipes/<member>/recipe.yaml`" in the Surface is read as the recipe's directory where a version moves the upstream layout: the build scripts, the installer script and a license collector change with the recipe. TEA 4.x ships `skills/` where 1.x shipped `src/agents` and `src/workflows`, so its build scripts and its `bmad-tea-install` script change. The `bmad-method` mirror takes the feedstock's `build.sh`, `build.bat` and `collect_licenses.mjs` at 7.2.1.
- **The metapackage's tests block.** It sits outside the generated block and runs the CLIs of two departing members (`bmad-builder-install`, `mybmad`). Without removing those lines the metapackage's own test cannot pass, so the edit is part of `recipes/bmad-suite/recipe.yaml`. The generator writes only the run block.
- **The roster keeps its rows.** `SUITE_PACKAGES` keeps its 13 definitions, each with a `deprecated` flag that equals the manifest's, as the manifest keeps its rows (STEWRD-CAP-40). The `steward suite pipeline-truth` duty reports the active members; `--baseline` replays the dated 2026-08-22 record over the roster of that date. The report builder keeps its default, every row, so `suite advance` and the install-class tests that call it directly see the roster they saw. The fresh-clone proof and the catalog read the definitions by name and keep working; their v7 form is Story 165.3's.
- **The roster's tests.** `test_suite_pipeline_truth.py`, which pins the roster's count, follows the roster. `tests/meta/test_adoption_register.py` compares the register's § 1 with a live report over the active rows, as the duty reports them, so the register's departed rows leave § 1 for a § 4 below it. `test_suite_advance.py` and `test_suite_wired_class_predicates.py` need no change: they call the report builder, whose default is every row.
- **Which Guild pins follow.** The six `pyforge-guild` pins of departed packages go. TEA, Manticore and eval-quality stay; their floors stay at the newest version a workspace channel holds (SelfExplainML: 1.27.2, 3.1.0.dev0, 4.3.0), since no upload happens here. The operator uploads the new builds and a later change lifts the floors. No pin-policy row names a departed package, so no row goes.
- **The `bmad-ui` and `bmad-suite-full` features.** Ruling (aq) moves the dashboards out of the suite's active set; it does not remove the opt-in `bmad-ui` environment, and its recipes stay. `bmad-ui` is unchanged. `bmad-suite-full` keeps `bmad-suite >=2026.9.26` and its PostgreSQL pin, since the published metapackage is the only one a channel holds and it still pulls `mybmad-dashboard`. The `local-recipes` feature's table is the operator's and no pin-policy row names a change to it, so it is unchanged.
- **Generated pages.** A page whose generator renders this Story's sources (the library catalog, the BMAD estate catalog, steward's catalog) is regenerated by its own generator, as Story 164.5 did; it is never edited by hand. The library catalog's check was clean without a regeneration; the other two moved.
- **Built on Story 164.1's tree.** The lead merged Story 164.1's lane into this one (its tip `dd80da5d72`): its skill removal retires the builder's and the creative suite's skills. Two live-tree assertions that named those members as wired are restated as what is true of the v7 set by ruling (aq): the builder's probe reads `unwired`, and no `bmad-cis-*` skill is provisioned. Each fails on a planted tree that holds those skills.
- **A pin that leaves the Guild is a fat-only pin.** `docs/foundry/sbom-gaps.md` lists every `local-recipes` pin that no SBOM feature declares, derived from `pixi.toml` (`sbom-gaps-check`). The six departed packages stay pinned in `local-recipes`, the operator's table, so each gains the derivation's default row, `won't-do`, as the 158 pins already there.
- **The companion pages keep every row.** `install-matrix.md` and the register split their tables into the six active members and the seven that left, each row unchanged; `install-class-playbook.md` keeps its six pieces, which its own test and the fresh-clone proof hold, and says which left. Which class a piece has on v7 is Story 165.3's.
- **Two bases.** The generator's `--lock-diff` takes the merge base with the execution branch (`f0da0684c5`), before Story 164.5 moved `bmad-method`. The lock comparison takes this branch's cut point (`de74abb034`), so it lists only what this Story moves.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-26, STEWRD-CAP-40 and STEWRD-CAP-41: their texts name 13 members; this Story moves the count to six and hands the lead session each sentence to amend. STEWRD-CAP-124 (the module template) loses its object; the amendment is handed back too. STEWRD-CAP-21 also names 13. No `SPEC.md` is edited here.
- spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-196, realized with no text change: no policy row moves and `bmad-method` keeps `>=7.2.1,<8`.

## Boundaries & Constraints

**Always:**
- Write each new test first and show it red.
- Bump a recipe by the conda-forge-expert rules: version re-derived from upstream (G109), the sha256 hashed from the archive, the `bin` map and `engines` re-read (G110, G103), every shipped CLI smoke-tested, the licenses of what ships.
- Regenerate the run block with the generator, and `pixi.lock` with `pixi exec --spec pixi=0.85.0 pixi lock` alone; compare the lock's record bodies with the cut point.
- Land recipe edits as `retro(cfe):` commits. Read every verdict from its exit code.

**Never:**
- Never upload a package or open a feedstock, staged-recipes or upstream pull request; never add a local channel to the workspace.
- Never edit a `SPEC.md`, a memlog, a ledger, `epics.md`, the spec-surface baseline, a Dream, `_bmad/`, `.gitignore`, `skills-lock.json` or a skill folder.
- Never run `pixi add`, `pixi update` or `pixi upgrade`, and never lower or hold another pin to pass a solve.
- Never weaken another lane's test; name the lane and the Story that repairs it.

## Acceptance Criteria

**Given** the manifest lists 13 active members, the metapackage's run block names them with `bmad-method >=6.12.4,<7`, the four moved recipes are behind upstream, and the Guild pins nine member packages
**When** seven members are marked `deprecated: true`, the four recipes build at their new versions, the generator rewrites the run block, and the Guild's member pins follow the manifest
**Then** `build-bmad-suite` builds every active member and the metapackage with `bmad-method` 7.2.1; the packaging test fails on a missing active member or a present deprecated one; `steward suite pipeline-truth --json` lists exactly the six active members; `pixi lock --check` passes, `environment.yaml` is the exporter's output, and `pyforge-guild` installs under 3 GiB
**And** nothing is uploaded; both halves of steward's suite pass in `pyforge-steward`; each other lane left red is named with the Story that repairs it

```bash
BASE_EXEC="$(git merge-base HEAD refs/remotes/origin/bmad-v7-execution-2026-12-11)"   # f0da0684c5
CUT=de74abb034
```

- **AC1 — The manifest marks seven members deprecated and six stay active.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -c "
  import sys, yaml
  m = yaml.safe_load(open('recipes/bmad-suite/suite-members.yaml'))['members']
  act = [e['name'] for e in m if not e.get('deprecated')]
  sys.exit(0 if act == ['bmad-method', 'bmad-loop', 'bmad-method-test-architecture-enterprise', 'bmad-module-skill-forge', 'bmad-eval-quality', 'bmad-manticore'] and len(m) == 17 else 1)"
  ```

- **AC2 — The packaging test passes, and failed before the run block was regenerated.** Expected: exit 0; exit 1 with the manifest changed and the run block not yet regenerated (shown in the Result).

  ```bash
  pixi run --frozen -e pyforge-atlas python -m pytest -q -p no:cacheprovider tests/packaging/test_bmad_suite_full_feature.py
  pixi run --frozen -e pyforge-ci pyforge-deps-test
  ```

- **AC3 — pipeline-truth lists the six active members, and the roster follows the manifest.** Expected: both exit 0; the roster tests fail on the tree before the roster change (shown in the Result).

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py
  pixi run --frozen -e pyforge-steward python -c "
  import json, subprocess, sys
  out = subprocess.run(['steward', 'suite', 'pipeline-truth', '--json'], capture_output=True, text=True).stdout
  names = [p['name'] for p in json.loads(out)['packages']]
  print(names); sys.exit(0 if names == ['bmad-method', 'bmad-loop', 'bmad-method-test-architecture-enterprise', 'bmad-module-skill-forge', 'bmad-eval-quality', 'bmad-manticore'] else 1)"
  ```

- **AC4 — The generated run block names the six with `bmad-method` under `<8`.** Expected: exit 0, and `--dry-run` afterwards reports no change.

  ```bash
  pixi run -e cfe generate-bmad-suite --lock-diff "$BASE_EXEC" --dry-run
  grep -n 'bmad-method >=7.2.1,<8' recipes/bmad-suite/recipe.yaml
  ```

- **AC5 — The suite builds.** Expected: exit 0; the report shows each of the six members and `bmad-suite` built, the metapackage's test passing with `bmad-method` 7.2.1 in its test environment.

  ```bash
  pixi run -e cfe build-bmad-suite
  ```

- **AC6 — The lock is current, `environment.yaml` is the exporter's output, and the Guild environment stays under its bound.** Expected: each exits 0.

  ```bash
  pixi exec --spec pixi=0.85.0 pixi lock --check
  python3 -c "import subprocess,sys; out=subprocess.run(['pixi','project','export','conda-environment','-e','build'],capture_output=True,text=True); sys.exit(0 if out.returncode==0 and out.stdout==open('environment.yaml',encoding='utf-8').read() else 1)"
  ```

  The `pyforge-guild` 3 GiB size-bound test passes (named in the Result).

- **AC7 — The lock moved only the records of the departed Guild packages.** Expected: exit 0. Every record that one side names and the other does not belongs to one of the six departed packages or to a dependency only they pulled, each listed in the Result; every record both sides name has the same body but for a purl's `source` qualifier.

- **AC8 — Steward's suite passes and its catalog is current.** Expected: each exits 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  pixi run --frozen -e pyforge-steward pyforge steward catalog check
  ```

- **AC9 — The conda-forge-expert surface is untouched, or touched only under a sanctioned retro.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-atlas python -m pytest -q src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py -k not_replaced
  ```

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-26, STEWRD-CAP-40, STEWRD-CAP-41 and STEWRD-CAP-124 (amendments handed back), STEWRD-CAP-21 (its count, handed back); works with STEWRD-CAP-167 and STEWRD-CAP-196; FR-70; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the entries of 2026-12-06 and 2026-12-07 that record rulings (b), (h), (aq) and (ar), and the 2026-12-11 entry that targets 7.2.1 (ruling (by)) and releases the Story (ruling (cb)).
- Epic: Epic 164, wave 1 of the execution branch (`bmad-v7-wave-1-2026-12-11`); this Story's branch is `v7-w1-s164-6`, cut from the wave's branch at `de74abb034`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line, the `SPEC.md` renders and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Measured on 2026-12-11 on `v7-w1-s164-6`, merged with Story 164.1's lane (`dd80da5d72`) at `1cb8c85465`. Each verdict is read from its exit code.

**Shown red first.**

- AC2: with the manifest changed and the run block not regenerated, `tests/packaging/test_bmad_suite_full_feature.py` exits 1: `test_metapackage_run_block_names_exactly_the_manifest_active_members` and `test_guild_pins_no_member_that_left_the_suite` fail (2 failed, 11 passed).
- AC3: on the tree before the roster change, `test_suite_roster_keeps_thirteen_rows_and_six_are_active`, `test_cli_pipeline_truth_json_lists_exactly_the_six_active_members` and `test_suite_roster_follows_the_manifest` fail (3 failed, 21 passed). With the duty's line put back to `packages = SUITE_PACKAGES`, the CLI test fails again (1 failed).
- After the merge, `test_live_repo_wired_predicates_ad9_and_five_name_and_studio` (`assert 'unwired' == 'wired'` on bmad-builder) and `test_skill_routing_matches_ad2_for_every_currently_provisioned_row` ("expected the bmad-cis-* row to be checked") fail on the merged tree. `test_wired_column_agrees_with_live_pipeline_truth_for_every_row` fails there with this lane's register, roster and test put back to the cut, naming bmad-builder `wired` against live `unwired`.
- Each restated assertion fails on a planted tree: a root holding the five builder skills fails on `assert probe_wired(repo, roster["bmad-builder"]).value == "unwired"`; a root holding a `bmad-cis-*` skill fails on `assert not any(n.startswith("bmad-cis") ...)`. The same root without that skill passes.

**Green.**

- AC1 exits 0: 17 members, the six active in order.
- AC2: the packaging test passes in `pyforge-atlas` (13 passed; `test-packaging` 225 passed) and `pyforge-deps-test` in `pyforge-ci` exits 0 (140 passed, 4 skipped).
- AC3: `test_suite_pipeline_truth.py` exits 0. `steward suite pipeline-truth --json` exits 0 with `package_count` 6 and exactly the six names.
- AC4: `generate-bmad-suite --lock-diff f0da0684c5 --dry-run` reports no change after the write. The run block reads `bmad-method >=7.2.1,<8`, `bmad-loop >=0.13.2`, `bmad-method-test-architecture-enterprise >=4.10.3`, `bmad-module-skill-forge >=12.0.0,<13`, `bmad-eval-quality >=10.3.0` and `bmad-manticore >=4.0.0`.
- AC5: `build-bmad-suite` exits 0. It built `bmad-manticore` 4.0.0, `bmad-eval-quality` 10.3.0, `bmad-method` 7.2.1, `bmad-loop` 0.13.2, TEA 4.10.3 (each of its 20 `tea-*` commands answers `--help`; `bmad-tea-install` installs 10 components), `bmad-module-skill-forge` 12.0.0 and `bmad-suite` 2026.12.11 (`ha6079dc_0`). The metapackage's test environment resolved `bmad-method` 7.2.1 and passed. Each built artifact's `info/recipe/recipe.yaml` equals the committed recipe but in two places: TEA's `about.summary` reads "BMad Method TEA module for …" in the artifact and "BMad Method TEA agent for …" in the commit (changed for the build, then put back), and the `extra` fields `cfe-local-build-status` and `cfe-local-build-datetime`, which the build writes back to the recipe after it. Since the build the manifest's note on the utility skills also changed its text.
- AC6: `pixi exec --spec pixi=0.85.0 pixi lock --check` and `pixi lock --check` (0.86.0) exit 0. The exporter's `environment.yaml` equals the tracked file (`cmp`, exit 0). `pyforge-guild` measures 2711 MiB under the 3072 MiB bound (`du -sm`), and the bound tests in `test_estate_verify.py` pass (5 passed).
- AC7: the lock comparison exits 0. Both sides hold 3145 records; none is removed or added. Six environment entries leave each of ten (environment, platform) pairs: `default`, `pyforge-foundry-full` and `pyforge-guild` on linux-64, osx-arm64-min and win-64, and `pyforge-foundry-full-stack` on linux-64. The six are the departed Guild packages. One record differs only in its purl's `source` qualifier: `types-pyyaml-6.0.12.20261113-pyh5ded981_0`.
- AC8: `pyforge-steward-test` exits 0 (2736 passed, 4 skipped; 33 passed). `pyforge-steward-live-test` exits 0 (2126 passed, 4 skipped; 74 passed, after round 2; round 1 read 2122 passed and 7 skipped, three of them the tests round 2 restated). `steward catalog check` exits 0.
- AC9: the atlas guard exits 0 (1 passed). The conda-forge-expert surface is untouched; every recipe change landed under a `retro(cfe):` subject.
- After the merge `skill-lock-check` exits 0. `lint-types`, `sbom-gaps-check`, `docs-gen-test`, `bmad-estate-check`, `llms-full-check` and the five bmad-suite unit files of the conda-forge-expert suite (168 passed) each exit 0.

**Pins that could not follow.** No workspace channel holds TEA 4.10.3, `bmad-manticore` 4.0.0, `bmad-eval-quality` 10.3.0 or `bmad-suite` 2026.12.11; SelfExplainML holds TEA 1.27.2, `bmad-eval-quality` 4.3.0, `bmad-manticore` 3.1.0.dev0 and `bmad-suite` 2026.9.26. So the Guild's floors (TEA `>=1.27.2`, `bmad-manticore >=3.1.0.dev0`, `bmad-eval-quality >=4.3.0`), the steward feature's `bmad-eval-quality >=4.3.0` and the `bmad-suite-full` floor (`>=2026.9.26`) stay. They follow once the operator uploads TEA 4.10.3, `bmad-manticore` 4.0.0 and `bmad-eval-quality` 10.3.0, then `bmad-suite` 2026.12.11. `bmad-method` 7.2.1 is already on conda-forge.

**Capability sentences handed to the lead** (spec-pyforge-steward `SPEC.md`, current text then proposed text; this Story edits no `SPEC.md`).

- STEWRD-CAP-21 intent. Current: "one command reports, for each of the 13 packages: upstream latest (npm AND GitHub, per its class), recipe version, channel version, installed version, wired-or-not — drift named per stage." Proposed: "one command reports, for each active suite package (six since the move to BMAD v7, steward Story 164.6; 13 before): upstream latest (npm AND GitHub, per its class), recipe version, channel version, installed version, wired-or-not — drift named per stage; `--baseline` replays the dated record over the 13 packages of its date."
- STEWRD-CAP-26 intent. Current: "one conda metapackage (`bmad-suite`) plus canonical manifest install all 13 channel products at upstream-aligned pins; the generator refreshes from the registry class per member." Proposed: "one conda metapackage (`bmad-suite`) plus canonical manifest install every active channel product (six since the move to BMAD v7, steward Story 164.6; 13 before) at upstream-aligned pins; the generator refreshes from the registry class per member."
- STEWRD-CAP-40 intent. Current: "tracked `recipes/bmad-suite/suite-members.yaml` lists every channel product by conda name (13 active + deprecated local-only recipes), with `deprecated: true` for packages removed from SelfExplainML (`bmad-autopilot`, `bmad-dashboard-extension`, `bmalph`)." Proposed: "tracked `recipes/bmad-suite/suite-members.yaml` lists every channel product by conda name (6 active since the move to BMAD v7, steward Story 164.6, 13 before, + deprecated rows), with `deprecated: true` for packages removed from SelfExplainML (`bmad-autopilot`, `bmad-dashboard-extension`, `bmalph`) and for the seven that left the suite's active set at the move (`bmad-builder`, `bmad-creative-intelligence-suite`, `bmad-utility-skills`, `bmad-labs-skills`, `bmad-module-template`, `bmad-dashboard`, `mybmad-dashboard`), whose recipes stay."
- STEWRD-CAP-41 intent. Current: "…whose `requirements.run` pins each manifest member at `>=` the resolved upstream version…". Proposed: "…whose `requirements.run` pins each active manifest member at `>=` the resolved upstream version…".
- STEWRD-CAP-41 success. Current: "tests assert every manifest member appears in `requirements.run`." Proposed: "tests assert every active manifest member appears in `requirements.run` and no deprecated one does (steward Story 164.6, `tests/packaging/test_bmad_suite_full_feature.py`)."
- STEWRD-CAP-124 intent. Current: "`bmad-module-template` is an authoring tool beside `bmad-builder`." Proposed: "`bmad-module-template` is an authoring tool. Since the move to BMAD v7 (the second 2026-12-06 Dream entry's ruling (b), steward Story 164.6) neither it nor `bmad-builder` is a member of the suite's active set; its recipe and its manifest row (`deprecated: true`) stay."
- STEWRD-CAP-124 success. Current: "Register row 11 is `wield (authoring tool only)`." Proposed: "Register row 11, in § 4 since the move to BMAD v7, is `wield (authoring tool only)`."

**Round 2 (2026-12-11).** The one review sent the Story back on `steward-share-tree-test`, which exited 1 on round 1's tip `ce30c29675` (3 passed, 2 skipped: the two share-tree tests skipped, "share package bmad-creative-intelligence-suite missing" and "share package bmad-utility-skills missing"), and on the labs consent test, which skipped ("bmad-labs-skills share tree not present"); the live half's skips rose from 4 to 7. Each item below was shown red, on a planted input or on the tree before its change, then green.

- The share-tree disjointness test (same id) checks every share tree the Guild carries, requires the share packages of the active members (TEA and manticore, read from `ACTIVE_SUITE_PACKAGES`), and holds the installed `skf-*` skills apart from them; it no longer skips at the first absent package. Planted, it fails on a duplicate name across the TEA and manticore trees, on a duplicate in a departed member's tree, on an absent active tree and on a share name equal to an installed `skf-*` skill; the control passes.
- The utility-skills test, renamed `test_the_lock_holds_exactly_the_ten_utility_skills`, checks that the committed lock's entries from the module set's `utility` source are exactly the ten `bmad-os-*` names. Planted, it fails on an eleventh entry and on a missing one. It needs no Guild, so it leaves `steward-share-tree-test` and runs in the live half; its durations key moves, the task's description and the `lint-types` workflow's comment say so, and the pixi-tasks page is regenerated (the `docs/map.yaml` stamp is the lead's). `pixi lock --check` (0.85.0 and 0.86.0) exits 0 and `pixi.lock` is unchanged.
- The labs consent test (same id) checks that the lock holds no entry from the `labs` source outside `_LABS_CONSENT_SKILLS`, and that it holds at least one. Planted, it fails on a fifth labs entry and on none.
- The register's TEA row names the ten skills the lock installs (`bmad-tea`, `bmad-tea-*`, `bmod-tea`) and says the Guild's `tea-test-review` does not find them; the routing test asserts that TEA's row is checked. It failed on the round-1 register and passes now: 18 names checked and 8 skipped as not provisioned, where 15 were checked and 10 skipped. The estate catalog follows.
- § 4 says once how its Wired column reads: a cell that begins with `was` is the value at the move, any other agrees with the live wired probe. The builder's cell reads `unwired`; the creative suite's and the utility skills', which the probe reads from the v6 module record under `_bmad/`, are marked `was wired`. The new test `test_section_4_holds_the_departed_members_and_each_wired_cell_is_live_or_marked` holds § 4's rows to the roster's deprecated rows and each cell to the probe or the mark: it failed on the round-1 register (bmad-builder `wired` against live `unwired`) and fails on a planted wrong labs cell, a planted unmarked builder `wired` and a planted missing row.
- The wired-predicates test derives the creative suite's and the utility skills' expected value from the module record, as it derives manticore's from the studio, so it holds on the tree Story 164.2's setup leaves; it fails when the probe stops following the record (planted: the record read without `cis`). The review's finding on it is closed, not deferred. TEA's assertion and § 1's TEA row still read the v6 record; Story 165.3 moves the pipeline-truth to the v7 install record.
- The new tests read `skills-lock.json`, so steward's live job in `pyforge-station-tests.yml` now fires on it (`test_station_tests_trigger_map.py` failed until it did), and the generated `docs/reference/github-workflows.md` follows (its `--check` exited 1 until it was regenerated).
- Two deferrals are added: TEA 1.27.2 in the Guild against the lock's v4.10.3 skills (medium), and `steward suite advance` over all 13 rows (low).
- On the final commit `steward-share-tree-test` exits 0 (4 passed, none skipped). `pyforge-steward-test` exits 0 (2736 passed, 4 skipped; 33 passed): `test_cutover.py` (no `bmad_loop` module), `test_deferral_flatten.py` (the `pyforge-steward` environment carries no creative-suite share, as before this Story) and two flag-state tests in `test_deploy_nic_packs.py`. `pyforge-steward-live-test` exits 0 (2126 passed, 4 skipped; 74 passed): `test_session.py` (no marshal CLI in `pyforge-steward`) and the three `test_lint_types_platform.py` ruff tests, which run in `steward-share-tree-test`. `lint-types`, `skill-lock-check`, `bmad-estate-check` and `pixi lock --check` exit 0.

**Lanes left red on the merged tree.** Round 1 said none turns red on this Story's change but the docs-currency finding above. That was false: `steward-share-tree-test` (a `pr-preflight` leg and a step of CI's `lint-types` job) exited 1, because two of its named tests skipped once the Guild lost the creative suite's and the utility skills' share packages, and the labs consent test skipped for the same cause. Round 2 repairs them (above).

- Story 164.1's skill removal: `governance-currency` (and `scripts-ci`'s live-tree test of it) names `bmad-spec`, `bmad-prd` and `bmad-architecture` as dead; doctor's `test_writer_tokens_still_present_in_cited_sources` (bmad-build's step file); scribe's four harness-projection and parity tests; marshal's 18 skill-contract, projection and live-path tests; conda-forge-expert's `test_repo_bmad_loop_skills_match_installed_package`; docs-currency's dead references and the stale `skills-catalog.md` and `troubleshoot-bmad-agent-loops.md`.
- The lead's, for the wave: spec-surface (`test_spec_surface_check_green` and the source), the deferred-work rows of the frontmatter deferrals of Stories 164.1 and 164.6, and the stale `roadmap.md`, which this Story does not touch.

## Spec Change Log

- 2026-12-11: minted on branch `v7-w1-s164-6` from the Story's text in `epics.md`, released by ruling (cb). Status `draft`.
- 2026-12-11: status `ready-for-dev`: the readings, the Surface and the Acceptance Criteria are set before any change.
- 2026-12-11: status `in-progress`: the build starts with the measurements and the two red tests.
- 2026-12-11: three deferrals recorded (steward's catalog lists three departed members; the license checker does not know `BlueOak-1.0.0`; Skill Forge 12.0.1 is out). `surface` gains the steward catalog, the estate catalog and the register's meta-test, and drops `test_suite_advance.py`, which needed no change. The readings follow the build: the pipeline-truth duty, not the report builder, picks the active rows; the companion pages keep every row.
- 2026-12-11: built on Story 164.1's lane, merged in on the lead's decision; the two live-tree tests that named the builder and the creative suite as wired state the v7 set; `surface` gains `test_suite_wired_class_predicates.py`.
- 2026-12-11: status `in-review`. The manifest's note counts the ten upstream utility skills the lock holds; the estate catalog follows the merged tree; a fourth deferral records the manticore-studio page; the Result holds the evidence.
- 2026-12-11: round 2, after the review's send-back. The share-tree, utility-skills and labs tests read what the Guild and the lock hold; the register's TEA row and § 4 are true of the tree, with a test of § 4; the wired-predicates test follows the module record for the departed members; the Result corrects the round-1 line on red lanes and the build's recipe inputs and lists the capability sentences handed to the lead; two deferrals are added; `surface` gains the six files round 2 changed. Status stays `in-review`.
- **Reviews and `done`.** The one full review, on Sonnet and in a separate session (operator ruling (bx)), measured the manifest, the four recipes (each source hash against the upstream tag archive), the metapackage against its generator, the roster's readers, the lock comparison and the pins that could not follow, and sent the build back on one finding: `steward-share-tree-test` exited 1, since two tests it names by id skipped once the share packages left the Guild. The second build restated those tests and the labs consent test on what the Guild and the committed lock hold, made the adoption register's TEA row and its § 4 true of the tree with a test of § 4, and corrected this spec; its separate re-review, the budget's one, passed it with nothing that sends the Story back. On the wave's tree, which holds Story 164.1 too: `pyforge-steward-test` exits 0 (2736 passed, 4 skipped; 33 passed) and `pyforge-steward-live-test` exits 0 (2126 passed, 4 skipped; 74 passed) on the wave's merge `316136cf5e`; `steward-share-tree-test` (4 passed), `skill-lock-check` and `lint-types` exit 0 there too. The lanes merged into the wave's branch as `5dcb27bdb7` (Story 164.1) and `316136cf5e` (this Story). Nothing was uploaded: the Guild's floors for TEA, manticore and eval-quality, and `bmad-suite-full`'s, move after the operator uploads TEA 4.10.3, bmad-manticore 4.0.0, bmad-eval-quality 10.3.0 and then bmad-suite 2026.12.11, and until then the Guild's `tea-test-review` does not find the locked TEA skills (a `deferred:` entry). The lead session rendered STEWRD-CAP-21, STEWRD-CAP-26, STEWRD-CAP-40, STEWRD-CAP-41 and STEWRD-CAP-124 in `SPEC.md` from this spec's proposed sentences, under operator ruling (cd), and wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-11.

## Criteria from v6 epics.md (Story 164.6)

As the operator who ruled which BMAD pieces stay,
I want the suite's manifest, its member pins and its metapackage to name the v7 set,
So that the channel product and the Guild's BMAD packages match what the estate installs.

**Type:** chore • **Effort:** M • **Deps:** S-164.5, S-164.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-26, STEWRD-CAP-40 and STEWRD-CAP-41 (amended and rendered by this Story where the member count or a member moves) and spec-pyforge-steward STEWRD-CAP-124 (the module template, which the second 2026-12-06 entry's ruling (b) removes); FR-70 follows; works with spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-196, and with `spec-pyforge-mason`; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `recipes/bmad-suite/suite-members.yaml`, `recipes/bmad-suite/recipe.yaml` (its generated block, by the generator), `recipes/bmad-method/recipe.yaml`, `recipes/bmad-method-test-architecture-enterprise/recipe.yaml`, `recipes/bmad-manticore/recipe.yaml`, `recipes/bmad-eval-quality/recipe.yaml`, `.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py` (only if a rule of the generator must change; under `.agents/skills/` once Story 164.9 has moved the skill), `pixi.toml` (the BMAD member pins of the `pyforge-guild` feature, and the `bmad-ui` and `bmad-suite-full` features), `pixi.lock`, `environment.yaml`, `docs/governance/pin-policy.yaml` (a row whose package leaves), `src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py` (its member roster), `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/install-matrix.md`, and `adoption-register.md` and `install-class-playbook.md` beside it (each where Story 164.4 leaves it), `tests/packaging/test_bmad_suite_full_feature.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py`, `src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py` and `src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py` (their assertions that name a member this Story deprecates, and the tests that read a share tree the Guild no longer carries), with the `steward-share-tree-test` task's list in `pixi.toml` and the steward live job's trigger paths in `.github/workflows/pyforge-station-tests.yml`
**Given** the manifest lists 13 active members; the second 2026-12-06 Dream entry's ruling (b), that every BMAD 6 skill and module is replaced by the latest, removes the dashboard and the module template and moves Manticore and eval-quality to their latest (the session wrote these under (h), whose picked label keeps the utility and labs skills); `bmad-builder` is archived upstream with Toolsmith in its place, and Creative replaces the creative suite, both inside BMAD-METHOD; upstream's latest on 2026-12-06 were TEA 4.10.3, Manticore 4.0.0 and eval-quality 10.3.0, against 1.27.2, 3.1.0.dev0 and 4.3.0 pinned here; the `pyforge-guild` feature pins nine member packages; and the first build of the suite at 2026.12.6 failed its own test until Story 100.15 gave it the `<7` cap and a new anchor
**When** the manifest marks seven members `deprecated: true` (their rows stay, as STEWRD-CAP-40 says): `bmad-dashboard` and `bmad-module-template` (the second 2026-12-06 entry's ruling (b)), `mybmad-dashboard`, `bmad-builder` and `bmad-creative-intelligence-suite` (with the dashboard, the four of operator ruling 2026-12-07 (aq): 'All four leave (Recommended)'), and `bmad-utility-skills` and `bmad-labs-skills` (operator ruling 2026-12-07 (ar): 'Leave the suite (Recommended)'), the moved members' recipes build at their new versions, the generator rewrites the metapackage's run block with `bmad-method` under the pin of Story 164.5, and the Guild's member pins follow the manifest
**Then** `pixi run -e cfe build-bmad-suite` builds every active member and the metapackage, and its report shows the metapackage's own test passed with `bmad-method` 7.2.1 (operator ruling 2026-12-11 (by); minted at 7.2.0); a test fails when an active manifest member is absent from `requirements.run` or a deprecated one is present; `steward suite pipeline-truth --json` lists exactly the six active members (`bmad-method`, `bmad-loop`, `bmad-method-test-architecture-enterprise`, `bmad-module-skill-forge`, `bmad-eval-quality` and `bmad-manticore`); `pixi lock --check` passes and `environment.yaml` is regenerated; `pyforge-guild` still installs under its 3 GiB bound
**And** the ten utility skills (minted as eleven; Story 164.1's lock holds ten) and the four labs skills stay installed from the committed lock (Story 164.1), and only their two conda packages leave the suite; Toolsmith and Creative come from that lock too (this plan's reading of the text under (aq)); a `pyforge-guild` pin whose package leaves goes with its policy row; the recipe edits land as `retro(cfe):` commits; nothing is uploaded and no feedstock pull request is opened; the amended capability texts are rendered under the operator's approval in session; the Story's lane merges Story 164.1's lane and its build finishes on that tree, where three of steward's live tests that read the roster and the adoption register against the skill folders are red until this Story repairs them (the fifth 2026-12-11 Dream entry, a decision of the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)'); by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the suite builds, and its evidence names each other lane still red and the Story named to repair it
**Status:** done (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-69` (FR-70). Restored on the evidence of `archive-v6/epics.md` line 11797, the archived Story 164.6's `**FR/AD:**` field: spec-pyforge-steward CAP-26, CAP-40 and CAP-41 (amended and rendered by this Story where the member count or a member moves) and spec-pyfor

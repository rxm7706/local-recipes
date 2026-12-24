---
title: "Skill Forge 14 is locked, and its skills are laid again"
ticket: 1
status: in-review
---

## Outcome

Skill Forge is the row `skf` of the module set at the tag `v14.2.0`, and `skills-lock.json` holds its record folder `bmod-skf` and its sixteen skills at that ref (STEWRD-REQ-83, STEWRD-REQ-66, STEWRD-CAP-193, STEWRD-CAP-15). Steward's own apply laid them. Its conda package left the dependency tables, the lock and the pin policy. One part waits for the operator: two version 12 files that carry an estate edit are still tracked (DW-steward-164-7, below).

This file's first build stopped before any change; its record is kept at the end.

- **The tag.** `v14.2.0` is the newest tag of the 14 line that `git ls-remote --tags` listed on 2026-12-24. GitHub's release list shows it published that day at 10:08 UTC, not a prerelease. Its record asks for the skill `bmad` at 7.2.1 or later (`.agents/skills/bmod-skf/bmod.toml`, `required_skills`), and the lock holds 7.3.0. conda-forge's newest build is 14.1.6, so the skills are ahead of it.
- **How the skills were laid.** The row, the two setup answers and the shorter estate list were committed first, with `skf-setup`, `shared` and `knowledge` removed. Then `pyforge steward upgrade bmad-core --target v14.2.0 --source skf`, report-only and then with `--apply`, exited 0. `diff -r` found each of the seventeen folders equal to a checkout of the tag.
- **The step that laid from the conda package** is deleted from the apply, with its verification and its tests. The gate that held `_bmad/skf/**` to its bytes went with it, because setup now writes `_bmad/skf/scripts/` from the record. `pyforge.steward.skill_forge` keeps `link` (a skill Skill Forge compiles still needs its harness links) and `lookup` (STEWRD-CAP-193 asks that each skill's customization resolves); `lay`, `verify` and `skf-tree` are gone from it.
- **Setup and migration.** The apply's setup step wrote `_bmad/skf/scripts/` and four default settings into `[modules.skf]` of `_bmad/config.toml`. Upstream's `migrate`, run from a checkout of the tag with the Node packages of the cached conda package 14.0.2, moved 24 entries out of the tree and restored `ides` and `snippet_skill_root_override` into `_bmad/custom/config.toml`. Skill Forge's own preflight then reports `ok` with no warning.
- **The two edited files.** `migrate` moved them too; they were checked out again from the commit before it. Skill Forge 14 runs its own copies, which lack mason Story 27.1's edit. The edit of `skf-provenance-gap-dispatch.py` changes no result: version 14's classifier returned the same as the edited one for 7,381 action sequences. The edit of `skill-brief.v1.json` does: version 14's schema neither requires an amendment's `action` nor limits its values.
- **The conda package.** The realization register named its command (`bmad-module-skill-forge update`, which the first build found changes nothing at 14), and that row left with the pin. Four places still speak of it on `npx`, and Story 173.3's entry covers them: the playbook, the matrix, the fresh-clone check and `prove-landed`'s advisory spot check `npx bmad-module-skill-forge --help` (`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2007`). With the package out of the environment that spot check would have to fetch it from npm; it was not run.
- **Other stations.** The station tests run the validators of `bmod-skf`. Scribe's estate page reads an install record when the tree holds one. Marshal's seed check reads Skill Forge's version from its record. Scribe's parity test reads `ides` from `_bmad/custom/config.toml`, and the workflow checks that file out.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test that reads the module set and the lock fails while no row exists | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:56`, `:63` | the file on the tree before any other change | exit 1, `5 failed`: "the module set holds 0 rows of armelhbobdad/bmad-module-skill-forge, not one" |
| The same test passes after, each locked skill at the row's ref | `docs/governance/bmad-module-set.toml:181`; `skills-lock.json` | the file on the final tree | exit 0, `6 passed` |
| `skill-lock-check` exits 0 | `skills-lock.json` | `pixi run --frozen -e pyforge-guild skill-lock-check` | exit 0, `skill-lock-check: ok` |
| `steward provision --list-modules` names the row | `docs/governance/bmad-module-set.toml:181` | `pixi run --frozen -e pyforge-guild pyforge steward provision --list-modules` | exit 0, ten modules, `skf  installed` |
| No `skf-*` folder differs from what the lock pins | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:80` | the test, and `diff -r` of each folder with a checkout of `v14.2.0` | exit 0; no difference |
| Each station skill passes version 14's validators | the eight station tests, for example `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py:89`; the briefs at `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py:212` | `skf-validate-frontmatter.py`, `skf-validate-output.py --generated-by create-skill` and `skf-validate-brief-schema.py` of `v14.2.0` over the eight | exit 0 for each of the 24 runs, no issue listed |
| The apply accepts what setup writes for Skill Forge | `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_reconcile.py:107` | the file with steward's source of `ce25af91`, then with this change | exit 1, `1 failed, 8 passed`: `_bmad/skf/scripts/skf-preflight.py (added)`; then exit 0 |
| No environment carries the conda package | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:98` | the test before and after the pin left | exit 1, nine lines named; then exit 0 |
| `pixi lock --check` exits 0 with the pinned pixi | `pixi.lock` | `.pixi/envs/pyforge-guild/bin/pixi lock` (0.85.0), a `diff` of the two locks, then `lock --check` | exit 0. The diff: one package record and its five environment lines gone; the `source=` label of `jiter`, `lxml`, `markupsafe` and `platformdirs` changed |
| No test skips because the package has no skill folder | the two tests that did are deleted | `grep -rn PACKAGED_SOURCE src/shared/packages/pyforge-steward/tests` | exit 1, nothing found |
| Scribe's page without an install record | `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py:403` | the file with scribe's source of the commit before, then with this change | exit 1, "cannot read _bmad/_config/skf-manifest.yaml"; then exit 0, `59 passed` |
| Marshal reads Skill Forge's record | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py:463` | the file with marshal's source of the commit before, then with this change | exit 1, a `referenced-dep-missing` finding; then exit 0 |
| Each skill's customization resolves | `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:139` | `python -m pyforge.steward.skill_forge lookup` on this tree | exit 0, `16 of 16 lookups resolved` |

### Gates

Read from exit codes. The runs were on the commits `62f6b781` and `b37d7044`; what came after them is this file, one comment in `pixi.toml`, one docstring and one memory line, for which the checks named at the end were run again.

- **Exit 1:** `detectors-ci`, on two detectors. `spec-surface` reports eight files of mason and warden that changed without a `Surface reconcile` line. `docs-currency` reports stale pages. Compared with the same check in a clone at `ce25af91`, this Story made these stale or staler: `docs/how-to/adopt-the-operating-model-with-marshal-seed.md`, `docs/how-to/recipe-testing-and-builds.md`, `docs/how-to/refresh-the-estate.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/bmad-v7-agent-card.md` and `docs/reference/marshal-seed-findings.md`. `platform-policy-suite` measured nothing, because its environment is not installed here.
- **Exit 0 on `b37d7044`:** `skill-lock-check`, `bmad-override-check`, `bmad-estate-check`, `pixi lock --check`, `pyforge-steward-live-test`, `pyforge-marshal-live-test`, `scripts-lib-test`.
- **Exit 0 on `62f6b781`:** `pyforge-steward-test`, `test_station_tests_trigger_map.py`, `lint-types`, `pyforge-scribe-test`, `pyforge-scribe-live-test`, `pyforge-marshal-test`, and the changed test files of atlas, doctor, herald, mason and warden, each in its own environment.
- **Exit 0 after the last edit:** `pixi lock --check`, `test_skill_forge_row.py`, `test_bmad_packages_come_from_conda_forge.py`, scribe's team-memory tests, `skill-lock-check`.
- `upgrade prove-landed --no-init --skip-native-spot-checks` exits 0, `verdict: PASS`, with the eight loop homes parked.

### Not run, and what remains

- `/skf-init-forge` and any compile, export or update by a Skill Forge skill: an agent runs those. DW-steward-164-7-2 stays open, with its steps restated for version 14.
- `migrate` through `npx` or from conda-forge's 14.1.6; `prove-landed`'s native-path spot checks; the full `pr-preflight`; the suites of atlas, doctor, herald, mason and warden beyond the files this Story touched.
- DW-steward-164-7 is the operator's: carry the edit or drop it. DW-steward-164-7-3 and DW-steward-164-7-4 are verified as superseded; their `status:` still reads `open`, because the estate's script writes the `verified:` line and no other field.
- `recipes/bmad-suite/recipe.yaml:34` still floors the package at `>=12.0.0,<13`; `recipes/` was not this Story's to change.

## The first build, which stopped on 2026-12-24

### Outcome

The build stopped on 2026-12-24 without moving Skill Forge. The conda package `bmad-module-skill-forge` 14.0.2 holds no skill folders, so steward's lay step has nothing to lay from it, and Skill Forge 14's own `update` changes nothing: it prints steps. `pixi.toml`, `pixi.lock`, the pin policy, `.agents/skills/` and `_bmad/skf/` are as they were, at 12.0.0. This file is the only change in the repository.

### What was found

- **The package lost its source.** The 12.0.0 package holds `src/` with the sixteen `skf-*` folders, `shared` and `knowledge`. The 14.0.2 package holds the command line under `tools/`, one docs file and no `src/`. Upstream's `tools/cli/lib/v13-defaults.js` in that package says so: "the npm package ships the CLI alone, without the record".
- **Skill Forge 13 and later is a BMAD v7 module.** The Skills CLI installs its skills from the GitHub repository at a tag, `bmad setup skf` writes its scripts under `_bmad/skf/scripts/`, and `migrate` moves the version 12 files into a backup folder. `migrate` refuses until that setup has run.
- **The layout changed.** At the tag `v14.0.2` the skills are under `skills/`. `skf-setup` is gone and `skf-init-forge` is new; the record folder `bmod-skf` is new; there is no `shared` and no `knowledge` folder, and the validators, schemas and knowledge pages are now under `skills/bmod-skf/scripts/`.
- **The lock itself moves cleanly.** With both specs at `>=14.0.2,<15` and the policy's cap below 15, the pinned pixi moved the one record 12.0.0 to 14.0.2 in six environments. It also changed the `source=` label of two package URLs, of `lxml` and `markupsafe`.
- **The existing equality tests do not catch this.** With 14.0.2 installed, the two tests of `test_skill_forge_beside_v7.py` that compare the tree with the package skip, because they skip whenever the package's `src/` is absent. The file reads 34 passed and 2 skipped, exit 0.

### What this rests on

- Operator ruling 2026-12-07 (y), "Outside, from conda package (Recommended)", keeps Skill Forge outside the Skills CLI lock and lays it from the conda package. That cannot be done at 13 or later.
- STEWRD-REQ-83 asks for the `skf-*` folders to equal the locked record's, and STEWRD-REQ-66 for the module tree and sixteen skills to equal the pinned conda package. No 14.0.2 record holds such folders.
- STEWRD-CAP-193 asks that Skill Forge keep working on a v7 tree with its module tree `_bmad/skf/` outside the lock, each station skill still validating. That holds today at 12.0.0.

### Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test of `pixi.lock` and the pin policy fails at 12.0.0 | Not committed; kept with the lock move as a patch outside the repository | `python -m pytest test_skill_forge_pin.py -q` on the lock at 12.0.0 | Exit 1, 3 failed and 1 passed: "the locked bmad-module-skill-forge 12.0.0 is below 14.0.2 (STEWRD-REQ-83)" |
| The same test after the lock move | As above | The same command on the lock at 14.0.2 | Exit 1, 1 failed and 3 passed: the module tree and its manifest still read 12.0.0 |
| `skill_forge verify` exits 0 on the laid tree | `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:118` | `python -m pyforge.steward.skill_forge verify`, then `lay`, with 14.0.2 installed | Not met: each exits 2, "cannot judge: no packaged source at .pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src" |
| Skill Forge's own update moves `_bmad/skf/` | None | `bmad-module-skill-forge update` of 14.0.2, in a scratch copy of the tree | Not met: exit 0, "This command changed nothing."; every file's sha256 is the same before and after |
| `migrate` | None | `bmad-module-skill-forge migrate --dry-run` of 14.0.2, in the same copy | Exit 1: Skill Forge 13 or later is not set up, run `bmad setup skf` first |
| `pixi lock --check` exits 0 with the pinned pixi | None | `.pixi/envs/pyforge-guild/bin/pixi lock --check` | Exit 0 with the lock at 14.0.2, and exit 0 on the tree as it is, at 12.0.0 |
| Each of the eight station skills passes its check | None | Skill Forge 12.0.0's three validators over the eight, from `_bmad/skf/shared/scripts` and from `.agents/skills/shared/scripts` | Exit 0 for both, before the move only; there is no moved tree to run them on |

Not run: `skill-lock-check` against a moved tree, and the station suites, since no station code changed.

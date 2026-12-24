---
title: "Skill Forge 14 is locked, and its skills are laid again"
ticket: 1
status: in-review
---

## Outcome

Skill Forge is the row `skf` of the module set at the tag `v14.2.0`, and `skills-lock.json` holds its record folder `bmod-skf` and its sixteen skills at that ref (STEWRD-REQ-83, STEWRD-REQ-66, STEWRD-CAP-193, STEWRD-CAP-15). Steward's own apply laid them. Its conda package left the dependency tables, the lock and the pin policy. One part waits for the operator: two version 12 files that carry an estate edit are still tracked (DW-steward-164-7, below).

This file's first build stopped before any change; its record is kept at the end. An independent review sent the second build back on 2026-12-24; *The round after the review*, below, says what it found and what was done.

- **The tag.** `v14.2.0` is the newest tag of the 14 line that `git ls-remote --tags` listed on 2026-12-24. GitHub's release list shows it published that day at 10:08 UTC, not a prerelease. Its record asks for the skill `bmad` at 7.2.1 or later (`.agents/skills/bmod-skf/bmod.toml`, `required_skills`), and the lock holds 7.3.0. conda-forge's newest build is 14.1.6, so the skills are ahead of it.
- **How the skills were laid.** The row, the two setup answers and the shorter estate list were committed first, with `skf-setup`, `shared` and `knowledge` removed. Then `pyforge steward upgrade bmad-core --target v14.2.0 --source skf`, report-only and then with `--apply`, exited 0. `diff -r` found each of the seventeen folders equal to a checkout of the tag.
- **The step that laid from the conda package** is deleted from the apply, with its verification and its tests. The gate that held `_bmad/skf/**` to its bytes went with it, because setup now writes `_bmad/skf/scripts/` from the record; the row's `scripts_digest` holds that folder since the round after the review. `pyforge.steward.skill_forge` keeps `link` (a skill Skill Forge compiles still needs its harness links) and `lookup` (STEWRD-CAP-193 asks that each skill's customization resolves); `lay`, `verify` and `skf-tree` are gone from it.
- **Setup and migration.** The apply's setup step wrote `_bmad/skf/scripts/` and four default settings into `[modules.skf]` of `_bmad/config.toml`. Upstream's `migrate`, run from a checkout of the tag with the Node packages of the cached conda package 14.0.2, moved 24 entries out of the tree and restored `ides` and `snippet_skill_root_override` into `_bmad/custom/config.toml`. Skill Forge's own preflight then reports `ok` with no warning.
- **The two edited files.** `migrate` moved them too; they were checked out again from the commit before it. Skill Forge 14 runs its own copies, which lack mason Story 27.1's edit. The edit of `skf-provenance-gap-dispatch.py` changes no result: version 14's classifier returned the same as the edited one for 7,381 action sequences. The edit of `skill-brief.v1.json` does: version 14's schema neither requires an amendment's `action` nor limits its values.
- **The conda package.** No environment holds its command, and no default step of the estate starts it (the evidence is in the round after the review). The realization register named the command (`bmad-module-skill-forge update`, which the first build found changes nothing at 14), and that row left with the pin.
- **Other stations.** The station tests run the validators of `bmod-skf`. Scribe's estate page reads an install record when the tree holds one. Marshal's seed check reads Skill Forge's version from its record. Doctor's bmad-method source reads it from the ref in `skills-lock.json`, since the round after the review. Scribe's parity test reads `ides` from `_bmad/custom/config.toml`, and the workflow checks that file out.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test that reads the module set and the lock fails while no row exists | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:59`, `:66` | the file on the tree before any other change | exit 1, `5 failed`: "the module set holds 0 rows of armelhbobdad/bmad-module-skill-forge, not one" |
| The same test passes after, each locked skill at the row's ref | `docs/governance/bmad-module-set.toml:186`; `skills-lock.json` | the file on the second build's final tree | exit 0, `6 passed` |
| `skill-lock-check` exits 0 | `skills-lock.json` | `pixi run --frozen -e pyforge-guild skill-lock-check` | exit 0, `skill-lock-check: ok` |
| `steward provision --list-modules` names the row | `docs/governance/bmad-module-set.toml:186` | `pixi run --frozen -e pyforge-guild pyforge steward provision --list-modules` | exit 0, ten modules, `skf  installed` |
| No `skf-*` folder differs from what the lock pins | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:83` | the test, and `diff -r` of each folder with a checkout of `v14.2.0` | exit 0; no difference |
| Each station skill passes version 14's validators | the eight station tests, for example `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py:89`; the briefs at `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py:212` | `skf-validate-frontmatter.py`, `skf-validate-output.py --generated-by create-skill` and `skf-validate-brief-schema.py` of `v14.2.0` over the eight | exit 0 for each of the 24 runs, no issue listed |
| The apply accepts what setup writes for Skill Forge | `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_reconcile.py:107` | the file with steward's source of `ce25af91`, then with this change | exit 1, `1 failed, 8 passed`: `_bmad/skf/scripts/skf-preflight.py (added)`; then exit 0 |
| No environment carries the conda package | `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py:127` | the test before and after the pin left | exit 1, nine lines named; then exit 0 |
| `pixi lock --check` exits 0 with the pinned pixi | `pixi.lock` | `.pixi/envs/pyforge-guild/bin/pixi lock` (0.85.0), a `diff` of the two locks, then `lock --check` | exit 0. The diff: one package record and its five environment lines gone; the `source=` label of `jiter`, `lxml`, `markupsafe` and `platformdirs` changed |
| No test skips because the package has no skill folder | the two tests that did are deleted | `grep -rn PACKAGED_SOURCE src/shared/packages/pyforge-steward/tests` | exit 1, nothing found |
| Scribe's page without an install record | `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py:403` | the file with scribe's source of the commit before, then with this change | exit 1, "cannot read _bmad/_config/skf-manifest.yaml"; then exit 0, `59 passed` |
| Marshal reads Skill Forge's record | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py:463` | the file with marshal's source of the commit before, then with this change | exit 1, a `referenced-dep-missing` finding; then exit 0 |
| Each skill's customization resolves | `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:139` | `python -m pyforge.steward.skill_forge lookup` on this tree | exit 0, `16 of 16 lookups resolved` |
| Doctor compares Skill Forge with upstream at the ref its skills are locked at | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:623`, `:680` | `test_sources_bmad_method.py` and `test_live_sources_bmad_method.py` of doctor, without the fix, then with it | exit 1, `3 failed, 219 passed`, one of them `KeyError: 'bmad-module-skill-forge'` on this tree's installed versions; then exit 0, `222 passed` |
| A changed, added or removed file under a module's laid scripts fails the lock check | `scripts/skill_lock_check.py:194`, `:470` | `pytest tests/scripts/test_skill_lock_check.py -k laid`, with the check as it was and a placeholder digest in the row, then with the rule | exit 1, `17 failed, 1 passed`: the check answered `skill-lock-check: ok`. With the rule, the whole file: `1 failed, 181 passed`, the one being this repository's tree, which recorded no digest yet; after the digests were written, the laid and live-tree tests: exit 0, `21 passed` |
| The same on this tree | `docs/governance/bmad-module-set.toml:191` | one byte added to `_bmad/skf/scripts/skf-preflight.py`, a file added beside it, the file moved away, each put back | exit 1 each time, one `[scripts] skf` line; exit 0 after |
| The apply writes the digest of what setup laid | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1122` | `test_upgrade_apply.py` and `test_skill_forge_row.py`, without the writer, then with it | exit 1, `4 failed, 71 passed`; then exit 0 |
| No spot check of `prove-landed` starts a command that downloads a package | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2045` | `test_upgrade_native_path_spot_checks.py` and `test_skill_forge_row.py`, on the old list, then on the new one | exit 1, `6 failed, 11 passed`: four entries started `npx`; then exit 0 |
| The spot checks with no network | the same list | `run_native_path_spot_checks` over this tree under `unshare -rn` | `npm-cli`, `own-npx`, `plugin-marketplace` and `uv-from-git` ok; `installer-selection` cannot start `bmad-tea-install`; `custom-source` exits 2, "--custom-source is gone" |

### Gates

The second build's, read from exit codes. The runs were on the commits `62f6b781` and `b37d7044`; what came after them is this file, one comment in `pixi.toml`, one docstring and one memory line, for which the checks named at the end were run again.

- **Exit 1:** `detectors-ci`, on two detectors. `spec-surface` reports eight files of mason and warden that changed without a `Surface reconcile` line. `docs-currency` reports stale pages. Compared with the same check in a clone at `ce25af91`, this Story made these stale or staler: `docs/how-to/adopt-the-operating-model-with-marshal-seed.md`, `docs/how-to/recipe-testing-and-builds.md`, `docs/how-to/refresh-the-estate.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/bmad-v7-agent-card.md` and `docs/reference/marshal-seed-findings.md`. `platform-policy-suite` measured nothing, because its environment is not installed here.
- **Exit 0 on `b37d7044`:** `skill-lock-check`, `bmad-override-check`, `bmad-estate-check`, `pixi lock --check`, `pyforge-steward-live-test`, `pyforge-marshal-live-test`, `scripts-lib-test`.
- **Exit 0 on `62f6b781`:** `pyforge-steward-test`, `test_station_tests_trigger_map.py`, `lint-types`, `pyforge-scribe-test`, `pyforge-scribe-live-test`, `pyforge-marshal-test`, and the changed test files of atlas, doctor, herald, mason and warden, each in its own environment.
- **Exit 0 after the last edit:** `pixi lock --check`, `test_skill_forge_row.py`, `test_bmad_packages_come_from_conda_forge.py`, scribe's team-memory tests, `skill-lock-check`.
- `upgrade prove-landed --no-init --skip-native-spot-checks` exits 0, `verdict: PASS`, with the eight loop homes parked.

### Not run by the second build, and what remains

- `/skf-init-forge` and any compile, export or update by a Skill Forge skill: an agent runs those. DW-steward-164-7-2 stays open, with its steps restated for version 14.
- `migrate` through `npx` or from conda-forge's 14.1.6; the full `pr-preflight`; the suites of atlas, doctor, herald, mason and warden beyond the files this Story touched.
- DW-steward-164-7 is the operator's: carry the edit or drop it. DW-steward-164-7-3 and DW-steward-164-7-4 are verified as superseded; their `status:` still reads `open`, because the estate's script writes the `verified:` line and no other field.
- `recipes/bmad-suite/recipe.yaml:34` still floors the package at `>=12.0.0,<13`; `recipes/` was not this Story's to change.

## The round after the review

The review read `38578800` and named one major and six minor findings. No apply, setup or migration was run in this round, and the row stays at `v14.2.0`.

- **Doctor's version (major).** `_installed_suite_versions` gave nothing for Skill Forge, because doctor joined a package to a lock source through its recipe's GitHub upstream name and this recipe's registry is npm. A recipe now joins by the repository its `cfe-upstream-repo` names as well. The live-tree test takes the expected version from the module set's row, so it types none.
- **The laid scripts.** Sessions run `_bmad/skf/scripts/` (159 files). The apply now writes `scripts_digest` into the row after setup, and `skill-lock-check` compares it with the folder. The rule covers each row whose module has such a folder, so the `method` row carries a digest too, for the three files of `_bmad/method/scripts/`. Both first digests were written by the apply's own function, `record_scripts_digests`. Before that, `diff -r` of `_bmad/skf/scripts` with `skills/bmod-skf/scripts` of the checkout at `d6b0f03e` exited 0, and each of the three method files compared equal to a copy in a locked skill. The digest covers paths and bytes; it does not cover file modes, and it leaves out `__pycache__`. `_bmad/scripts/`, which setup also writes, is not covered. DW-steward-164-7-3 has a line that corrects what it said of the module tree.
- **The spot checks that could fetch.** Four entries of `prove-landed`'s list started `npx`, which installs a package it does not find and runs it when no terminal is there to ask (read in the locked npm's `libnpmexec`; no fetch was made). Two named a package the lock holds only as part of another (`skills`) or not at all (`bmad-module-skill-forge`). Skill Forge is now checked by its own preflight as laid, the Skills CLI by the copy inside the locked `bmad-method`, and `bmad-method` by its own command. What is no longer checked: whether Skill Forge's npm command answers. Two entries of the list fail on this tree, as the table says; Story 173.3's entry covers the native-path checks.
- **The retired lay step.** `contract.md` and `skill_tree.py` named it as live; both are corrected, and so is the STEWRD-CAP-191 row of the oracle map.
- **The two kept version 12 files** (DW-steward-164-7 has both facts, written by `scripts/apply_verification_verdicts.py`; the intake script mints a new row and cannot add to one). Nothing was deleted.
  - `python -B _bmad/skf/shared/scripts/skf-provenance-gap-dispatch.py dispatch` on a scratch forge folder with one finished drift report: exit 1, "cannot load skf-validate-feasibility-report.py beside skf-provenance-gap-dispatch.py". With no report it exits 0 and prints `no-report`. Version 14's copy exits 0 on the same report.
  - `sed -n 372,376p tools/cli/lib/migrate.js` in the checkout: the plan reads each name in `_bmad/skf/`, passes over `scripts`, and adds the rest to its moves. `.agents/skills/bmod-skf/migration-1.toml:15` names `_bmad/skf/shared/` as a sign of version 12, so a later `bmad migrate skf` would plan to move both files. This was read, not run.

Does anything still need the package's command?

- **Environments:** `test_no_environment_carries_skill_forges_conda_package` finds the package in none of `pixi.toml`, `pixi.lock` and the pin policy.
- **Default steps:** `git grep` for the command with a verb over `src`, `scripts`, `.github`, `pixi.toml` and `.agents/hooks` finds three archived release catalogs, two tests, a recipe among warden's fixtures and the text the fresh-clone check looks for (`src/shared/packages/pyforge-steward/src/pyforge/steward/fresh_clone.py:272`). None of these starts it.
- **Texts for a person:** the install playbook and the install matrix still name `npx bmad-module-skill-forge install`, and the adoption register names `bmad-module-skill-forge install/update`. Story 173.3's entry covers them and the fresh-clone check.
- **Commit `3e0b9a65`** says "Nothing in the repository runs the package's command or reads its files now". The first half was not true: at that commit `upgrade.py:2007` started it through `npx`. The message also does not say that doctor took Skill Forge's version from the pin it removed.

Laid files that name `npx` with a migration, and when a session would reach them (they are upstream's and were not edited):

- `.agents/skills/bmod-skf/migration-1.toml:41`, `:44` and `:45`: the guide the `bmad` skill follows when a person asks for `bmad migrate skf`. `setup.py` does not contain the word "migration" (`grep -c -i` prints 0).
- `skf-preflight.py:157`, laid under `.agents/skills/bmod-skf/scripts/` and `_bmad/skf/scripts/`: the error text for a `sidecar_path` that is empty or holds a placeholder. On this tree the preflight reports `ok`. Its line 74 and `skf-seed-sidecar.py:11` are documentation.
- `.agents/skills/bmod-tea/migration-1.toml:51` and `migration-3.toml:32`: TEA's own command, `tea-migrate-customizations`, in the guide for `bmad migrate tea`.
- Given the Skill Forge migration command, `.agents/hooks/pre-shell.py` answers `deny`. `AGENTS.md` names four harnesses with no verified deny surface.

### Gates of this round

Read from exit codes.

- **Exit 1 on `601ec13e`:** `pyforge-steward-live-test`, `3 failed, 2596 passed`: the prove-landed fixture lays `_bmad/method/scripts/` and its row recorded no digest. The fixture records it since `a5d87fe8`, where the task exits 0.
- **Exit 1, then 0, before `64c73819` was made final:** `test_station_tests_trigger_map.py`, `5 failed`: the new test hands the repository root to the duty and was not declared. With the declaration, `86 passed` together with the two test files of the spot checks.
- **Exit 2:** `docs-currency` alone, with 39 lines. In a clone the check prints the same lines at `38578800` and at `a5d87fe8`, so this round made no further page stale by it.
- **Exit 0 on `601ec13e`:** `skill-lock-check`, `bmad-estate-check`, `pyforge-steward-test`, `pyforge-doctor-test`, `scripts-lib-test`, `lint-types`.
- **Exit 0 on `a5d87fe8`:** `pyforge-steward-live-test`, `lint-types`, and the files of marshal, scribe and doctor whose tests read the module set.
- **Not run:** `detectors-ci`, `spec-surface`, the full `pr-preflight`, the doctor live suite beyond the changed file, `docs-currency` on this file's own commit, and `pixi lock --check`, which may ask the network; `pixi.toml` changed in one task's description.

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

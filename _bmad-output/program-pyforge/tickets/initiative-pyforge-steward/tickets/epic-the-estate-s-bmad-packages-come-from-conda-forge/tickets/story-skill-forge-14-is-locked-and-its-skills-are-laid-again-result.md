---
title: "Skill Forge 14 is locked, and its skills are laid again"
ticket: 1
status: done
---

## Outcome

Skill Forge is the row `skf` of the module set at the tag `v14.2.0`, and `skills-lock.json` holds its record folder `bmod-skf` and its sixteen skills at that ref (STEWRD-REQ-83, STEWRD-REQ-66, STEWRD-CAP-193, STEWRD-CAP-15). Steward's own apply laid them. Its conda package left the dependency tables, the lock and the pin policy. The two version 12 files that carried an estate edit were dropped on the operator's ruling of 2026-12-24, "Drop them" (*The round after the second review*). DW-steward-164-7 stays open for what Skill Forge 14 checks less of an amendment than the estate's edit of the brief schema did (the item *What Skill Forge 14 checks of an amendment, and what it does not*, below, says exactly what).

This file's first build stopped before any change; its record is kept at the end. An independent review sent the second build back on 2026-12-24; *The round after the review*, below, says what it found and what was done. A second review sent that round back the same day; *The round after the second review* says what it found and what was done.

- **The tag.** `v14.2.0` is the newest tag of the 14 line that `git ls-remote --tags` listed on 2026-12-24. GitHub's release list shows it published that day at 10:08 UTC, not a prerelease. Its record asks for the skill `bmad` at 7.2.1 or later (`.agents/skills/bmod-skf/bmod.toml`, `required_skills`), and the lock holds 7.3.0. conda-forge's newest build is 14.1.6, so the skills are ahead of it.
- **How the skills were laid.** The row, the two setup answers and the shorter estate list were committed first, with `skf-setup`, `shared` and `knowledge` removed. Then `pyforge steward upgrade bmad-core --target v14.2.0 --source skf`, report-only and then with `--apply`, exited 0. `diff -r` found each of the seventeen folders equal to a checkout of the tag.
- **The step that laid from the conda package** is deleted from the apply, with its verification and its tests. The gate that held `_bmad/skf/**` to its bytes went with it, because setup now writes `_bmad/skf/scripts/` from the record; the row's `scripts_digest` holds that folder since the round after the review. `pyforge.steward.skill_forge` keeps `link` (a skill Skill Forge compiles still needs its harness links) and `lookup` (STEWRD-CAP-193 asks that each skill's customization resolves); `lay`, `verify` and `skf-tree` are gone from it.
- **Setup and migration.** The apply's setup step wrote `_bmad/skf/scripts/` and four default settings into `[modules.skf]` of `_bmad/config.toml`. Upstream's `migrate`, run from a checkout of the tag with the Node packages of the cached conda package 14.0.2, moved 24 entries out of the tree and restored `ides` and `snippet_skill_root_override` into `_bmad/custom/config.toml`. Skill Forge's own preflight then reports `ok` with no warning.
- **The two edited files.** `migrate` moved them too; they were checked out again from the commit before it. Skill Forge 14 runs its own copies, which lack mason Story 27.1's edit. The edit of `skf-provenance-gap-dispatch.py` changes no result: version 14's classifier returned the same as the edited one for 7,381 action sequences. The edit of `skill-brief.v1.json` does: version 14's schema neither requires an amendment's `action` nor limits its values. Both files have since been dropped.
- **The conda package.** No environment holds its command. With the two kept files dropped, no sign of version 12 holds on this tree, so a BMad setup has no Skill Forge migration to offer that would start it (*The round after the second review*). The realization register named the command (`bmad-module-skill-forge update`, which the first build found changes nothing at 14), and that row left with the pin.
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
| A changed, added or removed file under a module's laid scripts, outside `__pycache__`, fails the lock check | `scripts/skill_lock_check.py:195`, `:471` | `pytest tests/scripts/test_skill_lock_check.py -k laid`, with the check as it was and a placeholder digest in the row, then with the rule | exit 1, `17 failed, 1 passed`: the check answered `skill-lock-check: ok`. With the rule, the whole file: `1 failed, 181 passed`, the one being this repository's tree, which recorded no digest yet; after the digests were written, the laid and live-tree tests: exit 0, `21 passed` |
| The same on this tree | `docs/governance/bmad-module-set.toml:191` | one byte added to `_bmad/skf/scripts/skf-preflight.py`, a file added beside it, the file moved away, each put back | exit 1 each time, one `[scripts] skf` line; exit 0 after |
| The apply writes the digest of what setup laid | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1122` | `test_upgrade_apply.py` and `test_skill_forge_row.py`, without the writer, then with it | exit 1, `4 failed, 71 passed`; then exit 0 |
| No spot check of `prove-landed` names a package runner | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2049` | `test_upgrade_native_path_spot_checks.py` and `test_skill_forge_row.py`, on the old list, then on the new one | exit 1, `6 failed, 11 passed`: four entries started `npx`; then exit 0 |
| The spot checks with no network | the same list | `run_native_path_spot_checks` over this tree under `unshare -rn` | with `bmad-method` on PATH: `npm-cli`, `own-npx`, `plugin-marketplace` and `uv-from-git` ok; `installer-selection` cannot start `bmad-tea-install`; `custom-source` exits 2, "--custom-source is gone" |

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
- DW-steward-164-7 was the operator's: carry the edit or drop it. The operator has since ruled, and the row stays open for what Skill Forge 14 checks less of an amendment (below). DW-steward-164-7-3 and DW-steward-164-7-4 are verified as superseded; their `status:` still reads `open`, because the estate's script writes the `verified:` line and no other field.
- `recipes/bmad-suite/recipe.yaml:34` still floors the package at `>=12.0.0,<13`; `recipes/` was not this Story's to change.

## The round after the review

The review read `38578800` and named one major and six minor findings. No apply, setup or migration was run in this round, and the row stays at `v14.2.0`.

- **Doctor's version (major).** `_installed_suite_versions` gave nothing for Skill Forge, because doctor joined a package to a lock source through its recipe's GitHub upstream name and this recipe's registry is npm. A recipe now joins by the repository its `cfe-upstream-repo` names as well. The live-tree test takes the expected version from the module set's row, so it types none.
- **The laid scripts.** Sessions run `_bmad/skf/scripts/` (159 files). The apply now writes `scripts_digest` into the row after setup, and `skill-lock-check` compares it with the folder. The rule covers each row whose module has such a folder, so the `method` row carries a digest too, for the three files of `_bmad/method/scripts/`. Both first digests were written by the apply's own function, `record_scripts_digests`. Before that, `diff -r` of `_bmad/skf/scripts` with `skills/bmod-skf/scripts` of the checkout at `d6b0f03e` exited 0, and each of the three method files compared equal to a copy in a locked skill. The digest covers paths and bytes; it does not cover file modes, and it leaves out `__pycache__`. `_bmad/scripts/`, which setup also writes, is not covered. DW-steward-164-7-3 has a line that corrects what it said of the module tree.
- **The spot checks that could fetch.** Four entries of `prove-landed`'s list started `npx`, which installs a package it does not find and runs it when no terminal is there to ask (read in the locked npm's `libnpmexec`; no fetch was made). Two named a package the lock holds only as part of another (`skills`) or not at all (`bmad-module-skill-forge`). Skill Forge is now checked by its own preflight as laid, the Skills CLI by the copy inside the locked `bmad-method`, and `bmad-method` by its own command. What is no longer checked: whether Skill Forge's npm command answers. Two entries of the list fail on this tree where `bmad-method` is on PATH, as the table says; Story 173.3's entry covers the native-path checks.
- **The retired lay step.** `contract.md` and `skill_tree.py` named it as live; both are corrected, and so is the STEWRD-CAP-191 row of the oracle map.
- **The two kept version 12 files.** That round found two things about them and wrote both on DW-steward-164-7: the kept dispatcher could not load its sibling when it had a report to read, and Skill Forge's migration would have moved both files. Both files have since been dropped (below).

Does anything still need the package's command?

- **Environments:** `test_no_environment_carries_skill_forges_conda_package` finds the package in none of `pixi.toml`, `pixi.lock` and the pin policy.
- **Default steps:** `git grep` for the command with a verb over `src`, `scripts`, `.github`, `pixi.toml` and `.agents/hooks` finds three archived release catalogs, two tests, a recipe among warden's fixtures and the text the fresh-clone check looks for (`src/shared/packages/pyforge-steward/src/pyforge/steward/fresh_clone.py:272`). None of these starts it. `.agents/skills` was outside that search; *The round after the second review* lists what its files name.
- **Texts for a person:** the install playbook and the install matrix still name `npx bmad-module-skill-forge install`, and the adoption register names `bmad-module-skill-forge install/update`. Story 173.3's entry covers them and the fresh-clone check.
- **Commit `3e0b9a65`** says "Nothing in the repository runs the package's command or reads its files now". The first half was not true: at that commit `upgrade.py:2007` started it through `npx`. The message also does not say that doctor took Skill Forge's version from the pin it removed.

What that round wrote here about the laid files and when a session reaches them was wrong and short of the facts. *The round after the second review* has them.

### Gates of that round

Read from exit codes.

- **Exit 1 on `601ec13e`:** `pyforge-steward-live-test`, `3 failed, 2596 passed`: the prove-landed fixture lays `_bmad/method/scripts/` and its row recorded no digest. The fixture records it since `a5d87fe8`, where the task exits 0.
- **Exit 1, then 0, before `64c73819` was made final:** `test_station_tests_trigger_map.py`, `5 failed`: the new test hands the repository root to the duty and was not declared. With the declaration, `86 passed` together with the two test files of the spot checks.
- **Exit 2:** `docs-currency` alone, with 39 lines. In a clone the check prints the same lines at `38578800` and at `a5d87fe8`, so this round made no further page stale by it.
- **Exit 0 on `601ec13e`:** `skill-lock-check`, `bmad-estate-check`, `pyforge-steward-test`, `pyforge-doctor-test`, `scripts-lib-test`, `lint-types`.
- **Exit 0 on `a5d87fe8`:** `pyforge-steward-live-test`, `lint-types`, and the files of marshal, scribe and doctor whose tests read the module set.
- **Not run:** `detectors-ci`, `spec-surface`, the full `pr-preflight`, the doctor live suite beyond the changed file, `docs-currency` on this file's own commit, and `pixi lock --check`, which may ask the network; `pixi.toml` changed in one task's description.

## The round after the second review

The second review read `38578800..e45c2092`. It found the code fixes sound and failed the record on one major point, with six minor ones. While this round was running, the operator ruled on the two kept version 12 files: "Drop them" (2026-12-24). This round ran no apply, setup or migration, and no package runner.

### The two kept files are dropped

- `git ls-files _bmad/skf/shared` listed `scripts/skf-provenance-gap-dispatch.py` and `scripts/schemas/skill-brief.v1.json`, and `find` showed no other file in the folder of this worktree. `git rm` of the two removed the folder. `git show --stat 7fb1099b` names those two paths under `_bmad/skf/` and no third one.
- Their test, `tests/scripts/test_skf_provenance_gap_dispatch.py`, is deleted with them, and so is its line in `tests/scripts/scripts-lib-test.txt`. The two paths left mason's story 27 surface in `initiative-pyforge-mason/marshal-policy.toml`, where a comment says why.
- Left as they are: the release catalogs `bmad_core_releases/6.12.2.yaml` and `6.12.4.yaml`, which name the folder and are read by no steward code (`upgrade.py:24`); a comment at `scripts/cfe_rebuild_guard_check.py:174` that names the schema by file name, whose nine required keys are those of version 14's schema too; a fixture of scribe's estate test that names another file under the folder; `scripts/.spec-surface-baseline.json`, which the lead restamps; and memlogs, ledgers, plans and `archive/`, which are history. `git grep -l` for the two file names, the test's name and `_bmad/skf/shared` listed no file in `pixi.toml`, `.github/`, `docs/`, `docs-site/` or `.gitignore`.
- **The dispatcher's edit had no effect under Skill Forge 14.** With the docstrings left out, the dropped `_classify` and version 14's differ in a last `if action == "retro-mirror": continue` of the loop, which changes no result (compared with `ast`, the dropped file read from `e45c2092`).
- **What Skill Forge 14 checks of an amendment, and what it does not.** Each sentence here rests on the file or the run it names. The dropped `skill-brief.v1.json` was the estate's edit of upstream's schema; for an amendment it required `action` and limited it to seven values, held `date` to the pattern `^\d{4}-\d{2}-\d{2}$`, and held `path`, `reason` and `workflow` to strings. Upstream's 12.0.0 declared `category` alone for an amendment, and so does version 14 (`_bmad/skf/scripts/schemas/skill-brief.v1.json:115`). The third review gave six bad entries to each schema: the dropped copy rejected all six, and version 14's accepts all six. Version 14's `amend` command checks the entries it is given (`_check_amendments`, `_bmad/skf/scripts/skf-write-skill-brief.py:1081`): `path`, `action`, `reason` and `workflow` must each be a non-empty string, and `date` must match the same pattern, which is a shape and lets `2026-99-99` through. The fourth review gave `amend` six bad entries of its own, and the lead ran that probe again: five exit 1, and the one with an unknown `action` exits 0. `amend` does not check the entries a brief already holds. Version 14's `write` command enforces none of the estate's rules on an entry. It checks that `amendments` is a list of objects (`skf-write-skill-brief.py:488` to `:499`): the fifth review gave it one entry with numbers in all four string fields and `yesterday` as the date, and one empty entry, and it exited 0, and the validator then called that brief valid. With the flag `--held-amendments-only` it also drops some entries by their `action` and `path` (the sixth review's probe: an entry kept without the flag was dropped with it). So an entry that comes through `amend` is checked on each of the five fields except for which values `action` may take, and an entry that comes any other way is checked on none of the five. The estate's seven values would reject `demo-excluded` and `registry-confirmed`, which version 14's script handles as known values (`skf-write-skill-brief.py:583`, `:590`), so that limit cannot be carried over as it was. Version 14's scripts read version 14's schema. Until the drop one estate test read the dropped schema (`tests/scripts/test_skf_provenance_gap_dispatch.py` at `e45c2092`, lines 57 to 61), and it was dropped with the two files; the drop changed no check that Skill Forge 14 makes on a brief. DW-steward-164-7 stays open for the operator to say whether the estate wants a limit on `action`'s values, or checks on a brief that does not come through `amend`, under version 14; either needs an upstream change or a step of the estate's after setup. Mason's DW-12-1-3, closed by mason Story 27.1, cites the two dropped files as its proof; that row was not edited. Earlier statements are wrong and are left as written: a line of the row DW-steward-164-7 and the message of commit `dbafe973` say one rule is lost; a later line of the row and the message of commit `4f8f3dbc` say the rules on five fields hold nowhere. The row's last line gives the same account of the schema and the two commands.
- DW-steward-164-7 has a new `verified:` line that says this, written by `scripts/apply_verification_verdicts.py`.

### Skill Forge's migration: while the files were kept, and now

This record said that a session reaches the migration when a person asks for `bmad migrate skf`. That was wrong.

While `_bmad/skf/shared/` existed, an agent session had it on offer:

- The `bmad` skill runs setup, status, update, repair and doctor as one flow (`.agents/skills/bmad/references/setup.md:5`). Its fix part has a Migrations step that checks each installed migration's signs against the project, names each that applies and asks (`setup.md:73`; `references/migrate.md:5`, `:6`). `bmad setup skf` offers it as its last step (`.agents/skills/bmod-skf/migration-1.toml:31`), and `bmad migrate` lists it.
- It applied: the folder is one of the migration's four signs (`migration-1.toml:15`), and `knowledge.py` listed `skf 12 -> 13`.
- On a yes, the guide first runs `npx bmad-module-skill-forge@<version> migrate --dry-run` (`:44`), the version being the installed record's, 14.2.0. `pixi.toml` and `pixi.lock` do not name the package, so a machine with no other copy fetches it from npm, and npm does that without asking where no terminal is there (`libnpmexec/lib/index.js` of the locked npm, read). After the person approves the plan, the command with `--yes` (`:45`) moves every entry of `_bmad/skf/` but `scripts/` into a backup folder that git ignores, so both files would have moved.
- The session hook refuses that command (rule `adhoc-package-install`, `.agents/hooks/pre-shell.py:1099`) in Claude Code, Cursor and Antigravity. Codex, Copilot, Devin and Gemini CLI have no verified deny surface (`AGENTS.md:83-89`). The guide also gives the move by hand for when the command cannot run, and gives as cases of that a machine with no Node.js or no network (`:50`). This round read the rule and those steps and ran neither. The round before ran the hook on a Claude Code payload of the dry-run command, and it answered `deny`.

Now, on a checkout of this branch:

- `ls` finds no `_bmad/skf/config.yaml` (line 13), no `_bmad/_config/skf-manifest.yaml` (line 14) and no `_bmad/skf/shared` (line 15). A loop over `.agents/skills`, `.claude/skills` and `.devin/skills` found neither version 12 file of line 16 and no `skf-*` folder without a `bmod.toml`. So the flow has no sign of version 12 to report, and the migration's own file calls such a project migrated (`migration-1.toml:17`).
- `knowledge.py --root <worktree>/.agents/skills`, run under `unshare -rn`, still lists `skf 12 -> 13`. It lists what the installed records ship, whatever the tree holds. A person may still name that migration and say to run it anyway (`migrate.md:6`).
- **A checkout that holds an ignored file there keeps the folder.** Git removes the tracked files and keeps a folder that still holds an ignored one. On a scratch clone at `e45c2092`, one import of the dispatcher with bytecode writing on made `scripts/__pycache__/`; after a checkout of this branch the folder was still there and `git status` showed nothing. Such a checkout still meets the sign at line 15 until the folder is removed by hand. The primary checkout and the other worktrees were not looked at.

Steward's apply runs `setup.py`, not that flow; `grep -c -i migration` of `setup.py` prints 0.

### Laid lines that name a package's migration command

Found with `grep` for `tea-migrate-customizations` and for Skill Forge's `migrate` over the tracked files of `.agents/skills`, `_bmad/skf`, `_bmad/method` and `_bmad/scripts`. They are upstream's and were not edited. Lines that name `bmad migrate` are not listed.

- `.agents/skills/bmod-skf/migration-1.toml:9`, `:41`, `:44`, `:45`: the migration's summary and guide, reached as above.
- `skf-preflight.py:157`, laid under `.agents/skills/bmod-skf/scripts/` and `_bmad/skf/scripts/`: the error text for a `sidecar_path` that is empty or holds a placeholder. On this tree the preflight reports `ok` with no warning. Line 74 of that file and `skf-seed-sidecar.py:11` are documentation.
- Nine TEA skills, each at activation: the session stops and tells the person to run `npx --package=bmad-method-test-architecture-enterprise@4 tea-migrate-customizations` when a legacy customization exists under `_bmad/custom/`. The hook's rule above matches that command too.

| Skill file under `.agents/skills/` | The session tells the person to run it when |
| --- | --- |
| `bmad-tea/SKILL.md:22` | the agent starts and `bmad-tea.toml` or `bmad-tea.user.toml` has a `skill` value that begins `bmad-testarch-` or is `bmad-teach-me-testing` |
| `bmad-tea-automate/SKILL.md:32` | a `.toml` or `.user.toml` named `bmad-testarch-automate`, `bmad-testarch-atdd` or `bmad-tea-atdd` exists |
| `bmad-tea-evaluate/SKILL.md:37` | one named `bmad-testarch-evaluate` exists |
| `bmad-tea-framework/SKILL.md:27` | one named `bmad-testarch-framework`, `bmad-testarch-ci` or `bmad-tea-ci` exists, or `bmad-tea-framework.toml` or `.user.toml` has `ci_platform` directly under `[workflow]` |
| `bmad-tea-nfr/SKILL.md:26` | one named `bmad-testarch-nfr` exists |
| `bmad-tea-teach-me-testing/SKILL.md:27` | one named `bmad-teach-me-testing` exists |
| `bmad-tea-test-design/SKILL.md:25` | one named `bmad-testarch-test-design` exists |
| `bmad-tea-test-review/SKILL.md:26` | one named `bmad-testarch-test-review` exists |
| `bmad-tea-trace/SKILL.md:26` | one named `bmad-testarch-trace` exists |

  On the tracked tree none of these conditions holds: `git ls-files _bmad/custom` lists none of those files, and `bmad-tea.toml` holds an `[agent]` table of `persistent_facts` and no `skill` key. A personal `.user.toml` on a machine can meet one; `ls _bmad/custom` shows none here.

- `.agents/skills/bmod-tea/bmod.toml:23`: TEA's post-install message, which setup shows when the module is first set up or its version has changed (`setup.md:61`).
- `.agents/skills/bmod-tea/migration-1.toml:31` and `:51`, and `migration-3.toml:32`: two of TEA's migration files, reached by the same Migrations step or by `bmad migrate` when their signs hold. Whether their signs hold on this tree was not checked.

### Two sentences corrected

- The comment over `NATIVE_PATH_SPOT_CHECK_CATALOG` and `install-matrix.md` said that each check runs what the environment or the checkout holds. `installer-selection` names `bmad-tea-install`, which is looked up on PATH: `grep -c bmad-method-test-architecture-enterprise pixi.lock` prints 0, and `command -v` finds no such command in `pyforge-guild` or `pyforge-steward`. Both sentences say that now.
- `record_scripts_digests` said that setup leaves each folder as the installed skills declare it. Setup leaves `__pycache__`, `.pyc` and `.pyo` out on both sides of its comparison (`.agents/skills/bmad/scripts/setup.py:2652`, `:2690`). On a scratch clone with a `yaml.pyc` beside Skill Forge's laid scripts, `tree_matches` answered `True` and the digest differed from the row's. The docstring says that now. An apply on such a tree would record a digest that takes the file in, and `.gitignore:680` hides the file from git; no apply was run.

### What the scripts digest holds, and what it does not

For a row of the module set whose module has laid scripts, the digest covers the path and bytes of each file and link below `_bmad/<row name>/scripts/`, outside folders named `__pycache__`. `skill-lock-check` now also fails on a file the index tracks under such a folder there (`scripts/skill_lock_check.py:471`; `tests/scripts/test_skill_lock_check.py:1221`).

It does not hold these:

- File modes, empty folders, `_bmad/scripts/`, and a link in place of a parent of a laid folder, which the second review found.
- An untracked file under `__pycache__` on one machine. On a scratch clone such a file gave no finding, and the second review ran a planted bytecode file from there.
- An edit of a script together with its digest line. On a scratch clone, that edit of `tickets.py` and of `skf-preflight.py` passed `skill-lock-check` in both cases. It shows in the diff. For Skill Forge `test_skill_forge_row.py:94` fails on it (on the clone, exit 1), since it compares the laid folder with the locked record's `scripts/`. For `method` I found no test that compares the folder with the locked skills' copies (`git grep` of its path over the tests and `scripts/`).

### Closed stdin, and `prove-landed` with two failing checks

`prove-landed` still exits 0, when its hard gates pass, with two advisory spot checks failing on this tree. This is read from the code: the verdict is the hard gates' (`upgrade.py:2897`), and `test_advisory_fail_does_not_flip_cap5_verdict` and `test_advisory_fail_keeps_cli_exit_ok` hold that (`test_upgrade_native_path_spot_checks.py:207`, `:300`). Where `bmad-method` is on PATH, as in `pyforge-guild`, the two are `installer-selection`, since no `bmad-tea-install` is found, and `custom-source`, since the locked `bmad-method` has dropped `--custom-source` (`bmad-method/src/cli.js:31-33`) and exits 2. Those two results are the second build's run (the table above) and the second review's. This round ran neither the list of spot checks nor `prove-landed`. `pyforge-steward` holds no `bmad-method` (`command -v` finds none), so a run there would not start `npm-cli` or `custom-source` either; that was not run.

| What was asked | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A tracked file under `__pycache__` of laid scripts fails the check | `scripts/skill_lock_check.py:471` | `pytest tests/scripts/test_skill_lock_check.py -k tracked_file_under_pycache`, before the rule | exit 1, `3 failed`: the check answered `skill-lock-check: ok` |
| The same, after | the same | the whole file | exit 0, `185 passed` |
| The same on a scratch clone of the tree | the same | a file under `__pycache__` of Skill Forge's scripts, untracked, then `git add -f` | no finding, then one `[scripts] skf` line |
| A spot check started with an open stdin fails a test | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2151` | `test_upgrade_native_path_spot_checks.py:117` with the `stdin=subprocess.DEVNULL` line removed | exit 1, `assert ('fail', 3) == ('ok', 0)` |
| The same, with the line | the same | the two steward test files | exit 0, `18 passed` |
| The migration's signs do not hold | `.agents/skills/bmod-skf/migration-1.toml:13` to `:17` | `ls`, the loop over the skills folders, `knowledge.py` | no sign holds; `skf 12 -> 13` is still listed |

### Gates of the round after the second review

Read from exit codes. These ran at `dbafe973`, the last commit that changes code or the ledger row. The red ones come first.

- **Exit 2:** `docs-currency-check`, 38 findings. Each of its lines is also in the saved output of the round before, at `a5d87fe8`, which had one line more, for `station-cheat-sheet.md`. So this round made no page newly stale.
- **Exit 4, a wrong path and not a test result:** the brief names `tests/meta/test_skill_forge_row.py`; the file is under `tests/unit/`.
- **Exit 0:** `skill-lock-check`; `test_skill_lock_check.py`, `185 passed`; the two steward test files, `18 passed`; `test_station_tests_trigger_map.py`, `69 passed`; `deferred-work-check`; `lint-types`; `test_pyforge_ci_is_stdlib_only.py` with `test_detectors_task_match.py`, which read `scripts-lib-test.txt`, `70 passed, 2 skipped`; marshal's `test_policy_live_tree.py`, which reads mason's policy, `10 passed`.
- **No `pyforge-mason` run:** `git grep` for `marshal-policy`, `initiative_dir`, `planning_store` and the initiative's folder over mason's tests, the CFE skill's tests and `tests/packaging` found no test that reads mason's `marshal-policy.toml`.
- **Not run:** `detectors-ci`, `spec-surface`, the full `pr-preflight`, the station suites whole, `scripts-lib-test`, `pixi install`, `pixi lock --check` and `prove-landed`.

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

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `38578800`: FAIL. It found what was laid equal to the tag and the lock's change as claimed. Its major finding: doctor no longer knew which Skill Forge the tree holds, so its comparison with upstream was skipped and nothing tested it. Among its minor findings: the 159 scripts laid under `_bmad/skf/scripts/` were held by no check, and a default spot check of `prove-landed` downloaded and ran a package the lock no longer holds.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `e45c2092`: FAIL. It found the three code fixes to hold and the record wrong on when a session is offered Skill Forge's migration: BMAD's setup, update and repair each offer it, it applied because the kept folder of two version 12 files existed, and a yes would have fetched a package and moved both files.

Verdict: FAIL

Third independent review, 2026-12-24, by another session, read-only, on `f269b792`: FAIL, on one sentence. The operator had ruled during the round that the two version 12 files be dropped ("Drop them"), and the review found the drop exact and the new checks to fail when they should; the record said one validation rule was lost with the files, which was short.

Verdict: FAIL

Fourth independent review, 2026-12-24, by another session, read-only, on `4f8f3dbc`: FAIL. The lead's correction said the estate's rules on five fields of an amendment hold nowhere under Skill Forge 14; the review showed that version 14's `amend` command checks four of them and the date.

Verdict: FAIL

Fifth independent review, 2026-12-24, by another session, read-only, on the commit that followed, since replaced by `1871d810`: FAIL, on wording. It found the substance to hold and two sentences false, with five minor points, among them that the `write` command makes no such check.

Verdict: FAIL

Sixth independent review, 2026-12-24, by another session, read-only, on `1871d810`: PASS, with four minor phrases and one nit, corrected in `2b910d93`. It found each of the fifth review's seven findings answered.

The last three rounds were corrections of one passage of this file by the lead; no code changed in them.

Verdict: PASS

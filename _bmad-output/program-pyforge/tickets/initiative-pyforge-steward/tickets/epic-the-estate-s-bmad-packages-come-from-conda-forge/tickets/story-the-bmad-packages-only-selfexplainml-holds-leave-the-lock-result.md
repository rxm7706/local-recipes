---
title: "the bmad packages only SelfExplainML holds leave the lock"
ticket: 2
status: in-review
deferred:
  - summary: "Warden's optional scanner `tea-test-review` runs a command that no environment holds, so WARDEN-CAP-23 and the Warden half of STEWRD-CAP-33 are not met; the operator ruled \"Run it through the skill\" on 2026-12-24, and the gap stays open until warden Story 40.1 lands."
    evidence: >-
      2026-12-24. Found by the review of steward Story 173.2, which took TEA's conda package, the one that carries the
      command, out of the lock (`pixi.lock` names no record of it). Read while answering that review: the scanner looks
      the command up on `PATH`
      (`src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:225`), and when it is absent the plugin
      adds no note (`src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:376`). Measured on a folder
      with a `[modules.tea]` table: `cmp` finds the two reports of `warden scan --format json --warn-only`, one with
      `WARDEN_OPTIONAL_SCANNERS=tea-test-review` and one without it, equal, exit 0 both times, so the report does not say
      that the scanner did not run; `warden scan --self-check` says that the binary is not on `PATH`. The scanner is off
      by default. The review lens of the same name follows the skill since that Story
      (`_bmad/custom/bmad-review.toml:57`), so the Marshal half of STEWRD-CAP-33 does not rest on the command. Severity
      high: enabled for a target with that table, the report carries no result and no word of the absence. On 2026-12-24
      the operator ruled: "Run it through the skill". Warden Epic 40, Story 40.1, carries it
      (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/`).
      The row stays open until Story 40.1 lands; that Story's `verify` line asks for this row to be resolved by a line
      that cites path:line.
    location: src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:225
    severity: high
  - summary: "No environment of the workspace holds the `mybmad` launcher since the environment `bmad-ui` left, while STEWRD-CAP-125 and STEWRD-CAP-126 speak of mybmad, and its database schema, a comment in the chart's values and its host tile remain."
    evidence: >-
      2026-12-24. Found by the second review of steward Story 173.2, which removed the feature and environment
      `bmad-ui`, where the package `mybmad-dashboard` was installed; `grep -c mybmad` prints 0 for `pixi.lock`,
      `pixi.toml` and `environment.yaml`. The recipe stays and declares the launcher (`recipes/mybmad-dashboard/recipe.yaml:52`).
      The two capability lines are
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:254`
      (STEWRD-CAP-125, mybmad on the estate PostgreSQL and Keycloak/OIDC) and
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:255`
      (STEWRD-CAP-126, the host shows mybmad). What remains: the schema and its grants
      (`src/platform/db/changelog/changes/pyforge-mybmad-1-schema.sql:4`,
      `src/platform/db/changelog/changes/pyforge-mybmad-2-app-role-grants.sql:6`, included at
      `src/platform/db/changelog/db.changelog-master.yaml:102` and
      `src/platform/db/changelog/db.changelog-master.yaml:105`); a comment in the chart's values
      (`src/platform/deploy/charts/platform/values.yaml:456`), which with line 457 is what
      `git grep -i mybmad -- src/platform/deploy` lists; and the host tile (`src/shared/packages/django-pyforge/src/django_pyforge/sidecars.py:34`,
      `src/shared/packages/django-pyforge/src/django_pyforge/context_processors.py:31`,
      `src/shared/packages/django-pyforge/src/django_pyforge/templates/django_pyforge/switcher.html:8`), a link to
      `MYBMAD_PUBLIC_URL`, by default `http://127.0.0.1:3000`
      (`src/shared/packages/django-pyforge/src/django_pyforge/sidecars.py:15`). Closes when an environment holds the
      launcher again, or when STEWRD-CAP-125 and STEWRD-CAP-126 are reworded or retired and what remains follows.
    location: src/shared/packages/django-pyforge/src/django_pyforge/sidecars.py:34
    severity: low
---

## Outcome

`pixi.lock` takes its bmad packages from conda-forge (STEWRD-CAP-214, STEWRD-REQ-82; `test_bmad_packages_come_from_conda_forge.py` passes). The ten bmad packages it took from SelfExplainML left the dependency tables of `pixi.toml`, and the lock lost their ten records. `git diff 1b9561ba^..HEAD` lists no change under `.agents/skills/`, to `skills-lock.json` or to the module set, so TEA's skills and its record are as they were. In the roster `recipes/bmad-suite/suite-members.yaml` the same command changes `notes` lines, and no member's status. Skill Forge stays at 12.0.0. Two independent reviews sent the Story back; what each found and what changed is under the two `###` headings below.

- **Environments.** `bmad-suite-full` left with its feature, as the Story says. `bmad-ui` left too, which the Story does not say: it held the two dashboards and the PostgreSQL pin one of them needed, and its two tasks ran commands of those packages.
- **The review lens.** `tea-test-review` in `_bmad/custom/bmad-review.toml` keeps its code, its refusal without `[modules.tea]` and its way of resolving `min_score`. It now has the reviewing session follow the skill `bmad-tea-test-review` in its headless form. `pixi.toml` declares no task of that name (`grep -n -E '^tea-test-review *=' pixi.toml` prints nothing).
- **Provisioning.** `steward provision --module` has one route, the module set's row. The backends that ran the departed packages' installers or setup scripts are deleted, with the code that wrote the 6.x roster and the code that read it back for `--list-modules`. This is the retirement that DW-steward-165-3-2 waited for. The roster's tables stay in `_bmad/custom/config.toml`: `[modules.utility-skills]` (line 30), `[modules.tea]` (line 35) and `[modules.labs]` (line 54), the first two with an `installer =` value that names a command the lock no longer carries. `[modules.tea]` has to stay, since the `tea-test-review` lens refuses without it and warden's scanner reads it. The message of commit `5baf2112` says that the roster is deleted; what is said here replaces it. One installer is still named outside provisioning, by the upgrade duty (see "Left for others").
- **Registers.** The realization register, the pin policy, the SBOM gap list, the machine readiness list and the adoption register's two dashboard `Wired` cells follow. The studio's readiness row read pipeline-truth's `installed` and `wired` stages of the conda package; it now reads the studio's `wired` line.
- **Two other stations.** Warden's optional scanner `tea-test-review` runs a command that no environment of this workspace installs, so WARDEN-CAP-23 and the Warden half of STEWRD-CAP-33 are not met. On 2026-12-24 the operator ruled: "Run it through the skill". Warden Epic 40, Story 40.1, carries it; DW-steward-173-2-1 records the gap, names that Story and stays open until the Story lands. This Story changed no code in the scanner (the syntax-tree comparisons below). Marshal's seed manifest listed TEA and manticore as dependencies that must be installed, and both rows left. A steward Story changes marshal's and warden's packages here because a capability on the estate's environments is routed whole to Steward.
- **Deferrals closed as moot.** DW-steward-164-6-5, DW-steward-165-3-2, DW-FU-15-3-2 and DW-steward-100-15-2. DW-FU-46-6 stays open: manticore still follows a floating branch. This Story opened DW-steward-173-2-1 and DW-steward-173-2-2.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test that reads `pixi.lock` fails while a bmad record comes from another channel | `src/shared/packages/pyforge-steward/tests/meta/test_bmad_packages_come_from_conda_forge.py:120` | the test file on the lock as it stood, before any other change | exit 1, `5 failed, 1 passed`: "10 bmad records come from another channel than conda-forge", the ten listed |
| The same test passes after | `pixi.toml:1000` the Guild's table and its comment; `pixi.lock` | the test file after the change | exit 0, `6 passed` |
| What the lock lost | `pixi.lock` | `pixi lock` with pixi 0.85.0 (`.pixi/envs/pyforge-guild/bin/pixi`), then a comparison of the two locks record by record | exit 0. 36 environments became 34 (`bmad-suite-full`, `bmad-ui`). The ten package records are gone and none is new. Six records kept their file and changed the `source=` label of a `purls` line: `lxml` on three platforms, `markupsafe` on two, `pynacl` on one |
| `pixi lock --check` exits 0 with the pinned pixi | `pixi.lock` | `.pixi/envs/pyforge-guild/bin/pixi lock --check` | exit 0 |
| `bmad-estate-check` exits 0 on the regenerated page | `docs/reference/bmad-estate-llms-full.md` | `pixi run --frozen -e pyforge-guild scribe catalog bmad-estate --write`, then `bmad-estate-check` | exit 0: "the catalog matches its sources" |
| `steward provision --list-modules` exits 0 | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1016` | `pixi run --frozen -e pyforge-guild pyforge steward provision --list-modules` | exit 0, nine modules, each `installed` |
| The lens file names no command the lock no longer carries | `_bmad/custom/bmad-review.toml:57` | `test_bmad_packages_come_from_conda_forge.py:173` and `:182`; before the change both fail | pass. The resolver that `bmad-review` runs returns the lens, and `bmad-override-check` exits 0 |
| No pixi task runs a departed command, and no table names a bmad package the lock lacks | `pixi.toml` | `test_bmad_packages_come_from_conda_forge.py:143` and `:155`; before the change both fail, naming three tasks and thirteen pins | pass |
| `--module tea` keeps its route | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:323` | `pyforge steward provision --module tea`, and `--module manticore`, on this tree | exit 0, "row 'tea' is already provisioned (10 skill(s) ...); nothing was run"; exit 1, "has no row named 'manticore'", as before the change |
| No `--module` or `--plugin` name reaches a retired installer | `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py:66` and `:80` | the two tests on the code before the change, then after | `6 failed`: each installer was called, for example `bmad-tea-install`, and the labs skill was copied; then pass |
| The other new or restated tests fail on the old tree | `test_provision_list_modules.py`, `test_provision_plugin.py`, `test_suite_wired_class_predicates.py`, `test_story_52_1_consume_sidecar.py`, `test_provision_install_class_playbook.py`, `test_catalog.py`, `tests/packaging/test_bmad_suite_full_feature.py` | the new test files over an archive of `9b45eee1` | the restated test of each file fails there; four further tests failed in that run, and their cause was not checked again |
| The manticore readiness row | `docs/governance/machine-readiness.yaml:342` | `tests/meta/test_machine_readiness_data.py`; `pyforge steward suite pipeline-truth` on this machine | `35 passed`; the line the row looks for, `studio-module \| wired`, is printed |
| Steward's two suites | `src/shared/packages/pyforge-steward/tests/` | `pyforge-steward-test`; `pyforge-steward-live-test`, on the first build | exit 0: 3022 passed, 3 skipped, and 33 passed. Exit 0: 2623 passed, 4 skipped, and 75 passed. The runs after the review are in the next table |
| The scripts' tests | `pixi.toml` | `scripts-lib-test`; then all of `tests/scripts` and `tests/packaging` in `pyforge-guild` | exit 0: 1754 passed, 3 skipped. The second run found one test red, a task that still named a deleted test file; the task is corrected and that file passes, 26 passed |
| The other named checks | `pixi.toml` | `lint-types`, `skill-lock-check`, `pin-policy-check`, `realization-register-check`, `sbom-gaps-check`, `llms-full-check`, `steward-share-tree-test` | exit 0 each |
| The detectors | `scripts/detectors.py` | `detectors-ci` on the committed tree | exit 1, with findings from `spec-surface` and `docs-currency` |

### What the first review found, and what changed

The review read `9b45eee1..b5d4c824` and failed the Story on its first two findings.

| Finding | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Major: warden's scanner still runs `tea-test-review` and nothing records it | `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:225` looks the command up, and this Story changed no code there; the row DW-steward-173-2-1, severity high | `scripts/deferred_work_intake.py --fix --project steward`; `deferred-work-check` | exit 0, "ingested 1 spec-frontmatter deferral(s) — DW-steward-173-2"; the heading was then given the id the lane may mint, and a second run finds the row in the ledger. Exit 0 |
| What warden says when the scanner is enabled | `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:376` | `warden scan <folder> --format json --warn-only` with `WARDEN_OPTIONAL_SCANNERS=tea-test-review` and without, on a folder that has a `[modules.tea]` table; `warden scan <folder> --self-check` | exit 0 twice, and `cmp` finds the two reports equal: the report does not say that the scanner did not run. The self-check says "the binary is not on PATH" |
| Warden's texts that said the command is there | the docstrings at `tea_advisory.py:3`, `scanner_plugins.py:4` and `engines.py:979`; `src/shared/packages/pyforge-warden/README.md:106`; two rows of warden's `contract.md`, 10.1 and "What warden does not mint" | `test_contract_surface.py`, `test_public_contract.py`, `test_tea_advisory.py`, `test_cli_doctor.py` | exit 0, 156 passed. Without their docstrings and comments, the three modules parse to the same tree as before |
| DW-steward-164-6-5 closed as if nobody called the command | its resolution in the ledger names warden's lookup and the new row, and says that an earlier close named no remaining caller, as the close of DW-steward-164-6-4 does | `deferred-work-check` | exit 0 |
| Major: marshal's seed manifest requires TEA and manticore | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml:29` says why the two rows left; `:80` the count, now 8 | `marshal seed check --repo-root .` before and after | exit 0 both times. Before, `DRIFT (9)` with "bmad-method-test-architecture-enterprise: referenced dependency is not installed (manifest pin '>=1.23.2')" and the same for `bmad-manticore` at '>=3.1.0.dev0'. After, `DRIFT (7)`; those two lines are the whole difference |
| Marshal's tests of the manifest, changed first | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_templates_manifest.py:160` and `:388` | the test file on the old manifest, then on the new one | exit 1, `5 failed, 22 passed`; then exit 0, `27 passed` |
| Minor: false sentences | `pixi.toml:1004`; `docs/reference/library-llms-full.md:728`; `adoption-register.md:67`; `recipes/bmad-suite/suite-members.yaml:88` and `:95`; the docstring of `provision.py`; the Outcome above | `llms-full-check`; `bmad-estate-check` on the regenerated page; `pixi lock --check` with the pinned pixi; `test_adoption_register.py`, `test_suite_pipeline_truth.py` and `test_bmad_packages_come_from_conda_forge.py` | exit 0 each; 59 passed |
| Minor: the dashboards' probe read the removed feature `bmad-ui` alone | `src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py:515` reads `[tasks]` and a feature's task table, whatever the feature is called; `:731` names the missing task | `test_suite_fetchers_fail_open.py:221` and `:236`, `test_suite_wired_class_predicates.py:114` and `:123`, before the change and after | exit 1, `4 failed, 1 passed`: "assert 'missing' == 'runnable'"; then exit 0, 59 passed in the two files |
| Minor: the studio's readiness row uses the network | no change: it did before this Story | the row's probe of `9b45eee1`, run from an archive of that commit with a runner that records the command | the old register probe ran `pyforge steward suite pipeline-truth --json` (`src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py:262`; this Story's diff of that file is empty), and the row now runs the same command without `--json`. The review's sentence that the old probe did not fetch is wrong |
| Found here: a tutorial shows the studio's old readiness line | `docs/tutorials/onboard-a-machine.md:157` says what the row reads since this Story; this Story's diff of the page is that one line | read | the row is advisory, so a machine without a studio gets a `WARN` |
| The suites of the three stations | `src/shared/packages/` | `pyforge-marshal-test`; `pyforge-warden-test`; `pyforge-steward-test`; `pyforge-steward-live-test` | exit 0: 14057 passed, 17 skipped, and 27 passed, 4 skipped. Exit 0: 2370 passed, and 264 passed. Exit 0: 3023 passed, 3 skipped, and 33 passed. The live suite exited 2 at first: its 2623 tests passed, then `test_sigint_keeps_scratch_root` (`test_preflight_scratch.py:282`), which interrupts its own process from a timer of 0.3 seconds, ended the session with its interrupt, on a machine at a load of 60. This Story's diff names neither that test nor a preflight source file. Run again, exit 0: 2623 passed, 4 skipped, and 75 passed. The suites ran on commit `95ced616`; what ran on later commits is under the second review below |
| Marshal's and warden's live-tree suites | `src/shared/packages/` | `pyforge-marshal-live-test`; `pyforge-warden-live-test` | exit 0 each: 719 passed; 151 passed |
| The other named checks | | `test_station_tests_trigger_map.py`; `lint-types`; `bmad-estate-check`; `scripts-lib-test` | exit 0 each: 69 passed; no finding; the page matches its sources; 1754 passed, 3 skipped |
| The detectors | `scripts/detectors.py` | `detectors-ci` | exit 1, with findings from `spec-surface` and `docs-currency`. `spec-surface` asks for a `Surface reconcile` line on mason's memlog (`airgap_contract.py`, the first build) and on warden's (`README.md`, `engines.py`, `scanner_plugins.py` and `tea_advisory.py`) |

Left for others: the upgrade duty's native-path check still names `bmad-tea-install --help` (`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2369`, run at `:2562`), and Story 173.3's entry takes that check with the install matrix and the install playbook (`tickets/tickets.toml:31`).

Rows 12 (`bmad-dashboard`) and 13 (`mybmad-dashboard`) of the adoption register (`adoption-register.md:77` and `:78`), which still name commands no environment of this workspace installs, are left to Story 173.3, which covers STEWRD-REQ-84 (each register row) although its description names the register's six rows, the six active members.

The WDS expansion's row of the seed manifest keeps its finding in `marshal seed check`: marshal Story 139.17 kept that row, and the finding was reported before this Story. The row's rationale changed in the second round (below).

Not run: the lens itself, which needs a reviewing session; a render of the `bmad-tea-test-review` skill in its headless form; the suites of atlas, whose environment is not installed in this worktree; the full `pr-preflight`.

### What the second review found, and what changed

The second review read `b5d4c824..e03b6e10` and failed the Story, with one major and four minor findings, on sentences that said more than the tree bears out. `git diff --name-only e03b6e10..HEAD` lists the deferred-work ledger, this file, marshal's seed manifest, one steward test file and warden's README.

| Finding | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Major: the resolved row DW-steward-165-3-2 said that steward's installer calls had left | `deferred-work-ledger.md:10426` names the call that stays | `git grep -n -E -e _SUPPORTED_MODULES -e CondaInstallBackend -e 'bmad-[a-z-]+-install' -e merge-config -e provisioned_by -- src/shared/packages/pyforge-steward/src` | four lines: `suite.py:248`, a pixi task name; `suite.py:549`, a comment; `upgrade.py:2369` and `:2370`, the call and its citation. None is in `provision.py` |
| Minor: a test docstring said that any task table counts | `src/shared/packages/pyforge-steward/tests/unit/test_suite_fetchers_fail_open.py:221`; the test is now `test_pixi_task_declared_reads_the_root_and_feature_task_tables` | `_pixi_task_declared` run on one `pixi.toml` for each of four table forms | `[tasks]` True, `[feature.a.tasks]` True, `[target.linux-64.tasks]` False, `[feature.a.target.linux-64.tasks]` False. The message of commit `f9c1240f` says that a task counts wherever it is declared; the message stays as written, and the two False results correct it |
| Minor: warden's README said that enabling the scanner had no effect here | `src/shared/packages/pyforge-warden/README.md:109` | `warden scan <folder> --format json`, with `WARDEN_OPTIONAL_SCANNERS=tea-test-review` and without it, on three folders, the command not on `PATH` | With a `[modules.tea]` table, with and without `--warn-only`: exit 0 both ways, and `cmp` finds the reports equal. With no config file, with and without `--warn-only`: exit 0 without the scanner, exit 2 with it, and the report read with `--warn-only` names `config-validation`. With a config file whose one table is `[modules.labs]`: exit 0 without, exit 2 with |
| Minor: the WDS row of marshal's seed manifest said that its triage is open | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml:151` | `marshal seed check --repo-root .` before and after the edit; `pytest src/shared/packages/pyforge-marshal/tests -q -k seed_templates_manifest` | exit 0 each time and `diff` of the two outputs prints nothing, the row still reported as not installed; exit 0, 27 passed with the new wording |
| The operator ruled after the build: "Run it through the skill" | `deferred-work-ledger.md:11609`, and the Outcome above | `git show d0845972:docs/dreams/pyforge-warden.md` and the Epic 40 files at that commit; the row rewritten with intake's own formatter, then `scripts/deferred_work_intake.py --fix --project steward` twice | the ruling and Story 40.1 are at that commit of the integration branch, and this branch has no folder for the Epic. The second intake run reports all 498 deferrals as already tracked |
| A gap with no record: the `mybmad` launcher | row DW-steward-173-2-2, `deferred-work-ledger.md:11620` | the first intake run; `grep -c mybmad pixi.lock pixi.toml environment.yaml`; `git grep -n -i mybmad -- src/platform/deploy` | "ingested 1 spec-frontmatter deferral(s) — DW-steward-173-2-2"; 0 for each file; `values.yaml:456` and `:457`, which are a comment, so the row says comment and not chart value |
| This file, read again against the tree | the Outcome and the two tables above | cited lines printed with `sed -n`; the two locks compared record by record; `steward provision --list-modules`, `--module tea` and `--module manticore`; `warden scan <folder> --self-check`; the syntax trees of `tea_advisory.py`, `scanner_plugins.py` and `engines.py`, docstrings removed, against `b5d4c824` and `1b9561ba^` | one citation had moved with this round's docstring (`:235` to `:236`) and is corrected; ten records gone, none new, six with another `purls` label; nine modules `installed`; exit 0 and exit 1; "the binary is not on PATH"; the same trees |

Left as they are. The docstrings of `tea_advisory.py` and `scanner_plugins.py` describe the absent command without the condition on `[modules.tea]`, and `tea_advisory.py:13` calls the ruling an open question for the operator; this round did not edit warden's three modules, which the lead gave to warden Story 40.1. Marshal's companion document, `initiative-pyforge-marshal/pyforge-marshal/extraction-manifest.md:51`, says that the WDS triage is open; this round did not edit it.

Gates run in the second round, each read from its exit code, the red ones first:

| Gate | Exit | Observed |
| --- | --- | --- |
| `detectors-ci`, at commit `06e3f73f` | 1 | findings from `spec-surface` (mason's `airgap_contract.py`; warden's `README.md`, `engines.py`, `scanner_plugins.py` and `tea_advisory.py`) and from `docs-currency`; `platform-policy-suite` measured nothing, its environment not being installed |
| `python -m pyforge.doctor.sources docs-currency`, at commit `06e3f73f` | 2 | 26 authored pages and `docs/reference/roadmap.md` |
| `deferred-work-check` | 0 | |
| `lint-types` | 0 | |
| `test_suite_wired_class_predicates.py` and `test_suite_fetchers_fail_open.py` | 0 | 59 passed |
| `test_bmad_packages_come_from_conda_forge.py` and `test_provision_module.py` | 0 | 89 passed |
| marshal `-k seed_templates_manifest`, again after the header commit `0e7c9681` | 0 | 27 passed, 14817 deselected |
| `pyforge-warden-test` | 0 | 2370 passed, and 264 passed |
| `test_station_tests_trigger_map.py` | 0 | 69 passed |
| `marshal seed check --repo-root .`, again after `0e7c9681` | 0 | `result: OK` |

`docs-currency` pages that this Story made stale, by a source it changed: `docs/tutorials/getting-started.md`, `onboard-a-machine.md` and `local-platform-development.md`; `docs/how-to/adopt-the-operating-model-with-marshal-seed.md`, `ai-engine-operations.md`, `bootstrap-a-machine-with-steward.md`, `build-a-story-on-the-bmad-v7-execution-branch.md`, `deploy-the-docs-site-to-github-enterprise-pages.md`, `host-nebari.md`, `move-vendor-extracts-through-the-corridor.md`, `read-steward-registers.md`, `refresh-the-estate.md`, `run-a-deferral-burn-down.md`, `run-and-read-pr-preflight.md`, `run-herald-live-backend-locally.md`, `station-cli-operations.md`, `troubleshooting-recipe-builds.md`, `upgrade-bmad-core.md` and `use-steward-duties-that-need-operator-consent.md`; `docs/reference/agent-instruction-notes.md`, `bmad-v7-agent-card.md` and `marshal-seed-managed-regions.md`; `docs/explanation/enterprise-deployment.md`. `docs/how-to/scan-for-compliance-with-warden.md` and `docs/how-to/presentation-deck.md` were stale before the Story, which also changed a source of each.

Not tested in the second round: a `warden scan` of a folder with source files or findings, or with a `tea-test-review` command on `PATH`; `marshal seed check` on another repository. Not run again in the second round: the whole suites of steward and marshal and the live suites, `pixi lock --check`, `scripts-lib-test`, `llms-full-check`, the red runs against the old trees, and the full `pr-preflight`.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `b5d4c824`: FAIL, on two major findings. Warden's optional scanner still ran the command that left the lock, with two capabilities resting on it and nothing recording that; and marshal's seed manifest still listed TEA and manticore as referenced dependencies. It found the lock change sound record by record (ten records removed, none added, six with only a `source=` label changed; 36 environments to 34), no caller left of what was deleted from `provision.py`, and the lens in step with the skill.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `e03b6e10`: FAIL, on false statements only. It found both of the first review's major findings answered and no behaviour changed but for the dashboards' probe, and it agreed with the second builder that the readiness probe for `manticore-studio` ran the same command before the Story. The false statements: a row of the ledger said steward's calls of the conda installers were gone while `upgrade.py` still names one; a test docstring, a line of warden's README and a row of marshal's manifest each said more than the tree bears out.

Verdict: FAIL

Third independent review, 2026-12-24, by another session, read-only, on `be043368`: PASS, with two minor findings, both on the row DW-steward-173-2-2. The row ties the `mybmad` launcher to the environment `bmad-ui` alone, and the environment `bmad-suite-full` held it too before this Story removed both; and the row's list of what remains leaves out `src/platform/db/sqlmigrate-map.yaml:32` and the `mybmad-dashboard` row at `suite.py:251-256`. The review found no behaviour changed in the commits it read, the second review's findings answered, both new rows equal to what the intake script writes, and the test counts this file gives reproduced (59, 89, 69 and 27 passed).

Neither finding of the third review is fixed by this Story's commits.

Verdict: PASS


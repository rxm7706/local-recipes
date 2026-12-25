---
title: "the adoption register and the install texts say what the tree does"
ticket: 3
status: done
---

The entry covers `STEWRD-REQ-84` and `STEWRD-CAP-30`.

## Verification & AC Proof

In the commands, `$Q` is `~/.cache/pyforge-w46/when-quiet-ends.sh`, `$PY` is `.pixi/envs/pyforge-steward/bin/python`,
`$P` is `src/shared/packages/pyforge-steward`, `$T` is `$P/tests` and `$S` is `~/.cache/pyforge-w46/steward-173-3`. Each
test ran as `$Q $PY -m pytest <file> -q` with `TMPDIR=$S/tmp` and `PYTHONPATH=$P/src:scripts`. The line numbers are
those of `6dc74149`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| V1, a test fails on a register row whose version differs from the tree's and passes after | `$T/meta/test_adoption_register.py:517` (the test), `:479` (what the tree holds), `:496` (the comparison), `:555` (a planted tree) | `$T/meta/test_adoption_register.py` | Red on the register of `4bf7728a`: `1 failed, 13 passed`, exit 1, six rows named. Green: `14 passed`, exit 0 |
| V1, the historical mark (`DW-steward-164-6-8`) | `$T/meta/test_adoption_register.py:584`, `:609` | the same file, on a register whose utility cell reads `was wired` | Red: `1 failed, 13 passed`, exit 1. Green: `14 passed`, exit 0 |
| V2, the fresh-clone check | `$P/src/pyforge/steward/fresh_clone.py:38`, `:41`, `:43`, `:148`, `:180`; `$T/unit/test_fresh_clone_class_path.py:92`, `:114`, `:134` | `$T/unit/test_fresh_clone_class_path.py` | Red on the `fresh_clone.py` of `9fac4bff`: `10 failed, 20 passed`, exit 1. Green: `30 passed`, exit 0 |
| V2, the native-path checks cite the matrix | `$P/src/pyforge/steward/upgrade.py:2046`, `:104`; `$T/unit/test_upgrade_native_path_spot_checks.py:250` | `$T/unit/test_upgrade_native_path_spot_checks.py` | Red on the matrix of `9fac4bff`: `1 failed, 9 passed`, exit 1. Green: `10 passed`, exit 0 |
| V2, each native-path command starts on this tree | `$T/unit/test_native_path_spot_checks_live_tree.py:27` | `$T/unit/test_native_path_spot_checks_live_tree.py` | Red on the catalog of `9fac4bff`: `2 failed, 4 passed`, exit 1 (`installer-selection`, `custom-source`). Green: `6 passed`, exit 0 |
| V2, each steward command of the register, the playbook and the matrix is one steward's parser takes | `$T/unit/test_provision_install_class_playbook.py:155` | `$T/unit/test_provision_install_class_playbook.py` | Red on the three pages of `4bf7728a` and the `cli.py` of `9fac4bff`: `4 failed, 3 passed`, exit 1. Green: `7 passed`, exit 0 |
| V3, `bmad-estate-check` exits 0 and the table of sources that disagree names none of the six | `docs/reference/bmad-estate-llms-full.md:310` | `$Q pixi run --frozen -e pyforge-guild bmad-estate-check` | Red after the register moved: exit 1, section `suite` drifted. After `scribe catalog bmad-estate --write`: exit 0; line 310 reads "None: every active member's register version, `pixi.toml` floor, local recipe and lock ref agree." |
| V4, the `--module` help names only rows the module set holds | `$P/src/pyforge/steward/cli.py:245`; `$T/unit/test_provision_install_class_playbook.py:127` | `$T/unit/test_provision_install_class_playbook.py` | Red on the `cli.py` of `9fac4bff`: `1 failed, 6 passed`, exit 1. Green: `7 passed`, exit 0 |
| The new live-tree module and the module set are declared as reads from the root | `$T/meta/test_station_tests_trigger_map.py:2431`, `:1767` | `$T/meta/test_station_tests_trigger_map.py` with `-n 4` | Red before the declaration: `3 failed, 66 passed`, exit 1. Green: `69 passed`, exit 0 |
| Story 164.20, fault 1: the message says which of the two it is | `$T/meta/test_guild_covers_name_enforcing_work.py:164`, `:417` | `$T/meta/test_guild_covers_name_enforcing_work.py` | Red with the cases added and the reader as it stood: `5 failed, 26 passed`, exit 1 (three of the five). Green: `31 passed`, exit 0 |
| Story 164.20, fault 2: `spike` and `bug` | `$T/meta/test_guild_covers_name_enforcing_work.py:40`, `:384` | the same file with the pattern cut to `(?:story)` | Red: `2 failed, 29 passed`, exit 1. Green: `31 passed`, exit 0 |
| Story 164.20, fault 3: frontmatter that is not closed | `$T/meta/test_guild_covers_name_enforcing_work.py:42`, `:66`, `:157`, `:442` | the command of fault 1 | Red: the other two of the `5 failed`. Green: `31 passed`, exit 0 |

### Red runs

`test_adoption_register.py`, the rows the version test names:

```
bmad-method: the cell reads '6.12.0', the tree '7.3.0' (pixi.lock 7.3.0; docs/governance/bmad-module-set.toml 7.3.0; skills-lock.json 7.3.0)
bmad-loop: the cell reads '0.11.1', the tree '0.13.2' (pixi.lock 0.13.2; docs/governance/bmad-module-set.toml 0.13.2; skills-lock.json 0.13.2)
bmad-module-skill-forge: the cell reads '2.1.0', the tree '14.2.0' (docs/governance/bmad-module-set.toml 14.2.0; skills-lock.json 14.2.0)
bmad-eval-quality: the cell reads '0.2.0.dev0 @3172162f', the tree '10.3.0' (pixi.lock 10.3.0)
bmad-method-test-architecture-enterprise: the cell reads '1.24.0', the tree '4.10.3' (docs/governance/bmad-module-set.toml 4.10.3; skills-lock.json 4.10.3)
bmad-manticore: the cell reads '3.1.0.dev0 @c9bcf759', the tree 'no version' (in none of the three sources)
```

The same file with the utility cell written `was wired`:

```
('bmad-utility-skills', 'was wired', 'wired', 'install record: utility installed')
```

`test_provision_install_class_playbook.py`, on the three pages of `4bf7728a` and the `cli.py` of `9fac4bff`:

```
AssertionError: the help names ['bmad-method', 'loop', 'skill-forge', 'template'], which no row holds
AssertionError: adoption-register.md names command(s) this tree does not take: ['steward provision --runner bmad-loop --env …: --runner is retired', "steward provision --module cis: the module set holds no row 'cis'", "steward provision --module bmb: the module set holds no row 'bmb'", "steward provision --module utility-skills: the module set holds no row 'utility-skills'"]
AssertionError: install-class-playbook.md names command(s) this tree does not take: ['steward provision --runner bmad-loop --env …: --runner is retired', "steward provision --module manticore: the module set holds no row 'manticore'", 'steward provision --runner bmad-loop: --runner is retired']
```

The help test took the words `loop` and `template` for piece names in that run. It was narrowed to names with a hyphen
and run again on the `cli.py` of `9fac4bff`:

```
AssertionError: the help names ['bmad-method', 'module-template', 'skill-forge'], which no row holds
1 failed, 6 passed
```

`test_guild_covers_name_enforcing_work.py`, for a quoted, a dotted and a slug `ticket:`, then for the two records whose
frontmatter is not closed:

```
AssertionError: ["epic-the-coverage-gate-rule-is-enforced entry 1 (GATCOV-CAP-1): the cited plan's entry carries no v6_key and no listed epic number to tie it to doctor Story 89.1"]
AssertionError: []
```

### The commands the pages name

`unshare -rn $S/commands.sh`, with the Guild environment's folder first on `PATH`, the system's after it, and no
network. `git status --short` printed the same before and after it.

| Command | Exit | First line |
|---|---|---|
| `bmad-method --version` | 0 | `7.3.0` |
| `bmad-method install --help` | 0 | `bmad-method [install\|update\|status] [flags]` |
| `bmad-method install --custom-source <url> --help` | 2 | `--custom-source is gone.` |
| `bmad-loop --version` | 0 | `bmad-loop 0.13.2` |
| `eval-quality --help` | 0 | `Usage:` |
| `node <the Skills CLI> add --help` | 0 | `Usage: skills <command> [options]` |
| `uv tool install --help` | 0 | `Install commands provided by a Python package` |
| `npm install --help` | 0 | `Install a package` |
| `corepack prepare --help` | 0 | `$ corepack prepare ...` |
| `pnpm install --help` | 0 | `Install packages` |
| `python _bmad/skf/scripts/skf-preflight.py --project-root . --config-only` | 0 | `{` |
| `marshal init --help` | 0 | `usage: marshal init [-h] [--format {text,json}] [--json] slug` |
| `pyforge steward provision --help` | 0 | `usage: steward provision [-h] [--list-modules] [--module NAME]` |
| `pyforge steward provision --list-modules` | 0 | `bmad-loop   installed` |
| `pyforge steward provision --module <row>`, for each of the ten rows | 0, ten times | `provision --module: row '<row>' is already provisioned (…)` |
| `pyforge steward provision --plugin labs --skill mcp-builder` | 0 | `provision --plugin: row 'labs' is already provisioned (…)` |
| `pyforge steward provision --prove-class-path` | 0 | `provision --prove-class-path: PASS (…)` |
| `pyforge steward provision --runner bmad-loop --env x` | 1 | `provision --runner bmad-loop is RETIRED (Story 5.1). Use …` |
| `pyforge steward provision --module cis` | 1 | `provision: docs/governance/bmad-module-set.toml has no row named 'cis' (…)` |
| `pyforge steward upgrade bmad-core --help` | 0 | `usage: steward upgrade bmad-core [-h] [--target REF] [--source NAME]` |
| `pyforge steward upgrade prove-landed --help` | 0 | `usage: steward upgrade prove-landed [-h] [--repo-root DIR] [--loops-home DIR]` |
| `pyforge steward suite pipeline-truth --help` | 0 | `usage: steward suite pipeline-truth [-h] [--repo-root DIR] [--baseline]` |

### Gates, the red one first

| Command | Exit | Last line |
|---|---|---|
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 | names two pages, `docs/reference/github-workflows.md` and `docs/reference/roadmap.md`, each "stale against its generator" |
| `pixi run --frozen -e pyforge-guild bmad-estate-check` | 0 | `[bmad-estate] ok -- the catalog matches its sources` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | `[precommit-config] ok -- …` |
| `pixi run --frozen -e pyforge-guild deferred-work-check` | 0 | `[deferred-work] deferred-work: ok -- every Tier-3 deferral has a tracked twin …` |

### Other test files run

Steward, each exit 0: `meta/test_cap_citations.py` (23 passed), `meta/test_bmad_packages_come_from_conda_forge.py` (6),
`unit/test_story_52_1_consume_sidecar.py` (5), `unit/test_suite_wired_class_predicates.py` (33),
`unit/test_skill_forge_row.py` (8), `unit/test_estate.py` (40), `unit/test_cli.py` (47),
`unit/test_provision_module.py` (83), `unit/test_provision_plugin.py` (8), `unit/test_provision_runner.py` (8),
`unit/test_provision_list_modules.py` (18), `unit/test_upgrade_prove_landed.py` (67) and
`unit/test_upgrade_prove_landed_v7_tree.py` (7).

Herald, in its own environment, each exit 0: `tests/meta/test_release_comms_routing.py` (7 passed) and
`tests/meta/test_slides_generator_routing.py` (6). Scribe, in its own environment, exit 0:
`tests/unit/test_catalog_bmad_estate.py` (59).

### Not run or not verified

- The two halves of steward's suite, `detectors-ci`, `pr-preflight` and `spec_surface_check.py`.
- The installs themselves: `bmad-method install -m …`, `uv tool install "bmad-loop[tui] @ git+…"`,
  `npm install eval-quality`, `corepack prepare pnpm@10.26.2`, `pnpm install && pnpm build` and
  `recipes/mybmad-dashboard/build.sh`. The first five have a help form above, and `build.sh` has none: the review ran it,
  exit 1. The pages named these forms at `749e5296`; the section Review gives the forms they name now.
- Steps 3 to 6 of `docs/how-to/manticore-studio.md`.
- `pyforge steward provision --module <row>` on a tree that lacks a skill of the row.
- `pyforge steward suite pipeline-truth`, which reads the network.
- What the pages say of npm, of PyPI and of the upstream repositories. Some of it carries the date it was read.
- `test_native_path_spot_checks_live_tree.py` in CI, where the Guild environment is not installed for steward's
  live-tree job: the test skips there.
- `test_fresh_clone_class_path.py` in the plain virtual environment that `.github/workflows/pyforge-pip-install.yml`
  builds.
- Whether `docs/reference/roadmap.md` and `docs/reference/github-workflows.md` were stale at `4bf7728a`.
- The failure `DW-steward-173-3-5` records: its row rests on the code read, not on a run.

## Review

The review of `749e5296` ended `FAIL (code)`. The table gives the second round, with the line numbers of `7874fb4b`; what
stands above this section is the first round. `$R` is `$S/r2` and `CO` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward`.

| Finding | Change (file:line) | Test or command | Red | Green |
|---|---|---|---|---|
| F1 | `CO/install-matrix.md:25`, `:37`, `:39`, `:42`; `CO/install-class-playbook.md:22`, `:25`; `CO/adoption-register.md:19`, `:24`; `docs/how-to/manticore-studio.md:48`; `docs/governance/machine-readiness.yaml:356` | `$T/unit/test_provision_install_class_playbook.py:234`, `:241`, `:260`, `:269` | on the three pages and the `machine-readiness.yaml` of `749e5296`: `15 failed, 13 passed`, exit 1 | `28 passed`, exit 0 |
| F2 | `CO/adoption-register.md:19`, `:23`; `CO/install-class-playbook.md:11`, `:22`, `:44`, `:67`; `CO/install-matrix.md:21`; `docs/reference/bmad-estate-llms-full.md:297` | `$T/unit/test_provision_install_class_playbook.py:178` | the same run | the same run |
| F3 | `CO/install-matrix.md:57`, `:58`; `CO/install-class-playbook.md:30`, `:80`; `$P/src/pyforge/steward/fresh_clone.py:38` | `$T/unit/test_fresh_clone_class_path.py:64` | on the three pages of `749e5296`: `1 failed, 29 passed`, exit 1 | `30 passed`, exit 0 |
| F4 | `CO/install-matrix.md:41`; `CO/install-class-playbook.md:26` | `$T/unit/test_provision_install_class_playbook.py:280` | the run of F1 | the run of F1 |
| F5 | none: the rule at `$T/meta/test_adoption_register.py:634` stands | `$T/meta/test_adoption_register.py:656` | with the mark passed for any member: `4 failed, 1 passed, 18 deselected`, exit 1 | `23 passed`, exit 0 |
| F6, M7 | `CO/adoption-register.md:21`, `:24`; `CO/install-matrix.md:40`, `:42`; `CO/install-class-playbook.md:24`, `:27`, `:86`; `docs/how-to/manticore-studio.md:26` | `$T/unit/test_provision_install_class_playbook.py:296` | the run of F1 | the run of F1 |
| M1 | `CO/install-class-playbook.md:46` | `$P/src/pyforge/steward/suite.py:263`, `:1244` read | | |
| M2 | `$T/meta/test_adoption_register.py:471`, `:517` | `:594` | with the old text of the message: `2 failed, 2 passed, 19 deselected`, exit 1 | `23 passed`, exit 0 |
| M3 | `$T/meta/test_adoption_register.py:468`; `CO/adoption-register.md:79` to `:85` | `:524`, `:587` | on the register of `749e5296`: `1 failed, 22 deselected`, exit 1, seven rows named; with § 1 alone compared: `1 failed, 2 passed, 20 deselected`, exit 1 | `23 passed`, exit 0 |
| M4 | `$P/src/pyforge/steward/cli.py:1210` | `$T/unit/test_cli.py:108` | on the `cli.py` of `749e5296`: `3 failed, 47 passed`, exit 1 | `50 passed`, exit 0 |
| M5 | `.github/workflows/pyforge-pip-install.yml:57`, `:86` | `python $R/workflow_check.py` | with `749e5296`: `{'pull_request': False, 'push': False}`, exit 1 | `{'pull_request': True, 'push': True}`, exit 0 |
| M6 | `$T/meta/test_station_tests_trigger_map.py:1751` | `:3060` | without the three paths: `3 failed, 69 deselected`, exit 1 | `72 passed`, exit 0 |
| W1 | `CO/adoption-register.md:68` | the cells of § 4 at `4bf7728a` and here, compared (`$R/base4.txt`, `$R/new4.txt`) | | |
| W2, W3 | `CO/install-matrix.md:5`; this file, "Not run or not verified" | | | |
| Leftover 1 | `.agents/skills/bmad-agent-steward/SKILL.md:18`; `CO/adoption-register.md:41` | `$T/meta/test_adoption_register.py`, `test_skill_routing_matches_ad2_for_every_currently_provisioned_row` | on the persona of `749e5296`: `1 failed, 22 passed`, exit 1 | `23 passed`, exit 0 |
| Leftover 2 | `_bmad/custom/config.toml:31`, `:36`, `:37` | `$T/unit/test_provision_install_class_playbook.py:312` | on the `config.toml` of `749e5296`: `1 failed, 27 passed`, exit 1 | `28 passed`, exit 0 |
| Leftover 3 | `$P/src/pyforge/steward/cli.py:174`, `:337`, `:1859` | `$T/unit/test_cli.py:94` | the run of M4 | the run of M4 |
| Leftover 4 | the resolution line of `DW-steward-165-3-2` in `deferred-work-ledger.md` | `git grep -n -E '_SUPPORTED_MODULES\|CondaInstallBackend\|bmad-[a-z-]+-install\|merge-config\|provisioned_by' -- $P/src` | | two lines, `suite.py:248` and `:549`, exit 0 |

### The plan the installer prints (F1)

`BMAD_PKG=<the Guild environment>/lib/node_modules/bmad-method REF_METHOD=v7.3.0 REF_TEA=v4.10.3 unshare -rn node
$R/plan.mjs`, exit 0. It calls `chosenModules` and `moduleCalls` of the locked package, as the review's probe does; "this
tree" is the review's model of it, in which `method` lacks `bmad-build` and `bmad-build-auto`:

```
-- before: tea alone: -m tea#v4.10.3 (empty tree)
  NO REF skills add bmad-code-org/BMAD-METHOD/skills/core-tools -s '*'
  NO REF skills add bmad-code-org/BMAD-METHOD/skills/method -s '*'
  ref    skills add bmad-code-org/bmad-method-test-architecture-enterprise/skills#v4.10.3 -s '*'
-- before: tea alone: -m tea#v4.10.3 (this tree)
  NO REF skills add bmad-code-org/BMAD-METHOD/skills/method -s '*'
  ref    skills add bmad-code-org/bmad-method-test-architecture-enterprise/skills#v4.10.3 -s '*'
-- core tools, for the studio: -m core-tools#v7.3.0 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
-- core tools, for the studio: -m core-tools#v7.3.0 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
-- method: -m core-tools#v7.3.0,method#v7.3.0 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
-- method: -m core-tools#v7.3.0,method#v7.3.0 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
-- toolsmith: -m core-tools#v7.3.0,method#v7.3.0,toolsmith#v7.3.0 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/toolsmith#v7.3.0 -s '*'
-- toolsmith: -m core-tools#v7.3.0,method#v7.3.0,toolsmith#v7.3.0 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/toolsmith#v7.3.0 -s '*'
-- creative: -m core-tools#v7.3.0,method#v7.3.0,creative#v7.3.0 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/creative#v7.3.0 -s '*'
-- creative: -m core-tools#v7.3.0,method#v7.3.0,creative#v7.3.0 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/creative#v7.3.0 -s '*'
-- founder: -m core-tools#v7.3.0,method#v7.3.0,founder#v7.3.0 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/founder#v7.3.0 -s '*'
-- founder: -m core-tools#v7.3.0,method#v7.3.0,founder#v7.3.0 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/founder#v7.3.0 -s '*'
-- tea: -m core-tools#v7.3.0,method#v7.3.0,tea#v4.10.3 (empty tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/bmad-method-test-architecture-enterprise/skills#v4.10.3 -s '*'
-- tea: -m core-tools#v7.3.0,method#v7.3.0,tea#v4.10.3 (this tree)
  ref    skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.3.0 -s '*'
  ref    skills add bmad-code-org/BMAD-METHOD/skills/method#v7.3.0 -s '*'
  ref    skills add bmad-code-org/bmad-method-test-architecture-enterprise/skills#v4.10.3 -s '*'
lines without a ref in the forms the pages name: 0
```

### The build commands (F3)

`native-build.sh` with a stub `rattler-build` first on `PATH` that prints its arguments, then each `build.sh` alone:

```
$ bash .agents/scripts/conda-forge-expert/native-build.sh recipes/bmad-dashboard
 build --recipe recipes/bmad-dashboard --variant-config <worktree>/.ci_support/linux64.yaml --output-dir <worktree>/build_artifacts/linux64
exit 0
$ bash .agents/scripts/conda-forge-expert/native-build.sh recipes/mybmad-dashboard
 build --recipe recipes/mybmad-dashboard --variant-config <worktree>/.ci_support/linux64.yaml --output-dir <worktree>/build_artifacts/linux64
exit 0
$ bash recipes/bmad-dashboard/build.sh
recipes/bmad-dashboard/build.sh: line 26: SRC_DIR: unbound variable
exit 1
$ bash recipes/mybmad-dashboard/build.sh
recipes/mybmad-dashboard/build.sh: line 28: SRC_DIR: unbound variable
exit 1
```

### The hazards of the base register that are not in this one (F6)

`python $R/cells.py hazards` compares each Hazards cell of `4bf7728a` with this register's.

| Row | Hazard of the base | Reason |
|---|---|---|
| 1 | "pipeline-truth reads conda-meta, not `_bmad/_config/manifest.yaml`" | the code reads the v7 install record first (`$P/src/pyforge/steward/suite.py:781` to `:805`) |
| 5 | "npm 0.1.0 lacks `score`; exact commit pin load-bearing; `__win` variant missing" | the matrix of `4bf7728a` records each of the three as closed, and `pixi.lock` holds the win-64 build of 10.3.0 |
| 6 | "replaces `_bmad/scripts/bmad_tea_playwright.py` + 2 meta-tests (equivalence check first)" | the cell now names the equivalence report of 2026-09-07, which passed for none of the eight stations |

### Test files and gates of the second round

Each ran behind `$Q`, on the tree of `7874fb4b` before its commits. Steward, each exit 0: `meta/test_adoption_register.py`
(23 passed), `unit/test_provision_install_class_playbook.py` (28), `unit/test_fresh_clone_class_path.py` (30),
`unit/test_upgrade_native_path_spot_checks.py` (10), `unit/test_native_path_spot_checks_live_tree.py` (6),
`unit/test_cli.py` (50), `meta/test_station_tests_trigger_map.py` with `-n 4` (72),
`meta/test_cap_citations.py` (23), `meta/test_skill_path_filters.py` (29), `unit/test_estate.py` (40),
`meta/test_machine_readiness_data.py` (35), `unit/test_machine.py` (219), `unit/test_bootstrap.py` (14),
`meta/test_no_station_assumes_local_recipes.py` (15), `meta/test_bmad_packages_come_from_conda_forge.py` (6),
`unit/test_skill_writers_keep_one_tree.py` (43), `unit/test_bmad_v7_conversion.py` (64),
`unit/test_story_52_1_consume_sidecar.py` (5), `unit/test_suite_wired_class_predicates.py` (33),
`unit/test_skill_forge_row.py` (8), `unit/test_skill_forge_writes_the_one_tree.py` (3), `unit/test_provision_module.py`
(83), `unit/test_provision_plugin.py` (8), `unit/test_provision_runner.py` (8), `unit/test_provision_list_modules.py`
(18), `unit/test_upgrade_prove_landed.py` (67), `unit/test_upgrade_prove_landed_v7_tree.py` (7),
`meta/test_steward_persona.py` (23) and `meta/test_guild_covers_name_enforcing_work.py` (31).

Each in its station's environment, each exit 0: herald's `meta/test_release_comms_routing.py` (7) and
`meta/test_slides_generator_routing.py` (6), scribe's `unit/test_catalog_bmad_estate.py` (59) and
`meta/test_instruction_surface_parity.py` (296), doctor's `unit/test_sources_bmad_config.py` (22), warden's
`unit/test_tea_advisory.py` (95) and marshal's `meta/test_flag_mandate_overrides.py` (4).

| Command | Exit | Output |
|---|---|---|
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 | names three pages, `docs/reference/github-workflows.md`, `docs/reference/roadmap.md` and `docs/reference/station-cheat-sheet.md`, each "stale against its generator" |
| `pixi run --frozen -e pyforge-guild bmad-estate-check` | 0 | `[bmad-estate] ok -- the catalog matches its sources` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | `[precommit-config] ok -- …` |
| `pixi run --frozen -e pyforge-guild deferred-work-check` | 0 | `[deferred-work] deferred-work: ok -- …` |

### Not run or not verified in the second round

- `pixi run -e cfe recipe-build recipes/<name>`: the `cfe` environment is not installed in this worktree, and no package
  was built. The run above is of the script that `pixi.toml` gives for the task.
- `bmad-method install` with any of the forms the pages name; the plan above is what it would run.
- `npm install -g eval-quality`.
- The `uninstall` of Skill Forge 14.2.0: its code was read (`tools/cli/commands/uninstall.js`), in the package under
  `build_artifacts/linux64/linux-64/` of the worktree `local-recipes-wt-bmad-7-3-finish`.
- Manticore's README at v4.0.0.
- `test_upgrade_native_path_spot_checks.py` passes on the `upgrade.py` of `749e5296` too (`10 passed`, exit 0): the change
  there is the text of a citation and a fixture's line.

2026-12-24, the second review, at `44723dc0`: `FAIL (wording)`, code and tests found sound: one sentence of medium severity (register row 9 said that the studio's own lock names the commit; the studio on the operator's machine records the branch) and six of low severity. The lead corrected the seven sentences and regenerated the estate page. Its three minor code notes are not acted on here: the installer guard of `test_provision_install_class_playbook.py` does not read an installer command with no module list, the `v7.3.0` of `docs/how-to/manticore-studio.md` is held by no test, and `cli.py` imports `suite` on each call.

Verdict: closed by the lead on 2026-12-24 under the operator's rule for a review that fails on wording alone (the steward Dream's entry "How the rest of the v7.3.0 effort is built"). The review that failed did not read the corrected sentences.

---
title: "the adoption register and the install texts say what the tree does"
ticket: 3
status: in-review
---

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
  `npm install eval-quality`, `corepack prepare pnpm@10.26.2`, `pnpm install && pnpm build`,
  `recipes/mybmad-dashboard/build.sh` and the commands of `docs/how-to/manticore-studio.md`. Their help forms are above;
  the last two have none.
- `pyforge steward provision --module <row>` on a tree that lacks a skill of the row.
- `pyforge steward suite pipeline-truth`, which reads the network.
- What the pages say of npm, of PyPI and of the upstream repositories: each such line carries the date it was read.
- `test_native_path_spot_checks_live_tree.py` in CI, where the Guild environment is not installed for steward's
  live-tree job: the test skips there.
- `test_fresh_clone_class_path.py` in the plain virtual environment that `.github/workflows/pyforge-pip-install.yml`
  builds.
- Whether `docs/reference/roadmap.md` and `docs/reference/github-workflows.md` were stale at `4bf7728a`.
- The failure `DW-steward-173-3-5` records: its row rests on the code read, not on a run.

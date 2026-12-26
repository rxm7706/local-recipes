---
sources:
  - .claude/docs/cfe-upstream-knowledge-base.md
  - conda_build_config.yaml
  - .agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py
verified: 2026-12-26
---

# conda-forge upstream operating card

Harness-neutral card for Claude, Cursor, Copilot and Devin. It says where conda-forge knowledge lives here and which upstream facts are easy to get wrong. The dated snapshot behind it is `.claude/docs/cfe-upstream-knowledge-base.md`.

## First step in a session

1. Read `.agents/skills/conda-forge-expert/SKILL.md` before any conda work. Every rule about a recipe, a build or a submission is the skill's. This card restates none, and where the two differ the skill decides.
2. Run recipe tasks in the `cfe` environment: `pixi run -e cfe <task>`.
3. Check a claim about a tool by running the tool (§ Verify before you write), not from memory and not from this card.

## Which versions the estate runs

Read each from its own file, never from memory:

| What | Where to read it |
|---|---|
| rattler-build | `pixi.lock`; or `pixi run -e cfe rattler-build --version` |
| conda-smithy, the lint | `CFE_CONDA_SMITHY_SPEC` in `pixi.toml` |
| pixi | the floor is `requires-pixi` in `pixi.toml`; the one in use is `pixi --version` |
| The Python floor and every global pin | `python_min` and its neighbours in `.pixi/envs/cfe/conda_build_config.yaml`, the installed conda-forge pinning; the tracked copy is `conda_build_config.yaml` |

The versions the facts below were checked against are the snapshot's `verified-against:` record.

## Upstream facts that are easy to get wrong

Each was observed on 2026-12-23 by running the tool. The label is the fact's number in the snapshot.

| You might assume | What the tool does | Fact |
|---|---|---|
| A wrong key in a v1 recipe is ignored | It stops the parse, as `unknown field` (`unknown top-level field` at the top level) | F-recipe-1 |
| `run_constrained` and `build.run_exports` work in v1 | Both are v0 names. v1 has `requirements.run_constraints` and `requirements.run_exports` | F-recipe-4, F-cf-30 |
| A wrong `skip` fails loudly | An unknown name in `skip` means "do not skip". `py < 312` skips nothing and says nothing | F-recipe-12 |
| `${{ version.split('.')[0] }}` renders | v1 has no string methods. Write `${{ (version \| split('.'))[0] }}` | F-recipe-14 |
| There is a variable for the shared-library or the executable suffix | `${{ SHLIB_EXT }}`, uppercase, is the first. The second does not exist | F-recipe-8 |
| `arm64` and `aarch64` are one name | `aarch64` is Linux; `arm64` is macOS and Windows | F-recipe-11 |
| The variant file sets `python_min` whatever the recipe says | A `python_min` in `context:` wins over the variant file | F-recipe-36 |
| The variant file beside a recipe outranks the pinning | It is read, and it loses to every `-m` file. The last `-m` file wins | F-cli-13 |
| A multi-output recipe needs only its outputs | rattler-build accepts that; conda-smithy does not. The recipe names itself, with a version, under `recipe:` | F-recipe-7 |
| Outputs share a build through a top-level `cache:` | It is refused. A `staging:` output and `inherit:` replace it | F-recipe-6 |
| rattler-build reads pixi's configuration, as its `--help` says | It reads the `rattler` and `rattler-build` files, never `~/.pixi/config.toml` | F-cli-15 |
| A win-64 build on Linux tests `build.bat` | The build host picks the script, so it runs `build.sh` | F-cli-11 |
| Exit 0 means every build passed | With `--continue-on-failure` a failed build and a failed test both exit 0 | F-cli-21 |
| The one-Python test of a `noarch: python` recipe is a hint | It is a lint error, `R1-004`, from conda-smithy 2026.12.22 | F-cf-1 |
| `rattler-build lint`, `generate-recipe convert` and `debug -r` exist | None does | F-cli-1, F-cli-2, F-recipe-35 |

## Verify before you write

Before a claim goes into a recipe or a page, make the tool say it:

- **Does it render?** `--render-only` builds nothing. Pass the platform file first, the pinning next, and the recipe's own `conda_build_config.yaml` last where it has one, as a local build does:

  ```bash
  pixi run -e cfe rattler-build build --render-only \
    --recipe recipes/<name>/recipe.yaml \
    --variant-config .ci_support/linux64.yaml \
    --variant-config .pixi/envs/cfe/conda_build_config.yaml \
    --variant-config recipes/<name>/conda_build_config.yaml   # only if the recipe has one
  ```

  Without the pinning `${{ python_min }}` is undefined. Without the recipe's own file the render shows the pinning's values where the build uses the recipe's. A render stops at its first error.
- **Does it lint?** `pixi run -e cfe validate recipes/<name>/recipe.yaml` runs the skill's checks and conda-smithy at the estate's pin.
- **Does the option exist?** Run the command with `--help`. Where a run contradicts `--help`, the run is right.

A render proves a shape, not a build. A build that passes does not make a change allowed: the skill says what is.

## Source ranking

A run of the installed tool beats upstream's documentation. That documentation, at the installed version, beats the snapshot. The snapshot beats a model's memory. For a rule about recipes, the skill beats all of them.

## When the currency check is red

`.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py` compares the snapshot's record with the estate's pins. Red means a pin moved and nobody has read what upstream changed. Do not move the record to make it green:

1. Read upstream's release notes between the two versions the failure names.
2. Correct the snapshot with a dated addendum, and this card where a row changed.
3. Move the recorded version last.

A fact that also changes how a recipe is written goes to the skill, through its own retro.

## Related

- Snapshot: `.claude/docs/cfe-upstream-knowledge-base.md`. Sections 2 to 5 hold the facts, and section 6 the 145 findings against the skill with their status.
- Skill: `.agents/skills/conda-forge-expert/SKILL.md`, and its `CHANGELOG.md` for what changed.

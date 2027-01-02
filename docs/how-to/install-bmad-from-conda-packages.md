---
sources:
  - recipes/bmad-method/recipe.yaml
  - recipes/bmad-method/test_skills.mjs
  - recipes/bmad-suite/documented_install.py
  - .github/workflows/bmad-recipes.yml
verified: 2027-01-01
---

# Install BMAD from conda packages

Put BMAD Method v7.3 into any project on Linux, macOS or Windows with pixi alone, then test that it works. The result is the same as upstream's own route, `npx bmad-method install` and `uv tool install`: the same skills and the same `bmad-loop` program, file for file.

> [!NOTE]
> This is for your own projects. BMAD inside this repository moves only through `pyforge steward upgrade bmad-core`; see [Upgrade BMAD core](upgrade-bmad-core.md).

## The ten packages

| Package | Channel | What it brings |
|---|---|---|
| `bmad-method` | conda-forge | The installer, `bmad-install-all`, and with them the core, method, Toolsmith, creative and founder skills |
| `bmad-loop` | conda-forge | The loop program and `bmad-loop-install`; its 3 skills come with `bmad-install-all` |
| `bmad-eval-quality` | conda-forge | The `eval-quality` programs, which `tea-evaluate` scores with |
| `bmad-method-test-architecture-enterprise` | conda-forge | The 20 `tea-*` programs; the 9 Test Architect skills come with `bmad-install-all` |
| `bmad-module-skill-forge` | conda-forge | Optional: Skill Forge, 16 skills |
| `bmad-manticore` | SelfExplainML | Optional: video production, 15 skills |
| `bmad-animotion` | SelfExplainML | Optional: handmade animation, 1 skill |
| `bmad-holodeck-simulator` | SelfExplainML | Optional: an imagined world in chat, 1 skill |
| `bmad-blender-cinematographer` | SelfExplainML | Optional: 3D animation, 1 skill; Blender itself is not on conda-forge |
| `bmad-method-sample-data` | SelfExplainML | Optional: BMad's sample planning trees and documents |

The first four are the official set. Supported platforms are linux-64, linux-aarch64, osx-64, osx-arm64 and win-64.

## Set up a project

In a new, empty folder:

```bash
git init
pixi init -c conda-forge -c SelfExplainML
```

Leave out both `-c` flags when you need only the packages from conda-forge. With both channels, pixi takes a package from conda-forge when conda-forge has it.

## Install the official set

```bash
pixi add bmad-method bmad-loop bmad-eval-quality bmad-method-test-architecture-enterprise
pixi run bmad-install-all -t claude-code,universal --no-telemetry
```

`-t` names the coding agents. `universal` is the `.agents/skills` folder that Cursor, Codex, Gemini CLI, GitHub Copilot, Devin and others share. `pixi run bmad-method --list-tools` prints every agent.

This takes the newest skills and the newest loop program from their default branches. For released versions, which give the same files in every new project, run this in place of the second command:

```bash
pixi run bmad-install-all --pinned -t claude-code,universal --no-telemetry
```

> [!NOTE]
> The ticket tree of BMad v7 needs the newest `bmad-loop`. Release 0.13.2, which `--pinned` takes, runs the plans of BMad v6.

Then ask your coding agent to run `bmad setup`.

## Add the optional packages

Add the ones you want. Each has a command that installs its skills:

```bash
pixi add bmad-module-skill-forge bmad-manticore bmad-animotion
pixi add bmad-holodeck-simulator bmad-blender-cinematographer bmad-method-sample-data
pixi run bmad-skill-forge-install -t claude-code,universal --no-telemetry
pixi run bmad-manticore-install -t claude-code,universal --no-telemetry
pixi run bmad-animotion-install -t claude-code,universal --no-telemetry
pixi run bmad-holodeck-simulator-install -t claude-code,universal --no-telemetry
pixi run bmad-blender-cinematographer-install -t claude-code,universal --no-telemetry
```

A module that has no package installs from its repository, at a release tag:

```bash
pixi run bmad-method install -m "bmad-code-org/bmad-manticore/skills#v4.0.0" -t claude-code,universal -y --no-telemetry
```

## Update

Update the packages, then run the same install commands again. Keep `--pinned` if you installed with it.

```bash
pixi update bmad-method bmad-loop bmad-eval-quality bmad-method-test-architecture-enterprise
pixi run bmad-install-all -t claude-code,universal --no-telemetry
```

`pixi run bmad-loop-install --status` says which loop program runs: the source copy with its commit, or the packaged release.

## Test your project

**Programs.** Each prints its help and exits 0:

```bash
pixi run tea-evaluate --help
pixi run tea-trace --help
pixi run tea-test-review --help
pixi run tea-unit-check --help
pixi run eval-quality --help
```

**Skills.** The test that the recipes use also takes a finished project. In a bash shell, with `RECIPES` set to the `recipes/` folder of a checkout of this repository:

```bash
SKILLS_PROJECT="$PWD" EXPECTED_SKILLS="bmad-agent-:6 bmad-tea:9 bmad-loop-:3" pixi run node "$RECIPES/bmad-method/test_skills.mjs"
```

`EXPECTED_SKILLS` holds the start of a name and the least number of skills that begin with it. Add `skf-:16` for Skill Forge and `mc-:15` for Manticore. The test runs `bmad setup` with its default answers, so use it on a trial project. For each skill at a fixed release it fails when:

- the record of the skill's module lists it and it is not there
- a file that its `SKILL.md` names under `references/` or `scripts/` is missing
- it differs between `.agents/skills` and `.claude/skills`
- its start script does not run

**Loop.** With the sample data installed, copy a planning tree of five tickets:

```bash
pixi run bmad-sample-data copy sample-initiatives/initiative-clean-field-ops
pixi run bmad-loop init
```

The copy command names two settings. Put `active_initiative = "initiative-clean-field-ops"` under `[core]` in `_bmad/custom/config.user.toml`, and change `source` under `[stories]` to `"tickets"` in `.bmad-loop/policy.toml`. Commit, then let the loop plan without starting an agent:

```bash
pixi run bmad-loop run --dry-run
```

It reports `3 ready of 5 tickets`.

## Test the packages themselves

One script runs everything above. It needs Python, pixi, npx, uv and git, and a folder that does not exist yet. From the root of this repository:

```bash
python3 recipes/bmad-suite/documented_install.py ~/.cache/bmad-install-test
```

It reads the commands from the description in `recipes/bmad-method/recipe.yaml`, so it tests what a user reads. It makes these projects:

| Project | What it proves |
|---|---|
| `pixi` | The documented install and update commands work in order |
| `pinned` | With `--pinned`, each skill comes from a release tag and the loop runs its packaged release |
| `everything` | All ten packages work in one project, and the loop plans the sample tickets |
| `upstream` | Upstream's own route gives the same skills and the same loop program |

Without `--channel` it tests the packages that conda-forge serves now, and leaves out `everything`. `--channel` takes a channel with your own builds in front of conda-forge.

The workflow `bmad-recipes.yml` builds the recipes and runs this script with `--channel` on the five platforms, for each pull request that touches them. It can also publish the packages to a channel; see [GitHub Actions recipe CI](github-actions-recipe-ci.md).

> [!WARNING]
> After a rebuild with the same version and build number, delete the old copy of the package from `~/.cache/rattler/cache/pkgs/`. Otherwise the test can run the files of the old build.

## Keep Test Architect's evaluations on these programs

The skill `bmad-tea-evaluate` makes an npm install of its own in the `evals/` folder. The conda packages hold every file of those npm packages, so `evals/package.json` can link to them:

```json
{
  "private": true,
  "devDependencies": {
    "bmad-method-test-architecture-enterprise": "file:../.pixi/envs/default/lib/node_modules/bmad-method-test-architecture-enterprise",
    "eval-quality": "file:../.pixi/envs/default/lib/node_modules/eval-quality"
  }
}
```

`pixi run npm install --prefix evals` then makes links and downloads nothing, and `pixi.lock` decides the version. The skill's text tells an agent to write `latest` there, so say otherwise in `_bmad/custom/bmad-tea-evaluate.toml`:

```toml
[workflow]
persistent_facts = [
  "TeA and eval-quality come from this project's pixi environment. `{tea_evaluations_folder}/package.json` links to them: keep it, never write `latest` or a version there.",
]
```

This was tried on linux-64 with the npm registry unreachable. It was not tried on Windows or macOS, nor with an agent that runs the skill.

## What the tests do not show

- No AI agent runs. A skill's first step is tested, not its conversation.
- `bmad-loop-resolve` and `bmad-loop-sweep` run only inside a `bmad-loop` session, so the test checks their files alone.
- Blender is not installed, so nothing opens it.

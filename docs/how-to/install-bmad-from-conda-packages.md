---
sources:
  - recipes/bmad-method/recipe.yaml
  - recipes/bmad-method/test_skills.mjs
  - recipes/bmad-suite/documented_install.py
  - .github/workflows/bmad-recipes.yml
verified: 2027-01-02
---

# Install BMAD from conda packages

Use the BMAD conda packages to put BMAD Method v7.3 into any project on Linux, macOS or Windows with pixi, and to test that it works. The result is the same as upstream's own route, `npx bmad-method install` and `uv tool install`: the same skills and the same `bmad-loop` program, file for file.

## When to Use This

- You want BMAD in a project without installing Node.js, npm or uv yourself.
- You want the versions of BMAD's programs in a lock file. The `bmad-loop` program is in it with `--pinned` only. Without `--pinned`, its newest source is copied beside the package.
- You want one project with every BMAD module, official and optional.
- You changed a BMAD recipe and want to test it as a user would.

For a project that you keep, do steps 1 to 3 here. Steps 4 to 6 are tests: they run `bmad setup` with its default answers and copy sample tickets, so do them in a folder that you throw away. What to configure after step 3 is on [Set up BMAD in a new repository](set-up-bmad-in-a-new-repository.md) and [Add BMAD to an existing repository](add-bmad-to-an-existing-repository.md). In a repository with code, open the second one first: BMAD gets an environment of its own there.

Do not use it on this repository. BMAD in here moves only through `pyforge steward upgrade bmad-core`; see [Upgrade BMAD core](upgrade-bmad-core.md).

> [!NOTE]
> **Prerequisites:** pixi and git, on linux-64, linux-aarch64, osx-64, osx-arm64 or win-64. Each command block runs in the project's folder. On Windows, use Git Bash for the skill test, because it sets variables the bash way.

## The ten packages

| Package | Channel | What it brings |
|---|---|---|
| bmad-method | conda-forge | The installer and `pixi run bmad-install-all`, and with them the core, method, Toolsmith, creative and founder skills |
| bmad-loop | conda-forge | The loop program; its 3 skills come with `pixi run bmad-install-all` |
| bmad-eval-quality | conda-forge | The `eval-quality` programs, which `tea-evaluate` scores with |
| bmad-method-test-architecture-enterprise | conda-forge | The 20 `tea-*` programs; the 9 Test Architect skills come with `pixi run bmad-install-all` |
| bmad-module-skill-forge | conda-forge | Optional: Skill Forge, 16 skills |
| bmad-manticore | SelfExplainML | Optional: video production, 15 skills |
| bmad-animotion | SelfExplainML | Optional: handmade animation, 1 skill |
| bmad-holodeck-simulator | SelfExplainML | Optional: an imagined world in chat, 1 skill |
| bmad-blender-cinematographer | SelfExplainML | Optional: 3D animation, 1 skill; Blender itself is not on conda-forge |
| bmad-method-sample-data | SelfExplainML | Optional: BMad's sample planning trees and documents |

The first four are the official set.

## Steps

### 1. Set up a project

In a new, empty folder:

```bash
git init
pixi init -c conda-forge -c SelfExplainML
```

`pixi init` names only the platform of this machine. When others work on the project too, name theirs in `pixi.toml`:

```toml
platforms = ["linux-64", "osx-arm64", "win-64"]
```

Leave out both `-c` flags when you need only the packages from conda-forge. With both channels, pixi takes a package from conda-forge when conda-forge has it.

### 2. Install the official packages

```bash
pixi add bmad-method bmad-loop bmad-eval-quality bmad-method-test-architecture-enterprise
pixi run bmad-install-all -t claude-code,universal --no-telemetry
```

`-t` names the coding agents. `universal` is the shared folder that Cursor, Codex, Gemini CLI, GitHub Copilot, Devin and others read. This prints every agent:

```bash
pixi run bmad-method --list-tools
```

The install takes the newest skills and the newest loop program from their default branches. For released versions, run this in place of the second command. The same package versions then give the same files in every new project:

```bash
pixi run bmad-install-all --pinned -t claude-code,universal --no-telemetry
```

> [!NOTE]
> The ticket tree of BMad v7 needs the newest `bmad-loop`. Release 0.13.2, which `--pinned` takes, runs the plans of BMad v6.

### 3. Add the optional packages

Add the ones you want. Each package with skills has a command that installs them:

```bash
pixi add bmad-module-skill-forge bmad-manticore bmad-animotion
pixi add bmad-holodeck-simulator bmad-blender-cinematographer bmad-method-sample-data
pixi run bmad-skill-forge-install -t claude-code,universal --no-telemetry
pixi run bmad-manticore-install -t claude-code,universal --no-telemetry
pixi run bmad-animotion-install -t claude-code,universal --no-telemetry
pixi run bmad-holodeck-simulator-install -t claude-code,universal --no-telemetry
pixi run bmad-blender-cinematographer-install -t claude-code,universal --no-telemetry
```

Without the SelfExplainML channel, Manticore installs from its repository at a release tag. Any module that has no package does the same, at a full commit where it has no release:

```bash
pixi run bmad-method install -m "bmad-code-org/bmad-manticore/skills#v4.0.0" -t claude-code,universal -y --no-telemetry
```

Then start your coding agent through pixi, for example with `pixi run claude`, and tell it `/bmad setup`. Through pixi it finds `uv`, which each skill starts with. Two modules need one step more: `/skf-init-forge` for Skill Forge, and `mc-setup` for Manticore.

### 4. Test the programs

Each prints its help and exits 0:

```bash
pixi run tea-evaluate --help
pixi run tea-trace --help
pixi run tea-test-review --help
pixi run tea-unit-check --help
pixi run eval-quality --help
```

This says which loop program runs, the source copy with its commit or the packaged release:

```bash
pixi run bmad-loop-install --status
```

### 5. Test the skills, in a trial project

The test that the recipes use also takes a finished project. It runs `bmad setup` with the default answers, so use it on a trial project. Set `RECIPES` to the `recipes/` folder of a checkout of this repository. For all ten packages:

```bash
export SKILLS_PROJECT="$PWD"
export EXPECTED_SKILLS="bmad-agent-:6 bmad-tea:9 bmad-loop-:3 skf-:16 mc-:15 bmad-animotion:1 holodeck-simulator:1 blender-cinematographer:1"
export SKILL_SCRIPT="holodeck-simulator/scripts/milo.py blender-cinematographer/scripts/framing.py"
pixi run node "$RECIPES/bmad-method/test_skills.mjs"
```

`EXPECTED_SKILLS` holds the start of a name and the least number of skills that begin with it. `SKILL_SCRIPT` names a script of each skill that has no start of its own. Leave out the entries of packages that you did not add, and keep those of the ones you did.

The test fails when a skill is not the same in both folders, when `bmad setup` or `bmad-method status` fails, or when a start script fails. The status check looks at the module records too, so a missing record fails it for any skill. For a skill at a fixed release it also fails when:

- its module's record lists it and it is not there
- a file that its `SKILL.md` names under `references/` or `scripts/` is not there
- it names no start script and nothing explains why

For a skill from a default branch it prints those three as a note. Install with `--pinned` to have the official skills held to them.

### 6. Test the loop, in a trial project

With the sample data installed, copy a planning tree of five tickets and set up the loop:

```bash
pixi run bmad-sample-data copy sample-initiatives/initiative-clean-field-ops
pixi run bmad-loop init
```

Add this to `_bmad/custom/config.user.toml`. If the file has a `[core]` table already, put the line in there:

```toml
[core]
active_initiative = "initiative-clean-field-ops"
```

In `.bmad-loop/policy.toml`, change `source` under `[stories]` to `"tickets"`. Then commit, and let the loop plan without starting an agent:

```bash
git add -A
git commit -m "Set up BMAD"
pixi run bmad-loop run --dry-run
```

It reports `3 ready of 5 tickets`.

> [!NOTE]
> This is for a trial. `bmad-loop init` writes paths of this machine into `.claude/settings.json`, and git ignores the policy that you changed. For a project that other people clone, use [step 8 of the new-repository page](set-up-bmad-in-a-new-repository.md#8-add-the-loop).

### 7. Update

Update the packages, then run the same install commands again. Keep `--pinned` if you installed with it.

```bash
pixi update bmad-method bmad-loop bmad-eval-quality bmad-method-test-architecture-enterprise
pixi run bmad-install-all -t claude-code,universal --no-telemetry
```

For the optional packages, name the ones you have. For a module without a package, run its install command with the newer tag or commit.

```bash
pixi update bmad-module-skill-forge bmad-manticore bmad-animotion
pixi update bmad-holodeck-simulator bmad-blender-cinematographer bmad-method-sample-data
pixi run bmad-skill-forge-install -t claude-code,universal --no-telemetry
pixi run bmad-manticore-install -t claude-code,universal --no-telemetry
pixi run bmad-animotion-install -t claude-code,universal --no-telemetry
pixi run bmad-holodeck-simulator-install -t claude-code,universal --no-telemetry
pixi run bmad-blender-cinematographer-install -t claude-code,universal --no-telemetry
```

## What You Get

- `.agents/skills` with 79 skills when all ten packages are in at their newest, 78 with `--pinned`, and the same skills for Claude Code.
- `skills-lock.json`, which records where each skill came from. Commit it with `pixi.toml` and `pixi.lock`.
- The `bmad-loop`, `tea-*` and `eval-quality` programs in the project's environment.

## Test the packages themselves

One script runs the install, the official updates and the program and skill tests of this page. Given a channel that holds all ten packages, it also runs the loop test, with the settings of the new-repository page. It needs Python, Node.js and uv as well, and a folder that does not exist yet. From the root of this repository:

```bash
python3 recipes/bmad-suite/documented_install.py ../bmad-install-test
```

On Windows, use `python`. The script reads the official commands from the description in `recipes/bmad-method/recipe.yaml`, so it tests what a user reads on the package's page. It makes these projects:

| Project | What it proves |
|---|---|
| `pixi` | The documented install and update commands work in order |
| `pinned` | With `--pinned`, each skill comes from a release tag and passes the skill test, and the loop runs its packaged release |
| `everything` | All ten packages work in one project, the settings of the new-repository page pass their checks, and the loop plans the sample tickets |
| `upstream` | Upstream's own route gives the same skills and the same loop program |

As shown, it tests the packages that conda-forge serves now, and leaves out `everything`. With `--channel` and the address of a channel, it takes your own builds in front of conda-forge and makes all four.

The workflow `bmad-recipes.yml` builds the recipes and runs this script with `--channel` on the five platforms, for each pull request that touches them. It can also publish the packages to a channel; see [GitHub Actions recipe CI](github-actions-recipe-ci.md).

> [!WARNING]
> After a rebuild with the same version and build number, delete the old copy of the package from `pkgs/` in the cache folder that `pixi info` prints. Otherwise the test can run the files of the old build.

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

This then makes links and downloads nothing, and `pixi.lock` decides the version:

```bash
pixi run npm install --prefix evals
```

The skill's text tells an agent to write `latest` there, so say otherwise in `_bmad/custom/bmad-tea-evaluate.toml`:

```toml
[workflow]
persistent_facts = [
  "TeA and eval-quality come from this project's pixi environment. `{tea_evaluations_folder}/package.json` links to them: keep it, never write `latest` or a version there.",
]
```

## What was run, and what was not

| What | linux-64 | The other four platforms |
|---|---|---|
| The install, the tests and the official updates, with this repository's own builds in front of conda-forge | yes | yes |
| This page from conda-forge and SelfExplainML, in that order | yes, with the newest versions, with the packages written into `pixi.toml` in place of `pixi add`, and without step 7 | no: the ten packages were only resolved |
| The updates of the optional packages other than Skill Forge | no | no |
| The link from `evals/` to the conda programs | yes | no |

- No AI agent runs in any test. A skill's first step is tested, not its conversation, and no agent was given the note for `bmad-tea-evaluate`.
- `bmad-loop-resolve` and `bmad-loop-sweep` run only inside a `bmad-loop` session, so the test checks their files alone.
- Blender is not installed, so nothing opens it.

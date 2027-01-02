---
title: BMAD repository configuration
when: Someone asks what a new or existing repository has to set up, commit, ignore or change so that BMAD v7.3, its ticket tree, Test Architect or the bmad-loop program work, or why one of them stops
tags: [setup, configuration, greenfield, brownfield, tickets, loop, tea, pixi, conda, troubleshooting]
sources:
  - recipes/bmad-method/recipe.yaml
  - recipes/bmad-suite/documented_install.py
verified: 2027-01-01
---

Each file and setting that makes BMAD v7.3 work in a repository: who writes it, what belongs in git, which values matter, and what goes wrong. It holds for the modules at 7.3.0, Test Architect 5.0.0 and `bmad-loop` at its default branch of 2027-01-01.

The order of work is in two how-to pages: [a new repository](https://rxm7706.github.io/local-recipes/how-to/set-up-bmad-in-a-new-repository/) and [an existing one](https://rxm7706.github.io/local-recipes/how-to/add-bmad-to-an-existing-repository/).

This page is also a guide for agents. In `_bmad/custom/knowledge/` of any repository, the `bmad` skill finds it and answers from it.

## For an agent that sets up a repository

1. Look first, and change nothing. Is there a `_bmad/` folder, a `skills-lock.json`, an `AGENTS.md` or `CLAUDE.md`, a `pixi.toml`, hooks, tests, a pipeline? Is the working tree clean, and on which branch are you?
2. Choose the page: no code is a new repository, code is an existing one. A `_bmad/` folder with a `bmm` or `core` folder in it is BMad v6: read *From BMad v6* in the second page before any install.
3. Work on a branch. Install as [below](#install). Commit after each step.
4. Ask the person each question of `bmad setup`. Never accept a default for them.
5. Ask before you delete a file, run a migration, write a hook, replace a pipeline, or start the loop. The loop runs its agent with every permission prompt off, as the person who starts it.
6. Write settings in `_bmad/custom/`, in the smallest file that says it. Run the check after each change.
7. End with the checks: [Commands that check](#commands-that-check). Say what you did not run.

## Install

With pixi, from conda-forge, in an environment of its own. Without a `pixi.toml`, `pixi init --format pixi` makes one; name each platform that somebody works on under `platforms`. Then add:

```toml
[feature.bmad.dependencies]
bmad-method = ">=7.3"
bmad-loop = "*"
bmad-eval-quality = "*"
bmad-method-test-architecture-enterprise = ">=5"

[environments]
bmad = { features = ["bmad"], no-default-feature = true }
```

```bash
pixi run -e bmad bmad-install-all -t claude-code,universal --no-telemetry
```

`--pinned` takes released versions, and its loop reads no v7 tickets. `--copy` writes files in place of links, for colleagues on Windows. Start the agent with `pixi run -e bmad claude`, then run `/bmad setup`. In a new repository, the four packages can stand under `[dependencies]`, and every command is without `-e bmad`. Without pixi, upstream's way gives the same skills: `npx bmad-method install -m method,toolsmith,tea,bmad-loop,creative,founder`, with Node.js 22 and uv on the machine.

## Before the first commit

What one person owns stays out of git. `bmad setup` and `bmad-loop init` add the other lines themselves:

```gitignore
.pixi/
.claude/settings.local.json
.bmad-loop/archive/
```

Linters, formatters, type checks, pre-commit hooks and secret scans leave out `.agents/`, `.claude/`, `_bmad/` and `_bmad-output/`. In one trial the new folders gave ruff 588 findings.

## Files

"Commit" means that a clone needs the file. "Yours" means that git ignores it, and each person has one.

| File | Written by | Git | Holds |
|---|---|---|---|
| `pixi.toml`, `pixi.lock` | you, pixi | commit | the versions of the programs |
| `skills-lock.json` | the install | commit | where each skill came from |
| The skill folders `.agents/`, `.claude/` | the install | commit | the skills. Never edit one: an update replaces it |
| `_bmad/config.toml` | `bmad setup` | commit | the answers for the whole team. Do not edit it |
| `_bmad/scripts/`, `_bmad/method/scripts/` | `bmad setup` | commit | the scripts that every skill starts with. A file of your own in there is deleted when setup renews them |
| `.gitignore`, `.gitattributes` | you, pixi, `bmad-loop init` | commit | what stays out of git |
| `_bmad/custom/.gitignore` | `bmad setup` | commit | the line that keeps personal files out |
| `.v6-v7-migration-backup-*` | the clean-up after BMad v6 | yours | the old files. Delete it when the move is done |
| `_bmad/custom/config.toml` | you, or `bmad-customize` | commit | the team's changes to `_bmad/config.toml` |
| `_bmad/custom/config.user.toml` | setup, `bmad` | yours | personal answers, and the active initiative |
| `_bmad/custom/<skill>.toml` | you, or `bmad-customize` | commit | the team's changes to one skill |
| `_bmad/custom/<skill>.user.toml` | you | yours | your own changes to one skill |
| `_bmad/custom/rules.toml` | you, or `bmad-customize` | commit | one change for many skills |
| `_bmad/custom/knowledge/*.md` | you | commit | guides that `bmad` answers from |
| `_bmad/custom/ticketing-store-config.toml` | Sofia | commit | the tracker, if the tickets go to one |
| `_bmad/render/` | each skill | yours | skills as they ran last |
| `_bmad-output/` | the skills | commit | plans, tickets and results. The results hold the status |
| `AGENTS.md` | `bmad-project-context` | commit | the rules of the repository |
| `CLAUDE.md` | you | commit | the line `@AGENTS.md` |
| `TESTING.md`, `ARCHITECTURE.md`, `DESIGN.md`, `REVIEW.md` | you | commit | details. The build and the review read those that exist |
| `.bmad-loop/policy.toml` | `bmad-loop init`, or a copy of the team's | yours | the loop's settings |
| `.bmad-loop/policy.team.toml` | you | commit | the team's policy. The loop does not read it; you copy it. The name is this page's |
| `.bmad-loop/profiles/claude.toml` | you | commit | where the loop puts its hooks |
| `.claude/settings.local.json` | `bmad-loop init`, with that profile | yours | the loop's hooks, with a path of this machine |
| `.claude/settings.json` | you | commit | your team's permissions and hooks. Without that profile, `init` writes the loop's hooks here |
| `.bmad-loop/runs/`, `.bmad-loop/cache/` | the loop | yours | its runs |
| `.bmad-loop/archive/` | the loop | yours | old runs. `init` does not ignore it: add the line |
| `evals/` | `bmad-tea-evaluate` | commit, without `runs/` | evaluations, and the npm package that runs them |

## Which setting wins

For one skill, from the strongest to the weakest:

1. `_bmad/custom/<skill>.user.toml`
2. `_bmad/custom/rules.user.toml`
3. `_bmad/custom/<skill>.toml`
4. `_bmad/custom/rules.toml`
5. the `customize.toml` in the skill's folder

For the settings of the modules, such as `[modules.tea]`: `_bmad/custom/config.user.toml`, then `_bmad/custom/config.toml`, then `_bmad/config.toml`.

- A single value replaces the weaker one. A list is added to it, so you cannot take an entry away.
- Write only what differs. A copy of a whole `customize.toml` keeps old defaults after an update.
- A key that the skill does not know stops `bmad-agent-dev`, `bmad-agent-po`, `bmad-code-review`, `bmad-retrospective`, `bmad-walkthrough`, `bmad-distill` and the two deprecated builders, with `HALT` and the name of the key. Every other skill passes over it in silence, and so does each skill with a key of `rules.toml`. Only the check finds it, so run it after each change.
- Agents such as `bmad-agent-dev` take `persistent_facts` under `[agent]`. Workflows such as `bmad-code-review` and **bmad-build-auto** take it under `[workflow]`. A rule for all of them needs `[rules.agent]` and `[rules.workflow]`.

## Setup

`bmad setup` asks only what the installed modules need to know:

| Key | Default | For |
|---|---|---|
| `modules.core-tools.design_system` | none | the team |
| `modules.method.repo_topology` | `monorepo` | the team |
| `modules.creative.record_folder` | `{project-root}/creative` | the team |
| `modules.founder.record_folder` | `{project-root}/company` | the team |
| `modules.creative.voice_guide` | none | one person |

Run it again after each install or update of a skill, after a clone, and when a skill stops and names `--require-version`. It keeps your answers and everything in `_bmad/custom/`.

Without an agent, for a script. The answers file has a table for each module, with the keys above:

```toml
[modules."method"]
repo_topology = "monorepo"
```

```bash
pixi run uv run --no-project .agents/skills/bmad/scripts/setup.py --project-root . \
  --skill .agents/skills/bmad --root .agents/skills --list-config-questions
pixi run uv run --no-project .agents/skills/bmad/scripts/setup.py --project-root . \
  --skill .agents/skills/bmad --root .agents/skills --module-answers answers.toml
```

## Build and review

Three skills build, and each reads only its own file:

| | `bmad-agent-dev` | **bmad-build-auto** | `bmad-code-review` |
|---|---|---|---|
| Used by | you | the loop | you, or a pipeline |
| File in `_bmad/custom/` | `bmad-agent-dev.toml` | `bmad-build-auto.toml` | `bmad-code-review.toml` |
| `review` | `none`, `low`, `medium`, `high` | `none`, `quick`, `thorough`, `auto` | `low`, `medium`, `high` |
| Default | `medium` | `quick` | `medium` |
| Your checks | `verify_commands` | the loop's `[verify] commands` | `verify_commands`, after it changed something |
| Facts to read each time | `[agent] persistent_facts` | `[workflow] persistent_facts` | `[workflow] persistent_facts` |

Other keys of `bmad-agent-dev` under `[workflow]`: `commit` (`local` or `none`), `interactive`, `orchestrator`, `review_model`, `review_levels`, `extra_review_lenses`, `on_complete`. Of `bmad-code-review`: `fixes`, which is `apply` by default. Set `handoff` for a review that changes nothing.

**bmad-build** and **bmad-build-auto** are deprecated upstream, and the loop still uses the second one. The builders commit and never push. Only `main` and `master` are guarded against a build.

## Tickets

| Who | Writes |
|---|---|
| Sofia, `bmad-agent-po` | initiative, epics, `tickets.toml`, story files; `done` and `dropped` when you say so |
| The builder | the result file, up to `built` |
| `bmad-code-review` | its findings in the result file, and `deferred-work.md` |
| `bmad-retrospective` | the epic's retrospective |
| The loop | `done`, after its checks pass |

A result file goes from `ready-for-dev` to `in-progress`, `built` and `done`; or to `blocked`, or `dropped`. The deprecated builders also write `draft` and `in-review`. A story at `built` already frees the stories that wait for it.

`_bmad/method/scripts/tickets.py` reads and writes the tree: `next`, `status`, `trace`, `find`, `add`, `pull`, `move`, `note`, `mark`, `mirror`, `body`. Never write a status by hand; use `mark`.

- The active initiative is `active_initiative` under `[core]` in `_bmad/custom/config.user.toml`, a folder under `_bmad-output/`. With one initiative, `tickets.py` finds it alone. The loop does not: it needs the line.
- Tickets stay in git unless you ask Sofia to set up a store: GitHub issues, Jira, Linear, Notion or Trello. The loop works only with tickets in git.

## Test Architect

The keys stand under `[modules.tea]` in `_bmad/custom/config.toml`. Each value is a string, `"true"` and `"false"` too. A skill reads them once, so start a new chat after a change.

| Key | Default | Change it |
|---|---|---|
| `test_stack_type` | `auto` | `backend` for a service, `frontend`, `fullstack`, `mobile` |
| `test_framework` | `auto` | name yours: `playwright`, `cypress`, `jest`, `vitest`, `pytest`, `junit`, `go-test`, `dotnet-test`, `rspec`, `mobilewright`, `other` |
| `tea_browser_automation` | `auto` | `none` without a browser interface |
| `tea_use_playwright_utils` | `true` | `false` without Playwright, or to keep that library out |
| `tea_use_pactjs_utils` | `true` | `false` without contract tests |
| `tea_pact_mcp` | `mcp` | `none` without a Pact broker |
| `tea_execution_mode` | `auto` | `sequential` to spend less |
| `auto_validate` | `true` | `false` where the session cannot run the tests |
| `test_artifacts` | `{project-root}/_bmad-output/test-artifacts` | when you move `_bmad-output/`; it does not follow |

| Stack | What to write | What to know |
|---|---|---|
| JavaScript or TypeScript with a browser interface | `test_framework` | the defaults are made for it |
| Node.js service | `backend`, your framework, `tea_browser_automation = "none"` | |
| Python service | as above with `pytest`, and the three Playwright and Pact keys off | with `tea_use_playwright_utils` on, it advises that library for tests that call an HTTP API |
| Java or Kotlin | as above with `junit` | |
| Go, .NET, Ruby | as above with `go-test`, `dotnet-test` or `rspec` | Playwright Utils does not exist for them. Red mode writes failing tests as skipped ones, and its text does not say how to do that in these languages |
| Rust | as above with `other` | plans, traces and reviews work; the framework skill writes folders only |

Settings of one workflow are in its own file: `p0_required`, `p1_target`, `p1_minimum` and `overall_minimum` under `[workflow.gate]` in `bmad-tea-trace.toml`, `ci_platform` under `[workflow.ci]` in `bmad-tea-framework.toml`, and `evaluations_folder` under `[workflow]` in `bmad-tea-evaluate.toml`.

What a verdict means:

- **Trace `PASS`:** enough requirements have a test: by default all of priority P0, 90 % of P1, and 80 % in all. It runs no test, and it is not line coverage. A waiver file changes no verdict.
- **NFR `N/A`:** nobody declared a requirement, so nothing was judged. Write the limits down first.
- **Test review:** a skipped test without a reason is critical, and a fixed wait is high.

Programs that a pipeline can use: `tea-test-review`, `tea-trace`, `tea-nfr` and `tea-evaluate`. The first three call a model and need its key. `tea-evaluate` calls one only for a live run: its `check`, `status`, `compare`, `estimate` and `ci --tier pr` do not. They exit 0 for a pass, 1 for a failed verdict, 2 for a wrong setup and 3 when the agent failed; `tea-evaluate` has codes of its own.

To write failing tests before the code without a request each time, upstream has one way: `implementation_handoff` with `route = "full"` in the file of **bmad-build** or **bmad-build-auto**. Its text is in Test Architect's guide to `run-automate`. `bmad-agent-dev` has no such key.

## The loop

> [!WARNING]
> By default the loop starts the coding agent with all permission prompts off, with the files, the network and the logins of the person who runs it. Use a container, a virtual machine or an account that holds nothing else.

Its hooks hold a path of one machine. Without this, `bmad-loop init` writes them into `.claude/settings.json`, which a team commits. Run it before `init`, and again after an update of the loop:

```bash
profile="$(find .pixi/envs/*/share/bmad-loop -path '*/profiles/claude.toml')"
mkdir -p .bmad-loop/profiles
sed 's#^config_path = ".claude/settings.json"#config_path = ".claude/settings.local.json"#' "$profile" > .bmad-loop/profiles/claude.toml
```

`.bmad-loop/policy.toml` holds only what differs from the defaults. **A key or a table that the loop does not know is ignored, and `validate` says nothing.** A wrong value is an error.

| Key | Default | Meaning and advice |
|---|---|---|
| `[stories] source` | the plans of BMad v6 | `"tickets"` for a v7 ticket tree |
| `[verify] commands` | `[]` | your checks. Empty means none |
| `[verify] command_timeout_min` | `30` | for each command |
| `[review] enabled`, `trigger` | `true`, `"recommended"` | a second review when the build asks for it; `"always"` for each ticket |
| `[gates] mode` | `"per-epic"` | with tickets, the loop stops at each epic's end whatever this says |
| `[gates] retrospective` | `"notify"` | `"auto"` runs one before it stops |
| `[tickets] mark_done` | `"auto"` | `"never"` leaves each ticket at `built` for you |
| `[scm] isolation` | `"none"` | `"worktree"` keeps the work out of your checkout |
| `[scm] max_parallel` | `1` | more than 1 needs `"worktree"` |
| `[scm] worktree_seed` | `[]` | ignored files that a worktree needs, such as `.env` |
| `[adapter] name`, `model` | `"claude"`, the agent's own | `codex`, `gemini`, `copilot`, `antigravity`, `opencode-http`; name a model to keep the cost even |
| `[adapter] permission_mode` | `"bypass"` | `"sandboxed"` for Claude Code and Codex on Linux and macOS. It denies the network, and the build skill fetches a Python package at its start, so try it before you rely on it |
| `[limits] session_timeout_min` | `90` | a whole session, your tests included |
| `[environment] probes` | `[]` | commands that show that a service is up |
| `[plugins] enabled` | `[]` | `["tea"]` for Test Architect |
| `[notify] desktop` | `true` | `false` on a machine without a screen |

The Test Architect plugin has six steps, each a session of its own for each ticket. Keys under `[plugins.tea]`:

| Step | Key | Advice |
|---|---|---|
| Test design | `td_enabled` | `false`: it belongs before the code, and once for an epic |
| Failing tests | `atdd_enabled` | `false`: the plugin runs it after the code |
| More tests | `automate_enabled` | keep |
| Trace, NFR, test review | `trace_enabled`, `nfr_enabled`, `review_enabled` | keep those that you read |
| A verdict stops the ticket | `trace_blocking`, `nfr_blocking`, `review_blocking` | `false` at first. `true` also holds the ticket back when that session itself fails |

What the loop needs on the machine: git 2.34, a coding agent that you started once by hand in this folder, and a terminal multiplexer. The conda package brings tmux on Linux and macOS. On Windows you need psmux and PowerShell 7, and upstream calls that experimental.

## Commands that check

Each runs no agent. In a repository where BMAD has its own environment, add `-e bmad` after `pixi run`.

| Command | Checks |
|---|---|
| `pixi run uv run _bmad/scripts/resolve_customization.py --project-root . --skill .agents/skills/<skill> --check` | the file of one skill: its keys, and that each `file:` it names exists |
| `pixi run uv run _bmad/scripts/resolve_config.py --project-root . --check` | the two files of `_bmad/custom/` for the modules |
| `pixi run uv run _bmad/scripts/resolve_config.py --project-root . --key modules.tea` | what Test Architect will read |
| `pixi run uv run _bmad/method/scripts/tickets.py status` | the ticket tree |
| `pixi run bmad-loop-install --status` | which loop program runs: the newest or the release |
| `pixi run bmad-loop validate` | what stands in the way of a run |
| `pixi run bmad-loop run --dry-run` | the order of the tickets and each session's command |

## What goes wrong

| You see | Why | Do |
|---|---|---|
| `uv: command not found` at the start of a skill | the agent was started outside the environment | `pixi run claude`, or install uv for the machine |
| `HALT: … sets keys … does not declare` | a wrong key in `_bmad/custom/` | correct it, and run the check |
| `sprint status file not found` | the loop reads v6 plans | `source = "tickets"` |
| The loop reads no tickets after a clone or an update | the newest program is in `.pixi/`, and the release runs | `pixi run bmad-loop-install` |
| ``no `[core] active_initiative` is set`` | the line is personal | ask `bmad` to set it |
| `git worktree is not clean` | an untracked file is enough | commit, or ignore it |
| A session waits until its time is over | the agent asks something at its first start | start it once by hand in the folder, as the loop does: `claude --permission-mode bypassPermissions` |
| A check finds no `pytest`, or the wrong `python` | the agent runs in the environment of BMAD | a check that brings its own: `pixi run -e default pytest -q`, `uv run pytest -q`, `./mvnw verify` |
| A change to `bmad-agent-dev.toml` has no effect in the loop | the loop uses **bmad-build-auto** | change `bmad-build-auto.toml` |
| Tickets are `done`, and the tests are red | `[verify] commands` is empty or its name is misspelled | compare it with the table above |
| Each `bmad-loop init` changes `.claude/settings.json` | its hooks hold the path of one machine | the profile under [The loop](#the-loop) |
| Test Architect is at 4.11 | the environment holds an older Node.js | an environment of its own |
| A skill works for one person and not for another | a skill in the home folder hides the one of the project | keep BMAD in one of the two places |
| On Windows, Claude Code finds no skills in a clone | its skill folder holds links, and git for Windows can write a link as a text file | commit the skills of an install with `--copy`, or turn on Developer Mode and `core.symlinks` before the clone |
| `bmad-agent-dev`, `bmad-agent-po`, `bmad-code-review` and a few more stop without a network | they start with `uv run --no-cache`, which fetches a Python package each time | no setting for it; plan for a network or a package mirror |

## The optional modules

| Module | Its own setup | Writes | Know this |
|---|---|---|---|
| Skill Forge | `bmad setup skf`, then `/skf-init-forge` | `skills/`, `forge-data/`, `_bmad/_memory/`, which is yours | Set `ides` under `[modules.skf]` for an agent other than Claude Code. After an export, install the skill from `skills/`. It can offer to report a problem on its public GitHub page; `health_check_repo = ""` turns that off |
| Manticore | `mc-setup`, after `bmad setup` | `manticore/`, `[modules.manticore]` in `_bmad/custom/config.toml` | For a folder of its own, not a code repository. Its upgrade text says to remove `_bmad/` and `_bmad-output/`: do not, where other work is in them |
| Animotion | none; its first talk | films under `_bmad-output/`, settings in the home folder | `raw/` is ignored by git and holds the approved drawings |
| Holodeck Simulator | none | `holodeck/`, when you save | the saved visits are private talks: ignore the folder |
| Blender Cinematographer | none | `.blend` files and movies | Blender is a separate install |
| Creative, Founder | `bmad setup` | `creative/`, `company/` | part of the official install |

## How each statement was found

- **Run on 2027-01-01, in trial repositories on linux-64:** the files that setup, `bmad-loop init` and the install write; the personal hooks; the short policy, and the silence about a misspelled key; the `HALT` on a wrong key; the checks and their messages; a clone by a second person; the deletion of a file in `_bmad/scripts/`; the knowledge guide that `bmad` finds; Test Architect 4.11 beside Node.js 20.
- **Read in the source and the documents of each project that day, not run:** everything that an agent does, the meaning of Test Architect's verdicts, the loop's run itself, the Windows rows, and the optional modules' own setup.

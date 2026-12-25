---
sources:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/bootstrap.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py
  - docs/governance/machine-readiness.yaml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/session.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/machine_baseline.py
  - docs/governance/machine-baseline.toml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md
verified: 2026-12-25
---

# How to bootstrap a machine with steward

Use steward's bootstrap duties to check that a machine is ready for a kind of work, set up a checkout, wire your shell, and confirm a session is ready to work. For the walk-through of the readiness report, profile by profile, see [Onboard a machine](../tutorials/onboard-a-machine.md).

## When to use this

- You are on a new machine, or a machine that has not run PyForge before.
- You have a fresh clone and want to know it is healthy before you change anything.
- You are starting a session and want one verdict on its preconditions.
- A tool cannot find `pixi` or the repository root from your shell.

## When to skip this

- You only need a scratch worktree on a machine that already works. Use `pyforge steward workspace start`; see [Manage worktrees with BMAD](manage-worktrees-with-bmad.md).

:::note
**Prerequisites.** `pixi` must be installed for any of these to run, and a checkout must exist for all but the first clone. On a bare machine, [Onboard a machine](../tutorials/onboard-a-machine.md#step-0-prepare-a-bare-machine) Step 0 installs pixi, git and gh, clones the repository and signs gh in, each as the operator's step. Run from the repository root. The commands below use `-e pyforge-guild`, the session default environment, which carries steward.
:::

## The duties at a glance

| Duty | Writes? | What it does |
| --- | --- | --- |
| `steward init` | No | Reports whether the machine is ready, one verdict per profile (`desktop`, `container`, `pod`, `ocp`, `nkp`), each failing check with its remedy. |
| `steward shell-init` | No | Prints a shell snippet for `eval`. |
| `steward validate-fast` | No | The fast gate: the desktop software checks (`pixi`, `git`, `gh`), `environment.yaml` sync, a steward CLI smoke. |
| `steward session check` | No | One verdict over the eight session preconditions, and behind `pyforge.steward.machine_baseline` three advisory rows on this machine's own harness settings. |
| `steward setup` | Yes | Clones when the destination is missing, runs `pixi install`, installs the pre-commit hooks, renders this clone's untracked `.mcp.json`, and behind `pyforge.steward.machine_baseline` installs the machine baseline. `--dry-run` writes nothing. |
| `steward initrepo` | Yes | Scaffolds `pyforge.toml` when absent, materializes the environment, runs `validate-fast`. |

## Steps

### 1. Check that the machine is ready

```bash
pixi run -e pyforge-guild pyforge steward init
```

A bare `init` judges the `desktop` profile: a clone, the environments, the station CLIs, the tests and the full preflight. Its checks are rows of `docs/governance/machine-readiness.yaml`, and the report prints one line per check. Narrowed to the software checks, on a laptop where all three pass (exit `0`; the same laptop's full `init` exits `1`, so the verdict line says the run covered the software checks only and is not the profile's verdict):

```bash
pixi run -e pyforge-guild pyforge steward init --class software
```

```text
steward init: machine readiness on osx-arm64 (docs/governance/machine-readiness.yaml)
desktop - a clone, the environments, the station CLIs, the tests and the full preflight
  ok      pixi: pixi 0.85.0 (floor >= 0.85.0)
  ok      git: git 2.55.0
  ok      gh: gh 2.102.0
steward init: desktop READY (software checks only)
```

Since 2026-12-02 a software run also lists `tmux`, an advisory row (see Tips), so it never changes that verdict.

A check that is not ok prints its remedy as an exact command, marked `remedy (agent)` when a coding agent may run it and `remedy (operator)` when it is yours (an installer, a sign-in, a shell change). The pixi floor is read from the repository's own `requires-pixi` pin.

| Flag | Effect |
| --- | --- |
| `--profile NAME` | Judge another kind of work and the profiles it requires: `container`, `pod`, `ocp`, `nkp`, or `all`. Repeatable. |
| `--class CLASS` | Run only the checks of one class: `software`, `configuration`, `environment` or `usable`. The verdict line then reads `READY (<classes> checks only)`, and each `--json` profile's `classes` names them; only a run without `--class` is the profile's verdict. |
| `--deep` | Also run the deep checks: one throwaway `linux/amd64` container (it pulls one small image) and a cluster query. |
| `--list` | Print the profiles and checks. Probes nothing. |
| `--repo PATH` | Judge another checkout. |
| `--json` | Print the report as one JSON document. |

`init` installs nothing and writes nothing. A container engine is a `container` check, so desktop work needs none.

### 2. Set up the checkout

```bash
pixi run -e pyforge-guild pyforge steward setup --env pyforge-guild
```

`setup` clones the repository when `--dest` does not exist (from `--url`, which defaults to the local-recipes GitHub URL), runs `pixi install` for the environment, installs the pre-commit hooks, and renders this clone's `.mcp.json` for Claude Code from the one MCP manifest (`.agents/mcp/servers.toml`, through `scripts/mcp_manifest.py --write-local`; the file stays untracked; a `.mcp.json` it rendered and nobody edited is refreshed when the manifest moves, and any other is kept). `--dest` defaults to the current repository root.

`--env` defaults to `pyforge-guild`; the commands on this page pass it so the environment is on the line. `--env cfe` materializes the recipe-factory environment (about 1.9 GB) instead: use it only for recipe work.

:::caution
Do not run `setup` from a linked worktree: git hooks are shared with the primary checkout, so installing them there changes every worktree.
:::

The hook install sits behind the kill switch `pyforge.steward.setup_hooks`.

Behind the flag `pyforge.steward.machine_baseline` (off in production, on in staging and dev) `setup` also installs the machine baseline of `docs/governance/machine-baseline.toml`: it switches Claude Code's own commit and pull-request attribution off in your user settings, by the `attribution` setting Claude Code documents, and prints one line for each write. The baseline's other guards are not installed: a harness's folder trust for the checkout is reported with the operator's step, because `setup` never switches a security prompt off and never writes a harness's own trust state, and so is an attribution key the harness does not document. `--dry-run` runs no step and writes nothing: it lists what each step and the machine baseline would do, and the files it reads are only read. With the flag off, `setup` runs the steps above and nothing else.

### 3. Onboard the checkout

```bash
pixi run -e pyforge-guild pyforge steward initrepo --env pyforge-guild
```

`initrepo` writes a minimal `pyforge.toml` when the checkout has none, materializes the environment, then runs `validate-fast`. `--repo PATH` names another pixi project root. `--env` has the same `pyforge-guild` default as `setup`.

### 4. Confirm the checkout is green

```bash
pixi run -e pyforge-guild pyforge steward validate-fast --env pyforge-guild
```

`validate-fast` composes three checks: the desktop software checks of step 1 (`pixi` at its floor, `git`, `gh`; never a container engine; a missing tool prints the remedy its `desktop` row in `docs/governance/machine-readiness.yaml` names, the one `init` prints), that `environment.yaml` is in sync with `pixi.toml` (the same check as `steward provision --verify`), and a `steward --version` smoke in the named environment. Run it again whenever you want a quick answer to "is this checkout still usable?"

### 5. Wire your shell

```bash
eval "$(pixi run -e pyforge-guild pyforge steward shell-init)"
```

The snippet exports `PYFORGE_REPO_ROOT`, prepends `~/.pixi/bin` to `PATH`, and registers bash completion for `steward`. The completion offers every duty the parser registers: its word list is read from the parser when the snippet is printed, so `steward pr<Tab>` offers `provision` and `preflight`. It completes the console script `steward`, not `pyforge steward`, and only in bash. It is idempotent: evaluating it twice changes nothing more. `shell-init` itself sets nothing; it only prints. To keep the wiring, add the `eval` line to your shell profile yourself.

### 6. Check the session before you work

```bash
pixi run -e pyforge-guild pyforge steward session check
```

```text
steward session check: gate report
  ok   pixi-guild: .../.pixi/envs/pyforge-guild is materialized
  ok   bmad-method: no HARD/FAIL integrity findings (via `pixi run -e pyforge-guild bmad-drift-check`)
  FAIL gh-auth: You are not logged into any GitHub hosts. To log in, run: gh auth login
       remedy: gh auth login
  ...
steward session check: FAIL
```

The eight findings are `pixi-guild`, `bmad-method`, `token-kit`, `gh-auth`, `codegraph-index`, `ticket-store`, `scribe-recall` and `git-hooks` (the pre-commit, commit-msg and pre-push hooks, the same probe as `init`'s row `git-hooks`; its remedy is `steward setup`). Each failing one prints a `remedy:` line with the command to run. `--project SLUG` names the BMAD project, `pyforge-<station>`, whose initiative in the planning store `ticket-store` reads through `pyforge.core.ticket_tree`; without it the duty reads `BMAD_ACTIVE_PROJECT` alone (the retired active-project marker file is not read) and checks nothing when that is unset. Add `--json` for a machine-readable report. Behind the flag `pyforge.steward.machine_baseline`, three advisory rows follow them: `machine-allows`, `machine-guards` and `machine-only-denials` compare this machine's own harness settings with the repository's policy (see [Configure your coding agent](configure-your-coding-agent.md#your-machines-own-settings-against-the-repositorys-policy)); they print as `WARN` with each finding listed and never change the exit code, and `session check` only reads the files it names.

## How to tell it worked

| Exit | Meaning |
| --- | --- |
| `0` | The duty ran and reported ok. For `init`: every profile you asked for is ready. |
| `1` | The duty ran and reported not ok: a check or precondition failed, or an `init` profile is unsupported on this platform. |
| `2` | A usage error (an unknown `init` profile or class, also beside `all`), or a kill switch that is off. |
| `3` | `init` could not judge: `docs/governance/machine-readiness.yaml` is missing or breaks its schema. |
| `70` | An internal error. A crash is never reported as `1`. |

A machine is ready for desktop work when `init`, `validate-fast` and `session check` each exit `0`. For container or pod work, `init --profile container` or `init --profile pod` must exit `0` too. Read the exit code directly (`echo $?`), never through a pipe.

## Tips

- `setup` and `initrepo` were not executed for this page; their behaviour is taken from the station contract and `--help`. `init` (every profile) and `validate-fast` were run on 2026-11-25; `validate-fast` exited `0` on a laptop with no container engine.
- A failing `gh-auth` also means GitHub probes elsewhere may fail open. Fix it before you trust a drift verdict.
- `tmpdir-on-disk` fails when the temporary directory (`TMPDIR`, else `TEMP` or `TMP`, else `/tmp`) is on tmpfs or ramfs. Its remedy is yours to run as an agent: `mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && export TMPDIR="$HOME/.cache/pyforge-preflight-tmp"`. `pr-preflight` already puts its own scratch there when `TMPDIR` is unset or on tmpfs; the export also covers the commands you run yourself. A tmpfs `/tmp` failed a preflight lane on 2026-11-29 and started a run of skipped pushes. Checked on 2026-11-30 with `TMPDIR=/dev/shm`: the row reads `fail`, naming `/dev/shm` as tmpfs.
- `hook-python` runs the session hook's own imports and parse with the `python3` on `PATH`. The hook needs Python 3.11 or newer (for `tomllib`). With an older one, the hook exits `2` with a one-line message, so every guarded tool call stops until you install a newer `python3` and put it first on `PATH`.
- Seven more `desktop` checks, added from 2026-12-02, are advisory: each reports, and none changes the verdict or the exit code. Each reads by presence and never prints a value it checks. `tool-entry-in-factory-env` (since 2026-12-03): no MCP entry of your `~/.claude.json` runs a command under `.pixi/envs/local-recipes`, the operator's lab environment, which nothing tracked runs in; it names an entry and never prints its command, and re-pointing the entry is yours (`claude mcp list`). `claude-instruction-mode`: Claude Code loads nested `AGENTS.md` files (see [How to configure your coding agent](configure-your-coding-agent.md)). `mcp-conda-forge-server`: the `cfe` environment the tracked MCP configs launch `conda_forge_server` in; `WARN` (`blocked` in `--json`) until that environment is installed. `cfe-data`: this checkout's conda-forge-expert data set, about 13 GB. `gh-token`: `GH_TOKEN` in the environment or in `.env.github`. `loop-homes`: the loop-home root (`BMAD_LOOP_HOME_ROOT`, else `~/.bmad-loops`), which only `marshal factory dispatch` and `spin` need. `tmux`: only `marshal factory spin`, which is parked (`MRS-SPIN-019`), needs it; `n/a` on Windows. A command check stopped by a signal says `killed by signal <n>` and prints none of its output. Checked on 2026-12-02 on linux-64: `gh-token` was `WARN` and the other five `ok`.
- The full laptop install, with every station, is `pixi install -e pyforge-foundry-full`; [`environments.md`](../reference/environments.md) lists what each environment carries.
- Every flag and exit code is a row of the station contract, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`.

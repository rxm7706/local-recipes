---
sources:
  - .gemini/settings.json
  - GEMINI.md
  - .agents/hooks.json
  - .agents/mcp_config.json
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml
verified: 2026-12-21
---

# Antigravity developer startup

Use the Antigravity CLI (`agy`) to open an agent session on this repository that starts from the same contract as every other coding agent here. Antigravity is a supported harness: the repository wires it through checked-in files, and you set nothing per machine.

## When to Use This

- You are starting your first Antigravity or Gemini CLI session in this checkout.
- A session does not seem to know the rules in `AGENTS.md`.
- You need the `agy` flags for a one-shot prompt, a reasoning effort or a permission mode.

:::note[Prerequisites]
- The Antigravity CLI installed and on `PATH`. This repository does not install it and no pixi environment carries it.
- A checkout of this repository. Work in your own worktree and land through a PR, as `AGENTS.md` § *Trunk, worktrees, PRs* says.
:::

## What this repository wires

| File | What it does |
| --- | --- |
| `AGENTS.md` | The one cross-tool contract. Every rule an agent follows here is in it. |
| `.gemini/settings.json` | Sets `context.fileName` to `["AGENTS.md", "GEMINI.md"]`, so Gemini CLI and Antigravity load `AGENTS.md` first. Without it they never read `AGENTS.md`. |
| `GEMINI.md` | The Gemini-only addendum. It points back at `AGENTS.md` and must not repeat it. Its last two lines import the team-memory index, so a session starts with the index in context: `@./.agents/memory/MEMORY.md` for Gemini CLI and `@[Team memory index](.agents/memory/MEMORY.md)` for Antigravity, whose rules inline a file only through a bracketed-label include. `scripts/harness_projection.py` checks both lines. |
| `.agents/hooks.json` | Registers the session hook, `.agents/hooks/pre-shell.py`, as `pyforge-session-guardrails` on `PreToolUse` for `run_command`, `write_file`, `edit_file` and `call_mcp_tool`, and its matcher also names `agy`'s model-facing `sed_file`, `notebook_edit`, `send_command_input` and `notebook_execution`, whose hook-facing names are unverified. `agy -p "/hooks"` lists it `enabled`. |
| `.agents/mcp_config.json` | Gives `agy` the repository's MCP server, `conda_forge_server`, launched with `pixi run --frozen -e cfe python .agents/mcp/conda_forge_server.py` from the repository root. It is rendered from `.agents/mcp/servers.toml` by `scripts/mcp_manifest.py`, never edited by hand. The first launch materializes the `cfe` recipe-factory environment (about 1.9 GB). |

[How to configure your coding agent](configure-your-coding-agent.md) covers the other harnesses.

:::note[The session hook denies here]
The session hook denies the calls `AGENTS.md` § *Session guardrails* lists in Antigravity too, answering in Antigravity's own deny shape; a call on one of those four tools whose arguments it cannot read is denied, naming the hook. A call that reaches the hook as `sed_file`, `notebook_edit`, `send_command_input` or `notebook_execution` is read (its `Path` or `CommandLine`) or denied as not yet verified; `agy` may send those tools under other names, which pass unexamined until a live capture verifies them (`DW-steward-158-2-review-2026-12-02-1`). Use `write_file`, `edit_file` or `run_command` instead. A live `agy` 1.5.22 session was denied a governed write, a `pixi add` and a `conda_forge_server` submission without `dry_run` (steward Story 158.2). Gemini CLI still has no verified deny surface: there the rules stay instruction-only.
:::

## Steps

### 1. Check the CLI

```bash
agy --version
```

On 2026-11-18 this printed `1.5.10` on the operator's macOS laptop.

### 2. Start a session from the repository root

```bash
cd <your worktree of this repository>
agy
```

Start from the root so the checked-in `.gemini/settings.json` is the project's settings file.

### 3. Confirm the contract loaded

In `agy`, ask the session which hubs the team-memory index lists and which pixi environment is the session default, before it has read any file. Hub names from `.agents/memory/MEMORY.md` and the answer `pyforge-guild` show that `AGENTS.md` and the index are in context; if the hubs are missing, check the two import lines at the end of `GEMINI.md`. `/memory` is a Gemini CLI command; the one Antigravity page read for this repository, the Rules page (read 2026-12-19), does not name it, and its slash-command pages were not read, so whether `agy` has that command is not verified. In Gemini CLI, run `/memory show`: both `AGENTS.md` and `GEMINI.md` must appear, and the team-memory index after `GEMINI.md`'s own text. After you edit either file, run `/memory reload` there.

### 4. Close the session

Before you end a session, run `scribe capture`, the session-close step for every harness (`AGENTS.md` § *Team memory*).

## CLI flags and subcommands

From `agy --help` in `1.5.10`, checked 2026-11-18. The table lists the ones this page's readers reach for; `agy --help` prints them all.

| Form | What it does |
| --- | --- |
| `agy -p "<prompt>"` (`--print`) | Runs one prompt without the interactive session and prints the response. |
| `agy -i "<prompt>"` (`--prompt-interactive`) | Runs an initial prompt, then continues the session. |
| `agy -c` (`--continue`) | Continues the most recent conversation. |
| `agy --effort <level>` | Sets reasoning effort: `low`, `medium`, `high`, `xhigh` or `max`. |
| `agy --mode <mode>` | Sets the execution mode: `accept-edits`, `auto` or `plan`. |
| `agy --model <model>` | Chooses the model for the session. |
| `agy --add-dir <dir>` | Adds a directory to the workspace; repeatable. |
| `agy --sandbox` | Runs with terminal restrictions enabled. |
| `agy --settings <json or path>` | Applies settings for this session only; never saved. |
| `agy models` | Lists available models. |
| `agy agents` | Lists available agents. |
| `agy plugin list` | Lists installed plugins. |
| `agy mcp` | Manages MCP servers (add, remove, list, enable, disable). |
| `agy changelog` | Shows the changelog and release notes. |
| `agy update` | Updates the CLI. |

:::caution
`--dangerously-skip-permissions` approves every tool request without asking. With it, the session hook is all that stands between a call and its effect, and the hook denies only the calls `AGENTS.md` § *Session guardrails* lists. Marshal's Antigravity dispatch passes it, in a worktree of its own; in your own session, leave it off.
:::

## What You Get

A session whose context holds `AGENTS.md`, `GEMINI.md` and the team-memory index, shown in `agy` by asking which hubs the index lists and in Gemini CLI by `/memory show`. From there the agent works under the same Dream-first workflow, tier rules and pre-PR checklist as any other harness.

## Vendor notes as of 2026-08-23, not verified by this repository

One operator recorded the notes below on a Linux workstation on 2026-08-23. Nothing in this repository can check them, and they change with Antigravity releases. Treat them as a starting point and confirm against the vendor's own documentation.

**Surfaces.** The platform has three surfaces that share one agent engine: the CLI (`agy`), a desktop application for agent management and scheduled tasks, and an IDE built on VS Code. The CLI carries its own `1.x` version number, separate from the "Antigravity 2.0" platform name.

**Launch commands and paths on that workstation.** The desktop app started with `antigravity &` and the IDE with `antigravity-ide . &`. The CLI was at `~/.local/bin/agy`, the desktop and IDE executables under `/usr/local/bin/`, and the global configuration under `~/.gemini/`.

**Models.** `agy models` listed Gemini 3.7 Flash, 3.6 Flash, 3.5 Flash and 3.1 Pro; Claude Sonnet 4.6 and Opus 4.6 (Thinking); and GPT-OSS 120B. Run `agy models` for today's list.

**Quota.** Usage drew on two rolling 5-hour pools, one for Gemini models and one for Claude and GPT models, under a weekly cap. `agy -p "/quota"` showed the pools and `agy -p "/credits"` the credit balance. Because the pools are separate, switching between a Gemini and a Claude model spread the load.

**Upgrades.** Plan upgrades and compute credits were sold at `https://antigravity.google/g1-upgrade`.

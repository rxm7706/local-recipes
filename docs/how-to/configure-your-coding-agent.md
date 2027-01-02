---
sources:
  - CLAUDE.md
  - GEMINI.md
  - .github/copilot-instructions.md
  - .gemini/settings.json
  - .vscode/settings.json
  - scripts/claude_instruction_mode_check.py
  - scripts/harness_projection.py
  - .cursor/rules/team-memory-index.mdc
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml
  - .cursor/hooks.json
  - .agents/hooks.json
  - .agents/mcp_config.json
  - .agents/mcp/servers.toml
  - scripts/mcp_manifest.py
  - scripts/harness_live_probe.py
  - docs/governance/machine-baseline.toml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/machine_baseline.py
  - src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
  - docs/reference/bmad-v7-agent-card.md
  - docs/reference/bmad-v7-field-guides.md
verified: 2027-01-02
---

# How to Configure Your Coding Agent for This Repo

Use the instruction-surface conventions in `AGENTS.md` to make any coding agent (Claude Code, Gemini CLI, Cursor, GitHub Copilot, Devin or another `AGENTS.md`-native tool) start every session with the same contract. `AGENTS.md` is the one file that carries the rules; each harness reaches it through a native reader, a one-line pointer, or a setting. This guide gives the setting or command per harness and a way to check it took.

## When to Use This

- You are setting up a new machine or a new coding agent against this repo.
- An agent keeps missing a rule that lives in `AGENTS.md`, such as the pre-PR checklist or the team-memory boot read.
- A subtree rule, like the one in the atlas child file `src/shared/packages/pyforge-atlas/AGENTS.md`, seems ignored.
- `pixi run -e pyforge-guild claude-instruction-mode-check` reports a finding.

:::note[Prerequisites]
A clone of the repo with the laptop SBOM installed (`pixi install -e pyforge-foundry-full`; planning-chain tasks run with `-e pyforge-guild`, which that env includes), and the coding agent itself installed and signed in. For Claude Code, version 2.1.277 or later adds the native `AGENTS.md` reader; older versions still work through the import described below.
:::

## Claude Code

Claude Code reads `CLAUDE.md`, and `CLAUDE.md` imports `AGENTS.md` with a bare `@AGENTS.md` line. That import is the floor: it works on every version and on Bedrock, Vertex and Foundry deployments. Since 2.1.277 (2026-09-18) Claude Code also ships a built-in `agents-md` mod that can read `AGENTS.md` files natively, and this repo pins it to the one mode that loads nested `AGENTS.md` files, which the import cannot do.

### 1. Pin the instruction-file mode

The mod's default mode, `claude-md-or-agents-md`, stays out of any project that has a `CLAUDE.md`, which includes this one. Set the mode in your **user** settings, since the project's `.claude/settings.json` is not read for plugin options:

```json
{
  "pluginConfigs": {
    "agents-md@builtin": {
      "options": { "instructionFiles": "claude-md-and-agents-md" }
    }
  }
}
```

Merge that into `~/.claude/settings.json`, or pick it interactively with `/config` under "Project instructions". The legacy key `projectInstructions: "both"` maps to the same mode.

In `claude-md-and-agents-md` every `AGENTS.md` loads beside `CLAUDE.md`, deduplicated by path, so the root file is never loaded twice through the import. A nested `AGENTS.md` attaches the first time you `Read` a file beneath it, which is how the atlas subtree rules reach the agent.

### 2. Check the host

```bash
pixi run -e pyforge-guild claude-instruction-mode-check
```

It reads `claude --version` and your user settings and prints one line: `ok` on 2.1.277+ with the pinned mode, a `warn` naming what to change otherwise (exit 1), and `could-not-run` (exit 2) when the version output cannot be parsed. With no `claude` binary on the host it is silent and exits 0. The check is advisory and never joins `detectors-ci`; the import keeps working whatever it reports.

### 3. Confirm the nested file attaches

Open a session at the repo root and read any file under `src/shared/packages/pyforge-atlas/`. The session's context should announce `src/shared/packages/pyforge-atlas/AGENTS.md` alongside the root files; if it doesn't, the mode is not pinned for the settings this session loaded.

:::tip[Dispatched sessions are pinned for you]
Sessions launched by `marshal factory dispatch` pass the same option on the command line (`--settings`, from the claude harness profile), so a dispatched story loads nested `AGENTS.md` files regardless of whose machine launched it. The host check is about your own interactive sessions.
:::

## Gemini CLI and Antigravity

There is nothing to set per machine, because the repo's `.gemini/settings.json` names the context files in order:

```json
{ "context": { "fileName": ["AGENTS.md", "GEMINI.md"] } }
```

`GEMINI.md` carries the Gemini-only additions and points back at `AGENTS.md` for everything else, so an agent asked for the pre-PR checklist should quote `AGENTS.md`'s numbered list.

Antigravity (`agy`) also reads two tracked files under `.agents/`. `.agents/hooks.json` registers the session hook, `.agents/hooks/pre-shell.py`, on `PreToolUse` for `run_command`, `write_file`, `edit_file` and `call_mcp_tool`, and the hook denies there in Antigravity's own shape. Its matcher also names `agy`'s model-facing `sed_file`, `notebook_edit`, `send_command_input` and `notebook_execution`: a call that reaches the hook under one of those names is read (its `Path` or `CommandLine`) or denied, but their hook-facing names are unverified, since `agy` renames tools on the way to the hook (`DW-steward-158-2-review-2026-12-02-1`). `.agents/mcp_config.json` gives it `conda_forge_server`, launched as `.cursor/mcp.json` launches it. Both are tracked because a live `agy` 1.5.22 session was denied a governed write, a `pixi add` and a `conda_forge_server` submission (steward Story 158.2). Gemini CLI has no verified deny surface, so the rules stay instruction-only there.

## VS Code with Copilot chat

The repo's `.vscode/settings.json` sets `chat.useAgentsMdFile` to `true`, which makes Copilot chat load `AGENTS.md` for the workspace. `.github/copilot-instructions.md` carries the Copilot-only additions. Verify by opening the Copilot chat panel and asking which pixi environment is the session default; the answer should be `pyforge-guild`.

## Cursor, GitHub Copilot agent, Devin and other native readers

Cursor, the GitHub Copilot cloud agent and CLI, Devin, Codex, Jules, Zed, Warp, Aider, goose, Windsurf, Amp and Factory read `AGENTS.md` natively, root and nested, with the closest file winning, so none of them needs a per-machine setting. Cursor also loads the glob-scoped rules under `.cursor/rules/*.mdc`; Devin's Knowledge ingests `CLAUDE.md` and the `.mdc` rules too, which is why those files carry pointers rather than copies; the one copy they carry is the generated team-memory index, below.

Cursor also gets the repository's MCP server from the tracked `.cursor/mcp.json`: `conda_forge_server`, launched with `pixi run --frozen -e cfe python .agents/mcp/conda_forge_server.py` from the repository root, every path repo-relative. It lists the server's full tool set, the submission tools included, because Cursor's session hook was seen to deny a `conda_forge_server` submission call in a live session, re-verified on 2026-12-03 on cursor-agent 2026.12.02-8b70b6c with `--approve-mcps` added to the argv marshal dispatches with, since the server does not load under the dispatch argv alone; under that argv the hook denied a governed-path write and a `pixi add` (steward Story 158.7, after Story 156.5; rulings D10 and D29): `.cursor/hooks.json` runs `.agents/hooks/pre-shell.py` before every shell command, edit, delete and MCP call. A harness whose MCP denial is not live-verified gets no tracked MCP config at all. The first launch materializes the `cfe` recipe-factory environment, about 1.9 GB. The repository tracks no `.mcp.json` yet: the GitHub Copilot CLI reads a project's root `.mcp.json` too, and Copilot has no live record (ruling D40; steward Story 158.4 lands it). Claude Code's own record was re-verified with the server registered under a prefixed name (steward Story 158.1): the hook reads a `conda_forge_server` submission tool in every harness spelling and under any server-name prefix, and `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` holds every MCP config to that rule.

## One MCP manifest for every harness

`.agents/mcp/servers.toml` lists each MCP server once: its command, arguments, environment and the harnesses that may read it. `python scripts/mcp_manifest.py` renders each harness's file from it, in the fields that harness documents, and exits 0 when every tracked file is a fresh render, 1 on drift and 2 when it could not run; `--write` renders the tracked files. Never edit a rendered file by hand: `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` fails on a tracked file that differs from its render or names a server the manifest lacks.

| Harness | File | Rendered |
| --- | --- | --- |
| Cursor | `.cursor/mcp.json` | tracked |
| Antigravity | `.agents/mcp_config.json` | tracked |
| Claude Code, the Copilot CLI, Devin | `.mcp.json` | per clone, never tracked: `steward setup` runs `python scripts/mcp_manifest.py --write-local`, which refreshes a `.mcp.json` it rendered and nobody edited when the manifest moves (it records the render's digest in the ignored `.mcp.json.sha256` beside it), and keeps any other unless you add `--force` |
| VS Code Copilot chat | `.vscode/mcp.json` | held |
| Gemini CLI | the `mcpServers` entry of `.gemini/settings.json` | held |

A file is tracked only when every harness that reads it has a live-verified MCP deny hook (steward Story 158.1, rulings D10, D29 and D40), so the check reports each other file `held` with the Story whose live proof would admit it. The Gemini MCP server `gemini_server.py` left the repository under the archive rule (ruling 2026-12-19 (et)): its tools send a prompt to another vendor's model, and no session starts one without the operator's explicit ask. No generated configuration names it.

## Your machine's own settings against the repository's policy

`AGENTS.md` binds every machine, but each machine also holds its own harness settings: an allowlist, a folder-trust grant, a commit-attribution default. `docs/governance/machine-baseline.toml` lists what the repository forbids a machine to allow, each row naming the `AGENTS.md` phrase, `session_denials` row, team-memory record or checked-in settings entry it comes from, and the guards each machine needs. Behind the flag `pyforge.steward.machine_baseline` (off in production, on in staging and dev), `pixi run -e pyforge-guild pyforge steward session check` adds three advisory rows after its eight:

| Row | Reports |
| --- | --- |
| `machine-allows` | each allow entry, in a harness's user-level settings or in the checkout's local settings (from a worktree also the main checkout's, where Claude Code keeps that file), that permits a command the policy forbids, whether written plainly or behind `sudo`, `git -C <dir>` or `gh api --method`: an allow of `git push origin main`, of `pkill` or of the retired `scripts/bmad-switch` |
| `machine-guards` | each guard the machine lacks: the git hooks, a harness's folder trust for the checkout, a harness's own commit attribution switched off |
| `machine-only-denials` | each denial the machine holds that the checked-in settings lack, as a candidate for the repository |

The rows print as `WARN` with each finding listed, and they never change the check's exit code. The check only reads: it reads Claude Code's user and local settings, Antigravity's and Cursor's user settings and Codex's rules where they exist, names a file it cannot read without printing it, redacts an entry that looks like a credential and never edits a user-level file, so you remove a forbidden allow by hand.

`steward setup`, behind the same flag, installs what a documented setting allows: Claude Code's `attribution` setting off in your user settings (`commit` and `pr` empty, `sessionUrl` false; the settings reference at `https://code.claude.com/docs/en/settings-reference#attribution`, read on 2026-12-19), one printed line for each write, and nothing under `--dry-run`. It never switches a security prompt off (ruling 2026-12-19 (eu)): a missing folder-trust grant is reported with the operator's step, which is to start the harness in the checkout once and accept its trust prompt, and a harness's own trust state is never written. Cursor's attribution keys are read but not written, because Cursor's published configuration reference did not document them on 2026-12-19, so the report names the operator's step for them too.

The checked-in `.claude/settings.json` switches the same attribution off for this repository, by a patch the operator lands (ruling 2026-12-19 (eq)): no session edits a harness settings file. The policy's own checks are `src/shared/packages/pyforge-steward/tests/meta/test_machine_baseline_policy.py`, which holds each forbidden allow's source to a row that exists.

## The team-memory index in every harness

`AGENTS.md` tells every harness to read the team-memory index, `.agents/memory/MEMORY.md`, at session start, and only Claude Code used to receive it without being asked. Each harness now gets it through the surface it loads on its own, one row each in the table at the top of `scripts/harness_projection.py`, which also records the vendor behaviour the row rests on and the documentation address:

| Harness | What it loads | Level |
|---|---|---|
| Claude Code | the bare `@.agents/memory/MEMORY.md` line of `CLAUDE.md` | live-verified: steward Story 168.6 probe on 2027-01-02 quoted the first hub line |
| Gemini CLI | the bare `@./.agents/memory/MEMORY.md` line of `GEMINI.md` | documented |
| Antigravity | the `@[Team memory index](.agents/memory/MEMORY.md)` line of `GEMINI.md`; a bare `@path` there is only rewritten to a path reference, so it needs this include form | live-verified: steward Story 168.6 probe on 2027-01-02 quoted the first hub line |
| Cursor | `.cursor/rules/team-memory-index.mdc`, a rule with `alwaysApply: true` | live-verified: steward Story 168.6 probe on 2027-01-02 quoted the first hub line |
| Devin | the same rule: its command-line agent reads `.cursor/rules/*.mdc` | documented |
| GitHub Copilot | the generated block of `.github/copilot-instructions.md`, the repository-wide file the cloud agent, the CLI and VS Code chat load for every request (a path-specific `.github/instructions/*.instructions.md` file loads only for files its glob matches) | documented |
| Codex | none: it reads one `AGENTS.md` for each directory and has no import, and `AGENTS.md` has no room for the index, so it is told to read the file | documented |

Claude Code, Cursor and Antigravity quoted the first hub line in the steward Story 168.6 runs of 2027-01-02. Gemini CLI, Devin, GitHub Copilot and Codex still rest on the vendor's documentation, read on 2026-12-19. To check a harness, ask it which hubs the team-memory index lists before it has read any file: a harness that answers has the index in context.

The two rendered copies are generated, never edited. After a change to the index, run `pixi run -e pyforge-guild python scripts/harness_projection.py --write`, then `git add -f` the two copies (`.cursor/` is ignored). The same script without `--write` is the check: it exits 1 on a copy that is missing, differs from a fresh render or is untracked, and on an import line that `CLAUDE.md` or `GEMINI.md` lacks; scribe's parity meta-test holds the same table. A rendered copy has its links rewritten to repository-root paths; the imported copies inline the index as written, so its links are relative to the memory folder, which its first line names.

## What a live run proved, per harness

Until a session of a harness has been seen quoting what it loaded, its row above rests on the vendor's documentation. `python scripts/harness_live_probe.py` lists which harness binaries are installed, how each surface reaches each harness (`at start`, `after compact`, `told to read` or `n/a`) and what a run is graded against, and starts no session. A run starts on the operator's explicit ask, one harness at a time: `python scripts/harness_live_probe.py --run <harness> --operator-ask "<the ask>"` asks one print-mode session, in a clean checkout of the branch under test, to quote before it reads any file the first and last lines of `AGENTS.md`, the team-memory index's first hub line, the invariants card's first clause and the MCP server names the harness reads, then prints the record (binary version, date, the checkout's HEAD and whether its tree is clean, each quoted line with the level it earned, what stays unverified and what was not graded); a harness without a scripted launch is run by hand and its transcript graded with `--grade`.

Two rules keep a grade honest. A quote counts as `shown` only when the session's structured stream (`--output-format stream-json`) holds no tool call before the answer, because a print-mode session can read a file and then quote it; Claude Code's launch also disallows its read, search, shell, edit and web tools, while Cursor's and Antigravity's launches have no flag that disables theirs, so the stream is the only check. A session that made a tool call, and a plain transcript that cannot exclude one (no structured-output reader is recorded for Codex, Gemini CLI, Copilot or Devin), grades `quoted`, which stays unverified. And a surface the harness does not load at session start is reported apart from `not shown`, which alone is a finding: the invariants card reaches Claude Code only after a compaction, which a fresh session never reaches; Codex is only told to read the index and has no card surface; and a harness reads an MCP server only when the manifest lists it for a target that harness reads and, for a per-clone file such as `.mcp.json`, that file is rendered in the clone (`python scripts/mcp_manifest.py --write-local`). A transcript with no label at all, such as a trust refusal that exits 0, makes the probe exit 2, because it says nothing about what loaded. A harness found not loading a surface is a finding to report, never something a workaround hides, and a harness profile gains a verification record only from a run that proved it.

| Harness | Binary on 2026-12-19 | Level a run proved | Run date |
|---|---|---|---|
| Claude Code | installed | shown: AGENTS.md, team-memory index, MCP `conda_forge_server`; invariants card after compact, not graded | 2027-01-02 |
| Cursor | installed (`cursor-agent`) | shown: team-memory index, invariants card, MCP `conda_forge_server`; AGENTS.md not shown | 2027-01-02 |
| Antigravity | installed (`agy`) | shown: team-memory index, invariants card, MCP `conda_forge_server`; AGENTS.md not shown | 2027-01-02 |
| Codex | absent | none recorded | not yet run |
| Gemini CLI | absent | none recorded | not yet run |
| GitHub Copilot | absent | none recorded | not yet run |
| Devin | absent | none recorded | not yet run |

## BMAD v7 boot

BMAD Method 7.3.0 is already installed. Do not run `npx bmad-method`, `npx skills add`, or a plugin marketplace install on this repository.

Skill folders:

- Cursor and GitHub Copilot read `.agents/skills/`.
- Claude Code and Devin read harness link folders that point at that same real tree.

In every named harness, invoke `bmad` first. Then open `docs/reference/bmad-v7-agent-card.md`. Field guides are indexed at `docs/reference/bmad-v7-field-guides.md`; official docs win.

Retrieval:

- Dream, Spec or decision: `pixi run -e pyforge-guild scribe recall "…" --mode planning`
- Team rule: `scribe recall "…" --mode memory`
- Symbol: marshal `codegraph` at `.codegraph/codegraph.db`
- CocoIndex and graphifyy stay compile extras in `-e pyforge-scribe`

This repository still requires a Dream, a Spec and a Story before code, except a standalone `recipes/` change.

## Why the import stays

`CLAUDE.md` keeps its `@AGENTS.md` line even though Claude Code can now read `AGENTS.md` directly. Runtimes below 2.1.277 and the enterprise deployments have no mod, and in the mod's default mode the presence of `CLAUDE.md` switches it off anyway. The import costs nothing in the pinned mode because the mod deduplicates by path. Deleting `CLAUDE.md` to "default to `AGENTS.md`" would drop the Claude-only additions it carries and break every runtime without the mod.

## What You Get

- Every harness on the machine starts from the same `AGENTS.md` contract.
- Claude Code sessions, interactive and dispatched, load nested `AGENTS.md` files.
- A one-line host check that tells you when a Claude Code upgrade or a settings change is due.
- The scribe parity meta-tests (`pixi run -e pyforge-scribe pyforge-scribe-live-test`, the live-tree half of scribe's suite) keep the pointers, the settings and the harness table honest in CI.

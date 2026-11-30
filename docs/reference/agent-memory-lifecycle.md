---
sources:
  - .claude/memory/README.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py
  - CLAUDE.md
verified: 2026-11-29
---

# Agent Memory Lifecycle

This reference describes the team memory schema and the `scribe capture` promotion workflow. It is intended for Agentic Framework Builders configuring Claude Code, Gemini, or custom loops against the PyForge repository.

## Two memory layers
Agentic frameworks such as Claude Code save contextual facts to a private, operator-bound auto-memory (e.g., `~/.claude/projects/<encoded-path>/memory/`). That layer is per-user: a fact learned by one agent there is invisible to every other agent, worktree and contributor.

PyForge adds a **team** layer on top of it, not in place of it. The checked-in `.claude/memory/MEMORY.md` index is imported into every session's context (the bare `@.claude/memory/MEMORY.md` line in `CLAUDE.md`), and it lists hubs that the session opens on demand, so anything that passes the team-relevance test in `.claude/memory/README.md` belongs there; purely personal preferences stay in auto-memory.

## The `.claude/memory/` Schema
Team-relevant architectural decisions, failure-mode traps, and reference facts are recorded in the shared team memory at `.claude/memory/`, curated by the Scribe station.

Each entry is one markdown file at `.claude/memory/<type>/<slug>.md` with YAML frontmatter (`name`, `description`, and `type` nested under `metadata:`, mirroring the live auto-memory shape). The index has two tiers (spec-pyforge-scribe CAP-36): `MEMORY.md` lists one line per hub, each saying when to read it, and each hub at `.claude/memory/hubs/<name>.md` lists one line per record under `## Entries`. Every record is linked from exactly one hub. `MEMORY.md` stays within 60 lines because every session pays for it in tokens; Claude Code truncates only its own auto-memory `MEMORY.md` (200 lines or 25 KB), never an `@` import. A landing receipt or a "traps met" episode is not a record: git, the ledger and the story spec hold it. Pruning moves a record with `git mv` to `archive/.claude/memory/<type>/` under git review.

### Fact Categories
- **`feedback/`**: Lessons learned from failures (e.g., "Read a detector's exit code directly, never through a pipe").
- **`project/`**: Operator rulings still in force and operator-only open asks (e.g., "a test-only CFE fix still takes the full chain").
- **`reference/`**: Durable facts about the environment and its tools (e.g., "the fleet landing-pass liveness check is `bmad-loop status <run_id> --json`").

## The `scribe capture` Workflow

When an agent learns a team-relevant fact or a decision is made, record it through the Scribe station rather than editing the index by hand. `scribe` runs from the `pyforge-guild` session default (scribe Story 19.2):

```bash
pixi run -e pyforge-guild scribe capture --type <feedback|project|reference> --text "Your fact here" --description "<the rule, at most 120 characters>" [--hub <name>]
```

The record's index line goes to the hub `--hub` names, or to its type's own hub (`hubs/feedback.md`, `hubs/project.md`, `hubs/reference.md`); an unknown hub exits 2 and writes nothing. `--description` is the line the hub shows; without it capture uses the start of `--text`, and a blank or over-long one exits 2. Capture never writes `MEMORY.md`; a new hub is a hand edit with its `MEMORY.md` line.

### Promoting Auto-Memory
If a useful fact is trapped in a user's local auto-memory, propose its promotion to the team layer:
```bash
pixi run -e pyforge-guild scribe capture --promote
```
This scans the user-local auto-memory, classifies each entry, and proposes team-voice promotions — proposal-then-confirm, never a silent copy. `--transcripts` does the same over raw session transcripts, and `--source <path>` overrides the auto-detected directory for either.

### Recall
`scribe recall "<question>"` answers from the compiled graph with a resolvable citation, or reports no grounded coverage — it never invents an uncited answer. By default it leaves out code (AST) nodes; `--mode planning`, `--mode memory` or `--mode code` picks one surface (or `--kind` names the node kinds; the two are exclusive), and `--scope <slug>` limits it to one project. For a team decision, `AGENTS.md` names `--mode planning`. `scribe graph compile` rebuilds that graph from `.claude/memory/`, the Spec memlogs, git history, retros and CHANGELOGs; with its heavy extras it runs in `-e pyforge-scribe`.

To rebuild that graph every night, see [How to schedule the Scribe nightly compile](../how-to/schedule-the-scribe-nightly-compile.md).

## Integration Requirements for New Agents
If you are building a new agent loop to run against PyForge:
1. Load `.claude/memory/MEMORY.md` into the agent's context at session start (Claude Code gets it through the `CLAUDE.md` import; other harnesses must read it explicitly), and let the agent open a hub when its trigger fires. The rules file itself is a separate matter: `AGENTS.md` reaches Claude Code through `CLAUDE.md`'s `@AGENTS.md` import on every version, and natively on 2.1.277+ once the built-in `agents-md` mod is pinned to `claude-md-and-agents-md`; see [Configure your coding agent](../how-to/configure-your-coding-agent.md) for the per-harness setting.
2. Give the agent a shell capability that can invoke `scribe capture` for team-relevant findings, and `scribe recall` before re-deriving something the team may already know.
3. Close each session with the ritual `AGENTS.md` names for every harness: `scribe capture` and `marshal context advisory`.

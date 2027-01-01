---
sources:
  - .agents/memory/README.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/promote.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/promotion_lag.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/secret_scan.py
  - scripts/pre_push_preflight.sh
  - CLAUDE.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py
verified: 2027-01-01
---

# Agent Memory Lifecycle

This reference describes the team memory schema and the `scribe capture` promotion workflow. It is intended for Agentic Framework Builders configuring Claude Code, Gemini, or custom loops against the PyForge repository.

## Two memory layers
Agentic frameworks such as Claude Code save contextual facts to a private, operator-bound auto-memory (e.g., `~/.claude/projects/<encoded-path>/memory/`). That layer is per-user: a fact learned by one agent there is invisible to every other agent, worktree and contributor.

PyForge adds a **team** layer on top of it, not in place of it. The checked-in `.agents/memory/MEMORY.md` index is imported into every session's context (the bare `@.agents/memory/MEMORY.md` line in `CLAUDE.md`), and it lists hubs that the session opens on demand with `scribe hub <name>`, so anything that passes the team-relevance test in `.agents/memory/README.md` belongs there; purely personal preferences stay in auto-memory.

## The `.agents/memory/` Schema
Team-relevant architectural decisions, failure-mode traps, and reference facts are recorded in the shared team memory at `.agents/memory/`, curated by the Scribe station.

Each entry is one markdown file at `.agents/memory/<type>/<slug>.md` with YAML frontmatter (`name`, `description`, and `type` nested under `metadata:`, mirroring the live auto-memory shape). The index has two tiers (SCRIBE-CAP-36): `MEMORY.md` lists one line per hub, each saying when to read it, and `scribe hub <name>` prints that hub's listing derived from the records under `## Entries`. Every record is linked from exactly one hub. `MEMORY.md` stays within 60 lines because every session pays for it in tokens; Claude Code truncates only its own auto-memory `MEMORY.md` (200 lines or 25 KB), never an `@` import. A landing receipt or a "traps met" episode is not a record: git, the ledger and the story spec hold it. Pruning moves a record with `git mv` to `archive/.agents/memory/<type>/` under git review. A live rule never sends a session to an artifact the move to BMAD v7 retired (SCRIBE-CAP-38): `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` reads every `MEMORY.md` line, each hub file line, each derived hub-listing line and each record's description and *How to apply* against a closed list of retired names, beside a kept list that only shrinks and, since Story 44.9, holds only records kept as written (a ruling, or a rule held until the Tier-3 feed retires), each with its reason.

### Fact Categories
- **`feedback/`**: Lessons learned from failures (e.g., "Read a detector's exit code directly, never through a pipe").
- **`project/`**: Operator rulings still in force and operator-only open asks (e.g., "a test-only CFE fix still takes the full chain").
- **`reference/`**: Durable facts about the environment and its tools (e.g., "the fleet landing-pass liveness check is `bmad-loop status <run_id> --json`").

## The `scribe capture` Workflow

When an agent learns a team-relevant fact or a decision is made, record it through the Scribe station rather than editing the index by hand. `scribe` runs from the `pyforge-guild` session default (scribe Story 19.2):

```bash
pixi run -e pyforge-guild scribe capture --type <feedback|project|reference> --text "Your fact here" --description "<the rule, at most 120 characters>" [--hub <name>] [--enforcement "<tier> — <enforcer>"]
```

The record belongs to the hub `--hub` names, or to its type's own hub (`hubs/feedback.md`, `hubs/project.md`, `hubs/reference.md`); an unknown hub exits 2 and writes nothing. WHILE `pyforge.scribe.gate.bmad_estate` is on, a capture writes only that new record and `scribe hub <name>` derives the listing; WHILE the flag is off, capture still appends the hub line. `--description` is the line the hub shows; without it capture uses the start of `--text`, and a blank or over-long one exits 2. Capture never writes `MEMORY.md`; a new hub is a hand edit with its `MEMORY.md` line. A feedback record ends with one `Enforcement: <detector|hook|prose> — <enforcer>` line: `--enforcement` names the check or the session-hook denial row that enforces the rule, and without it capture writes `Enforcement: prose — <the record's description>`; a project or reference record carries the line only when one is given. A line already in `--text` is rewritten to that form; an invalid tier, two lines or a line beside `--enforcement` exits 2 and writes nothing, and a promotion checks every note's line before it writes any.

The checked-in tree is public, so a capture whose `--text` or `--description` holds a secret-shaped value (a token, a key, a password assignment or a private-key block) exits 2 before any write. The message names the pattern and the line, never the value. The patterns are steward's declared table, the one `steward keys audit --secrets` reads, plus a password-assignment pattern; scribe reads the table from steward's source rather than keeping a copy (`secret_scan.py`).

### Promoting Auto-Memory
If a useful fact is trapped in a user's local auto-memory, propose its promotion to the team layer. A reusable rule reaches team memory in the session that learns it (operator ruling 2026-12-19 (em)):
```bash
pixi run -e pyforge-guild scribe capture --promote
```
This scans the user-local auto-memory, classifies each entry, and proposes team-voice promotions — proposal-then-confirm, never a silent copy. It works from any worktree: every worktree of a repository shares one auto-memory folder, the one the primary checkout's path names, so the default source is derived from the primary checkout (`--source <path>` overrides it, for `--transcripts` too).

- **Classes.** An entry is `team-relevant`, `personal`, `already-promoted`, `stale`, `receipt` or `spent`. A `receipt` (its description, or most of its lines, says what merged, landed or closed) and a `spent` note (a project note whose own text marks its state finished, or a session handoff) are listed with the rule that fired and never proposed: git, the ledger and the story spec hold what landed. A note's author opts back in with `hub: <name>` or `promote: true` in its frontmatter; the proposal names the opt-out.
- **Hub.** Each team-relevant rule is filed under a topic hub: the one its frontmatter names (`hub: <name>`), else the hub whose `Read when:` line matches the note's words firmly (two of the hub's own words in the note's description or name), else its type's hub, which is where a thin match falls. The proposal shows the hub and why; add `hub: <name>` to the private note's frontmatter to file it elsewhere.
- **Secrets.** A note that holds a secret-shaped value refuses the whole promotion with exit 2 before the proposal is shown; nothing is written.
- **Stub.** A promoted note is rewritten to a pointer stub that keeps its original body below the pointer line.

`scribe capture --transcripts` does the same over raw session transcripts (a candidate that holds a secret is left out with a warning, since a transcript is never edited).

### How long a rule waits
`scribe promotion-lag` (the pixi task `scribe-promotion-lag`) lists the private notes a promotion would propose and their age in days, oldest first. It also counts the notes it left out as `receipt` or `spent`, and names a note it cannot read and skips it. It is advisory: it writes nothing, exits 0 however long a note has waited, and runs in no CI job. The pre-push hook (`scripts/pre_push_preflight.sh`) prints it after a green `pr-preflight`, as it prints `preflight-budget`, and ignores its exit code.

### Recall
`scribe recall "<question>"` answers from the compiled graph with a resolvable citation, or reports no grounded coverage — it never invents an uncited answer. By default it leaves out code (AST) nodes; `--mode planning`, `--mode memory` or `--mode code` picks one surface (or `--kind` names the node kinds; the two are exclusive), and `--scope <slug>` limits it to one project. For a team decision, `AGENTS.md` names `--mode planning`. `scribe graph compile` rebuilds that graph from `.agents/memory/`, git history, CHANGELOGs and the planning store read as the BMAD v7 ticket tree (the memlogs, epic retrospectives, open initiative tickets and their capability sections, in-flight plans and planning pointers); with its heavy extras it runs in `-e pyforge-scribe`.

To rebuild that graph every night, see [How to schedule the Scribe nightly compile](../how-to/schedule-the-scribe-nightly-compile.md).

## Integration Requirements for New Agents
If you are building a new agent loop to run against PyForge:
1. Load `.agents/memory/MEMORY.md` into the agent's context at session start (Claude Code gets it through the `CLAUDE.md` import; other harnesses must read it explicitly), and let the agent open a hub with `scribe hub <name>` when its trigger fires. The rules file itself is a separate matter: `AGENTS.md` reaches Claude Code through `CLAUDE.md`'s `@AGENTS.md` import on every version, and natively on 2.1.277+ once the built-in `agents-md` mod is pinned to `claude-md-and-agents-md`; see [Configure your coding agent](../how-to/configure-your-coding-agent.md) for the per-harness setting.
2. Give the agent a shell capability that can invoke `scribe capture` for team-relevant findings, and `scribe recall` before re-deriving something the team may already know.
3. Close each session with the ritual `AGENTS.md` names for every harness: `scribe capture` and `marshal context advisory`.

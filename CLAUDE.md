# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The cross-tool contract lives in `AGENTS.md` (the verified `bmad:context` block, the team-memory
boot line, the pre-PR checklist); with a `CLAUDE.md` present, Claude Code reads it only through the
import below — keep this line bare (SCRIBE-CAP-27).

@AGENTS.md

## Interactive session path

`marshal factory dispatch` is the **measured** path (policy-rendered, journaled, benchmarked);
`marshal factory loop` is parked (`MRS-LOOP-019`). An interactive Claude Code session on the shared
checkout is the **documented convenience path** — the same instruments, wired by hand, from repo root:

```bash
caveman-install --only claude --with-hooks   # once per machine: output-compression skill + hooks
headroom wrap claude --code-memory none      # launch this session behind the wire-compression proxy
```

Neither path gets a second kit, and the interactive path gets no separate benchmark (operator
decision 2026-09-16; MARSHL-CAP-195). Once the session is open, retrieve/recall discipline
replaces wholesale loads of an initiative's ticket tree or PRD — see AGENTS.md § *Scribe recall
(session path)* and `marshal context retrieve`.

**Behavioural guidelines** — the eight principles every harness follows (Think before coding · Simplicity first · Surgical changes, healed tissue · Goal-driven execution · Dream to code, always · State over action · Harness-owned ledgers are read-only · Implementation and review stay separate) live in `AGENTS.md` § *Behavioural guidelines (every harness)*, imported above; the `conda-forge-expert` skill specialises them for recipe work and the BMAD skills for planning/dev. Not restated here (SCRIBE-CAP-27, point-don't-copy; SCRIBE-CAP-29 collapsed the duplicate).

## Where moved sections went

This file carried more sections until 2026-09-26 (scribe Story 21.1). A link that names one
lands here: where each went, and its full former text, are in
`docs/reference/agent-instruction-notes.md` § *Moved from CLAUDE.md*.

### Spec-driven, framework-neutral layout

Now `AGENTS.md` § *The tiers* and § *Dream-first workflow*; the full tier rules, the durable plan rule among
them (`story-<slug>-plan.md` and `story-<slug>-result.md` beside a Story's ticket), are in
`docs/reference/agents-md-on-trigger.md` § *The tiers*.

### Multi-Project Pattern

The rules, including PARALLEL AGENTS: `AGENTS.md` § *Policy* and § *Dream-first workflow* item 6.
Config layers: `_bmad-output/PROJECTS.md`; the v6 marker-and-symlink mechanism the move retired: the notes
file § *Multi-Project Pattern*.

## Team Memory

This repo carries a checked-in team-memory index at `.agents/memory/MEMORY.md` — one line per hub, each saying when to open it with `scribe hub <name>`, which prints the team-relevant rules, rulings and reference material on its topic as reviewable prose derived from the records (see `.agents/memory/README.md` for the two tiers, the schema and the promotion workflow). It is imported below so the index is in context for every session; the hubs are read on demand. The import line must stay bare — a backticked `@path` is an inert code span, not an import.

The session-close ritual is `scribe capture`, stated once, in `AGENTS.md` § *Team memory — read at
session start, every harness* (imported above via `@AGENTS.md`) — not restated here.

@.agents/memory/MEMORY.md

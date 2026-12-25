---
id: 1
type: story
title: "Claude Code reads a nested `AGENTS.md`"
parent: epic-agents-md-reaches-claude-code-in-every-folder
covers: [SCRIBE-REQ-33, SCRIBE-CAP-27]
after: []
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # one-line pointer files, a line in a how-to and a meta-test; no command and no runtime path changes
---

# Claude Code reads a nested `AGENTS.md`

## Description

Each nested `AGENTS.md` gets a `CLAUDE.md` beside it whose one line imports it, so Claude Code loads it when it works in that folder. A test fails on a nested `AGENTS.md` that has none.

## Requirements

- **SCRIBE-REQ-33 — pointer:** Each tracked nested `AGENTS.md` outside fixture and archive folders shall have a `CLAUDE.md` beside it.
- **SCRIBE-REQ-33 — one line:** Each such `CLAUDE.md` shall hold the import `@AGENTS.md` and no other line.
- **SCRIBE-REQ-33 — missing:** IF a nested `AGENTS.md` has no `CLAUDE.md` beside it, THEN the meta-test shall fail and name the folder.
- **SCRIBE-REQ-33 — more than the import:** IF such a `CLAUDE.md` holds another line, THEN the meta-test shall fail and name the file.
- **SCRIBE-REQ-33 — root:** The root `CLAUDE.md` shall keep its import of `AGENTS.md`.
- **SCRIBE-REQ-33 — how-to:** The harness how-to shall say how a person sees a nested file load in Claude Code.

## Invariants & Boundaries

- Must not change: a rule of `AGENTS.md`; the other lines of the root `CLAUDE.md`.
- Folders under `tests/fixtures/` and `archive/` are outside the rule.
- No session is run. That Claude Code loads the pointer rests on its own page, read 2026-12-25, and the how-to's table keeps it at 'documented' until a run on the operator's ask.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the tree as landed | pass | scribe's `tests/meta` |
| no pointer | a fixture folder with an `AGENTS.md` and no `CLAUDE.md` | fail; the message names the folder | the meta-test's negative case |
| more than the import | a fixture `CLAUDE.md` with a second line | fail; the message names the file | the meta-test's negative case |
| red first | the meta-test before the pointer is added beside `src/shared/packages/pyforge-atlas/AGENTS.md` | fail | shown in the Story's proof |

Verify: the meta-test passes on the tree and fails on a fixture folder with an `AGENTS.md` and no `CLAUDE.md`, and on one whose `CLAUDE.md` holds more than the import; the harness how-to says how to see the file load

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-agents-md-reaches-claude-code-in-every-folder/epic-agents-md-reaches-claude-code-in-every-folder.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-REQ-33
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

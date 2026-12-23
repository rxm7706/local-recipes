---
sources:
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/reference/bmad-estate-llms-full.md
  - docs/governance/bmad-module-set.toml
  - skills-lock.json
verified: 2026-12-22
---

# BMAD v7 operating card

Harness-neutral card for Claude, Cursor, Copilot and Devin. The dated snapshot stays at `.claude/docs/bmad-v7-knowledge-base.md`; this page is the card every harness can open.

## What is installed

Read versions from `docs/reference/bmad-estate-llms-full.md`, never from memory. As of this card: BMAD-METHOD modules at `v7.2.1`, TEA at `v4.10.3`, bmad-loop skills at `v0.13.2`. The lock is `skills-lock.json`. The module set is `docs/governance/bmad-module-set.toml`.

## Where skills load

- Real tree: `.agents/skills/` — Cursor, Copilot, Codex, Gemini, Antigravity
- Claude Code and Devin read harness link folders that point at that same real tree.

## First step in a session

1. Load `AGENTS.md` and `.agents/memory/MEMORY.md`.
2. Invoke the `bmad` skill. It answers from installed modules.
3. For a Dream, Spec or decision: `pixi run -e pyforge-guild scribe recall "…" --mode planning`.
4. For a team rule: `scribe recall "…" --mode memory`.
5. For a symbol: marshal `codegraph` (`.codegraph/codegraph.db`). Never `scribe recall --mode code` for symbols.
6. This repo: Dream, Spec, Story, then build. Implementation lives in a steward worktree.

## Source ranking

Installed skills beat official docs. Official docs at https://docs.bmad-method.org/ beat field guides. Field guides beat bmadcode.com. `bmadcode.com/method` may still describe v6.

## Upgrade

Move BMAD only through `pyforge steward upgrade bmad-core`. Never unpinned `npx bmad-method`, a bare `bmad setup`, or a plugin-marketplace install on top of this tree.

## Related

- Field guides: `docs/reference/bmad-v7-field-guides.md`
- Snapshot addendum of 2026-12-22: `.claude/docs/bmad-v7-knowledge-base.md` section 16
- Boot how-to: `docs/how-to/configure-your-coding-agent.md`

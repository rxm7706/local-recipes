---
id: 2
type: story
title: "the skill block of `AGENTS.md` names the neutral folder"
parent: epic-agents-md-reaches-claude-code-in-every-folder
covers: [SCRIBE-REQ-34, SCRIBE-CAP-27]
after: []
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # a generated block of an instruction file is rendered again with one setting changed
---

# the skill block of `AGENTS.md` names the neutral folder

## Description

The skill block of `AGENTS.md` names each station skill under `.agents/skills/`, the real tree, where it named `.claude/skills/`. The block is rendered again by its own generator and stays inside the file's byte limit.

## Requirements

- **SCRIBE-REQ-34 — roots:** The skill block of `AGENTS.md` shall name each station skill's root under `.agents/skills/`.
- **SCRIBE-REQ-34 — no harness folder:** `AGENTS.md` shall name no path under `.claude/skills/`.
- **SCRIBE-REQ-34 — generator:** The block's own generator shall render the block from its settings.
- **SCRIBE-REQ-34 — size:** `AGENTS.md` shall stay at most 16,384 bytes and 199 lines.
- **SCRIBE-REQ-34 — parity:** WHEN the instruction-surface parity test runs on the new block, it shall pass.

## Invariants & Boundaries

- Must not change: a station skill's folder or content; any other line of `AGENTS.md`.
- `governance-currency-check` reads paths under `.agents/` only after marshal bug 32.9; until then nothing checks the new roots.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| roots | the block as rendered | eight roots, each under `.agents/skills/` and each a real folder | a search of `AGENTS.md` in the Story's proof |
| no harness folder | a search of `AGENTS.md` for `.claude/skills/` | no hit | the same proof |
| limits | the file as landed | at most 16,384 bytes and 199 lines; the parity test passes | scribe's `tests/meta` |

Verify: `AGENTS.md` names no path under `.claude/skills/`; the instruction-surface parity test and `governance-currency-check` pass; `AGENTS.md` is at most 16,384 bytes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-agents-md-reaches-claude-code-in-every-folder/epic-agents-md-reaches-claude-code-in-every-folder.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-REQ-34
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

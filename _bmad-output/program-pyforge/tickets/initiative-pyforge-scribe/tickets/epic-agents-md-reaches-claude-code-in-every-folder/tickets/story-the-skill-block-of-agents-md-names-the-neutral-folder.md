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

The setting that gives the skill block its roots names `.agents/skills/`, the real tree, from now on. Each station skill's row of `AGENTS.md` follows when that skill is next exported; no compiled skill folder is edited.

## Requirements

- **SCRIBE-REQ-34 — setting:** `_bmad/custom/config.toml` shall set `snippet_skill_root_override` to `.agents/skills/`.
- **SCRIBE-REQ-34 — three files:** The setup answers file and the Skill Forge config shall hold the same value as that setting.
- **SCRIBE-REQ-34 — next export:** WHEN a station skill is next exported, its row of the skill block shall name its root under `.agents/skills/`.
- **SCRIBE-REQ-34 — until then:** WHILE a station skill is not yet exported again, its row shall keep its root under `.claude/skills/`.
- **SCRIBE-REQ-34 — compiled folders:** The Story shall edit no compiled skill version folder.
- **SCRIBE-REQ-34 — baseline:** The v6 path baseline's entry for `AGENTS.md` shall say that a row moves at its skill's next export.
- **SCRIBE-REQ-34 — size:** `AGENTS.md` shall stay at most 16,384 bytes and 199 lines.

## Invariants & Boundaries

- Must not change: a compiled skill version folder; any line of `AGENTS.md` in this Story.
- `governance-currency-check` does not read the block's roots: they are not in backticks.
- Operator ruling 2026-12-25, shown that the roots are a recorded choice: 'Change at next export (Recommended)'.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| setting | the three files that hold the value | each holds `.agents/skills/`; steward's test that holds them equal passes | steward's `tests/meta` |
| nothing compiled moved | the Story's diff | no file under a skill's version folder | the Story's proof |
| checks | the tree as landed | `v6-planning-path-check` and the parity test pass | each read from its exit code |

Verify: the override reads `.agents/skills/` in the three files that hold it; no compiled skill version folder changed; `v6-planning-path-check` and the instruction-surface parity test pass; `AGENTS.md` is at most 16,384 bytes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-agents-md-reaches-claude-code-in-every-folder/epic-agents-md-reaches-claude-code-in-every-folder.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-REQ-34
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

---
id: 2
type: story
title: "the skill block of `AGENTS.md` names the neutral folder"
parent: epic-agents-md-reaches-claude-code-in-every-folder
covers: [SCRIBE-REQ-34, SCRIBE-CAP-27]
after: []
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # one setting of the skill compiler, and the block it renders in an instruction file
surface: ["_bmad/custom/config.toml", "AGENTS.md", "scripts/v6_planning_path_baseline.toml", ".agents/skills/.export-manifest.json", ".agents/skills/pyforge-*/*/pyforge-*/context-snippet.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the skill block of `AGENTS.md` names the neutral folder

## Description

The setting that gives the skill block its roots names `.agents/skills/`, the real tree, and one export moves all eight rows of `AGENTS.md` in this Story. No compiled skill folder is edited by hand.

## Requirements

- **SCRIBE-REQ-34 — setting:** `_bmad/custom/config.toml` shall set `snippet_skill_root_override` to `.agents/skills/`.
- **SCRIBE-REQ-34 — rows:** The skill block of `AGENTS.md` shall name each of the eight station skills by a root under `.agents/skills/`.
- **SCRIBE-REQ-34 — by export:** The Story shall change the block through the skill compiler's export, and edit no row by hand.
- **SCRIBE-REQ-34 — baseline:** The v6 path baseline shall hold no entry that `v6-planning-path-check` reports as stale.
- **SCRIBE-REQ-34 — compiled folders:** The Story shall edit no file of a compiled skill version folder by hand.
- **SCRIBE-REQ-34 — size:** `AGENTS.md` shall stay at most 16,384 bytes and 199 lines.

## Invariants & Boundaries

- Must not change: a line of `AGENTS.md` outside the skill block; a rule a skill's row states.
- One export rewrites the root of every row (`_bmad/skf/scripts/skf-rebuild-managed-sections.py`), so the eight rows move together. The first wording of this Story said row by row; a review of 2026-12-25 found that false.
- The setting sits in `_bmad/custom/config.toml` alone. `_bmad/config.toml` is setup's output, and the setup answers file refuses a key that is no pending question.
- The baseline's entry for `AGENTS.md` excuses a skill path under a harness folder inside the block; once no row names one, the entry is stale and leaves.
- Operator ruling 2026-12-25, shown that one export moves every row: 'Rebuild block now (Recommended)'. It replaces 'Change at next export (Recommended)' of the same day.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| setting | `_bmad/custom/config.toml` | the override reads `.agents/skills/` | a search in the Story's proof |
| rows | `AGENTS.md` as landed | eight rows, each with a root under `.agents/skills/`, and none under a harness folder | the instruction-surface parity test |
| by export | the Story's proof | it names the export that wrote the block and each file that export changed | the Story's proof |
| checks | the tree as landed | `v6-planning-path-check`, `skill-lock-check` and the parity test pass; `AGENTS.md` is within its size | each read from its exit code |

Verify: `_bmad/custom/config.toml` sets the override to `.agents/skills/`; the skill block of `AGENTS.md` names all eight station skills under `.agents/skills/`, written by the skill compiler's export; `v6-planning-path-check`, `skill-lock-check` and the instruction-surface parity test pass; `AGENTS.md` is at most 16,384 bytes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-agents-md-reaches-claude-code-in-every-folder/epic-agents-md-reaches-claude-code-in-every-folder.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-REQ-34
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the export's rebuild call moves the rows with no change to a compiled skill's own files; the Story's proof lists what the export wrote.

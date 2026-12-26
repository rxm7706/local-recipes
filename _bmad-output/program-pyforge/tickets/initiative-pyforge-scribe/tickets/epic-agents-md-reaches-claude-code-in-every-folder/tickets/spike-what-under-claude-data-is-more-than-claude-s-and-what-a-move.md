---
id: 3
type: spike
title: "what under `.claude/data/` is more than Claude's, and what a move costs"
parent: epic-agents-md-reaches-claude-code-in-every-folder
covers: [SCRIBE-CAP-27]
after: []
refined: true
hitl: true
risk: low
surface: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md"]
---

# what under `.claude/data/` is more than Claude's, and what a move costs

## Description

`.claude/data/` holds scribe's compiled graph and other stations' data, and code of four stations names it. The spike lists each thing there, who reads it, and what a move to a neutral folder would touch. The answer goes on the station Dream. No ticket waits on the answer; the operator decides on a move after reading it.

## Approach

1. List each file and folder under `.claude/data/` in a checkout that has run the estate's tools, with its size.
2. Find each reader and writer of each one by a search of `src/`, `scripts/`, `.github/` and the skills.
3. Mark each one as read by Claude Code alone or by more than one harness.
4. List the files a move to a neutral folder would touch, and each ignore rule and cache key that names the path.
5. Time box: one session. The spike moves nothing and edits no code.

## Acceptance Criteria

1. **The list:** each thing under `.claude/data/` is named with its size, its writer and its readers.
   Verify: a dated entry on `docs/dreams/pyforge-scribe.md`.
2. **Who it serves:** each one is marked as Claude Code's alone or as read by more than one harness.
   Verify: the same entry.
3. **What a move touches:** the entry lists the code, tests, workflows, ignore rules and pages a move would change, by station.
   Verify: the same entry, with the search commands it used.
4. **The operator's decision:** the entry puts the move to the operator and records the answer in the operator's words.
   Verify: the entry's ruling line; no file moves in this spike.

Verify: the station Dream holds a dated entry with the list, each reader and the files a move would touch

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-agents-md-reaches-claude-code-in-every-folder/epic-agents-md-reaches-claude-code-in-every-folder.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

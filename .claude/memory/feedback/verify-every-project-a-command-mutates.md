---
name: "verify-every-project-a-command-mutates"
description: "Scope a verification to everything the command writes, not only to the project the task is about"
metadata:
  type: feedback
---

A verification is only as wide as its scope. Before running a command, establish which artifacts it writes; afterwards, check all of them, not only the one the task concerns. If you cannot state the command's write set, find it out before running it.

**Why:** on 2026-08-08 a task renaming five marshal story keys ran `sprint-ledger-sync` with no `--project`, which writes every project's tracked ledger. Four stations' stale Tier-3 feeds overwrote their good twins and 96 `done` markers vanished across herald, steward, doctor and scribe, while a before/after diff scoped to marshal alone passed. The damage was then filed as a pre-existing fleet defect and retracted as DW-LEDGER-2026-08-08-1 in `_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md`. The `--project` help in `scripts/promote_sprint_status.py` now cites the incident.

**How to apply:** read the command's help or source for its default scope ("every project" is common) and bound it where a flag exists (`sprint-ledger-sync -- --project <station>`). Then verify over the same set: `pixi run -e pyforge-guild ledger-regression-check` and `chain-completeness-check` read every station's ledger, not one.

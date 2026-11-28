---
name: "renaming-a-station-command-sweeps-readiness-and-docs"
description: "Renaming a station command updates machine-readiness.yaml's argv and the docs, skills, Frames and transcripts naming it"
metadata:
  type: feedback
---

`steward init` runs station CLIs from `docs/governance/machine-readiness.yaml`; a renamed or removed command must change its argv and notes there, or init reads the usage error as a failing check. Also sweep the package READMEs, the marketplace skills and their site pages, the Frames, the persona prompts and golden transcripts, and steward's contract.

**Why:** PRs #2400 and #2401 (2026-11-26).

**How to apply:** `git grep -n '<old command>'` across the tree before and after.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md item (1)

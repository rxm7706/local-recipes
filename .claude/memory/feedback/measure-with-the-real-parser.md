---
name: "measure-with-the-real-parser"
description: "Measure a repo artifact with the parser its consuming code ships, never with a regex written on the spot"
metadata:
  type: feedback
---

When you count or diff an artifact this repository's own code reads, import that code's parser instead of writing a regex on the spot. Every sprint feed and tracked `sprint-status-ledger.yaml` twin is read by `parse_sprint_status` in `scripts/fleet_scan.py`; `scripts/promote_sprint_status.py` and `scripts/deck_facts.py` reuse it so there is no second parser to drift.

**Why:** on 2026-08-08 a hand regex (`^ {2}\d+-\d+`) skipped the letter-prefixed story keys atlas used then and produced three wrong findings in one session. One was published as DW-LEDGER-2026-08-08-3 ("atlas is one command from losing 35 done keys") and retracted once the real parser showed the feed and its twin agreeing exactly; the row stands retracted in `_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md`. The artifact was fine every time; the measuring instrument was the defect.

**How to apply:** before measuring, find the artifact's consumer (`grep -rn "def parse_" scripts src`) and call that function, loading a script with `importlib.util.spec_from_file_location` when it is not a package. When no parser exists, follow `.claude/memory/feedback/verify-the-detector-not-just-the-artifact.md`: check the match list, not its length.

---
name: "when-you-count-or-diff-an-artifact-this-repository-s-own-cod"
description: "Measure a repo artifact with the parser its consuming code ships, never with a regex written on the spot"
metadata:
  type: feedback
---

When you count or diff an artifact this repository's own code reads, import that code's parser instead of writing a regex on the spot. A station's Stories and their statuses are read by `pyforge.core.ticket_tree` (`read_statuses`, over `_bmad/method/scripts/tickets.py`); `scripts/fleet_scan.py` and `scripts/deck_facts.py` import it so there is no second parser to drift.

**Why:** on 2026-08-08 a hand regex (`^ {2}\d+-\d+`) skipped the letter-prefixed story keys atlas used then and produced three wrong findings in one session. One was published as DW-LEDGER-2026-08-08-3 ("atlas is one command from losing 35 done keys") and retracted once the real parser showed the feed and its twin agreeing exactly; the row stands retracted in the marshal deferred-work ledger, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md` since the v7 move. The artifact was fine every time; the measuring instrument was the defect.

**How to apply:** before measuring, find the artifact's consumer (`grep -rn "def parse_" scripts src`) and call that function, loading a script with `importlib.util.spec_from_file_location` when it is not a package. When no parser exists, follow `.agents/memory/feedback/verify-the-detector-not-just-the-artifact.md`: check the match list, not its length.

Enforcement: prose — this record

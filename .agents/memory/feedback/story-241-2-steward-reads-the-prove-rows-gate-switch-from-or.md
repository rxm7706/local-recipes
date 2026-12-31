---
name: "story-241-2-steward-reads-the-prove-rows-gate-switch-from-or"
description: "Steward reads pyforge.steward.gate.prove_rows from origin/main in prove_rows_gate.py and does not import pyforge.doctor"
metadata:
  type: feedback
---

Story 241.2: steward reads the prove-rows gate switch from origin/main (the pull request base in CI) in prove_rows_gate.py. Steward's environment does not import pyforge.doctor; a missing or unreadable switch reads on, and off skips prove-rows, records the skip and still lets a green full preflight record its receipt.

Enforcement: prose — Story 241.2 review

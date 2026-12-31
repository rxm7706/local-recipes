---
name: "story-241-3-steward-reads-the-detectors-sweep-gate-switch-fr"
description: "Steward reads pyforge.steward.gate.detectors_sweep from origin/main in detectors_sweep_gate.py"
metadata:
  type: feedback
---

Story 241.3: steward reads the detectors-sweep gate switch from origin/main (the pull request base in CI) in detectors_sweep_gate.py. Steward's environment does not import pyforge.doctor; a missing or unreadable switch reads on, and off records the skipped sweep and exits 0. The Detectors job no longer waits for the preflight receipt; a green full preflight still posts pyforge/preflight-full.

Enforcement: prose — Story 241.3 build

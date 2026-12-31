---
name: "scripts-detectors-py-lists-a-detector-as-skipped-from-the-ga"
description: "Detector skip listing reads origin/main, not the branch flags.json"
metadata:
  type: feedback
---

scripts/detectors.py lists a detector as skipped from the gate switch on origin/main (the pull request base in CI), the same source as pyforge.steward.gate.detectors_sweep. A branch cannot turn a detector off only in its working-tree flags.json.

Enforcement: prose — Story 241.3 review fix

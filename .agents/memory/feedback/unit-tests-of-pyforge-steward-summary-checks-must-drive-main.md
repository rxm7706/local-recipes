---
name: "unit-tests-of-pyforge-steward-summary-checks-must-drive-main"
description: "Unit-test summary_checks.main skip and the gate_flags-off fallback"
metadata:
  type: feedback
hub: "test-design"
---

Unit tests of pyforge.steward.summary_checks must drive main() when summary_checks is off on the origin/main reader and when pyforge.steward.gate_flags is off so the Story 241.1 fallback still judges. The live-tree CI skip test consults scripts/summary_checks_consult.py and does not execute those main() branches, so the 80% unit floor reds if only the pass and fail judge paths are covered.

Enforcement: detector — pyforge-steward-coverage-gate

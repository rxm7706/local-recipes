---
name: "story-245-1-skip-script-if-off-keeps-a-parked-loop-check-run"
description: "A parked-loop check's pytest fixture still runs the check while its origin/main switch is off"
metadata:
  type: feedback
hub: "test-design"
---

Story 245.1: skip_script_if_off keeps a parked-loop check running while PYTEST_CURRENT_TEST is set, because CFE skill tests cannot be edited and a fixture test of a gate must stay green when main turns that gate off.

Enforcement: prose — Story 245.1

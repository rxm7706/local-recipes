---
name: "when-a-story-sets-detector-none-and-drops-a-detector-from-de"
description: "A retired detector drops its LIVE_TASKS row; a gate flag's residual CLI must honor ON skip and OFF fallback"
metadata:
  type: feedback
---

When a story sets DETECTOR = None and drops a detector from detectors-ci, tests/scripts/test_detectors_task_match.py LIVE_TASKS must drop that name or discover() KeyErrors. When the story registers a gate flag whose fallback is that the finished check still runs, the residual CLI must read the flag and skip on ON / run on OFF; discarding read_boolean leaves the fallback unimplemented. A new flags.json key still joins core test_flags.py and platform _SHIPPED_BOOLEANS until doctor Story 96.3 derives those tables.

Enforcement: detector — tests/scripts/test_detectors_task_match.py, src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py

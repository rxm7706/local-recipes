---
name: "story-241-4-the-pre-push-hook-honors-pyforge-preflight-off-t"
description: "The pre-push hook honors PYFORGE_PREFLIGHT, touched by default, and journals each opt-out"
metadata:
  type: feedback
---

Story 241.4: the pre-push hook honors PYFORGE_PREFLIGHT=off|touched|full, touched by default, behind pyforge.steward.gate.pre_push. PYFORGE_PREFLIGHT_SKIP=1 stays an alias of off. The switch is read from origin/main in pre_push_gate.py.

Enforcement: detector — tests/scripts/test_pre_push_preflight_switch.py

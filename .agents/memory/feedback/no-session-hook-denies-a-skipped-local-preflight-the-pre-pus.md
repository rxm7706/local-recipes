---
name: "no-session-hook-denies-a-skipped-local-preflight-the-pre-pus"
description: "No session hook denies a skipped local preflight"
metadata:
  type: feedback
---

No session hook denies a skipped local preflight. The pre-push hook honors PYFORGE_PREFLIGHT=off|touched|full, touched by default (steward Story 241.4, tests/scripts/test_pre_push_preflight_switch.py). PYFORGE_PREFLIGHT_SKIP=1 stays an alias of off. The session hook row git-push-skips-pre-push-hook denies --no-verify and hook-path overrides; it does not read PYFORGE_PREFLIGHT_SKIP (.agents/hooks/pre-shell.py). CI holds the merge gate. Local preflight is the agent's choice.

Enforcement: prose — this record

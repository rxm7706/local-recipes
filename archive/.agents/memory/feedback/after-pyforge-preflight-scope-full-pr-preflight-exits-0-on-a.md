---
name: "after-pyforge-preflight-scope-full-pr-preflight-exits-0-on-a"
description: "Push a head a full preflight passed with a plain git push; the hook reuses that green run, and a skip push is denied"
metadata:
  type: feedback
---

After PYFORGE_PREFLIGHT_SCOPE=full pr-preflight exits 0 on a clean tree, push that head with a plain git push origin <branch>. The pre-push hook's preflight reuses the journal's green run of the same tree (steward Story 117.17, PYFORGE_PREFLIGHT_REUSE in src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:416) and passes in seconds. A push that sets PYFORGE_PREFLIGHT_SKIP=1 is denied in an agent session by the session hook's outward-git-push row (docs/governance/guild-roster.json), so the journaled final-push skip of operator rulings (dk) and (ei) is the operator's act, and its reason (the hook would rerun the same gate on an identical tree) no longer holds. Found 2026-12-27 on pull request 60: the skip push was refused, and the plain push of 213dba497 passed the hook in 16 seconds after full run 7 at that SHA. Any commit after the green run still needs a new full run.

Enforcement: hook — outward-git-push

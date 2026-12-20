---
name: "operator-rulings-dk-and-ei-2026-12-18-while-no-pr-is-open-ch"
description: "Push an integration PR's final head with the journaled skip only when a full preflight exited 0 at that same SHA"
metadata:
  type: feedback
---

Operator rulings (dk) and (ei), 2026-12-18. While no PR is open, checkpoint pushes of an integration branch may use PYFORGE_PREFLIGHT_SKIP=1 with a reason saying it is a WIP checkpoint; each skip is journaled in .steward/preflight-skips.log. The final push may skip the pre-push gate only when PYFORGE_PREFLIGHT_SCOPE=full pr-preflight exited 0 at the exact SHA being pushed, and the reason names that run and its log; then post the receipt with 'pyforge steward preflight receipt post --sha <full sha>'. Why: the pre-push hook would rerun the same hour-long gate on an identical tree. How to apply: any commit after the green run means a new full run before the push.

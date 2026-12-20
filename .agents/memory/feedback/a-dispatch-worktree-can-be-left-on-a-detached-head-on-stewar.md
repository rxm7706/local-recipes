---
name: "a-dispatch-worktree-can-be-left-on-a-detached-head-on-stewar"
description: "Before pushing a fix-forward from a dispatch worktree, attach its branch and merge the origin branch"
metadata:
  type: feedback
---

A dispatch worktree can be left on a detached HEAD: on steward 117.50, marshal's finalize commit sat beside two auto-checkpoint commits the dispatched agent had pushed to origin/dispatch/<station>/<story>, and 'git push origin <branch>' answered 'Everything up-to-date' while the fix-forward commits stayed local. **How to apply:** check git branch --show-current first; merge the origin dispatch branch into HEAD, then 'git branch -f <branch> HEAD && git switch <branch>' and push. A merge with the same tree still needs a full-scope preflight at the new SHA before 'receipt post' accepts it; Story 117.17's tree reuse makes that run quick.

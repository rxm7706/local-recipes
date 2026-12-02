---
name: "stage-a-tracked-file-under-an-ignored-dir-with-add-u"
description: "Stage a tracked file inside an ignored directory with git add -u --; plain git add -- refuses it"
metadata:
  type: feedback
---

`git add -- <path>` refuses a tracked file that sits inside an ignored directory ("The following paths are ignored by one of your .gitignore files", exit 1); `git add -u -- <path>` stages it. This repository ignores `.cursor/` (`.gitignore` line 742) yet tracks `.cursor/rules/*.mdc`.

**Why:** on 2026-10-10 doctor 37.1 edited `.cursor/rules/*.mdc`; marshal's checkpoint and finalize staged named paths with plain `git add --`, failed on the refusal, and the run ended `stopped_externally` with its work uncommitted. Marshal Story 88.1 fixed its own `commit_paths`. Re-checked 2026-12-02 with git 2.53 in a scratch repository: plain add exits 1, `add -u` exits 0.

**How to apply:** in any script or hand commit that stages named paths, use `git add -u -- <path>` for a path the index already tracks and `git add -- <path>` only for a new file; read the exit code of each add before committing.

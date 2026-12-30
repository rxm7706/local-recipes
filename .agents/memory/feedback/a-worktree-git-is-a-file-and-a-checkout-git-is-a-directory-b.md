---
name: "a-worktree-git-is-a-file-and-a-checkout-git-is-a-directory-b"
description: "docs_roadmap.py write still stamps via head_stamp; the no-git stand-in is only for --render"
metadata:
  type: feedback
---

A worktree .git is a file, and a checkout .git is a directory; both count as git. docs_roadmap.py --render uses a stand-in stamp only when .git is absent. A write or --check still calls head_stamp, which tests/scripts/test_docs_roadmap.py monkeypatches.

Enforcement: detector — tests/scripts/test_docs_roadmap.py

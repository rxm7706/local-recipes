---
name: "scripts-memlog-py-append-without-story-still-lands-bookkeepi"
description: "CLI Story resolution treats a unique changed plan or result as that Story"
metadata:
  type: feedback
---

scripts/memlog.py append without --story still lands bookkeeping on a per-Story file when this branch uniquely changed that Story's ticket, plan, result or bookkeeping file. Marshal landing and steward estate reconcile pass --story when they can name the Story. Two branches that only append bookkeeping then merge with no manual repair.

Enforcement: prose — scripts/memlog.py _changed_story_file

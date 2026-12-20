---
name: "keep-repository-clones-and-worktrees-off-a-tmpfs-tmp-a-clone"
description: "Keep repo clones and worktrees off a tmpfs /tmp; a clone costs about 40,000 inodes and running out stops every session"
metadata:
  type: feedback
---

Keep repository clones and worktrees off a tmpfs /tmp. A clone of this repository costs about 40,000 inodes, and a tmpfs /tmp of 1,048,576 inodes runs out after a few; ENOSPC on inodes then stops every session on the machine, not only the one that cloned.

**Why:** briefs of the BMAD v7 move capped lanes at two clones in /tmp after the inode budget ran low.

**How to apply:** put scratch clones in a folder on disk, check df -i before a clone that must go in /tmp, delete each clone when done, and never run git worktree add from inside a lane's scratch clone.

Enforcement: prose — this record

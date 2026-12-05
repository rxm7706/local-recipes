---
name: "for-a-measurement-whose-verdict-gates-a-story-brief-the-inde"
description: "Have a measurement's reviewer re-implement its replay from the raw records"
metadata:
  type: feedback
---

For a measurement whose verdict gates a story, brief the independent reviewer to recompute the result from the raw records with its own code, not to read the script. On steward 117.50 a reviewer doing that reproduced all 385 pair-lane rows and found the outside-test time O off the spec's formula (which biased the ceiling up by two points), reads of the worktree's .git file and of TMPDIR counted as past the tree, wide-fixture records overwritten across xdist workers, and a lane that failed at R kept as measured. **How to apply:** give the reviewer the spec's formula, the scratch data directory and read-only rules; ask for the numbers that move under each correction, and re-check the fixes the same way.

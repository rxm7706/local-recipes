---
id: 6
type: bug
title: "the branch sweep reads every pull request of a branch, and a missing ticket list as unreadable"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: medium
---

# the branch sweep reads every pull request of a branch, and a missing ticket list as unreadable

## Description

`load_pr_states_from_github` in `scripts/worktree_sweep.py` keeps the last pull request read for a branch name, so a branch with a merged and an open pull request can read DELETE. A station whose initiative folder or ticket list the checkout lacks holds no key and is not counted as unreadable, so a Story open there does not hold its branch. Both are older than bug 89.4, whose review found them.

## Requirements

Verify: tests that fail on the code as it stood: a branch with an open pull request reads KEEP whatever the order and the state of its others; with none open the newest one decides, in either order; a station with no initiative folder or no ticket list makes a closed branch that names no station read INSPECT and is named; a branch with one pull request reads as before; over the live tree no verdict changes for a branch with one pull request

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md

---
id: 4
type: bug
title: "a branch that names no station is not deleted while its Story is open at another station"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: medium
---

# a branch that names no station is not deleted while its Story is open at another station

## Description

`ledger_status_for_branch` in `scripts/worktree_sweep.py` returns the status of the first station that holds a Story key when the branch name gives no station. Seventeen keys are done at that station and not at another, so the sweep reads DELETE for such a branch with a closed pull request, and `--remote --execute` deletes it on origin (the row DW-doctor-89-1-3, high).

## Requirements

Verify: a test with a key that is done at the first station and open at another reads DELETE on the code as it stood and INSPECT after, with the stations and their statuses named; a key every holder has done still reads DELETE; a dropped holder reads INSPECT; a branch that names its station reads as before; over the live tree none of the seventeen keys gives DELETE; the row DW-doctor-89-1-3 is resolved with a line that cites path:line

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md

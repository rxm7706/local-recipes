---
id: 2
type: story
title: "a Story built under BMAD v7 is in the flag gate's scope"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: medium
flag-exempt: flag-infrastructure   # the flag rule, its gate, its baseline and its inventory
---

# a Story built under BMAD v7 is in the flag gate's scope

## Description

The gate's scope test is true only for `type: feature`, which BMAD v7 never writes, so every v7 Story reads out of scope. Under v7 a Story of `type: story` minted from 2026-12-24 is in scope, and a spike or a bug is not (FTFLAG-CAP-1 as reworded on 2026-12-24); the gate and marshal's dispatch refusal follow, as do the two mandates that prompt an author and a builder. Each Story minted from that date carries a `flag:` block or a `flag-exempt:` value from the roster's closed list. The inventory's eight reports are regenerated, and the runtime capabilities with no flag are tracked by a deferred-work row.

## Requirements

Verify: a test with a v7 Story of `type: story` and no flag key fails while the gate passes it and passes after, and marshal's dispatch refusal refuses the same Story; a spike, a bug, and a Story minted before 2026-12-24 stay out of scope; `flag-gate-check` exits 0 on the live tree with every Story minted from 2026-12-24 carrying a key; the checked-in inventory reports equal a fresh run; the suites of each package touched exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md

---
id: 1
type: story
title: "no reader keeps a hand-typed copy of a value the Charter fixes"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # readers take the station list from the roster, and a test reports a hand-typed copy
---

# no reader keeps a hand-typed copy of a value the Charter fixes

## Description

Eight places type the station list by hand, and for seven no test compares the copy with the roster; doctor's fallback for the guild's Dreams holds one of the roster's four. Each reader takes the value from `docs/governance/guild-roster.json` or from core's recorded copy. A reader that cannot import core (a script that runs on the standard library alone, the docs site's script) keeps a copy that a test holds to the roster. A test scans the tracked Python for any other literal equal to a roster list and reports it. This is the fix of GLDCHR-CAP-3 that the closure check of guild Epic 1 asked for.

## Requirements

Verify: a test that scans tracked Python for a literal equal to a roster list fails on the tree as it stood, naming each of the eight copies, and passes after; each copy that stays is held to the roster by a test that fails when the copy is changed; doctor's fallback holds the roster's four guild Dreams or is gone; the suites of each package touched exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md

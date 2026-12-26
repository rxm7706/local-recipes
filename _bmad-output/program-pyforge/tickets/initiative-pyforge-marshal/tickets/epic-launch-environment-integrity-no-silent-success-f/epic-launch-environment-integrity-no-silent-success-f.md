---
type: epic
title: "Launch-environment integrity — no silent-success failure and no orphaned worktree"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Launch-environment integrity — no silent-success failure and no orphaned worktree

## Description


**HARD boundaries:** Story 34.1 reuses `cli/dispatch.py:935`'s `station_in_flight_conflict` check
— it is a narrowed CALL, never a re-derived guard (mirrors Epic 22/28's own "narrowed conflict, not
a new one" precedent). Story 34.2's checkpoint commit is local-only (never pushed, never opens a
PR) — it exists purely so a crash cannot destroy uncommitted work; landing a story is still a
human/operator-triggered act. Story 34.3 does not weaken `factory drain`'s existing
"never-auto-retried, never-forced-past" guarantee for a GENUINE story failure — it only adds a way
to tell "the session died before doing anything" apart from "the session ran and failed."

## Outcome


## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes


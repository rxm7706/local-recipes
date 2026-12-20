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

**Goal:** every finding from `docs/dreams/marshal-launch-environment-integrity.md`'s 2026-09-10
recovery session that is NOT already closed by that Dream's four environment-integrity fixes
(`fix/marshal-harness-preference-4-stations`, `fix/marshal-tmux-dependency`,
`feat/marshal-sprint-status-sync-and-drift-detection`, and the in-progress
`spec-sprint-status-promotion-regression-guard` fix) or by
[`marshal-parallel-dispatch-fanout.md`](../../../../docs/dreams/marshal-parallel-dispatch-fanout.md)'s
own 2026-09-10 addendum (`factory spin`'s missing station-in-flight guard). Three real gaps
surfaced live, each hit multiple times in the same session, each costing real operator time to
recover from by hand: `factory spin` can be launched twice against the same loop home with zero
refusal; a crashed dispatch/spin session loses uncommitted worktree progress unless the operator
notices and manually checkpoints it before the worktree is reprovisioned; and a crashed session's
terminal verdict (`failed`, `stopped_externally`) is indistinguishable from a genuine code failure
to `factory drain`, which treats both as permanently blocked with no sanctioned retry path.

**HARD boundaries:** Story 34.1 reuses `cli/dispatch.py:935`'s `station_in_flight_conflict` check
— it is a narrowed CALL, never a re-derived guard (mirrors Epic 22/28's own "narrowed conflict, not
a new one" precedent). Story 34.2's checkpoint commit is local-only (never pushed, never opens a
PR) — it exists purely so a crash cannot destroy uncommitted work; landing a story is still a
human/operator-triggered act. Story 34.3 does not weaken `factory drain`'s existing
"never-auto-retried, never-forced-past" guarantee for a GENUINE story failure — it only adds a way
to tell "the session died before doing anything" apart from "the session ran and failed."

## Outcome

Goal: every finding from `docs/dreams/marshal-launch-environment-integrity.md`'s 2026-09-10 recovery session that is NOT already closed by that Dream's four environment-integrity fixes (`fix/marshal-harness-preference-4-stations`, `fix/marshal-tmux-dependency`, `feat/marshal-sprint-status-sync-and-drift-detection`, and the in-progress `spec-sprint-status-promotion-regression-guard` fix) or by [`marshal-parallel-dispatch-fanout.md`](../../../../docs/dreams/marshal-parallel-dispatch-fanout.md)'s own 2026-09-10 addendum (`factory spin`'s missing station-in-flight guard).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 34` (ledger key `epic-34`: done).

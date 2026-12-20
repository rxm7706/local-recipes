---
title: "marshal Story 74.2: Dispatch refuses a story the flag gate would red, before any session starts"
ticket: 9
status: done
created: '2026-12-19'
---

# Plan: marshal Story 74.2: Dispatch refuses a story the flag gate would red, before any session starts

## Intent

**Problem:** the guild capability FTFLAG-CAP-3 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by marshal Story 74.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: marshal Story 74.2, "Dispatch refuses a story the flag gate would red, before any session starts".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-capability-ships-behind-a-flag-the-fixture/tickets/story-dispatch-refuses-a-story-the-flag-gate-would-red-plan.md` (its status reads `done`).
- The work that enforces the rule: `dispatch_once` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` runs `scripts/flag_gate_check.py` in preflight, and `core/dispatch_flag_gate.py` refuses a story the gate would red before any session starts.

## Covers (v7 ids)

- FTFLAG-CAP-3: Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

---
title: "doctor Story 34.4: Each station has a checked-in flag inventory of its runtime capabilities"
ticket: 6
status: done
created: '2026-12-19'
---

# Plan: doctor Story 34.4: Each station has a checked-in flag inventory of its runtime capabilities

## Intent

**Problem:** the guild capability FTFLAG-CAP-7 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 34.4, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 34.4, "Each station has a checked-in flag inventory of its runtime capabilities".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-capability-ships-behind-a-flag-the-rule-th/tickets/story-each-station-has-a-checked-in-flag-inventory-of-plan.md` (its status reads `done`).
- The work that enforces the rule: `scripts/flag_inventory.py` writes a checked-in inventory of each station's runtime capabilities under `docs/governance/flag-inventory/`, joined to the one flag tree.

## Covers (v7 ids)

- FTFLAG-CAP-7: Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

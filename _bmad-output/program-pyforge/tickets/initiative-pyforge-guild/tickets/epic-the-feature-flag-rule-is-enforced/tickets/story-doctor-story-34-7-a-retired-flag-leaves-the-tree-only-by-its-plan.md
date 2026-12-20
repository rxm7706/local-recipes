---
title: "doctor Story 34.7: A retired flag leaves the tree only by its owner, and never while read"
ticket: 5
status: done
created: '2026-12-19'
---

# Plan: doctor Story 34.7: A retired flag leaves the tree only by its owner, and never while read

## Intent

**Problem:** the guild capability FTFLAG-CAP-2 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 34.7, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 34.7, "A retired flag leaves the tree only by its owner, and never while read".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-capability-ships-behind-a-flag-the-rule-th/tickets/story-a-retired-flag-leaves-the-tree-only-by-its-owner-plan.md` (its status reads `done`).
- The work that enforces the rule: `scripts/flag_gate_check.py` counts a retirement only from the key's owner and reds a reader left behind when a flag leaves the tree.

## Covers (v7 ids)

- FTFLAG-CAP-2: A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

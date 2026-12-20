---
title: "steward Story 76.2: Every flag in the tree carries its owner, story and cleanup clock in flagd metadata"
ticket: 12
status: done
created: '2026-12-19'
---

# Plan: steward Story 76.2: Every flag in the tree carries its owner, story and cleanup clock in flagd metadata

## Intent

**Problem:** the guild capability FTFLAG-CAP-5 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by steward Story 76.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: steward Story 76.2, "Every flag in the tree carries its owner, story and cleanup clock in flagd metadata".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-one-flag-tree-can-say-what-the-flag-rule-nee/tickets/story-every-flag-in-the-tree-carries-its-owner-story-a-plan.md` (its status reads `done`).
- The work that enforces the rule: Each flag in `src/platform/config/flags.json` carries its owner, story key and cleanup clock in flagd `metadata`.

## Covers (v7 ids)

- FTFLAG-CAP-5: The one flag tree shall hold per-environment overlays and, in flagd `metadata`, each flag's owner, story key and lifecycle dates.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

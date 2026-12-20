---
title: "doctor Story 21.4: `CONSTITUTIVE` is derived from the roster, not hardcoded beside it"
ticket: 1
status: done
created: '2026-12-19'
---

# Plan: doctor Story 21.4: `CONSTITUTIVE` is derived from the roster, not hardcoded beside it

## Intent

**Problem:** the guild capability GLDCHR-CAP-3 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 21.4, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 21.4, "`CONSTITUTIVE` is derived from the roster, not hardcoded beside it".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-realization-gate-hygiene/tickets/story-constitutive-is-derived-from-the-roster-not-hard-plan.md` (its status reads `done`).
- The work that enforces the rule: `CONSTITUTIVE` in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` is derived from the `guild_dreams` key of `docs/governance/guild-roster.json`, so the roster is the one declaration and a second `guild` Dream needs no code edit.

## Covers (v7 ids)

- GLDCHR-CAP-3: Every reader of a value the Charter fixes (stations, `guild` Dreams, Dream statuses, types) shall take it from `docs/governance/guild-roster.json`.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

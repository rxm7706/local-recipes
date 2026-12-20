---
title: "doctor Story 34.2: The flag gate ships in scripts, outside every station, and runs in detectors-ci"
ticket: 2
status: done
created: '2026-12-19'
---

# Plan: doctor Story 34.2: The flag gate ships in scripts, outside every station, and runs in detectors-ci

## Intent

**Problem:** the guild capability FTFLAG-CAP-2 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 34.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 34.2, "The flag gate ships in scripts, outside every station, and runs in detectors-ci".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-capability-ships-behind-a-flag-the-rule-th/tickets/story-the-flag-gate-ships-in-scripts-outside-every-sta-plan.md` (its status reads `done`).
- The work that enforces the rule: `scripts/flag_gate_check.py` runs in `detectors-ci` as the `flag-gate-check` task and reds a post-rule feature story with neither a flag block nor an exemption, an exemption off the closed list, a stray key and an unread key.

## Covers (v7 ids)

- FTFLAG-CAP-2: A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

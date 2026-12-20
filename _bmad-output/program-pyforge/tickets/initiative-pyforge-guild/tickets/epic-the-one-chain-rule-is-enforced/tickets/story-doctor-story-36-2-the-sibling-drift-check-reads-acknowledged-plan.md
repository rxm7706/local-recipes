---
title: "doctor Story 36.2: The sibling-drift check reads acknowledged Dreams under the archive"
ticket: 13
status: done
created: '2026-12-19'
---

# Plan: doctor Story 36.2: The sibling-drift check reads acknowledged Dreams under the archive

## Intent

**Problem:** the guild capability CHNSTN-CAP-11 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 36.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 36.2, "The sibling-drift check reads acknowledged Dreams under the archive".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-fold-is-proven-complete-before-its-file-moves/tickets/story-the-sibling-drift-check-reads-acknowledged-dream-plan.md` (its status reads `done`).
- The work that enforces the rule: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/sibling_dreams.py` reads acknowledged Dreams under `archive/docs/dreams/`, as `CHAIN-STANDARD.md` section 11 requires before a fold PR moves a file.

## Covers (v7 ids)

- CHNSTN-CAP-11: Each fold shall move what the fleet retires to `archive/<original path>`, preserving structure and deleting nothing.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

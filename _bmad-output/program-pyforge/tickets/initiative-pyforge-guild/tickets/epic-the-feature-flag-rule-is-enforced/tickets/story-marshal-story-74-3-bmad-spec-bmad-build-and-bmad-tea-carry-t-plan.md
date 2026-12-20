---
title: "marshal Story 74.3: bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides"
ticket: 10
status: done
created: '2026-12-19'
---

# Plan: marshal Story 74.3: bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides

## Intent

**Problem:** the guild capability FTFLAG-CAP-6 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by marshal Story 74.3, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: marshal Story 74.3, "bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-capability-ships-behind-a-flag-the-fixture/tickets/story-bmad-spec-bmad-build-and-bmad-tea-carry-the-flag-plan.md` (its status reads `done`).
- The work that enforces the rule: `_bmad/custom/bmad-build.toml` and `_bmad/custom/bmad-tea.toml` carry the Builder and TEA flag mandates as persistent facts, `_bmad/custom/bmad-agent-po.toml` (line 13) carries the Architect mandate that the retired `bmad-spec.toml` carried, and no installer-owned `SKILL.md` is edited.

## Covers (v7 ids)

- FTFLAG-CAP-6: The `_bmad/custom/` overrides `bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` shall carry the Architect, Builder and TEA flag mandates.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

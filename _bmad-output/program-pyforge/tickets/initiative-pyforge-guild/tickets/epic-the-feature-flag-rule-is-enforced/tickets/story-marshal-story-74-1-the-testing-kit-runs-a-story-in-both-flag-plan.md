---
title: "marshal Story 74.1: The testing kit runs a story in both flag states through one fixture"
ticket: 8
status: done
created: '2026-12-19'
---

# Plan: marshal Story 74.1: The testing kit runs a story in both flag states through one fixture

## Intent

**Problem:** the guild capability FTFLAG-CAP-4 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by marshal Story 74.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: marshal Story 74.1, "The testing kit runs a story in both flag states through one fixture".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-capability-ships-behind-a-flag-the-fixture/tickets/story-the-testing-kit-runs-a-story-in-both-flag-states-plan.md` (its status reads `done`).
- The work that enforces the rule: `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/flags.py` ships a flag fixture on OpenFeature's `InMemoryProvider`, an ON/OFF parametrize helper and a temporary flagd FILE tree.

## Covers (v7 ids)

- FTFLAG-CAP-4: `pyforge-testing-kit` shall ship a flag fixture and an ON/OFF parametrize helper for unit, integration and Playwright tests.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

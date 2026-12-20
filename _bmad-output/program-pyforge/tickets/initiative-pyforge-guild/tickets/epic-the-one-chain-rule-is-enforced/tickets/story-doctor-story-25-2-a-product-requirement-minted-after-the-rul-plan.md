---
title: "doctor Story 25.2: A product requirement minted after the rule date names its source capability"
ticket: 2
status: done
created: '2026-12-19'
---

# Plan: doctor Story 25.2: A product requirement minted after the rule date names its source capability

## Intent

**Problem:** the guild capability CHNSTN-CAP-5 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 25.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 25.2, "A product requirement minted after the rule date names its source capability".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-one-chain-per-station-the-sprawl-gate-the-fr-che/tickets/story-a-product-requirement-minted-after-the-rule-date-plan.md` (its status reads `done`).
- The work that enforces the rule: `gather_fr_without_cap` in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py` (the `fr-without-cap-check` task) fails a PRD requirement minted after the rule date that cites no defined capability, judged against `docs/governance/fr-baseline.json`.

## Covers (v7 ids)

- CHNSTN-CAP-5: Every PRD requirement shall cite one or more defined capabilities, never a Constraint, a Charter clause, an AD or a decision id.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

---
title: "doctor Story 24.2: An import-linter contract catches the class structurally"
ticket: 2
status: done
created: '2026-12-19'
---

# Plan: doctor Story 24.2: An import-linter contract catches the class structurally

## Intent

**Problem:** the guild capability GATCOV-CAP-3 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 24.2, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 24.2, "An import-linter contract catches the class structurally".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-coverage-gate-ships-outside-every-station-it/tickets/story-an-import-linter-contract-catches-the-class-stru-plan.md` (its status reads `done`).
- The work that enforces the rule: An import-linter contract in `src/shared/packages/pyforge-marshal/pyproject.toml` forbids any `pyforge.<station>` module from importing or defining the gate evaluator, and `src/shared/packages/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py` fails on a planted reintroduction.

## Covers (v7 ids)

- GATCOV-CAP-3: An import-linter contract shall forbid any `pyforge.<station>` module from evaluating that station's own CI gate.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

---
title: "doctor Story 24.1: The evaluator and the thresholds move out of marshal's package, together"
ticket: 1
status: done
created: '2026-12-19'
---

# Plan: doctor Story 24.1: The evaluator and the thresholds move out of marshal's package, together

## Intent

**Problem:** the guild capability GATCOV-CAP-1, GATCOV-CAP-2 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 24.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 24.1, "The evaluator and the thresholds move out of marshal's package, together".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-coverage-gate-ships-outside-every-station-it/tickets/story-the-evaluator-and-the-thresholds-move-out-of-mar-plan.md` (its status reads `done`).
- The work that enforces the rule: `scripts/coverage_gate.py` and `docs/governance/coverage-thresholds.toml` sit outside every `pyforge.<station>` package, so no station evaluates the CI gate that judges it or holds the floor that binds it.

## Covers (v7 ids)

- GATCOV-CAP-1: `coverage_gate.py` shall live outside every `pyforge.<station>` package, so no station governs the gate that judges it.
- GATCOV-CAP-2: A station shall not lower the thresholds `coverage_thresholds.toml` sets for it without the judging station's verdict.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

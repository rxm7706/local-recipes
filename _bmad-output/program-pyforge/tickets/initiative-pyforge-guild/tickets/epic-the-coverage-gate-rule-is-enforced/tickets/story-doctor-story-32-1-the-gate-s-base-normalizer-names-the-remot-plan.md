---
title: "doctor Story 32.1: The gate's base normalizer names the remote-tracking ref"
ticket: 3
status: done
created: '2026-12-19'
---

# Plan: doctor Story 32.1: The gate's base normalizer names the remote-tracking ref

## Intent

**Problem:** the guild capability GATCOV-CAP-4 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 32.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 32.1, "The gate's base normalizer names the remote-tracking ref".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-coverage-gate-diffs-against-the-remote-track/tickets/story-the-gate-s-base-normalizer-names-the-remote-trac-plan.md` (its status reads `done`).
- The work that enforces the rule: `_normalize_base` in `scripts/coverage_gates_ci.py` names `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, and `tests/scripts/test_coverage_gates_ci_driver.py` holds the cases.

## Covers (v7 ids)

- GATCOV-CAP-4: The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

---
title: "marshal Story 63.1: The station-tests lane picks suites from the remote-tracking ref"
ticket: 4
status: done
created: '2026-12-19'
---

# Plan: marshal Story 63.1: The station-tests lane picks suites from the remote-tracking ref

## Intent

**Problem:** the guild capability GATCOV-CAP-4 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by marshal Story 63.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: marshal Story 63.1, "The station-tests lane picks suites from the remote-tracking ref".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-station-tests-lane-picks-suites-from-the-rem/tickets/story-the-station-tests-lane-picks-suites-from-the-rem-plan.md` (its status reads `done`).
- The work that enforces the rule: The `pull_request` base of `.github/workflows/pyforge-station-tests.yml` names `refs/remotes/origin/${GITHUB_BASE_REF}`, and `tests/scripts/test_workflow_diff_bases_name_full_refs.py` fails on a workflow that builds a base from a short `origin/${...}`.

## Covers (v7 ids)

- GATCOV-CAP-4: The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.

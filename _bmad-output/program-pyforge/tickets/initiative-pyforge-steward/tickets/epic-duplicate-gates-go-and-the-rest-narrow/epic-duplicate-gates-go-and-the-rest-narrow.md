---
type: epic
title: "Duplicate gates go, and the rest narrow (STEWRD-CAP-223)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-223]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Duplicate gates go, and the rest narrow (STEWRD-CAP-223)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Phase 2 of the parallel-work effort. About 40 gates repeat another check or guard finished work, and several remaining checks reach further than the change they judge.

## Outcome

Each rule has one check, and each check judges only what it needs.

## Done when

- Each removed gate has no remaining caller.
- Each narrowed check still fails on a planted defect inside its scope.

## Boundaries

- Non-goal: Doctor's, marshal's and mason's own removals, which their epics carry.
- Non-goal: The receipt step, which Story 241.3 removes.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-223
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-223

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-223 declares the permanent flag `pyforge.steward.narrowed_gates`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 245 for the gate flags.

Planned scope, to be cut into Stories when the epic is refined:

- platform_ci_test_requirements_check goes.
- cap_citation_check folds into ad_citation_check, and older_skill_name_check folds into canonical_names_check.
- The docs-map-render-test and docs-gen-test lanes go.
- The gh-pr-merge-squash denial goes by a patch the operator lands.
- The three finished v7-move tests go.
- The 21 copies of the platform import guard go, and one canonical guard stays.
- Five of the six CFE retro guard copies go.
- The 20 live reruns of registered detectors go, and their fixture tests stay.
- Live-tree CI fan-out narrows, and each station declares its own trigger inputs.
- Citation checks judge only the citations a branch adds.
- workspace clean skips empty and dirty worktrees.
- Shared catalogs derive their version cells, and a missing preflight budget row is allowed.
- Cross-station meta-tests move their foreign inputs into fixtures.
- The policy enforcer map and team-memory enforcement lines follow each removal.

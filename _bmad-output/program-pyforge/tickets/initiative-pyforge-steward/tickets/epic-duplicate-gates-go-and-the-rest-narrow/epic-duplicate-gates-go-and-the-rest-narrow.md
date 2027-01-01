---
type: epic
title: "Duplicate gates go, and the rest narrow (STEWRD-CAP-223)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-223]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
surface: ["src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml", "src/shared/packages/pyforge-steward/**", "scripts/**", "tests/scripts/**", "pixi.toml", ".github/workflows/**", "docs/governance/**", "docs/reference/skills-catalog.md", "docs/reference/library-llms-full.md", "docs/reference/bmad-estate-llms-full.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-atlas/tests/**", "src/shared/packages/pyforge-doctor/tests/**", "src/shared/packages/pyforge-herald/tests/**", "src/shared/packages/pyforge-marshal/tests/**", "src/shared/packages/pyforge-mason/tests/**", "src/shared/packages/pyforge-scribe/tests/**", "src/shared/packages/pyforge-warden/tests/**", "src/platform/tests/**", "src/platform/pyproject.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
updated: 2026-12-31
---

# Duplicate gates go, and the rest narrow (STEWRD-CAP-223)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Phase 2 of the parallel-work effort. About 40 gates repeat another check or guard finished work, and several remaining checks reach further than the change they judge.

## Outcome

Each rule has one check, and each check judges only what it needs.

## Requirements

- STEWRD-CAP-223: Steward shall remove duplicate and finished gates and narrow the gates that remain.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 246.1 | duplicate and finished gates go | STEWRD-CAP-223 |
| 246.2 | remaining checks judge only what they need | STEWRD-CAP-223 |
| 246.4 | the cross-station fixture spells the conda-smithy pin once | STEWRD-CAP-223 |

## Done when

- Each removed gate has no remaining caller.
- Each narrowed check still fails on a planted defect inside its scope.
- The pin test passes, and the cross-station fixture does not spell the conda-smithy CalVer pin.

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
- Decision: 2026-12-30 — this epic is pulled forward and no longer waits on Epic 245. Duplicate or finished gates go before gate switches.
- Decision: 2026-12-30 — Stories 246.1 and 246.2 are minted for Wave 1.
- Decision: 2026-12-30 — the operator approved the exact gate list for Story 246.1. The Story names those paths. `tests/scripts/test_bmad_v7_execution_branch_page.py` also tests a living how-to page, so only its finished-move cases go. The squash denial stays until the operator lands the hook patch.

Stories:

- platform_ci_test_requirements_check goes.
- cap_citation_check folds into ad_citation_check, and older_skill_name_check folds into canonical_names_check, with the BMAD v6 skill names added to docs/governance/canonical-names.toml.
- The docs-map-render-test and docs-gen-test lanes go.
- The gh-pr-merge-squash denial stays until the operator lands the hook patch.
- The finished v7-move cases go; the living how-to cases of the execution-branch page stay.
- The 22 copies of the platform import guard go; the canonical steward guard and the platform contract stay.
- Story 246.1 removes the atlas, marshal and steward CFE retro-guard copies; mason Story 54.1 keeps mason's three copies.
- The live-tree pass goes in the inventory tests/scripts files except mason CFE tests; fixture tests stay.
- Live-tree CI fan-out narrows, and each station declares its own trigger inputs.
- Citation checks judge only the citations a branch adds.
- workspace clean skips empty and dirty worktrees.
- Shared catalogs derive their version cells, and a missing preflight budget row is allowed.
- Cross-station meta-tests move their foreign inputs into fixtures.
- The policy enforcer map and team-memory enforcement lines follow each removal.

---
type: epic
title: "Preflight reruns only the lanes that were not green, with optional producer refresh (STEWRD-CAP-218)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-218]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
surface: ["src/shared/packages/pyforge-steward/**", "docs/governance/preflight-budgets.toml", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
updated: 2026-12-31
---

# Preflight reruns only the lanes that were not green, with optional producer refresh (STEWRD-CAP-218)

## Description

Holds Story 248.1. After the 2026-12-31 ruling, that Story is the smaller rerun rule. After a red run on an unchanged tree, `pr-preflight` reruns only the lanes that were not green. WHILE `pyforge.steward.lane_cache_producers` is on, it also reruns each green producer a rerunning selected lane depends on. That flag ships off.

## Outcome

A repeated red run on an unchanged tree reruns only the lanes that were not green. Producer refresh stays off unless `pyforge.steward.lane_cache_producers` is on.

## Requirements

- STEWRD-CAP-218: WHEN a red run is repeated on an unchanged tree, `pr-preflight` shall rerun only the lanes that were not green.
- STEWRD-CAP-218: WHEN `pyforge.steward.lane_cache_producers` is on, `pr-preflight` shall rerun each green producer of a not-green selected lane.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 248.1 | preflight reruns only the lanes that were not green, with optional producer refresh | STEWRD-CAP-218 |

## Done when

- Story 248.1 is done.
- STEWRD-CAP-218 ships after 248.1 is done.

## Boundaries

- Non-goal: Full lane reuse by inputs, which the 2026-12-31 ruling dropped.
- Non-goal: Closing Epic 241, which ends at Story 241.4.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218

## Notes

- Decision: 2026-12-31 — operator ruling: defer Story 241.5. Do not build or amend it now. Move it out of Epic 241. It comes back for a decision once the preflight profile has replayed it on real run pairs, including reuse of green lanes from red runs.
- Decision: 2026-12-31 — Story 248.1 drops its after wait on 241.4. Story 241.4 is already on main, and Epic 248 does not declare a wait on Epic 241.
- Decision: 2026-12-31 — operator ruling: Story 248.1 is the first step of Wave 4, after the preflight profile. The board that relies on waves names that Story.
- Decision: 2026-12-31 — Epic 248 tickets.toml description, Done when, and Boundaries name Story 248.1 as the first step of Wave 4 after the preflight profile.
- Decision: 2026-12-31 — operator ruling: "Use the new order — Small fixes, then the three conflict Stories, then 245; 248.1 becomes the smaller rerun rule". Story 248.1 drops its other requirements.
- Decision: 2026-12-31 — Story 248.1 is Wave 4 step 3, after the small fixes and the conflict Stories. The earlier first-step ruling is replaced.
- Decision: 2027-01-01 — operator selected option flag_off: "B: add pyforge.steward.lane_cache producer-refresh flag, shipped default off. Same default speed as the ticket; turn it on when you want producers rerun. Needs flags, contract docs, and a PO amend for the on path." The lead session assigns the key `pyforge.steward.lane_cache_producers`. Shipped default off. WHILE that flag is off, a repeated red run reruns only the lanes that were not green. WHILE it is on, `pr-preflight` also reruns each green producer a rerunning selected lane depends on.

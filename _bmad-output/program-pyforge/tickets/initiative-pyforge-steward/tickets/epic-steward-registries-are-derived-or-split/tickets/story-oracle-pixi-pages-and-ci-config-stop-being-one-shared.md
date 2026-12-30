---
id: 2
type: story
title: "oracle, pixi pages and CI config stop being one shared rewrite"
parent: epic-steward-registries-are-derived-or-split
covers: [STEWRD-CAP-220]
after: [1]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.steward.derived_registries
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the oracle map, pixi pages and CI config stay one shared file each"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-registries-are-derived-or-split/epic-steward-registries-are-derived-or-split.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/bmad_v7_fold.py", "docs/foundry/**", "docs/governance/**", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/environments.md", "docs/dreams/pyforge-unifying-strategy.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# oracle, pixi pages and CI config stop being one shared rewrite

## Description

A pixi task edit changes only pixi.toml, and two branches that change unrelated tests or CI jobs touch different registry files.

A split that drops a live CI job hides a merge gate, so this is high risk.

## Requirements

- **STEWRD-CAP-220 — oracle:** The oracle map shall be derived from test metadata.
- **STEWRD-CAP-220 — contracts:** Contracts shall be split per capability.
- **STEWRD-CAP-220 — pixi:** WHEN a pixi task is edited, the change shall touch only `pixi.toml` among the pixi-derived pages.
- **STEWRD-CAP-220 — tracked:** `pixi.lock` and `environment.yaml` shall stay tracked.
- **STEWRD-CAP-220 — ci:** The CI surface registry and the preflight budgets shall be split per workflow or station.
- **STEWRD-CAP-220 — live:** Steward's live-tree tests shall read the new record formats.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: splitting `skills-lock.json` or the durations files.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-220 oracle | the test metadata | the oracle map matches the derived rows | generator check |
| STEWRD-CAP-220 contracts | two capabilities | each contract is its own file | meta-test |
| STEWRD-CAP-220 pixi | a pixi task edit | only pixi.toml changes among pixi-derived pages | unit test |
| STEWRD-CAP-220 tracked | the git tree | pixi.lock and environment.yaml stay tracked | meta-test |
| STEWRD-CAP-220 ci | two unrelated CI job edits | they touch different registry files | unit test |
| STEWRD-CAP-220 live | steward's live-tree tests | they read the new record formats | unit test |
| STEWRD-CAP-220 flag states | `pyforge.steward.derived_registries` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` |

Verify:

- STEWRD-CAP-220 oracle: given the test metadata, the oracle map matches the derived rows (generator check).
- STEWRD-CAP-220 contracts: given two capabilities, each contract is its own file (meta-test).
- STEWRD-CAP-220 pixi: given a pixi task edit, only pixi.toml changes among pixi-derived pages (unit test).
- STEWRD-CAP-220 tracked: given the git tree, pixi.lock and environment.yaml stay tracked (meta-test).
- STEWRD-CAP-220 ci: given two unrelated CI job edits, they touch different registry files (unit test).
- STEWRD-CAP-220 live: given steward's live-tree tests, they read the new record formats (unit test).
- STEWRD-CAP-220 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` runs `pyforge.steward.derived_registries` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-registries-are-derived-or-split/epic-steward-registries-are-derived-or-split.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-220
- dream — docs/dreams/pyforge-steward.md, 2026-12-30

## Notes

- This Story follows 243.1, because live-tree tests read the new ledger and map formats first.
- Pixi-derived pages and the env matrix are rendered on demand.

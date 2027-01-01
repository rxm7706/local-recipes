---
id: 1
type: story
title: "preflight reruns only the lanes that were not green"
parent: epic-preflight-reuses-each-lane-by-its-inputs
covers: [STEWRD-CAP-218]
after: []
refined: true
hitl: false
risk: high
flag:
  key: pyforge.steward.lane_cache
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "every selected lane runs"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-preflight-reuses-each-lane-by-its-inputs/epic-preflight-reuses-each-lane-by-its-inputs.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "docs/governance/preflight-budgets.toml", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# preflight reruns only the lanes that were not green

## Description

After a red run on an unchanged tree, `pr-preflight` reruns only the lanes that were not green. The earlier lane-reuse rules are dropped.

A skipped red lane would hide a failure. That is high risk.

## Requirements

- **STEWRD-CAP-218 — rerun:** WHEN a red run is repeated on an unchanged tree, `pr-preflight` shall rerun only the lanes that were not green.
- **STEWRD-CAP-218 — changed:** WHEN the tree changed since that red run, `pr-preflight` shall run every selected lane.
- **STEWRD-CAP-218 — off:** WHEN `pyforge.steward.lane_cache` is off, `pr-preflight` shall run every selected lane.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: full lane reuse by inputs, which the 2026-12-31 ruling dropped.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 rerun | a red run repeated on an unchanged tree | only the lanes that were not green run | unit test |
| STEWRD-CAP-218 changed | a tree that changed since the red run | every selected lane runs | unit test |
| STEWRD-CAP-218 off | the flag off | every selected lane runs | unit test |

Verify:

- STEWRD-CAP-218 rerun: given a red run repeated on an unchanged tree, only the lanes that were not green run (unit test).
- STEWRD-CAP-218 changed: given a tree that changed since the red run, every selected lane runs (unit test).
- STEWRD-CAP-218 off: given the flag off, every selected lane runs (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-preflight-reuses-each-lane-by-its-inputs/epic-preflight-reuses-each-lane-by-its-inputs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Beyond the criteria: a test plants one red lane and one green lane, then repeats the run on the same tree.
- Decision: 2026-12-31 — operator ruling: "Use the new order — Small fixes, then the three conflict Stories, then 245; 248.1 becomes the smaller rerun rule". Story 248.1 is Wave 4 step 3, after steps 1 and 2.

---
id: 1
type: story
title: "preflight reruns only the lanes that were not green, with optional producer refresh"
parent: epic-preflight-reuses-each-lane-by-its-inputs
covers: [STEWRD-CAP-218]
after: []
refined: true
hitl: false
risk: high
flag:
  key:
    - pyforge.steward.lane_cache
    - pyforge.steward.lane_cache_producers
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "every selected lane runs"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-preflight-reuses-each-lane-by-its-inputs/epic-preflight-reuses-each-lane-by-its-inputs.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "docs/governance/preflight-budgets.toml", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "docs/how-to/run-and-read-pr-preflight.md", "docs-site/src/content/docs/how-to/run-and-read-pr-preflight.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "src/platform/tests/test_openfeature_file_flags.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract/STEWRD-CAP-218.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# preflight reruns only the lanes that were not green, with optional producer refresh

## Description

After a red run on an unchanged tree, `pr-preflight` reruns only the lanes that were not green. The earlier lane-reuse rules are dropped.

WHILE `pyforge.steward.lane_cache_producers` is on, a rerunning lane also reruns each green producer it depends on. That flag ships off, so the default retry keeps the ticket's speed.

A skipped red lane would hide a failure. That is high risk.

## Requirements

- **STEWRD-CAP-218 — rerun:** WHEN a red run is repeated on an unchanged tree, `pr-preflight` shall rerun only the lanes that were not green.
- **STEWRD-CAP-218 — changed:** WHEN the tree changed since that red run, `pr-preflight` shall run every selected lane.
- **STEWRD-CAP-218 — off:** WHEN `pyforge.steward.lane_cache` is off, `pr-preflight` shall run every selected lane.
- **STEWRD-CAP-218 — producers off:** WHEN `pyforge.steward.lane_cache_producers` is off, `pr-preflight` shall skip a green producer as it skips any other green lane.
- **STEWRD-CAP-218 — producers on:** WHEN `pyforge.steward.lane_cache_producers` is on, `pr-preflight` shall rerun each green producer of a not-green selected lane.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: full lane reuse by inputs, which the 2026-12-31 ruling dropped.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 rerun | a red run repeated on an unchanged tree | only the lanes that were not green run | unit test |
| STEWRD-CAP-218 changed | a tree that changed since the red run | every selected lane runs | unit test |
| STEWRD-CAP-218 off | the lane-cache flag off | every selected lane runs | unit test |
| STEWRD-CAP-218 producers off | the producer-refresh flag off, a green producer of a not-green lane | the green producer is skipped | unit test |
| STEWRD-CAP-218 producers on | the producer-refresh flag on, a green producer of a not-green lane | the green producer reruns | unit test |
| STEWRD-CAP-218 lane_cache states | `pyforge.steward.lane_cache` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` |
| STEWRD-CAP-218 producers states | `pyforge.steward.lane_cache_producers` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_producers_flag.py` |

Verify:

- STEWRD-CAP-218 rerun: given a red run repeated on an unchanged tree, only the lanes that were not green run (unit test).
- STEWRD-CAP-218 changed: given a tree that changed since the red run, every selected lane runs (unit test).
- STEWRD-CAP-218 off: given the lane-cache flag off, every selected lane runs (unit test).
- STEWRD-CAP-218 producers off: given the producer-refresh flag off, a green producer of a not-green lane is skipped (unit test).
- STEWRD-CAP-218 producers on: given the producer-refresh flag on, a green producer of a not-green lane reruns (unit test).
- STEWRD-CAP-218 lane_cache states: `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` runs `pyforge.steward.lane_cache` in each of its states.
- STEWRD-CAP-218 producers states: `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_producers_flag.py` runs `pyforge.steward.lane_cache_producers` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-preflight-reuses-each-lane-by-its-inputs/epic-preflight-reuses-each-lane-by-its-inputs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Beyond the criteria: a test plants one red lane and one green lane, then repeats the run on the same tree.
- Decision: 2026-12-31 — operator ruling: "Use the new order — Small fixes, then the three conflict Stories, then 245; 248.1 becomes the smaller rerun rule". Story 248.1 is Wave 4 step 3, after steps 1 and 2.
- Decision: 2027-01-01 — operator selected option flag_off: "B: add pyforge.steward.lane_cache producer-refresh flag, shipped default off. Same default speed as the ticket; turn it on when you want producers rerun. Needs flags, contract docs, and a PO amend for the on path." The operator also wrote: "so A and B are the same - except flag allows us to turn on when we do want producers rerun". The operator asked that a new check not ship on by default after earlier default-on gates added little value and slowed the run. The lead session assigns `pyforge.steward.lane_cache_producers`, shipped off in every environment, permanent. The `flag.default` mapping stays on because `pyforge.steward.lane_cache` ships on; both keys are the permanent class, so the flag gate does not compare that mapping to the tree. WHILE the producer-refresh flag is off, its fallback is to skip a green producer as any other green lane. Close `DW-steward-248-1` when this Story lands the flag.
- The entry id and the result file keep the slug of the title this Story was minted with.

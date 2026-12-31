---
id: 1
type: story
title: "preflight reuses each lane by its inputs"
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
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md"]
surface: ["src/shared/packages/pyforge-steward/**", "docs/governance/preflight-budgets.toml", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# preflight reuses each lane by its inputs

## Description

Each preflight lane reuses its green result while its inputs are unchanged, and the receipt no longer requires the head to contain the tip of main.

A cache that misses an input reports a false green, so this is high risk.

## Requirements

- **STEWRD-CAP-218 — reuse:** WHEN a lane's inputs, command and environment match those of a green run, `pr-preflight` shall reuse that lane's result.
- **STEWRD-CAP-218 — flag state:** The cache key of a lane shall include the state of each gate switch that lane reads.
- **STEWRD-CAP-218 — changed:** WHEN any input of a lane changes, `pr-preflight` shall run that lane.
- **STEWRD-CAP-218 — undeclared:** IF a lane declares no inputs, THEN `pr-preflight` shall run that lane.
- **STEWRD-CAP-218 — day:** WHEN a lane's result depends on the day, `pr-preflight` shall include the day in that lane's cache key.
- **STEWRD-CAP-218 — off:** WHEN `PYFORGE_PREFLIGHT_REUSE` is `0`, `pr-preflight` shall run every selected lane.
- **STEWRD-CAP-218 — contain:** A green full `pr-preflight` shall record its receipt whether or not its head contains the tip of `main`.
- **STEWRD-CAP-218 — fetch:** WHEN a fetch moves the base during a run, `pr-preflight` shall keep that run's result.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 reuse | a resolved bookkeeping-only conflict | only the lanes whose inputs changed run | unit test |
| STEWRD-CAP-218 flag state | a cached lane after one of its gate switches changes | that lane runs | unit test |
| STEWRD-CAP-218 changed | one changed input of a cached lane | that lane runs | unit test |
| STEWRD-CAP-218 undeclared | a lane with no declared inputs | that lane runs | unit test |
| STEWRD-CAP-218 day | a day-bound lane on the next day | that lane runs | unit test |
| STEWRD-CAP-218 off | PYFORGE_PREFLIGHT_REUSE=0 | every selected lane runs | unit test |
| STEWRD-CAP-218 contain | a green full run whose head lacks the tip of main | the receipt is recorded | unit test |
| STEWRD-CAP-218 fetch | a base that moves during a run | the result is kept | unit test |
| STEWRD-CAP-218 flag states | `pyforge.steward.lane_cache` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` |

Verify:

- STEWRD-CAP-218 reuse: given a resolved bookkeeping-only conflict, only the lanes whose inputs changed run (unit test).
- STEWRD-CAP-218 flag state: given a cached lane after one of its gate switches changes, that lane runs (unit test).
- STEWRD-CAP-218 changed: given one changed input of a cached lane, that lane runs (unit test).
- STEWRD-CAP-218 undeclared: given a lane with no declared inputs, that lane runs (unit test).
- STEWRD-CAP-218 day: given a day-bound lane on the next day, that lane runs (unit test).
- STEWRD-CAP-218 off: given PYFORGE_PREFLIGHT_REUSE=0, every selected lane runs (unit test).
- STEWRD-CAP-218 contain: given a green full run whose head lacks the tip of main, the receipt is recorded (unit test).
- STEWRD-CAP-218 fetch: given a base that moves during a run, the result is kept (unit test).
- STEWRD-CAP-218 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` runs `pyforge.steward.lane_cache` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-preflight-reuses-each-lane-by-its-inputs/epic-preflight-reuses-each-lane-by-its-inputs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Beyond the criteria: a meta-test holds each lane's declared inputs to the paths its tests read.
- Decision: 2026-12-31 — doctor Story 96.4 is done. This Story is the first step of Wave 4, after the preflight profile and the keep-or-drop ruling. Do not build or amend it before that ruling.

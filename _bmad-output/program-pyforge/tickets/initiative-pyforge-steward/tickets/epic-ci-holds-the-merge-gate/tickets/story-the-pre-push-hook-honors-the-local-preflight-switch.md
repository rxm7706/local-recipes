---
id: 4
type: story
title: "the pre-push hook honors the local preflight switch"
parent: epic-ci-holds-the-merge-gate
covers: [STEWRD-CAP-218]
after: [3]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.steward.gate.pre_push
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the pre-push hook runs as before"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md"]
surface: ["scripts/pre_push_preflight.sh", ".pre-commit-config.yaml", "src/shared/packages/pyforge-steward/**", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# the pre-push hook honors the local preflight switch

## Description

The pre-push hook runs local preflight as PYFORGE_PREFLIGHT sets it, touched by default, and journals each opt-out.

A wrong default either slows every push or hides failures until CI, so this is medium risk.

## Requirements

- **STEWRD-CAP-218 — default:** WHEN `PYFORGE_PREFLIGHT` is unset, the pre-push hook shall run `pr-preflight` at the `touched` scope.
- **STEWRD-CAP-218 — off:** WHEN `PYFORGE_PREFLIGHT` is `off`, the pre-push hook shall let the push through without a preflight.
- **STEWRD-CAP-218 — journal:** WHEN `PYFORGE_PREFLIGHT` is `off`, the pre-push hook shall journal the opt-out with its reason.
- **STEWRD-CAP-218 — full:** WHEN `PYFORGE_PREFLIGHT` is `full`, the pre-push hook shall run `pr-preflight` at the `full` scope.
- **STEWRD-CAP-218 — alias:** WHEN `PYFORGE_PREFLIGHT_SKIP` is `1`, the pre-push hook shall act as for `off`.
- **STEWRD-CAP-218 — unknown:** IF `PYFORGE_PREFLIGHT` holds another value, THEN the pre-push hook shall refuse the push and name the three values.
- **STEWRD-CAP-218 — red:** IF the preflight that the hook runs is red, THEN the pre-push hook shall refuse the push.
- **STEWRD-CAP-218 — flags:** In every scope, the pre-push hook's preflight shall honor each lane's gate switch.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 default | a push with the switch unset | the touched scope runs | hook test |
| STEWRD-CAP-218 off | a push with off | the push goes through and no preflight runs | hook test |
| STEWRD-CAP-218 journal | a push with off and a reason | the skip journal holds that reason | hook test |
| STEWRD-CAP-218 full | a push with full | the full scope runs | hook test |
| STEWRD-CAP-218 alias | a push with PYFORGE_PREFLIGHT_SKIP=1 | the push goes through as for off | hook test |
| STEWRD-CAP-218 unknown | a push with an unknown value | the push is refused and the values are named | hook test |
| STEWRD-CAP-218 red | a red touched run | the push is refused | hook test |
| STEWRD-CAP-218 flags | a touched run with one lane switched off | that lane is recorded as skipped | unit test |
| STEWRD-CAP-218 flag states | `pyforge.steward.gate.pre_push` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_flag.py` |

Verify:

- STEWRD-CAP-218 default: given a push with the switch unset, the touched scope runs (hook test).
- STEWRD-CAP-218 off: given a push with off, the push goes through and no preflight runs (hook test).
- STEWRD-CAP-218 journal: given a push with off and a reason, the skip journal holds that reason (hook test).
- STEWRD-CAP-218 full: given a push with full, the full scope runs (hook test).
- STEWRD-CAP-218 alias: given a push with PYFORGE_PREFLIGHT_SKIP=1, the push goes through as for off (hook test).
- STEWRD-CAP-218 unknown: given a push with an unknown value, the push is refused and the values are named (hook test).
- STEWRD-CAP-218 red: given a red touched run, the push is refused (hook test).
- STEWRD-CAP-218 flags: given a touched run with one lane switched off, that lane is recorded as skipped (unit test).
- STEWRD-CAP-218 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_flag.py` runs `pyforge.steward.gate.pre_push` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Marshal's own pushes use PYFORGE_PREFLIGHT_SKIP=1, so the alias stays.
- This Story follows 241.3, so local preflight is relaxed only once CI enforces the gate.
- needs: doctor:96.4

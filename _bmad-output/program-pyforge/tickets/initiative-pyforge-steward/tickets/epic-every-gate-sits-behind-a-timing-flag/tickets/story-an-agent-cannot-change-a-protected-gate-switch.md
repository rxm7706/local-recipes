---
id: 2
type: story
title: "an agent cannot change a protected gate switch"
parent: epic-every-gate-sits-behind-a-timing-flag
covers: [STEWRD-CAP-222]
after: [1]
refined: false
hitl: true
risk: high
flag:
  key: pyforge.steward.gate_flags
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "each protected gate switch stays as Story 245.1 left it"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-gate-sits-behind-a-timing-flag/epic-every-gate-sits-behind-a-timing-flag.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md", "docs/governance/guild-roster.json", "docs/reference/story-spec-flag-block.md"]
surface: ["src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-mason/**", ".github/workflows/**", "scripts/**", "tests/scripts/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/platform/tests/test_openfeature_file_flags.py", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "pixi.toml", ".pre-commit-config.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/github-workflows.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md"]
---

# an agent cannot change a protected gate switch

## Description

An agent cannot change a protected gate's switch. The operator lands the session-hook patch that refuses that change.

The protected set is `flag_gate_check`, `ledger-regression`, `writer-lock`, `record_loss_check`, the secret scans, `lint-types`, the station suites, marshal's verification, failed-review and red-CI gates, and the core session denials. A missed refusal lets an agent switch off a gate that judges its own change, so this is high risk.

Operator step: apply the session-hook patch this Story prepares. The session guard, its denial rows and the files that register it change only by that patch.

## Requirements

- **STEWRD-CAP-222 — protected:** The gate registry shall mark `flag_gate_check`, `ledger-regression`, `writer-lock`, `record_loss_check`, `secret_scans`, `lint-types`, `station_suites`, `marshal_verification`, `marshal_failed_review`, `marshal_red_ci` and `session_denials` as protected.
- **STEWRD-CAP-222 — refuse:** IF an agent tries to change a protected gate's switch, THEN Steward shall refuse the change.
- **STEWRD-CAP-222 — operator:** WHEN the operator changes a protected gate's switch, Steward shall accept the change.
- **STEWRD-CAP-222 — open:** WHEN an agent changes an unprotected gate's switch, Steward shall accept the change.
- **STEWRD-CAP-222 — hook:** WHEN the operator lands the session-hook patch, the session hook shall refuse an agent's write to a protected gate switch.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Must not change: the session guard, its denial rows and the files that register it, except by the operator's patch.
- Not in this Story: wiring remaining gates, which Story 245.1 carries.
- Not in this Story: removing gates, which Epic 246 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-222 protected | the gate registry | each named protected gate is marked | meta-test |
| STEWRD-CAP-222 refuse | an agent write to a protected gate switch | the write is refused | unit test of the prepared hook patch |
| STEWRD-CAP-222 operator | an operator change to a protected gate switch | the change is accepted | unit test |
| STEWRD-CAP-222 open | an agent change to an unprotected gate switch | the change is accepted | unit test |
| STEWRD-CAP-222 hook | the operator-applied session-hook patch | an agent's write to a protected gate switch is refused | live check after the operator step |
| STEWRD-CAP-222 flag states | `pyforge.steward.gate_flags` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` |

Verify:

- STEWRD-CAP-222 protected: given the gate registry, each named protected gate is marked (meta-test).
- STEWRD-CAP-222 refuse: given an agent write to a protected gate switch, the write is refused (unit test of the prepared hook patch).
- STEWRD-CAP-222 operator: given an operator change to a protected gate switch, the change is accepted (unit test).
- STEWRD-CAP-222 open: given an agent change to an unprotected gate switch, the change is accepted (unit test).
- STEWRD-CAP-222 hook: given the operator-applied session-hook patch, an agent's write to a protected gate switch is refused (live check after the operator step).
- STEWRD-CAP-222 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` runs `pyforge.steward.gate_flags` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-gate-sits-behind-a-timing-flag/epic-every-gate-sits-behind-a-timing-flag.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-222
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)
- hook — docs/governance/guild-roster.json, session_denials session-guard-write

## Notes

- hitl: the operator lands the session-hook patch that protects the protected gate flags.
- Beyond the criteria: the builder prepares the patch and its tests on a scratch clone and hands the operator the patch file.
- Decision: 2026-12-29 — the operator lands the session-hook patch that protects the protected gate flags.

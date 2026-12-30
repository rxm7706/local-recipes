---
id: 1
type: story
title: "a permanent flag has no cleanup clock"
parent: epic-the-flag-rule-holds-permanent-and-gate-flags
covers: [DOCTOR-CAP-124]
after: []
refined: true
hitl: false
risk: high
flag:
  key: pyforge.doctor.permanent_flags
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "every flag keeps the 90-day clock"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md"]
surface: ["scripts/flag_rule.py", "scripts/flag_gate_check.py", "tests/scripts/**", "docs/reference/story-spec-flag-block.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-marshal/**", "src/platform/tests/test_openfeature_file_flags.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# a permanent flag has no cleanup clock

## Description

A flag may be declared permanent, with no 90-day cleanup clock, and the flag gate stops comparing its declared default with the live tree.

This changes the rule that judges every flagged Story, so this is high risk.

## Requirements

- **DOCTOR-CAP-124 — class:** The flag tree shall accept a permanent flag with no cleanup date.
- **DOCTOR-CAP-124 — clock:** The flag gate shall raise no cleanup finding for a permanent flag.
- **DOCTOR-CAP-124 — mismatch:** The flag gate shall raise no `flag-default-env-mismatch` finding for a permanent flag.
- **DOCTOR-CAP-124 — clock kept:** IF a flag outside the permanent class is past its cleanup date, THEN the flag gate shall fail as it does today.
- **DOCTOR-CAP-124 — block:** A Story's `flag:` block shall accept a permanent cleanup value.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 class | a permanent flag in the tree | metadata validation passes | unit test |
| DOCTOR-CAP-124 clock | a permanent flag on for over 90 days | no cleanup finding | unit test |
| DOCTOR-CAP-124 mismatch | a permanent flag whose live value differs from its Story | no mismatch finding | unit test |
| DOCTOR-CAP-124 clock kept | an overdue ordinary flag | flag-clock-overdue FAIL | unit test |
| DOCTOR-CAP-124 block | a Story block with a permanent cleanup | the block is valid | unit test |
| DOCTOR-CAP-124 flag states | `pyforge.doctor.permanent_flags` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-doctor/tests/unit/test_permanent_flags_flag.py` |

Verify:

- DOCTOR-CAP-124 class: given a permanent flag in the tree, metadata validation passes (unit test).
- DOCTOR-CAP-124 clock: given a permanent flag on for over 90 days, no cleanup finding (unit test).
- DOCTOR-CAP-124 mismatch: given a permanent flag whose live value differs from its Story, no mismatch finding (unit test).
- DOCTOR-CAP-124 clock kept: given an overdue ordinary flag, flag-clock-overdue FAIL (unit test).
- DOCTOR-CAP-124 block: given a Story block with a permanent cleanup, the block is valid (unit test).
- DOCTOR-CAP-124 flag states: `src/shared/packages/pyforge-doctor/tests/unit/test_permanent_flags_flag.py` runs `pyforge.doctor.permanent_flags` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md, Currency reconciliation — 2026-12-29 (gate flags)

## Notes

- Beyond the criteria: run flag-gate-check on the finished tree and read its exit code.
- This amends flag-governance ruling Q4.

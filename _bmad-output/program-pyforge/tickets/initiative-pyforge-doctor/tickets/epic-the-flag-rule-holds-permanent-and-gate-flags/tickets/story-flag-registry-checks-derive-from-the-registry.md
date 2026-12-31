---
id: 3
type: story
title: "flag registry checks derive from the registry"
parent: epic-the-flag-rule-holds-permanent-and-gate-flags
covers: [DOCTOR-CAP-124]
after: [1]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.doctor.derived_flag_checks
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the hand-kept flag tables"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md"]
surface: ["src/shared/packages/pyforge-core/**", "src/platform/tests/test_openfeature_file_flags.py", "src/shared/packages/pyforge-marshal/**", "docs/reference/story-spec-flag-block.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "src/shared/packages/pyforge-doctor/**"]
---

# flag registry checks derive from the registry

## Description

Checks derived from the flag registry replace the hand-kept _SHIPPED_CLOCKS and _SHIPPED_BOOLEANS tables.

A weaker check could let a malformed flag through, so this is medium risk.

## Requirements

- **DOCTOR-CAP-124 — clocks:** The core flag tests shall check each flag's metadata from the registry alone.
- **DOCTOR-CAP-124 — booleans:** The platform flag tests shall check each boolean flag from the registry alone.
- **DOCTOR-CAP-124 — new:** WHEN a valid flag joins the registry, the flag tests shall pass without an edit.
- **DOCTOR-CAP-124 — bad:** IF a registry flag is malformed, THEN the flag tests shall fail and name it.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 clocks | the core flag tests | no hand-kept clock table | meta-test |
| DOCTOR-CAP-124 booleans | the platform flag tests | no hand-kept boolean table | meta-test |
| DOCTOR-CAP-124 new | a fixture registry with one more valid flag | the checks pass | unit test |
| DOCTOR-CAP-124 bad | a fixture registry with a malformed flag | the checks fail and name it | unit test |
| DOCTOR-CAP-124 flag states | `pyforge.doctor.derived_flag_checks` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-doctor/tests/unit/test_derived_flag_checks_flag.py` |

Verify:

- DOCTOR-CAP-124 clocks: given the core flag tests, no hand-kept clock table (meta-test).
- DOCTOR-CAP-124 booleans: given the platform flag tests, no hand-kept boolean table (meta-test).
- DOCTOR-CAP-124 new: given a fixture registry with one more valid flag, the checks pass (unit test).
- DOCTOR-CAP-124 bad: given a fixture registry with a malformed flag, the checks fail and name it (unit test).
- DOCTOR-CAP-124 flag states: `src/shared/packages/pyforge-doctor/tests/unit/test_derived_flag_checks_flag.py` runs `pyforge.doctor.derived_flag_checks` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Marshal's landing heal reads these tables today and follows the change.

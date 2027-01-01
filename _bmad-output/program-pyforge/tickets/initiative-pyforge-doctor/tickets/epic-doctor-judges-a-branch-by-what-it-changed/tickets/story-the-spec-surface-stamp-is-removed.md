---
id: 1
type: story
title: "the spec-surface stamp is removed"
parent: epic-doctor-judges-a-branch-by-what-it-changed
covers: [DOCTOR-CAP-122]
after: ["96.4"]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.doctor.narrowed_docs_checks
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the spec-surface stamp still runs in detectors-ci"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-judges-a-branch-by-what-it-changed/epic-doctor-judges-a-branch-by-what-it-changed.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md"]
surface: ["src/shared/packages/pyforge-doctor/**", "scripts/spec_surface_check.py", "scripts/chain_currency_sweep_check.py", "scripts/docs_*.py", "scripts/detectors.py", "docs/MAP.md", "docs/map.yaml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md"]
---

# the spec-surface stamp is removed

## Description

No spec-surface stamp runs in detectors-ci. A branch no longer writes a stamp to land. Two branches that change different files under one Spec can merge without a stamp conflict.

This Story removes a gate, so a missed path can land unchecked. That is high risk.

## Requirements

- **DOCTOR-CAP-122 — stamp:** `detectors-ci` shall run no spec-surface stamp.
- **DOCTOR-CAP-122 — land:** WHEN a branch lands, Doctor shall write no spec-surface stamp.
- **DOCTOR-CAP-122 — flag:** WHILE `pyforge.doctor.narrowed_docs_checks` is off, the spec-surface stamp shall still run.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the rest of Epic 94, which stays for Wave 5.
- Not in this Story: memlog split, which Story 95.1 carries.
- Waits on Story 96.4, the gate-flag reader. Story 96.4 is done.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-122 stamp | detectors-ci on a pull request | no spec-surface stamp runs | unit test |
| DOCTOR-CAP-122 land | a landing branch | no stamp file is written | unit test |
| DOCTOR-CAP-122 flag | the flag off | the stamp still runs | unit test |

Verify:

- DOCTOR-CAP-122 stamp: given detectors-ci on a pull request, no spec-surface stamp runs (unit test).
- DOCTOR-CAP-122 land: given a landing branch, no stamp file is written (unit test).
- DOCTOR-CAP-122 flag: given the flag off, the stamp still runs (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-judges-a-branch-by-what-it-changed/epic-doctor-judges-a-branch-by-what-it-changed.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-122
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Beyond the criteria: a test plants a stamp call and shows detectors-ci no longer runs it.
- Decision: 2026-12-31 — Wave 4 step 2a. Story 94.1 lands before Story 95.1. The remaining Epic 94 work stays for Wave 5.

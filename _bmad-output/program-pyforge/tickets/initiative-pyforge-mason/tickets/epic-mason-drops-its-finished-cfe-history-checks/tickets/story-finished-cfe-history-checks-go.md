---
id: 1
type: story
title: "finished CFE history checks go"
parent: epic-mason-drops-its-finished-cfe-history-checks
covers: [MASON-CAP-39]
after: []
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.mason.gate.cfe_seam
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the finished CFE history checks still run"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-mason.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-drops-its-finished-cfe-history-checks/epic-mason-drops-its-finished-cfe-history-checks.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md"]
surface: ["src/shared/packages/pyforge-mason/**", "scripts/mason_cfe_surface_check.py", "scripts/cfe_rebuild_guard_check.py", ".github/workflows/detectors.yml", "pixi.toml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md"]
---

# finished CFE history checks go

## Description

mason_cfe_surface_check and the CFE rebuild guard no longer run, and mason's seam tests still fail on a planted fork of the wrapped skill.

Removing the wrong check would let a forked skill ship, so this is medium risk.

## Requirements

- **MASON-CAP-39 — surface:** `mason_cfe_surface_check` shall no longer run in detectors-ci or CI.
- **MASON-CAP-39 — rebuild:** The CFE rebuild guard and its blocking CI step shall no longer run.
- **MASON-CAP-39 — req:** MASON-REQ-45 shall retire with `mason_cfe_surface_check`.
- **MASON-CAP-39 — seam:** Mason's seam tests shall still fail on a planted fork of the wrapped skill.
- **MASON-CAP-39 — kept:** Mason's seam tests shall stay.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Must not change: mason's seam tests, which stay.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-39 surface | detectors-ci and CI | mason_cfe_surface_check does not run | meta-test |
| MASON-CAP-39 rebuild | detectors-ci and CI | the CFE rebuild guard does not run | meta-test |
| MASON-CAP-39 req | the mason initiative ticket | MASON-REQ-45 is retired | read-through |
| MASON-CAP-39 seam | a planted fork of the wrapped skill | the seam tests fail | unit test |
| MASON-CAP-39 kept | the mason suite | the seam tests still run | meta-test |
| MASON-CAP-39 flag states | `pyforge.mason.gate.cfe_seam` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py` |

Verify:

- MASON-CAP-39 surface: given detectors-ci and CI, mason_cfe_surface_check does not run (meta-test).
- MASON-CAP-39 rebuild: given detectors-ci and CI, the CFE rebuild guard does not run (meta-test).
- MASON-CAP-39 req: given the mason initiative ticket, MASON-REQ-45 is retired (read-through).
- MASON-CAP-39 seam: given a planted fork of the wrapped skill, the seam tests fail (unit test).
- MASON-CAP-39 kept: given the mason suite, the seam tests still run (meta-test).
- MASON-CAP-39 flag states: `src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py` runs `pyforge.mason.gate.cfe_seam` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-drops-its-finished-cfe-history-checks/epic-mason-drops-its-finished-cfe-history-checks.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md, MASON-CAP-39
- dream — docs/dreams/pyforge-mason.md, 2026-12-30

## Notes

- Decision: 2026-12-29, operator: 'Remove only MASON-REQ-45 from MASON-CAP-7. Keep mason's seam tests.'
- This Story does not wait on steward Epic 245.
- This Story does not wait on doctor Story 96.4. The finished checks go in Wave 1.
- Epic 245 later puts the remaining seam tests behind `pyforge.mason.gate.cfe_seam`.

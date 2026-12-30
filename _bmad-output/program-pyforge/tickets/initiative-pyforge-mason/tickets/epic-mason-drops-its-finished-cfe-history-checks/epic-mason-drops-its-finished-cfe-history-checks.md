---
type: epic
title: "Mason drops its finished CFE history checks (MASON-CAP-39)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-39]
sources: [docs/dreams/pyforge-mason.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
surface: ["src/shared/packages/pyforge-mason/**", "scripts/mason_cfe_surface_check.py", "scripts/cfe_rebuild_guard_check.py", ".github/workflows/detectors.yml", "pixi.toml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md"]
updated: 2026-12-30
---

# Mason drops its finished CFE history checks (MASON-CAP-39)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Mason drops its finished CFE history checks". Phase 2 of the parallel-work effort. mason_cfe_surface_check judges every commit in history that touches mason, and the CFE rebuild guard still blocks for a campaign that closed.

## Outcome

Mason's seam with conda-forge-expert is held by its live tests alone.

## Requirements

- MASON-CAP-39: Mason shall drop the finished checks of its commit history against the conda-forge-expert surface and keep its seam tests.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 54.1 | finished CFE history checks go | MASON-CAP-39 |

## Done when

- Neither check runs in detectors-ci or CI.
- Mason's seam tests still fail on a planted fork of the wrapped skill.

## Boundaries

- Non-goal: Mason's seam tests, which stay (operator answer of 2026-12-29).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, MASON-CAP-39
- dream — docs/dreams/pyforge-mason.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md, MASON-CAP-39
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — MASON-CAP-39 declares the permanent flag `pyforge.mason.gate.cfe_seam`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on doctor Epic 96. Its Stories carry the matching needs lines when they are cut.
- Decision: 2026-12-30 — this epic is pulled forward and no longer waits on steward Epic 245. Finished checks go before gate switches. Story 54.1 does not wait on doctor Story 96.4. Epic 245 later puts the remaining seam tests behind the gate switch.
- Decision: 2026-12-30 — Story 54.1 is minted for Wave 1.
- Decision: 2026-12-29, operator: 'Remove only MASON-REQ-45 from MASON-CAP-7. Keep mason's seam tests.' The earlier Source conflict is settled.

Stories:

- mason_cfe_surface_check goes, and MASON-REQ-45 retires with it.
- The CFE rebuild guard and its blocking CI step go.
- The remaining seam tests stay. Epic 245 later puts them behind one binary on/off gate switch.

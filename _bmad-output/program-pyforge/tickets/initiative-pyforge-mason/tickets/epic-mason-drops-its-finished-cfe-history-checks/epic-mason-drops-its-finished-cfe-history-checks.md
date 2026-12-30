---
type: epic
title: "Mason drops its finished CFE history checks (MASON-CAP-39)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-39]
sources: [docs/dreams/pyforge-mason.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Mason drops its finished CFE history checks (MASON-CAP-39)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Mason drops its finished CFE history checks". Phase 2 of the parallel-work effort. mason_cfe_surface_check judges every commit in history that touches mason, and the CFE rebuild guard still blocks for a campaign that closed.

## Outcome

Mason's seam with conda-forge-expert is held by its live tests alone.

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
- Decision: 2026-12-29, operator: 'Remove only MASON-REQ-45 from MASON-CAP-7. Keep mason's seam tests.' The earlier Source conflict is settled.

Planned scope, to be cut into Stories when the epic is refined:

- mason_cfe_surface_check goes, and MASON-REQ-45 retires with it.
- The CFE rebuild guard and its blocking CI step go.
- The remaining seam tests sit behind one gate flag.

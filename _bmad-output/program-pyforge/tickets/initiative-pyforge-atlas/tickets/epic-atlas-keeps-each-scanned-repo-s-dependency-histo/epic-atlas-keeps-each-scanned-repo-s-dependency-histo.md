---
type: epic
title: "Atlas keeps each scanned repo's dependency history (spec-pyforge-atlas CAP-61)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-61, ATLAS-REQ-69]
sources: []
companions: []
after: []
status: done
risk: low
---

# Atlas keeps each scanned repo's dependency history (spec-pyforge-atlas ATLAS-CAP-61)

## Description

**Spec binding.** Minted 2026-09-28 from the station Dream's entry *Atlas keeps each scanned repo's dependency history,
so a fix knows when a dependency arrived and which other repos carry it* — carried from the Warden Dream's entry of the
same day (the security-scanning intake, whose Phase 2 persisted a `dependency_graphs` table per repo and commit).
Warden's actuator and fleet scan (`spec-pyforge-warden:WARDEN-CAP-24`, `spec-pyforge-warden:WARDEN-CAP-26`) read the history. **HARD boundaries:** Atlas
measures, Warden judges — the dataset carries no verdict, score or threshold; no hook or file is ever written into a
scanned repo; no `sqlite3` import and no `subprocess` import under `src/pyforge/atlas` (AD-4's F1 gate, the no-inline-IO
gate — `git` and `git pkgs` run through `pyforge.core.process`); no webhook; no import of `pyforge.warden` or
`django_warden_fabric`; every story ships behind its flag (`spec-feature-flag-governance:FTFLAG-CAP-1`).

## Outcome

Spec binding.

## Requirements

- ATLAS-CAP-61: Atlas keeps each scanned repo's dependency history
- ATLAS-REQ-69 (FR-69): Atlas shall keep each scanned repo's dependency history ← ATLAS-CAP-61

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-61 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).

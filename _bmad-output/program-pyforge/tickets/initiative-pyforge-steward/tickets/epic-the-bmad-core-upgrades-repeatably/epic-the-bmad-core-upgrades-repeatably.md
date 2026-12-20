---
type: epic
title: "The BMAD core upgrades repeatably"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-13, STEWRD-CAP-14, STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-17, STEWRD-CAP-37, STEWRD-CAP-39]
sources: []
companions: []
after: []
status: done
risk: low
---

# The BMAD core upgrades repeatably

## Description

**Spec binding.** Decomposes `spec-bmad-method-core-upgrade` (this station's specs/ dir;
authored 2026-08-21 from `docs/dreams/bmad-method-core-upgrade.md`, grounded in that day's
live 6.10.0→6.11.0 upgrade session — the second manual one-off, which re-hit the first's
traps). Ownership resolved 2026-08-15 in the Dream: steward owns the mutating apply half;
detection stays doctor's (shipped 10.1/10.2). The spec's `failure-modes.md` companion is
the trap catalog every story's tests draw from. Report-only for foreign-station surfaces —
steward reports, owners act.

## Outcome

Spec binding.

## Requirements

- STEWRD-CAP-9: Pre-flight diff (report-only)
- STEWRD-CAP-10: Deliberate, reviewable apply
- STEWRD-CAP-11: Custom-surface reconciliation
- STEWRD-CAP-12: Downstream pin fan-out report (report-only)
- STEWRD-CAP-13: Post-apply verification gate
- STEWRD-CAP-14: Non-interactive installer drive
- STEWRD-CAP-15: Custom-module awareness
- STEWRD-CAP-16: Local-customization scan and re-apply
- STEWRD-CAP-17: Deliberate shim retirement (`--no-shims`)
- STEWRD-CAP-37: Release cadence is one runbook
- STEWRD-CAP-39: Shim retirement (relay)

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-13, STEWRD-CAP-14, STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-17, STEWRD-CAP-37, STEWRD-CAP-39 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).

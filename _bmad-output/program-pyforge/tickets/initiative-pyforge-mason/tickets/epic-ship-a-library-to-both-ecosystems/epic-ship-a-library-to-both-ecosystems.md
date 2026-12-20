---
type: epic
title: "Ship a library to both ecosystems"
parent: initiative-pyforge-mason
covers: [MASON-REQ-15, MASON-REQ-16, MASON-REQ-17, MASON-REQ-18, MASON-REQ-19, MASON-REQ-20, MASON-REQ-21, MASON-REQ-22, MASON-REQ-23, MASON-REQ-24, MASON-REQ-40, MASON-REQ-50]
sources: []
companions: []
after: []
status: done
risk: low
---

# Ship a library to both ecosystems

## Description

**Goal:** One command builds a library and ships it to PyPI, a conda channel, and conda-forge —
reporting each target's true state.

**FRs covered:** FR-15 – FR-24, FR-40, FR-50
**NFRs:** NFR-2, NFR-7, NFR-8, NFR-9, NFR-10
**ADs:** AD-6, AD-9, AD-10, AD-11, AD-12, AD-14

## Outcome

Goal: One command builds a library and ships it to PyPI, a conda channel, and conda-forge — reporting each target's true state.

## Requirements

- MASON-REQ-15 (FR-15): `mason package build` ← MASON-CAP-3
- MASON-REQ-16 (FR-16): `mason package ship` and the target vocabulary ← MASON-CAP-3
- MASON-REQ-17 (FR-17): Asymmetric ship reporting ← MASON-CAP-3
- MASON-REQ-18 (FR-18): Partial-failure semantics ← MASON-CAP-3
- MASON-REQ-19 (FR-19): Dry-run by default for shipping ← MASON-CAP-3
- MASON-REQ-20 (FR-20): Credential handling ← MASON-CAP-3
- MASON-REQ-21 (FR-21): `--target` project shapes ← MASON-CAP-3
- MASON-REQ-22 (FR-22): Version consistency check ← MASON-CAP-3
- MASON-REQ-23 (FR-23): Recipe sourcing for `conda-forge` shipping ← MASON-CAP-3
- MASON-REQ-24 (FR-24): Self-hosting ← MASON-CAP-3
- MASON-REQ-40 (FR-40): Engine provisioning ← MASON-CAP-6
- MASON-REQ-50 (FR-50): Rehearsal before an irreversible publish ← MASON-CAP-3

## Done when

- Every story of this epic is done and requirements MASON-REQ-15, MASON-REQ-16, MASON-REQ-17, MASON-REQ-18, MASON-REQ-19, MASON-REQ-20, MASON-REQ-21, MASON-REQ-22, MASON-REQ-23, MASON-REQ-24, MASON-REQ-40, MASON-REQ-50 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 3` (ledger key `epic-3`: done).

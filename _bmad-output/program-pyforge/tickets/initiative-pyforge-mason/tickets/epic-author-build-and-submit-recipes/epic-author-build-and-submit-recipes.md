---
type: epic
title: "Author, build, and submit recipes"
parent: initiative-pyforge-mason
covers: [MASON-REQ-1, MASON-REQ-4, MASON-REQ-6, MASON-REQ-7, MASON-REQ-8, MASON-REQ-9, MASON-REQ-10, MASON-REQ-11, MASON-REQ-12, MASON-REQ-13, MASON-REQ-14, MASON-REQ-42, MASON-REQ-43]
sources: []
companions: []
after: []
status: done
risk: low
---

# Author, build, and submit recipes

## Description

**Goal:** The full conda-forge recipe lifecycle through Mason's verbs, with zero recipe knowledge in
Mason.

**FRs covered:** FR-1, FR-4, FR-6, FR-7 – FR-14, FR-42, FR-43
**NFRs:** NFR-1, NFR-2, NFR-5, NFR-16
**ADs:** AD-1, AD-2, AD-3, AD-4, AD-9, AD-14

## Outcome

Goal: The full conda-forge recipe lifecycle through Mason's verbs, with zero recipe knowledge in Mason.

## Requirements

- MASON-REQ-1 (FR-1): … FR-64 since 2026-11-10, the later ones registered in the dated Currency reconciliation sections).
- MASON-REQ-4 (FR-4): Typed invocation result ← MASON-CAP-1
- MASON-REQ-6 (FR-6): Credential isolation ← MASON-CAP-1
- MASON-REQ-7 (FR-7): `mason recipe new` ← MASON-CAP-2
- MASON-REQ-8 (FR-8): `mason recipe validate` ← MASON-CAP-2
- MASON-REQ-9 (FR-9): `mason recipe build` ← MASON-CAP-2
- MASON-REQ-10 (FR-10): `mason recipe diagnose` ← MASON-CAP-2
- MASON-REQ-11 (FR-11): `mason recipe optimize` ← MASON-CAP-2
- MASON-REQ-12 (FR-12): `mason recipe scan` ← MASON-CAP-2
- MASON-REQ-13 (FR-13): `mason recipe submit` ← MASON-CAP-2
- MASON-REQ-14 (FR-14): `mason recipe update` ← MASON-CAP-2
- MASON-REQ-42 (FR-42): No recipe knowledge in Mason ← MASON-CAP-7
- MASON-REQ-43 (FR-43): Adapter is the sole CFE caller ← MASON-CAP-7

## Done when

- Every story of this epic is done and requirements MASON-REQ-1, MASON-REQ-4, MASON-REQ-6, MASON-REQ-7, MASON-REQ-8, MASON-REQ-9, MASON-REQ-10, MASON-REQ-11, MASON-REQ-12, MASON-REQ-13, MASON-REQ-14, MASON-REQ-42, MASON-REQ-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).

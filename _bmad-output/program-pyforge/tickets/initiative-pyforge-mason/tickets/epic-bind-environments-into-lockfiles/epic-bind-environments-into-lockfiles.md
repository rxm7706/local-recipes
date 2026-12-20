---
type: epic
title: "Bind environments into lockfiles"
parent: initiative-pyforge-mason
covers: [MASON-REQ-25, MASON-REQ-26, MASON-REQ-27, MASON-REQ-28, MASON-REQ-29, MASON-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Bind environments into lockfiles

## Description

**Goal:** One lockfile across conda and pip, and a CI check that it is current.

**FRs covered:** FR-25 – FR-29
**NFRs:** NFR-5, NFR-12
**ADs:** AD-6, AD-12

## Outcome

Goal: One lockfile across conda and pip, and a CI check that it is current.

## Requirements

- MASON-REQ-25 (FR-25): `mason environment lock` ← MASON-CAP-4
- MASON-REQ-26 (FR-26): Manifest discovery ← MASON-CAP-4
- MASON-REQ-27 (FR-27): Platform targeting ← MASON-CAP-4
- MASON-REQ-28 (FR-28): Lock verification ← MASON-CAP-4
- MASON-REQ-29 (FR-29): Engine reporting ← MASON-CAP-4
- MASON-CAP-4: `mason environment`: dependency binding

## Done when

- Every story of this epic is done and requirements MASON-REQ-25, MASON-REQ-26, MASON-REQ-27, MASON-REQ-28, MASON-REQ-29, MASON-CAP-4 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 4` (ledger key `epic-4`: done).

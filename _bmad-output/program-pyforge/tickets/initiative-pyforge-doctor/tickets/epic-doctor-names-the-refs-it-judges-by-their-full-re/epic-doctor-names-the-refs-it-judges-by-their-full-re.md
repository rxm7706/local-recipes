---
type: epic
title: "Doctor names the refs it judges by their full refname (spec-pyforge-doctor CAP-85)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-85, DOCTOR-REQ-18]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor names the refs it judges by their full refname (spec-pyforge-doctor DOCTOR-CAP-85)

## Description

Minted 2026-09-27 (late) from the station Dream's entry of the same name: marshal Stories 60.1 and 61.1 closed the
short-name shadowing trap inside marshal's package, and 61.1's third review left one reader in Doctor
(`DW-marshal-doctor-route3-short-main-2026-09-27`); a sweep found four more Doctor sources reading a branch by short
name, all of them in `detectors-ci`, `ledger-regression` a blocking one. A new epic because Epic 30 is `done`. **HARD boundaries:** no
verdict changes when no stray ref exists; one Doctor-local helper, never an import of a station's internals; findings
keep the short names people read. **FRs covered:** FR-18 (minted 2026-09-27 on the PRD, citing DOCTOR-CAP-85).

## Outcome

Minted 2026-09-27 (late) from the station Dream's entry of the same name: marshal Stories 60.1 and 61.1 closed the short-name shadowing trap inside marshal's package, and 61.1's third review left one reader in Doctor (`DW-marshal-doctor-route3-short-main-2026-09-27`); a sweep found four more Doctor sources reading a branch by short name, all of them in `detectors-ci`, `ledger-regression` a blocking one.

## Requirements

- DOCTOR-CAP-85: Doctor names the refs it judges by their full refname
- DOCTOR-REQ-18 (FR-18): Doctor shall name each git ref it judges by its full refname. (spec-pyforge-doctor DOCTOR-CAP-85)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-85 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 31` (ledger key `epic-31`: done).

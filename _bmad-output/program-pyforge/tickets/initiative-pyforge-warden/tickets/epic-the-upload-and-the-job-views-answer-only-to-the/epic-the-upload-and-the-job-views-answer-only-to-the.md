---
type: epic
title: "The upload and the job views answer only to the warden role (spec-pyforge-warden CAP-16)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# The upload and the job views answer only to the warden role (spec-pyforge-warden WARDEN-CAP-16)

## Description

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code". Three views of the compliance web face carried no role check, and the upload was exempt from the CSRF check and took a file of any size.
**HARD boundaries:**
- No flag: an access check behind a switch is a silent open door.
- No model, migration or task changes; the engines the job calls are untouched.
- The tests live with the platform's tests and import nothing of `pyforge`.

## Outcome

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code".

## Requirements

- WARDEN-CAP-16: the service skeleton

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-16 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 28` (ledger key `epic-28`: done).

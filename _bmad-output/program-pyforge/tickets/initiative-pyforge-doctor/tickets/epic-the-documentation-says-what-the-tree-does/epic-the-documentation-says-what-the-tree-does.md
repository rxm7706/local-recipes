---
type: epic
title: "The documentation says what the tree does (spec-pyforge-doctor CAP-84)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-84]
sources: []
companions: []
after: []
status: done
risk: low
---

# The documentation says what the tree does (spec-pyforge-doctor DOCTOR-CAP-84)

## Description

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code". Every documentation detector and generator reads green at main `7da08791f3`; a read of each page against the tree found about 48 pages and files that state something the tree contradicts.
**HARD boundaries:**
- Documentation only: no detector, generator, station code or CLI changes in this epic.
- A finding is re-verified against the tree before its page moves; a finding the tree does not support leaves the page alone.
- A `SPEC.md` moves only by its memlog and re-derive, a generated page by its generator, a `bmad:context` block by its skill.

## Outcome

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code".

## Requirements

- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-84 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 61` (ledger key `epic-61`: done).

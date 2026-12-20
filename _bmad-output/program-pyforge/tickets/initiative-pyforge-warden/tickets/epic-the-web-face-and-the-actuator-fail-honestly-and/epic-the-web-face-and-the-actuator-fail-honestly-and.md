---
type: epic
title: "The web face and the actuator fail honestly and leave nothing behind (spec-pyforge-warden CAP-12, CAP-16, CAP-17, CAP-24, CAP-29)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-12, WARDEN-CAP-16, WARDEN-CAP-17, WARDEN-CAP-24, WARDEN-CAP-29]
sources: []
companions: []
after: []
status: done
risk: low
---

# The web face and the actuator fail honestly and leave nothing behind (spec-pyforge-warden WARDEN-CAP-12, WARDEN-CAP-16, WARDEN-CAP-17, WARDEN-CAP-24, WARDEN-CAP-29)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The review of main `7da08791f3` reported five defects below high severity in the compliance web face and the fix-PR actuator; Story 28.1 closed the access gap only, and doctor Story 61.1 wrote the rest as `DW-warden-review-2026-11-24-1`.
**HARD boundaries:**
- Every defect is reproduced by a failing test before it is fixed; one the tree does not show is closed as not a defect, with what was run recorded in the story spec.
- No flag, no model and no migration; a job status and a proposal state never become a verdict.
- The platform's tests import nothing of `pyforge`, and `django-warden` reaches `pyforge.warden` only through a function-local import.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route.

## Requirements

- WARDEN-CAP-12: fix-PR actuator
- WARDEN-CAP-16: the service skeleton
- WARDEN-CAP-17: results + derived progress
- WARDEN-CAP-24: the fix-PR actuator finishes the fix on the estate's repos
- WARDEN-CAP-29: the fleet runs from the portal: inventory, per-repo scans and operator-approved proposals

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-12, WARDEN-CAP-16, WARDEN-CAP-17, WARDEN-CAP-24, WARDEN-CAP-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).

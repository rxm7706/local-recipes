---
type: epic
title: "Two platform auth controls stop failing open (security hotfix)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Two platform auth controls stop failing open (security hotfix)

## Description

Minted 2026-10-01 from the station Dream's entry of the same date, found by the 2026-09-30 deferral
burn-down. Both are defects of shipped capabilities, so no CAP is minted: Langflow's mount is STEWRD-CAP-99;
revocation on the next request is `spec-pyforge-unifying-strategy` UNIFY-CAP-12 (Story 49.6) and CAP-86. A
new epic because Epics 11, 26 and 49 are `done`. **HARD boundaries:** credentials come from the
environment or a secret, never code, defaults or CLI flags (canopy:AD-19); a userinfo failure never
grants access it could not confirm; no test may mock the function under test.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date, found by the 2026-09-30 deferral burn-down.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 78` (ledger key `epic-78`: done).

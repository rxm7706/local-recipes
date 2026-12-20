---
type: epic
title: "Warden scans the enterprise fleet, one verdict per repo (spec-pyforge-warden CAP-26)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-26, WARDEN-REQ-43, WARDEN-REQ-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden scans the enterprise fleet, one verdict per repo (spec-pyforge-warden WARDEN-CAP-26)

## Description

Minted 2026-09-28 from the same Dream entry (ruling 2: "scan the enterprise fleet on GitHub Enterprise … every fleet
fix is queued as a proposal, and it opens as a PR only after the operator approves it"). It lifts two Non-goals,
*Fleet aggregation* and *Non-Python osv-scanner ecosystems* (the Spec's Non-goals are re-rendered). **HARD
boundaries:** one `warden scan` verdict per repo and no fleet-level verdict — a job status (pending, running, succeeded,
failed) is never a verdict, and nothing is ever CLEAN or VULNERABLE; the fleet lives in `django-warden` on the
`ComplianceJob` pattern (spine § Currency reconciliation — 2026-09-28 Decision 2), never a FastAPI/SQLAlchemy service
and never gitgres; no webhook; nothing auto-opens on a fleet repo; GHE credentials come from Steward.

**Amended 2026-10-11 (operator rulings; the Spec memlog records them, with the target's names redacted).** The
inventory's fleet is an operator-designated **github.com** organisation, not a GitHub Enterprise host. github.com is
the designated host, not a stand-in. The inventory reads through the operator's existing `gh` login at run time, and
no token is copied into `steward keys` or any file; steward Story 75.1 stays on main as the path for a future GitHub
Enterprise target. This repository is public, so no tracked file names the organisation, its repositories or its
projects. The names live in a gitignored local config, the exports are gitignored, and tests use fictional fixtures.
Story 16.1 is re-scoped (key kept, title changed) and Story 16.5 adds the items of the operator-designated GitHub
Projects. The rest of the HARD boundaries stand. The inventory is read-only: `GET` for REST and `query` for GraphQL.

## Outcome

Minted 2026-09-28 from the same Dream entry (ruling 2: "scan the enterprise fleet on GitHub Enterprise … every fleet fix is queued as a proposal, and it opens as a PR only after the operator approves it").

## Requirements

- WARDEN-CAP-26: Warden scans the enterprise fleet, one verdict per repo
- ATLAS-CAP-61: Atlas keeps each scanned repo's dependency history
- WARDEN-REQ-43 (FR-43): Warden shall scan the enterprise fleet, one verdict per repo ← WARDEN-CAP-26, WARDEN-CAP-29
- WARDEN-REQ-41 (FR-41): The fix-PR actuator shall finish the fix on the estate's repos ← WARDEN-CAP-24

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-26 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 16` (ledger key `epic-16`: done).

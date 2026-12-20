---
type: epic
title: "Chrome and the trusted client"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-1, STEWRD-REQ-2, STEWRD-REQ-3, STEWRD-REQ-14, STEWRD-REQ-15, UNIFY-CAP-1, UNIFY-CAP-3, UNIFY-CAP-12, UNIFY-CAP-6]
sources: []
companions: []
after: []
status: done
risk: low
---

# Chrome and the trusted client

## Description

An operator installs one package and every portal looks like the estate. Services independently verify who called them. Lands in `django-pyforge` (canopy:AD-1, canopy:AD-3, canopy:AD-7). No `pyforge.*` import under `src/platform/` (parent AD-2).

## Outcome

An operator installs one package and every portal looks like the estate.

## Requirements

- STEWRD-REQ-1 (FR-1): Host-scoped credential resolution ← STEWRD-CAP-1
- STEWRD-REQ-2 (FR-2): At-rest secret encryption via `age` ← STEWRD-CAP-1
- STEWRD-REQ-3 (FR-3): Key rotation ← STEWRD-CAP-1
- STEWRD-REQ-14 (FR-14): Environment inventory ← STEWRD-CAP-3
- STEWRD-REQ-15 (FR-15): Sync-gate check ← STEWRD-CAP-3
- UNIFY-CAP-1: `django-pyforge` shall supply, as one installable Django app, the chrome every station portal mounts: app switcher, OIDC-aware layout, theme assets and registration seam.
- UNIFY-CAP-3: Every station shall be reachable as a Lane 2 application under the one host, so an operator moves between stations without re-authenticating or changing origin.
- UNIFY-CAP-12: Portal authorization shall derive from identity-provider roles, runtime secrets arriving from a secret manager rather than the pod environment.
- UNIFY-CAP-6: Portals shall reach their station services through a shared client that carries the end user's identity as a signed, audience-bound assertion, not a trusted header.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-1, STEWRD-REQ-2, STEWRD-REQ-3, STEWRD-REQ-14, STEWRD-REQ-15 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 18` (ledger key `epic-18`: done).

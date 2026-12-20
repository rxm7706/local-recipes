---
type: epic
title: "The published front door"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-4, STEWRD-REQ-5, STEWRD-REQ-8, STEWRD-REQ-30, UNIFY-CAP-11, UNIFY-CAP-2, UNIFY-CAP-12]
sources: []
companions: []
after: []
status: done
risk: low
---

# The published front door

## Description

Wagtail at `/` supersedes the static console *as the front door*; removal of the old pipeline is Epic 30.

## Outcome

Wagtail at `/` supersedes the static console *as the front door*; removal of the old pipeline is Epic 30.

## Requirements

- STEWRD-REQ-4 (FR-4): Credential audit / drift detection ← STEWRD-CAP-1
- STEWRD-REQ-5 (FR-5): Credential inventory ← STEWRD-CAP-1
- STEWRD-REQ-8 (FR-8): Dashboard build ← STEWRD-CAP-2, STEWRD-CAP-168
- STEWRD-REQ-30 (FR-30): Fail loud, fail alone ← STEWRD-CAP-60
- UNIFY-CAP-11: The task broker and the cache shall be separate resources with separate eviction policies, the web and worker pools scaling independently.
- UNIFY-CAP-2: A public front door at `/` shall serve pages edited and published without a code deploy, its admin reachable only through the estate's identity provider.
- UNIFY-CAP-12: Portal authorization shall derive from identity-provider roles, runtime secrets arriving from a secret manager rather than the pod environment.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-4, STEWRD-REQ-5, STEWRD-REQ-8, STEWRD-REQ-30 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 20` (ledger key `epic-20`: done).

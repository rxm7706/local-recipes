---
type: epic
title: "The atlas public contract is written and held to the code (spec-pyforge-atlas CAP-73, FR-78)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-73, ATLAS-REQ-78]
sources: []
companions: []
after: []
status: done
risk: low
---

# The atlas public contract is written and held to the code (spec-pyforge-atlas ATLAS-CAP-73, FR-78)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the audit's decision D1: no
atlas Spec file names the 13 MCP tools, the `ipython` and `package` verbs, 7 of the 11 flag keys, most environment
variables or the bring-up tool's exit codes, and `catalog-contract.md` and `gate-contract.md` froze on 2026-07-29 at
seven pipelines, 86 datasets and seven gates, so a rebuild from the Spec cannot know what the station exposes.
`spec-pyforge-atlas` ATLAS-CAP-73 is minted (the public contract is written beside the Spec and held to the code), FR-78 ←
ATLAS-CAP-73 is registered, and `contract.md` joins `companions:`. Story 47.1 writes `contract.md` and its meta-test; Story
47.2 brings the catalog and gate companions to the tree and holds them with a second meta-test.
**HARD boundaries:**
- Derive, never declare: each test reads the names from the code and fails on a name the record lacks; no hand-typed
  list is trusted.
- Each meta-test reads outside the package and carries `pytestmark = pytest.mark.live_tree` (registered by Story 48.1).
- No runtime path changes; both stories are `flag-exempt: detector-or-gate`.
- Neither story writes `SPEC.md` or the memlog; Story 48.4, the unit's closer, flips ATLAS-CAP-73 to `(shipped <date>)` once
  both are done (ruling 6 of the second addendum) and writes the unit's one surface-reconcile event.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the audit's decision D1: no atlas Spec file names the 13 MCP tools, the `ipython` and `package` verbs, 7 of the 11 flag keys, most environment variables or the bring-up tool's exit codes, and `catalog-contract.md` and `gate-contract.md` froze on 2026-07-29 at seven pipelines, 86 datasets and seven gates, so a rebuild from the Spec cannot know what the station exposes.

## Requirements

- ATLAS-CAP-73: the public contract is written beside the Spec and held to the code
- ATLAS-REQ-78 (FR-78): Atlas shall record its public contract beside the Spec and hold the record to the code ← ATLAS-CAP-73

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-73 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 47` (ledger key `epic-47`: done).

---
type: epic
title: "Basilisk, the OT identity sources and the estate source (spec-pyforge-atlas CAP-66..CAP-68, FR-74..FR-76)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-66, ATLAS-CAP-67, ATLAS-CAP-68, ATLAS-REQ-74, ATLAS-REQ-75, ATLAS-REQ-76]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Basilisk, the OT identity sources and the estate source (spec-pyforge-atlas ATLAS-CAP-66..ATLAS-CAP-68, FR-74..FR-76)

## Description

Minted 2026-10-18 with Epics 34 and 35 (the operator's extras: "Basilisk vulns, OT identity sources,
Estate-source producer"). Two of its stories start from an open question on the Spec (`## Open Questions —
2026-10-18`), settled with the operator before the story's spec is written. **HARD boundaries:** as Epic 35's for
credentials; each feature story names its own flag.

## Outcome

Minted 2026-10-18 with Epics 34 and 35 (the operator's extras: "Basilisk vulns, OT identity sources, Estate-source producer").

## Requirements

- ATLAS-CAP-66: Atlas shall refresh the Basilisk package listing unattended and query its advisories for the conda PURL population through driver nodes
- ATLAS-CAP-67: The OT project board and the staged-recipes PR list shall fetch with `github_token` under `PYFORGE_ATLAS_CREDENTIALED=1`, beside the public identity lists
- ATLAS-CAP-68: A named Atlas node shall write `query_plane_estate_source`, so the estate cache builds from data rather than a test fixture
- ATLAS-REQ-74 (FR-74): Atlas shall run the Basilisk population through driver nodes ← ATLAS-CAP-66
- ATLAS-REQ-75 (FR-75): Atlas shall fill the OT identity sources only on opt-in ← ATLAS-CAP-67
- ATLAS-REQ-76 (FR-76): A named Atlas node shall produce the query-plane estate source ← ATLAS-CAP-68

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-66, ATLAS-CAP-67, ATLAS-CAP-68 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 36` (ledger key `epic-36`: in-progress).

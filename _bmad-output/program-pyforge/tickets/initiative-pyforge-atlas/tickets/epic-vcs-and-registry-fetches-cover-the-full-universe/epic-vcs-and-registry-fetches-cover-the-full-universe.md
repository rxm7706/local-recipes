---
type: epic
title: "VCS and registry fetches cover the full universe, credentialed on opt-in (spec-pyforge-atlas CAP-65, FR-73)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-65, ATLAS-REQ-73]
sources: []
companions: []
after: []
status: done
risk: low
---

# VCS and registry fetches cover the full universe, credentialed on opt-in (spec-pyforge-atlas ATLAS-CAP-65, FR-73)

## Description

Minted 2026-10-18 with Epic 34, from the same Dream entry and rulings ("Full universe (Recommended)"; the opt-in
`PYFORGE_ATLAS_CREDENTIALED=1`). Supersedes Story 27.2's identity-derived batches. **HARD boundaries:**
- A request that carries a credential runs only under the opt-in; a transport fixture proves it in each story.
- Credentials attach to their own host only (AD-2); no token appears in a log, a dataset or a staleness marker.
- Feature stories ship behind `pyforge.atlas.live_vcs_universe`, whose OFF state is today's identity-scoped behaviour.

## Outcome

Minted 2026-10-18 with Epic 34, from the same Dream entry and rulings ("Full universe (Recommended)"; the opt-in `PYFORGE_ATLAS_CREDENTIALED=1`).

## Requirements

- ATLAS-CAP-65: VCS and registry fetches cover the full universe, credentialed on opt-in
- ATLAS-REQ-73 (FR-73): Atlas shall run its VCS and registry fetches over the full universe, with credentials only on opt-in ← ATLAS-CAP-65

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-65 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 35` (ledger key `epic-35`: done).

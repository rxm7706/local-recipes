---
type: epic
title: "A review entry is as new as the commit that wrote it"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-169]
sources: []
companions: []
after: []
status: done
risk: low
---

# A review entry is as new as the commit that wrote it

## Description

Minted 2026-10-11 from the station Dream's entry of the same date (a passing review read as older), on the operator's
ruling "Mint fix story (Recommended)". The story fixes one defect of shipped behaviour under the capability that
shipped it, so no CAP is minted and no flag is added. It is a new epic because Epic 89, which shipped the gate, is
`done`. **HARD boundaries:** git's order stays the authority for which review entry is latest (AD-33); a line whose
commit time cannot be read is never counted as oldest (AD-8); the gate's rule, its callers, its finding codes and the
`VcsPort` signature do not change; marshal never edits a story spec or its Review Triage Log to get past the gate.

Story 94.2 joined the epic on 2026-10-11, from the station Dream's entry of that date (a held PR is never marked
ready), on the operator's ruling "Fold into 94.1 (Recommended)": a second land-only landing-review bug, fixed under
the capability that shipped it (no CAP, no flag). Story 94.1 had already been dispatched, so the fold is a second story
in this epic rather than a wider 94.1; 94.1 has since landed, and the epic reopens while 94.2 is open (doctor Story
41.5). **HARD boundaries (94.2):** marshal marks a PR ready only when its spec reads `landing_review: passed`; a held
story still opens or keeps a draft; a ready call that fails is a refusal, never a merge attempt (AD-8); the hold
predicates, the `ForgePort` signature and every finding code do not change.

## Outcome

Minted 2026-10-11 from the station Dream's entry of the same date (a passing review read as older), on the operator's ruling "Mint fix story (Recommended)".

## Requirements

- MARSHL-CAP-169: after harness exit, at most one follow-up review, then land

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-169 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 94` (ledger key `epic-94`: done).

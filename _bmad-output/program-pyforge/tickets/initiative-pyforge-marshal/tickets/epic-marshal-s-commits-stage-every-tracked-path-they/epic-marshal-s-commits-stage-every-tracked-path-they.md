---
type: epic
title: "Marshal's commits stage every tracked path they name"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-4, MARSHL-REQ-54]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's commits stage every tracked path they name

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (ignored-directory commit), on the operator's ruling
"Mint both (Recommended)". Each story fixes one defect of shipped behaviour under the capability that shipped it, so no
CAP is minted and no flag is added. It is a new epic because the behaviour it fixes spans Epics 4, 28, 59 and 83, which
are all `done`. **HARD boundaries:** marshal never forces a path git was told to ignore (`git add -f`), never stages
more than the named paths (`git add -A`), and never edits `.gitignore` to get a commit through.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (ignored-directory commit), on the operator's ruling "Mint both (Recommended)".

## Requirements

- MARSHL-CAP-4: landing with a durable paper trail
- MARSHL-REQ-54 (FR-30): Marshal shall promote each merged story's spec from run scratch into tracked planning artifacts *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-4 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 88` (ledger key `epic-88`: done).

---
type: epic
title: "A derived file lands only as its generator wrote it"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-170]
sources: []
companions: []
after: []
status: done
risk: low
---

# A derived file lands only as its generator wrote it

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (a corrupt environment.yaml landed), on the operator's
ruling "yes mint both stories". Each story fixes one defect of shipped behaviour under the capability that shipped it,
so no CAP is minted and no flag is added. It is a new epic because the behaviour it fixes spans Epics 22 and 83, which
are `done`. **HARD boundaries:** marshal regenerates a derived file only from its generator's stdout, never by editing
its text; a file that still differs refuses the landing under the existing cross-surface gate code; the idle
checkpoint, the landing's CI wait and Story 85.7's one fix turn do not change; a hand-landed branch is steward's
detector's job, not this epic's.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (a corrupt environment.yaml landed), on the operator's ruling "yes mint both stories".

## Requirements

- MARSHL-CAP-170: a diff that touches `src/platform/` also needs the platform-wide check

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-170 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 91` (ledger key `epic-91`: done).

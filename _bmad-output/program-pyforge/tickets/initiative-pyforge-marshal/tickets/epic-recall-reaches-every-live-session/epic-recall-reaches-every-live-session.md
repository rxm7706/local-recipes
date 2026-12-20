---
type: epic
title: "Recall reaches every live session (spec-pyforge-marshal CAP-288..CAP-291 ← spec-marshal-recall-in-the-loop CAP-1..4)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-288]
sources: []
companions: []
after: []
status: done
risk: low
---

# Recall reaches every live session (spec-pyforge-marshal MARSHL-CAP-288..MARSHL-CAP-291 ← spec-marshal-recall-in-the-loop CAP-1..4)

## Description

Minted 2026-10-11 from the station Dream's entry of the same date (recall is built and never runs), on the operator's
rulings "Mint a wiring story (Recommended)" and "Fold into pyforge-marshal (Recommended)". The story fixes a gap in
shipped behaviour: Stories 47.1–47.4 built the recall fold and its layer gate, and no live launch path calls them
(`DW-marshal-47-2`, `DW-marshal-47-3`). It mints no CAP: the fold carries the satellite Spec's four as
`spec-pyforge-marshal` MARSHL-CAP-288..MARSHL-CAP-291, and the story binds the first two. It adds no flag: `[context.recall]`'s
`enabled` key stays the off switch. A new epic because Epic 47 is `done`. **HARD boundaries:** scribe stays the sole
owner of capture and grounding, reached as a CLI subprocess, never by `import pyforge.scribe`; one `scribe recall` runs
per story dispatch; a miss or a failure injects nothing; marshal never edits bmad-loop's installed package; the other
five `[context]` layers do not change.

## Outcome

Minted 2026-10-11 from the station Dream's entry of the same date (recall is built and never runs), on the operator's rulings "Mint a wiring story (Recommended)" and "Fold into pyforge-marshal (Recommended)".

## Requirements

- MARSHL-CAP-288: a dev pass receives relevant team-memory feedback before it starts

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-288 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 93` (ledger key `epic-93`: done).

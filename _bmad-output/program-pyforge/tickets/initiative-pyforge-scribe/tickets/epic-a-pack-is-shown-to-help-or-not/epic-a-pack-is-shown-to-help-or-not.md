---
type: epic
title: "A pack is shown to help, or not (SCRIBE-CAP-50)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-50, SCRIBE-REQ-37]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
risk: medium
refined: true
---

# A pack is shown to help, or not (SCRIBE-CAP-50)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "A new knowledge pack is one command, and the catalog says what has none". A pack carries the questions a model gets wrong from memory, and nothing asks them. This epic adds a proof run that asks a pack's questions with the pack and without it, on the operator's ask, and shows the result in the catalog.

## Outcome

The operator sees for each pack whether a session answers better with it, and which packs give no gain.

## Requirements

- SCRIBE-CAP-50: WHEN the operator asks, Scribe shall ask a pack's questions with and without the pack and record the difference.
- SCRIBE-REQ-37 (FR-70): WHEN the operator asks, Scribe shall ask a pack's questions with and without the pack and record the difference ← SCRIBE-CAP-50

## Done when

- Story 55.1 is done and SCRIBE-CAP-50 holds. A proof run of a real pack is the operator's ask and no part of the Story's proof.

## Boundaries

- Non-goal: a proof run in the Story's own build. The grading is proved on recorded transcripts.
- Non-goal: retiring a pack. The catalog marks; the operator decides.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-50
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

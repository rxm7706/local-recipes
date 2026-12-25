---
type: epic
title: "The packs answer recall and are published (SCRIBE-CAP-48)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-48, SCRIBE-REQ-32, SCRIBE-REQ-36]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
risk: medium
refined: true
---

# The packs answer recall and are published (SCRIBE-CAP-48)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "Knowledge about an upstream tool is a pack every harness loads, and one check keeps every pack current". No index holds the knowledge bases' text, and the docs site publishes two cards and no snapshot. This epic lets `scribe recall` answer from the packs and publishes a catalog, each card and each snapshot on the docs site, by the operator's ruling 'Full snapshots too'.

## Outcome

A question to `scribe recall` returns the part of a pack that answers it, and a reader of the docs site or of its `/llms.txt` finds every pack.

## Requirements

- SCRIBE-CAP-48: Scribe shall answer recall from the knowledge packs and publish them to the docs site: catalog, cards and snapshots.
- SCRIBE-REQ-32 (FR-65): Scribe shall answer recall from the knowledge packs and publish them to the docs site: catalog, cards and snapshots ← SCRIBE-CAP-48
- SCRIBE-REQ-36 (FR-69): The catalog shall list each library and tool of the estate with the pack that covers it, or none ← SCRIBE-CAP-48

## Done when

- Stories 52.1 to 52.3 are done and SCRIBE-CAP-48 holds.

## Boundaries

- Non-goal: a new retrieval library. The compile and the change fingerprints scribe has are used.
- Non-goal: any other page of `docs/` in the compile's named list.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-48
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

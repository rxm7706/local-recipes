---
type: epic
title: "The estate knows the knowledge packs (STEWRD-CAP-216)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-216, STEWRD-REQ-89]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
---

# The estate knows the knowledge packs (STEWRD-CAP-216)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "The estate's skill list, its CI lanes and its refresh procedure know the knowledge packs". Scribe's knowledge packs are skills the estate writes itself, held current by a check. The estate's list of its own skills, the CI lanes, the refresh procedure and the live-harness probe do not know them. This epic makes each of the four know them.

## Outcome

A pack is admitted by the estate's skill checks, the check that holds it runs when it can go red, and an estate refresh says what to do about it.

## Requirements

- STEWRD-CAP-216: Steward shall make the estate's skill list, CI lanes, refresh procedure and live probe know the knowledge packs.
- STEWRD-REQ-89 (FR-90): Steward shall make the estate's skill list, CI lanes, refresh procedure and live probe know the knowledge packs. ← STEWRD-CAP-216

## Done when

- Stories 181.1 and 181.2 are done and STEWRD-CAP-216 holds.

## Boundaries

- Touch point: the v6 path baseline's key for the BMAD snapshot moves with the snapshot in scribe Story 50.2; this epic's Stories do not wait for it.
- Non-goal: the packs, the registry and the check themselves; they are scribe's (Epics 50 and 51 of scribe's initiative).
- Non-goal: a live run of any harness. The probe gains a surface; a run waits for the operator's ask.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-216
- dream — docs/dreams/pyforge-steward.md, 2026-12-25

---
type: epic
title: "One check keeps every knowledge pack current (SCRIBE-CAP-47)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-47, SCRIBE-REQ-31]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
risk: medium
refined: true
---

# One check keeps every knowledge pack current (SCRIBE-CAP-47)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "Knowledge about an upstream tool is a pack every harness loads, and one check keeps every pack current". One of the seven knowledge bases has a currency check, and six carry no record a program can read. This epic gives every pack a record, one registry and one offline check that goes red when the tree moves past a record, and one runbook for adding a pack and refreshing one.

## Outcome

A change that moves a version a pack was verified against cannot land without the pack following or the gap being written down.

## Requirements

- SCRIBE-CAP-47: Scribe shall hold every knowledge pack to the tree with one registry, one offline check and one runbook.
- SCRIBE-REQ-31 (FR-64): Scribe shall hold every knowledge pack to the tree with one registry, one offline check and one runbook ← SCRIBE-CAP-47

## Done when

- Stories 51.1 and 51.2 are done and SCRIBE-CAP-47 holds.

## Boundaries

- Non-goal: moving a pin. The check reports a move; it makes none.
- Non-goal: asking the network. The watch on upstream releases is doctor's (Epic 90 of doctor's initiative).
- Touch point: the estate refresh how-to that names the check, and the live probe's knowledge surface, are steward's (Story 181.2).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-47
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

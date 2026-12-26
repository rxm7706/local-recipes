---
type: epic
title: "The estate sprint-ledger query engine (spec-pyforge-steward CAP-146..149; partially CAP-140)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-146, STEWRD-CAP-147, STEWRD-CAP-148, STEWRD-CAP-149, STEWRD-CAP-150]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate sprint-ledger query engine (spec-pyforge-steward STEWRD-CAP-146..149; partially STEWRD-CAP-140)

## Description

Minted 2026-09-19 at the review of PR #1507 (a parallel session): the session had appended this as Story 63.5 under
Epic 63 "The Guild environment", which it has nothing to do with, under a standalone Dream + Spec carrying
`fold-exemption: cross-station-seam`. Folded per one-chain-per-station: the seed is the 2026-09-19 entry on
`docs/dreams/pyforge-steward.md`, the contract is `spec-pyforge-steward` STEWRD-CAP-146..149, the passport slice binds to
STEWRD-CAP-140 with Story 61.2 still the story of record. The `63-5` key never reached `main`; re-minted here as 65.1.
**HARD boundaries:** steward exports, Atlas renders (canopy:AD-13 / canopy:AD-23); no default write into another station's
tree; the minted UUID is identity; TRACKED ledgers only and `fleet_scan.parse_sprint_status` stays the reader of
record; stdout carries payload only.

## Outcome

Minted 2026-09-19 at the review of PR #1507 (a parallel session): the session had appended this as Story 63.5 under Epic 63 "The Guild environment", which it has nothing to do with, under a standalone Dream + Spec carrying `fold-exemption: cross-station-seam`.

## Requirements

- STEWRD-CAP-146: One engine, `SprintLedgerQueryEngine`, shall let an operator, agent or dashboard filter and inspect story and epic telemetry across each initiative's ticket tree, the guild's included.
- STEWRD-CAP-147: pluggable, hookable, feature-flagged
- STEWRD-CAP-148: every consumer gets its own shape from one engine
- STEWRD-CAP-149: three front doors, one engine
- STEWRD-CAP-150: the ledger query answers done / running / next in one call

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-146, STEWRD-CAP-147, STEWRD-CAP-148, STEWRD-CAP-149, STEWRD-CAP-150 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.

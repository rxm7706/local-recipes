---
type: epic
title: "The cutover control plane tells the truth: one generated ledger, one writer lock (spec-python-foundry-cutover fnd:CAP-8 fnd:CAP-9 / spec-foundry-capability-ledger fcl:CAP-1 fcl:CAP-2)"
parent: initiative-pyforge-steward
covers: [CAPBLT-CAP-1]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The cutover control plane tells the truth: one generated ledger, one writer lock (spec-python-foundry-cutover fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 / spec-foundry-capability-ledger fcl:CAPBLT-CAP-1 fcl:CAPBLT-CAP-2)

## Description

Minted 2026-11-10 with Epic 120 from the same Dream entries. Operator ruling 2 retires `steward cutover apply` and the move-manifest form of `plan`, makes `plan` the generator and validator of the capability ledger that fnd:CUTOVR-CAP-9 promises, and makes `pyforge.cutover_root` the writer lock, with the chain-write guard as one of its three consumers. Story 121.5 is minted `blocked` as the expiry anchor `"steward:121.5"` of the host, platform and portal rows. Story 44.1 retired at the same mint; its ledger half is this Epic. The generator's two write modes sit behind `pyforge.steward.cutover_ledger_write`, which Story 124.4 registers. No FR (the Epic 44, 54 and 67 precedent).

## Outcome

Minted 2026-11-10 with Epic 120 from the same Dream entries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 121` (ledger key `epic-121`: in-progress).

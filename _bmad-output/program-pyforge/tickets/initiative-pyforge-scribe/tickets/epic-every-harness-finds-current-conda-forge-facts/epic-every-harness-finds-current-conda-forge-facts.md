---
type: epic
title: "Every harness finds current conda-forge facts (SCRIBE-CAP-45)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-45, SCRIBE-REQ-28]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
status: done
risk: low
refined: true
---

# Every harness finds current conda-forge facts (SCRIBE-CAP-45)

## Description

Minted 2026-12-23 from the station Dream's entry of that date, "Agents in every named harness find current conda-forge upstream knowledge". The audit of that day and its verification sit outside the repository. This epic lands them as a dated snapshot, a harness-neutral operating card and the pointers to both, and holds the snapshot's versions against the estate's pins with a test.

## Outcome

A session on any named harness opens the conda-forge operating card and the snapshot behind it, and a pin that moves past the snapshot turns a test red.

## Requirements

- SCRIBE-CAP-45: Scribe shall give every harness current conda-forge upstream knowledge: snapshot, operating card, pointers, and a currency check.
- SCRIBE-REQ-28 (FR-61): Scribe shall give every harness current conda-forge upstream knowledge: snapshot, operating card, pointers, and a currency check ← SCRIBE-CAP-45

## Done when

- Stories 48.1 and 48.2 are done and SCRIBE-CAP-45 holds.

## Boundaries

- Non-goal: fixing the findings in the conda-forge-expert skill (its own retro does), restating a rule of the skill, dumping upstream docs, adding a retrieval vendor.
- Non-goal: moving a pin. The check reports a move; it makes none.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-45
- dream — docs/dreams/pyforge-scribe.md, 2026-12-23

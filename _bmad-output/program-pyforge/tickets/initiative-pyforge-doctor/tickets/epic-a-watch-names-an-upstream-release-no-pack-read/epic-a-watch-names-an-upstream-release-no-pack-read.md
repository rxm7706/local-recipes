---
type: epic
title: "A watch names an upstream release no pack has read (DOCTOR-CAP-116)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-116, DOCTOR-REQ-45]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
risk: low
refined: true
---

# A watch names an upstream release no pack has read (DOCTOR-CAP-116)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "The docs currency check reads paths under `.agents/`, and an opt-in watch names an upstream release no pack has read". Scribe's currency check says when this repository's own versions move past a knowledge pack. Nothing says when the upstream tool has a release the pack has not read. This epic adds a watch a person starts.

## Outcome

A person asks once and learns which packs have a newer upstream release to read.

## Requirements

- DOCTOR-CAP-116: WHEN a person asks, Doctor shall name each upstream release that no knowledge pack has read.
- DOCTOR-REQ-45 (FR-45): WHEN a person asks, Doctor shall name each upstream release that no knowledge pack has read. ← DOCTOR-CAP-116

## Done when

- Story 90.1 is done and DOCTOR-CAP-116 holds.

## Boundaries

- Non-goal: a scheduled run, or any part in the merge bar. The watch asks the network.
- Non-goal: refreshing a pack. The watch names; scribe's runbook says how.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-116
- dream — docs/dreams/pyforge-doctor.md, 2026-12-25

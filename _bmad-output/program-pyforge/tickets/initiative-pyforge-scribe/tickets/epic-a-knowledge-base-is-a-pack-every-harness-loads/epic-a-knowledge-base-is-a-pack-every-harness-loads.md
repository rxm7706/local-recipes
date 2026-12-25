---
type: epic
title: "A knowledge base is a pack every harness loads (SCRIBE-CAP-46)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-46, SCRIBE-REQ-30, SCRIBE-REQ-38]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
risk: medium
refined: true
---

# A knowledge base is a pack every harness loads (SCRIBE-CAP-46)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "Knowledge about an upstream tool is a pack every harness loads, and one check keeps every pack current". The seven knowledge bases under `.claude/docs/` reach a session only by a chain of pointers, and no harness loads that folder. This epic makes each one a knowledge pack, a skill with a card, its dated snapshots and its own questions, so every harness finds it as it finds any skill, and leaves `.claude/docs/` empty.

## Outcome

A session on any harness finds the pack for the tool it is about to use in its skill list, and opens a card that says how to use the snapshot behind it.

## Requirements

- SCRIBE-CAP-46: Scribe shall keep each upstream knowledge base as a knowledge pack every harness loads: a card, dated snapshots and its own questions.
- SCRIBE-REQ-30 (FR-63): Scribe shall keep each upstream knowledge base as a knowledge pack every harness loads: a card, dated snapshots and its own questions ← SCRIBE-CAP-46
- SCRIBE-REQ-38 (FR-71): The pack standard shall cap the skill names knowledge takes and say when a tool joins a family pack ← SCRIBE-CAP-46

## Done when

- Stories 50.1 to 50.3 are done and SCRIBE-CAP-46 holds.

## Boundaries

- Non-goal: changing what a snapshot says. A body moves unchanged; only the record at its head is new.
- Non-goal: a live run of any harness. It waits for the operator's ask.
- Touch point: the estate's skill list and the link folders are steward's (Epic 181 of steward's initiative), and Story 50.1 builds after its Story 181.1.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-46
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

---
id: 2
type: story
title: "the knowledge pack reads BMAD v7.3.0"
parent: epic-every-harness-finds-current-bmad-v7-knowledge
covers: [SCRIBE-CAP-44, SCRIBE-REQ-27]
after: []
refined: true
hitl: false
risk: low
---

# the knowledge pack reads BMAD v7.3.0

## Description

The operating card, the field-guide index, the boot how-to, the snapshot's dated addendum and the instruction files name BMAD v7.3.0 and `bmad-agent-dev`. Builds after steward Story 170.2.

## Requirements

- **SCRIBE-CAP-44 — card:** The operating card shall name v7.3.0, `bmad-agent-dev` as the build skill and `bmad-distill`.
- **SCRIBE-CAP-44 — deprecated:** The card shall say `bmad-build` and `bmad-build-auto` are deprecated and still run.
- **SCRIBE-CAP-44 — addendum:** A dated addendum shall record the v7.3.0 facts without rewriting earlier sections.
- **SCRIBE-CAP-44 — instructions:** The instruction files shall name the live build skill.

## Invariants & Boundaries

- Must not change: the `bmad:context` block by hand, the `AGENTS.md` byte budget, or the snapshot's earlier sections.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| card | `docs/reference/bmad-v7-agent-card.md` | names 7.3.0, `bmad-agent-dev`, `bmad-distill` | read |
| addendum | the snapshot's new dated section | records the v7.3.0 facts | read |
| currency | `docs-currency-check`, `docs-map-hygiene-check` | exit 0 | run |

Verify: the card names 7.3.0, bmad-agent-dev and bmad-distill; the instruction files name the live build skill; docs-currency-check and docs-map-hygiene-check exit 0; detectors-ci exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/epic-every-harness-finds-current-bmad-v7-knowledge.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-22

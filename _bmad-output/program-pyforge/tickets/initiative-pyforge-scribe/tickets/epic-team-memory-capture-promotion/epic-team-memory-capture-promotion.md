---
type: epic
title: "Team Memory — Capture & Promotion"
parent: initiative-pyforge-scribe
covers: [SCRIBE-REQ-1, SCRIBE-REQ-2, SCRIBE-REQ-3, SCRIBE-REQ-4, SCRIBE-REQ-5, SCRIBE-REQ-6, SCRIBE-REQ-7, SCRIBE-REQ-8, SCRIBE-REQ-14, SCRIBE-REQ-15]
sources: []
companions: []
after: []
status: done
risk: low
---

# Team Memory — Capture & Promotion

## Description

A developer (human or agent) captures a decision once, at the moment it's made, and it becomes visible to every teammate and every agent session from then on. Realizes UJ-1, UJ-4. Absorbs the legacy `claude-team-memory` spec's full 10-story scope (Waves A/B/C), reshaped per the architecture's AD-1/AD-2/AD-3.

## Outcome

A developer (human or agent) captures a decision once, at the moment it's made, and it becomes visible to every teammate and every agent session from then on.

## Requirements

- SCRIBE-REQ-1 (FR-1): Frontmatter schema parity ← SCRIBE-CAP-1
- SCRIBE-REQ-2 (FR-2): MEMORY.md index size discipline ← SCRIBE-CAP-1
- SCRIBE-REQ-3 (FR-3): Proposal-then-confirm promotion ← SCRIBE-CAP-1
- SCRIBE-REQ-4 (FR-4): Team-voice rewrite required ← SCRIBE-CAP-1
- SCRIBE-REQ-5 (FR-5): Pointer stub after promotion ← SCRIBE-CAP-1
- SCRIBE-REQ-6 (FR-6): Detect already-promoted entries (idempotency) ← SCRIBE-CAP-1
- SCRIBE-REQ-7 (FR-7): Scribe's capture and promotion path shall write only inside `.agents/memory/` and Scribe's own package and skill surface ← SCRIBE-CAP-1
- SCRIBE-REQ-8 (FR-8): Type taxonomy match ← SCRIBE-CAP-1
- SCRIBE-REQ-14 (FR-14): CLI is the public contract ← SCRIBE-CAP-4
- SCRIBE-REQ-15 (FR-15): Pixi workspace membership ← SCRIBE-CAP-4

## Done when

- Every story of this epic is done and requirements SCRIBE-REQ-1, SCRIBE-REQ-2, SCRIBE-REQ-3, SCRIBE-REQ-4, SCRIBE-REQ-5, SCRIBE-REQ-6, SCRIBE-REQ-7, SCRIBE-REQ-8, SCRIBE-REQ-14, SCRIBE-REQ-15 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 1` (ledger key `epic-1`: done).

---
type: epic
title: "The session contract reaches every harness"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-28, SCRIBE-REQ-17]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The session contract reaches every harness

## Description

**Spec binding.** `spec-pyforge-scribe` SCRIBE-CAP-27. Minted 2026-09-19 at the review of PR #1513 (a
parallel session's AGENTS.md / GEMINI.md governance PR) from the Dream entry "Scribe serves every
harness"; the research that fixed the shape is
`planning-artifacts/research/multi-harness-instruction-surface-2026-09-19.md`. Operator rulings the
same day: point, don't copy; `@AGENTS.md` import + no attribution trailers; direct-capture the
team-relevant notes; full chain. **HARD boundaries:** the `bmad:context` block is
`bmad-project-context`'s, never hand-edited; no instruction content that belongs in `AGENTS.md` is
authored into a per-tool file; Dream items (4)–(10) are seeded, not this epic's scope.

## Outcome

Spec binding.

## Requirements

- SCRIBE-CAP-28: `scribe capture` and `scribe recall` shall run from the session default environment
- SCRIBE-REQ-17 (FR-17): `scribe capture` and `scribe recall` shall run from the session default environment ← SCRIBE-CAP-28

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-28 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 19` (ledger key `epic-19`: done).
- Decision: 2026-12-29, operator: 'yes, finish planning'. Story 19.5 first, then Epic 240.
- Decision: 2026-12-29, fix-forward through `bmad-agent-po` (memlog of this date). Epic 19 reopens from `done` to `in-progress` to carry Story 19.5, and returns to `done` when Story 19.5 is done. Requirements and `covers` are unchanged.

---
type: epic
title: "The planning chain regenerates itself, and audits whether it's coherent"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-192]
sources: []
companions: []
after: []
status: done
risk: low
---

# The planning chain regenerates itself, and audits whether it's coherent

## Description

**Goal:** FR-192 (the second, full decomposition — completes FR-148..152's Epic 17
`marshal chain` slice as the `marshal planning` verb group; overlap resolved 2026-08-27,
PRD § 18.1 — each id keeps its shipped owner, no renumber): decomposes
`spec-fleet-chain-completeness`'s CAP-1..5 (found undecomposed beyond Epic 17's slice,
2026-08-15 fleet-wide decomposition audit). The factory's 8-layer planning chain
(Dream→Spec→Research→Brief→PRD→Architecture→Epics→Code) falls out of sync by hand today — the
2026-08-02 dream-consolidation pass across all 8 stations did every satellite retirement and
Spec/PRD/epics update by hand, with nothing verifying the chain stayed coherent afterward.
MARSHL-CAP-102's own invocation shape (Q1) and error/resume semantics (Q2) are genuinely undecided in
the Spec's own Open Questions — this epic is **not cleared to dispatch in full**: only Story
21.1 (MARSHL-CAP-104, audit mode) is independent of those open questions, since it reads and reports,
never orchestrates — though 21.1 itself depends on Epic 17's Story 17.3 landing first (see
21.1's own note: it extends 17.3's layer-presence check rather than duplicating it).

## Outcome

Goal: FR-192 (the second, full decomposition — completes FR-148..152's Epic 17 `marshal chain` slice as the `marshal planning` verb group; overlap resolved 2026-08-27, PRD § 18.1 — each id keeps its shipped owner, no renumber): decomposes `spec-fleet-chain-completeness`'s CAP-1..5 (found undecomposed beyond Epic 17's slice, 2026-08-15 fleet-wide decomposition audit).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 21` (ledger key `epic-21`: done).

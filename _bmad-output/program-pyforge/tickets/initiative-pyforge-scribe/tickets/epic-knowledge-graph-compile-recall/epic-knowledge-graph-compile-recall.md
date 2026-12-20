---
type: epic
title: "Knowledge Graph — Compile & Recall"
parent: initiative-pyforge-scribe
covers: [SCRIBE-REQ-9, SCRIBE-REQ-10, SCRIBE-REQ-11, SCRIBE-REQ-12, SCRIBE-REQ-13]
sources: []
companions: []
after: []
status: done
risk: low
---

# Knowledge Graph — Compile & Recall

## Description

A developer or agent asks "why did we do X" and gets a grounded, cited answer, compiled nightly from the tools the team already uses. Realizes UJ-2, UJ-3. This is the previously-unbuilt core the Sentinel Dream diagnosed in 2026-04 and nobody owned until Scribe.

## Outcome

A developer or agent asks "why did we do X" and gets a grounded, cited answer, compiled nightly from the tools the team already uses.

## Requirements

- SCRIBE-REQ-9 (FR-9): Nightly compile reads named tool surfaces ← SCRIBE-CAP-2
- SCRIBE-REQ-10 (FR-10): Fact supersession, not deletion ← SCRIBE-CAP-2
- SCRIBE-REQ-11 (FR-11): Compile is unattended and idempotent ← SCRIBE-CAP-2
- SCRIBE-REQ-12 (FR-12): Recall returns a grounded, cited answer ← SCRIBE-CAP-3
- SCRIBE-REQ-13 (FR-13): Recall is queryable by any session, any operator ← SCRIBE-CAP-3

## Done when

- Every story of this epic is done and requirements SCRIBE-REQ-9, SCRIBE-REQ-10, SCRIBE-REQ-11, SCRIBE-REQ-12, SCRIBE-REQ-13 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).

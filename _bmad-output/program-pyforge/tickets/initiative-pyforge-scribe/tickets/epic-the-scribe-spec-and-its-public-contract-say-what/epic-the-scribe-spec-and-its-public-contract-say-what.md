---
type: epic
title: "The scribe Spec and its public contract say what the code does (spec-pyforge-scribe CAP-4, CAP-33, CAP-34; the truth sweep amends CAP-1..3, CAP-6, CAP-9, CAP-17, CAP-18, CAP-21..23, CAP-31, CAP-32)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-1, SCRIBE-CAP-4, SCRIBE-CAP-27, SCRIBE-CAP-32, SCRIBE-CAP-33, SCRIBE-CAP-34, SCRIBE-REQ-18, SCRIBE-REQ-19, SCRIBE-REQ-21]
sources: []
companions: []
after: []
status: done
risk: low
---

# The scribe Spec and its public contract say what the code does (spec-pyforge-scribe SCRIBE-CAP-4, SCRIBE-CAP-33, SCRIBE-CAP-34; the truth sweep amends SCRIBE-CAP-1..3, SCRIBE-CAP-6, SCRIBE-CAP-9, SCRIBE-CAP-17, SCRIBE-CAP-18, SCRIBE-CAP-21..23, SCRIBE-CAP-31, SCRIBE-CAP-32)

## Description

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date: the fleet cutover-readiness audit
at `82a2b18828` (`research/cutover-readiness-audit-2026-11-10.md`) and the operator rulings of 2026-11-10 with their
two addenda (`docs/dreams/pyforge-unifying-strategy.md` § Realization log). The code is right; the Spec text, its
markers, its citations and the record of the public contract are wrong or missing. Four stories: 31.1 writes the
contract and its meta-test, 31.2 re-derives the Spec from its memlog, 31.3 carries the planning chain after it, and
31.4 closes scribe's part of the one PR at the integration head. One of the station epics of the 2026-11-10
single-PR cutover-readiness change (branch `cutover-readiness-2026-11-10`). **HARD boundaries:** no product
behaviour and no kill switch (second addendum, item 5); `SPEC.md` is never hand-edited (memlog entry, then the
anchored script render, both self-validate passes logged); the `bmad:context` block changes only through
`bmad-project-context`; a build story never writes the ledger (the CLOSE-LEDGERS job promotes every key once).

## Outcome

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date: the fleet cutover-readiness audit at `82a2b18828` (`research/cutover-readiness-audit-2026-11-10.md`) and the operator rulings of 2026-11-10 with their two addenda (`docs/dreams/pyforge-unifying-strategy.md` § Realization log).

## Requirements

- SCRIBE-CAP-1: A developer or agent can capture a decision
- SCRIBE-CAP-4: Scribe ships as an installable package whose public contract is written down
- SCRIBE-CAP-27: The session contract reaches every harness from one file
- SCRIBE-CAP-32: every session reads one derived picture of the BMAD estate
- SCRIBE-CAP-33: `scribe index refresh` recomputes a derived artifact only when its sources changed
- SCRIBE-CAP-34: `scribe index move-list` lists the lines a package fold would touch
- SCRIBE-REQ-21 (FR-54): Scribe shall record the station's public contract in one companion that cannot fall behind the code ← SCRIBE-CAP-4
- SCRIBE-REQ-18 (FR-51): Scribe shall let an operator refresh the derived index artifacts without recomputing an unchanged one ← SCRIBE-CAP-33
- SCRIBE-REQ-19 (FR-52): Scribe shall let an operator list every line a package fold would touch ← SCRIBE-CAP-34

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-1, SCRIBE-CAP-4, SCRIBE-CAP-27, SCRIBE-CAP-32, SCRIBE-CAP-33, SCRIBE-CAP-34 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 31` (ledger key `epic-31`: done).
- Decision: 2026-12-18 (scribe Story 45.2, spec-pyforge-steward:STEWRD-CAP-200; the board rules of `bmad-agent-po` for `order_conflict`): the breakdown in the initiative's `tickets/tickets.toml` builds Epics 32 and 33 before this Epic and declares both in its `after`, because Stories 31.2 and 31.4 wait on them. No id, requirement line or entry moves.

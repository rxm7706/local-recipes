---
type: epic
title: "Every session loads the hubs, not every record (spec-pyforge-scribe CAP-36, CAP-1)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-1, SCRIBE-CAP-36, SCRIBE-REQ-22]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every session loads the hubs, not every record (spec-pyforge-scribe SCRIBE-CAP-36, SCRIBE-CAP-1)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's rulings of 2026-11-28 ("Two-tier hub index", "Archive them", "Stop writing them", "One PR, two stories", then "Start build"). The imported `.claude/memory/MEMORY.md` had reached 171 lines and about 36 KB for 147 records, its third rise toward the 200-line test in seven weeks, because each landing captured a trap episode and a landing receipt. The index becomes two-tier: `MEMORY.md` lists hubs, each hub lists its records. Three stories, not the two the ruling named, because the index test is a gate (`spec-feature-flag-governance` Q2) and the capture path follows SCRIBE-CAP-1; marshal Story 128.1 carries the landing heal for hub files.
**HARD boundaries:**
- Nothing is deleted: a record leaves the live tree only by `git mv` to `archive/.claude/memory/<type>/` (CHAIN-STANDARD § 11).
- Every record a live surface cites keeps its path (a dated record that cites one, a memlog, a done story spec or a research file, is not rewritten; `archive/<original path>` resolves it): the records `AGENTS.md` names, `reference/fleet-landing-pass-liveness.md` (a CFE meta-test, `scripts/fleet_picture.py`, marshal `status.py`, three how-tos), `reference/bmad-loop-escalation-and-landing-traps.md` (a docs-currency source) and the ruling mason's spec-42-1 lists.
- An operator ask recorded only in a record that moves is folded into the operator inbox record first.
- `scribe recall` and `scribe graph compile` read the same record files; no flag.

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's rulings of 2026-11-28 ("Two-tier hub index", "Archive them", "Stop writing them", "One PR, two stories", then "Start build").

## Requirements

- SCRIBE-CAP-1: A developer or agent can capture a decision
- SCRIBE-CAP-36: The imported team-memory index lists hubs, and no record is a landing receipt
- SCRIBE-REQ-22 (FR-55): Scribe shall give a session a short index of hubs and keep landing receipts out of team memory ← SCRIBE-CAP-36

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-1, SCRIBE-CAP-36 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).

---
type: epic
title: "The instruction surface, team memory and the seed state the ruled cutover (spec-pyforge-scribe CAP-1, CAP-27, CAP-35)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-35, SCRIBE-REQ-20]
sources: []
companions: []
after: []
status: done
risk: low
---

# The instruction surface, team memory and the seed state the ruled cutover (spec-pyforge-scribe SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-35)

## Description

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date. Ruling 1 of 2026-11-10 makes A the
writer until the flip and Dream plus memlog the seed; `AGENTS.md` still says otherwise, nothing tests the team-memory
index, and nothing reds a Spec its memlog has moved past. Three stories, each a guard test, with no product code:
32.1 refreshes the `bmad:context` block from the rulings (per-PR approval b, given 2026-11-10), 32.2 holds the
team-memory index and moves the operator-approved superseded records to the archive, and 32.3 mints SCRIBE-CAP-35. **HARD
boundaries:** the block changes only through `bmad-project-context`, its whole proposed text shown in the PR; a record
moves with `git mv` and is never deleted; scribe re-derives no other owner's Spec; no new verb and no new detector.

## Outcome

Minted 2026-11-10 from the station Dream's Realization-log entry of the same date.

## Requirements

- SCRIBE-CAP-1: A developer or agent can capture a decision
- SCRIBE-CAP-27: The session contract reaches every harness from one file
- SCRIBE-CAP-35: No Spec is behind its memlog
- SCRIBE-REQ-20 (FR-53): Scribe's suite shall fail when an initiative ticket is behind its memlog ← SCRIBE-CAP-35

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-35 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 32` (ledger key `epic-32`: done).

---
type: epic
title: "A dispatch landing waits for its PR's checks (spec-pyforge-marshal CAP-284)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-284, MARSHL-REQ-231]
sources: []
companions: []
after: []
status: done
risk: low
---

# A dispatch landing waits for its PR's checks (spec-pyforge-marshal MARSHL-CAP-284)

## Description

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's ruling of that date: gate
landings before the follow-up review chain runs. A new epic because Epic 79 is `done`. **HARD boundaries:** a pending
or unreadable check is never passing (AD-8); the wait is bounded by policy; `landing_rules` and `marshal land` are
unchanged; a refusal leaves the PR open and merges nothing.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's ruling of that date: gate landings before the follow-up review chain runs.

## Requirements

- MARSHL-CAP-284: a dispatch landing waits for its PR's checks and refuses on a red one
- MARSHL-REQ-231 (FR-231): The dispatch landing shall poll the PR head's check runs before the forge merge and refuse on a red one ← MARSHL-CAP-284

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-284 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 80` (ledger key `epic-80`: done).

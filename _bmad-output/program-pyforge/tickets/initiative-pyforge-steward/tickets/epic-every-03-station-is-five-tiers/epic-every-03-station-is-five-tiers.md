---
type: epic
title: "Every 03 station is five tiers"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-37, STEWRD-REQ-38, STEWRD-REQ-39, UNIFY-CAP-15, UNIFY-CAP-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every 03 station is five tiers

## Description

Every 03 station is five tiers

## Outcome

Every 03 station is five tiers

## Requirements

- STEWRD-REQ-37 (FR-37): `steward keys` learns the GitHub Enterprise host — a read identity for the fleet scan, a PR-draft identity only for an approved proposal ← STEWRD-CAP-164
- STEWRD-REQ-38 (FR-38): The protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits ← STEWRD-CAP-165
- STEWRD-REQ-39 (FR-39): Every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged ← STEWRD-CAP-166
- UNIFY-CAP-15: Each 03 station capability shall carry an agent-loadable domain skill encoding how that station's work is actually done.
- UNIFY-CAP-16: Each 03 station capability shall expose an autonomous persona that acts through that station's own command grammar and service face, not ad-hoc tool calls.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-37, STEWRD-REQ-38, STEWRD-REQ-39 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epics 21, 22, 121, 124, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.

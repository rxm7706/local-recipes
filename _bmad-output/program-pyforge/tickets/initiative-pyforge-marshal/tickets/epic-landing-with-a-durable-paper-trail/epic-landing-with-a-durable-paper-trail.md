---
type: epic
title: "Landing with a durable paper trail"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-54, MARSHL-REQ-55, MARSHL-REQ-6, MARSHL-REQ-50, MARSHL-REQ-56, MARSHL-REQ-52, MARSHL-REQ-53, MARSHL-REQ-59, MARSHL-REQ-57, MARSHL-REQ-58, MARSHL-REQ-60, MARSHL-REQ-61, MARSHL-REQ-62, MARSHL-REQ-22, MARSHL-REQ-23, MARSHL-REQ-25, MARSHL-REQ-26, MARSHL-REQ-27, MARSHL-CAP-9, MARSHL-CAP-91, MARSHL-CAP-92, MARSHL-CAP-209, MARSHL-CAP-211]
sources: []
companions: []
after: []
status: done
risk: low
---

# Landing with a durable paper trail

## Description

**Goal:** the operator can close a wave in one command and the paper trail survives by construction. This epic exists because the motivating incident — 13 of 31 story specs lost outright, 8 more reduced to zero-byte husks — was caused by a step a human had to remember.

## Outcome

Goal: the operator can close a wave in one command and the paper trail survives by construction.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 4` (ledger key `epic-4`: done).
- Retrospective: epic-landing-with-a-durable-paper-trail-retrospective.md
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 1, 2, 3 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.

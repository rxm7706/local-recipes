---
type: epic
title: "Gates you can run"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-42, MARSHL-REQ-43, MARSHL-REQ-44, MARSHL-REQ-49, MARSHL-REQ-45, MARSHL-REQ-46, MARSHL-REQ-47, MARSHL-REQ-48, MARSHL-REQ-51, MARSHL-REQ-35, MARSHL-CAP-99]
sources: []
companions: []
after: []
status: done
risk: low
---

# Gates you can run

## Description

**Goal:** the gate stops being a configuration line inside somebody else's orchestrator and becomes a first-class object a human or CI can invoke. After this epic the operator can, at any moment, ask "would this pass?" and get a deterministic answer that can never be a false green.

## Outcome

Goal: the gate stops being a configuration line inside somebody else's orchestrator and becomes a first-class object a human or CI can invoke.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).
- Retrospective: epic-gates-you-can-run-retrospective.md
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 1, 3 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named; Story 2.7's wait on Story 4.1 stays as a note on its entry by ruling (dr).

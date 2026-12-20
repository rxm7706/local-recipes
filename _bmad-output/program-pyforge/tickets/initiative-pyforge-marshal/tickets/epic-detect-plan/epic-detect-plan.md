---
type: epic
title: "Detect & Plan"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-103, MARSHL-REQ-91]
sources: []
companions: []
after: []
status: done
risk: low
---

# Detect & Plan

## Description

**Goal:** The pure, side-effect-free half of the pipeline — walk a repo, classify every
artifact, hash what is managed, and emit a reviewable plan. `check` is nothing more than this
epic plus a renderer, so E9 completing means the product's read-side is done.

## Outcome

Goal: The pure, side-effect-free half of the pipeline — walk a repo, classify every artifact, hash what is managed, and emit a reviewable plan.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 9` (ledger key `epic-9`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 7, 8 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.

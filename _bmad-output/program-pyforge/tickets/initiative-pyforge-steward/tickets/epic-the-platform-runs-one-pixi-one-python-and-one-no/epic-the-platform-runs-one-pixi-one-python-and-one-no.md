---
type: epic
title: "The platform runs one pixi, one Python and one nodejs (spec-pyforge-steward CAP-153)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153]
sources: []
companions: []
after: []
status: done
risk: low
---

# The platform runs one pixi, one Python and one nodejs (spec-pyforge-steward STEWRD-CAP-153)

## Description

Minted 2026-11-27 from the station Dream's entry of the same date on the operator's ruling of 2026-11-27: "check and confirm - every env is now python 3.14.10, there are no other versions of python installed or used", then "Yes, fix them".
**Amended 2026-11-27:** on the operator's rulings "do the same check and confirmation for pixi and nodejs" and "the entire platform should use a single version of pixi, python, and nodejs" (the station Dream's second entry of that date), Stories 149.2 and 149.3 hold nodejs and pixi to one version each, and the epic's title says so.
**HARD boundaries:**
- The declaration in `pixi.toml` stays the one place the version is chosen; every other copy is held to it.
- No environment's other packages move. No flag (chore).

## Outcome

Minted 2026-11-27 from the station Dream's entry of the same date on the operator's ruling of 2026-11-27: "check and confirm - every env is now python 3.14.10, there are no other versions of python installed or used", then "Yes, fix them".

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 149` (ledger key `epic-149`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epic 148, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.

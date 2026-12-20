---
type: epic
title: "The estate's Python and pixi are declared once and used everywhere (spec-pyforge-steward CAP-153)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate's Python and pixi are declared once and used everywhere (spec-pyforge-steward STEWRD-CAP-153)

## Description

Minted 2026-11-27 from the station Dream's entry of the same date on the operator's rulings of 2026-11-27: "python version should be declared once - and used everywhere" at Python 3.14.10, "update pixi to the latest too everywhere used pixi 0.85.0", and "nodejs needs to stay at >=24.19.0,<27.0,!=25.*".
**HARD boundaries:**
- One declaration of Python, in `pixi.toml`; every other copy is derived from it or held to it by `target-version-check`.
- nodejs keeps its LTS pin. The recipe lanes' `setup-miniconda` `python-version` stays a per-build choice.
- No test, floor or gate is weakened. No flag (chores).

## Outcome

Minted 2026-11-27 from the station Dream's entry of the same date on the operator's rulings of 2026-11-27: "python version should be declared once - and used everywhere" at Python 3.14.10, "update pixi to the latest too everywhere used pixi 0.85.0", and "nodejs needs to stay at >=24.19.0,<27.0,!=25.*".

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 148` (ledger key `epic-148`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epics 66, 117, 124, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.

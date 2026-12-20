---
type: epic
title: "spec-surface tolerates governed overlap (spec-surface-overlap-tolerance CAP-1..2)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-242, MARSHL-CAP-243]
sources: []
companions: []
after: []
status: done
risk: low
---

# spec-surface tolerates governed overlap (spec-surface-overlap-tolerance CAP-1..2)

## Description

**Goal:** `spec-surface-check`'s DRIFT half stops flagging a file whose co-governing spec
already reconciled it cleanly. Extension point of `spec-regenerable-factory` CAP-3
(shipped). Contract is marshal's; the code is doctor's
(`pyforge.doctor.sources.chain`), so doctor records an incoming surface claim in its own
memlog before any code lands — the established cross-station convention.

**Why now:** the class is live and recurring, not theoretical. PR #1288 papered over 178
findings across 17 specs with per-file `surface-drift-exclude:` entries, and on
2026-09-14 a single `pixi.toml` description edit plus two source edits generated drift
against **13 more specs** — every one of them a kernel spec that co-governs a path a
narrower spec had already reconciled. Each cleared only by a hand-written memlog line and
a scoped stamp. Minting narrow specs under kernel specs is the fleet's normal shape, so
the noise compounds with every new spec.

## Outcome

Goal: `spec-surface-check`'s DRIFT half stops flagging a file whose co-governing spec already reconciled it cleanly.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 42` (ledger key `epic-42`: done).

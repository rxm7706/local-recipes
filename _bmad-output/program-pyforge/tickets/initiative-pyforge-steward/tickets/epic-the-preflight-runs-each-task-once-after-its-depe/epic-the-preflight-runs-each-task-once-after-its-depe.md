---
type: epic
title: "The preflight runs each task once, after its dependencies (fix under CAP-159)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight runs each task once, after its dependencies (fix under STEWRD-CAP-159)

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (preflight deps run twice) and the operator's ruling
"Mint both (Recommended)". `pr-preflight` runs a task's `depends-on` both as separate lanes and again inside the task's
own `pixi run`, all at once, so the pages lanes collide in one `docs-site/` and one `dist/`, and the red lane cancels
the rest of the run. A defect against STEWRD-CAP-159 (Epic 71), so no CAP is minted; a new epic because Epic 71 is `done`.
**HARD boundaries:** the dependency graph is read from `pixi.toml` only (AD-1); every task keeps its own lane, exit
code and journal row (AD-8); lanes with no order between them stay concurrent; the lanes CI's rules select do not
change; `pr-preflight`'s command line, the `pre-push` hook and `PYFORGE_PREFLIGHT_SKIP` do not change.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (preflight deps run twice) and the operator's ruling "Mint both (Recommended)".

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 88` (ledger key `epic-88`: done).

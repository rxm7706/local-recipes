---
type: epic
title: "The recipe CI picks changed recipes from the remote-tracking ref (spec-pyforge-mason CAP-28)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-28]
sources: []
companions: []
after: []
status: done
risk: low
---

# The recipe CI picks changed recipes from the remote-tracking ref (spec-pyforge-mason MASON-CAP-28)

## Description

Minted 2026-09-27 (night) from the station Dream's entry of the same name, closing
`DW-mason-recipe-ci-short-base-ref-2026-09-27` (found by doctor Story 32.1). Hardening: the pull_request branch is
dormant today (no recipe workflow runs on `pull_request`). **HARD boundaries:** the manual
`workflow_dispatch` `recipes` input path is untouched; no recipe and no CFE surface changes; the regression test is
`pyforge-core:CORE-CAP-10`'s workflow scan (marshal Story 63.1), not a second one.

## Outcome

Minted 2026-09-27 (night) from the station Dream's entry of the same name, closing `DW-mason-recipe-ci-short-base-ref-2026-09-27` (found by doctor Story 32.1).

## Requirements

- MASON-CAP-28: the recipe CI picks changed recipes from the remote-tracking ref

## Done when

- Every story of this epic is done and requirements MASON-CAP-28 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 18` (ledger key `epic-18`: done).

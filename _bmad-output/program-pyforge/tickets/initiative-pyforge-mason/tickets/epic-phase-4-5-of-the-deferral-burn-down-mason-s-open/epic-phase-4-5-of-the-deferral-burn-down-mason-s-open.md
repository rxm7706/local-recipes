---
type: epic
title: "Phase 4+5 of the deferral burn-down: mason's open medium and low deferrals"
parent: initiative-pyforge-mason
covers: [MASON-CAP-4, MASON-CAP-5, MASON-CAP-7, MASON-CAP-14, MASON-CAP-16, MASON-CAP-17, MASON-CAP-19, MASON-CAP-21, MASON-CAP-22, MASON-CAP-23, MASON-CAP-34]
sources: []
companions: []
after: []
status: done
risk: low
---

# Phase 4+5 of the deferral burn-down: mason's open medium and low deferrals

## Description

Minted 2026-10-03 from the station Dream's entry of the same date, on the operator's Phase 4+5 ruling: the open medium
deferrals (Phase 4) and the open low ones (Phase 5) are fixed where they sit, as fewer, larger stories of at most about
30 rows each, split by package area, with the CFE-surface rows in their own story so its `retro(cfe):` landing stays
separate. Counted with a parser over this station's `deferred-work-ledger.md`: 20 open medium and 42 open low rows. 61
are placed below. DW-PRESENTON-PHASE0-1 is not: its exits 1, 2, 4 and 5 and the formal closure of 6(a) wait on decisions and access outside this repo (a benching decision, the customer's JFrog allowlist, a content review), and the Dream it gates is archived; no story can close it with a fix. Operator ruling 2026-10-03, after the mint: the six rows in Story 27.2 that only an independent follow-up review of an already-landed story can close (DW-FRR-7-1, DW-FRR-7-2, DW-FRR-24-1, DW-FU-5-5, DW-FRR-12-5, DW-FRR-12-6) leave that story and stay open for a separate per-station review batch, so 55 rows are now placed.
**HARD boundaries:**
- Both stories are `fix` stories: no new CAP and no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).
- A row closes only with a `resolution:` naming its story and a `verified:` line citing the line that fixed it, or,
  where Story 15.1 retired the surface or another station's landed story delivered it, the line that records that.
- Story 27.2 goes through `conda-forge-expert` (Rule 1) and lands its CFE edits in one `retro(cfe):` commit with a CFE
  `CHANGELOG.md` semver entry (Rule 2, AD-15).
- No commit touches both `src/shared/packages/pyforge-mason/` and the CFE surface (`mason-cfe-surface-check`): the
  package is 27.1's, the CFE surface 27.2's.
- No feedstock, staged-recipes or upstream PR opens without an explicit ask.

## Outcome

Minted 2026-10-03 from the station Dream's entry of the same date, on the operator's Phase 4+5 ruling: the open medium deferrals (Phase 4) and the open low ones (Phase 5) are fixed where they sit, as fewer, larger stories of at most about 30 rows each, split by package area, with the CFE-surface rows in their own story so its `retro(cfe):` landing stays separate.

## Requirements

- MASON-CAP-4: `mason environment`: dependency binding
- MASON-CAP-5: the CLI shell and output contract
- MASON-CAP-7: proving the seam holds, and closing the loop
- MASON-CAP-14: the slice map, derived not guessed
- MASON-CAP-16: the anti-atlas guard, parallel-run form: divergence and the endgame enforced by a detector, not by discipline
- MASON-CAP-17: campaign state: the sequence survives sessions
- MASON-CAP-19: per-recipe internal metadata
- MASON-CAP-21: the generated catalog
- MASON-CAP-22: the lint + drift gate
- MASON-CAP-23: recipe lifecycle machinery
- MASON-CAP-34: The CFE host-gate tests give the same verdict in any developer shell

## Done when

- Every story of this epic is done and requirements MASON-CAP-4, MASON-CAP-5, MASON-CAP-7, MASON-CAP-14, MASON-CAP-16, MASON-CAP-17, MASON-CAP-19, MASON-CAP-21, MASON-CAP-22, MASON-CAP-23, MASON-CAP-34 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 27` (ledger key `epic-27`: done).

---
type: epic
title: "The Design tier leaves the estate (spec-pyforge-steward CAP-135, amended; spec-python-foundry-cutover deck-carriage, amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-135]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Design tier leaves the estate (spec-pyforge-steward STEWRD-CAP-135, amended; spec-python-foundry-cutover deck-carriage, amended)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date, "the Design tier leaves the estate, and decks travel as tracked sources", on the operator's rulings of 2026-11-28: "Repo-first" (the repository is the source of every deck) and "Everything in one PR". Standalone Claude Design closes on 2026-12-14, and herald's Epic 67 retires the bridge to it; the steward surfaces that read the bridge leave in the same PR. STEWRD-CAP-135 keeps its vocabulary clauses and loses its Design-tier drift clause, and the cutover Spec's `deck-carriage` answer now names the tracked sources under `presentations/` (two memlog decisions of the same date, each rendered into its `SPEC.md`). The PRD and the architecture spine cite none of the removed clause, so no FR and no AD moves. Story 152.3, added the same day in the PR's integration, gives the Guild environment the pinned Playwright headless shell herald's refresh run (herald Story 67.5) measures in, and drops the `mcp` dependency herald kept for the retired Design transport; it realizes STEWRD-CAP-5 with no text change, and `spec-pyforge-unifying-strategy`, which governs `pixi.toml`, records it as a memlog decision.
**HARD boundaries:**
- STEWRD-CAP-135's vocabulary clauses stand: the deck's teaching-only wording, the retired BMAD names and the `DW-VOCAB-2026-09-14-3` ruling are not touched. Only the `deck-drift` duty and what reads or counts it leave.
- No other duty and no other `estate reconcile` step moves: `GATING_CHECKS` is untouched and `WARN_CHECKS` keeps `pixi-currency-staleness-check`.
- The duty-count assertions move with the duty, from 31 to 30, in the change that removes it.
- Story 152.2 depends on herald Story 67.3, the Epic 67 story that retires `herald deck status` with the Design bridge: the portal must not call a verb that no longer exists, and herald's own test of the portal's home moves in the same PR.
- No `pixi add` and no `pixi update`. Only Story 152.3 edits `pixi.toml` (and herald's package manifests), and its lock moves through `pixi lock`, never an update. No flag (chores).

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date, "the Design tier leaves the estate, and decks travel as tracked sources", on the operator's rulings of 2026-11-28: "Repo-first" (the repository is the source of every deck) and "Everything in one PR".

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-135: practice vocabulary is teaching-only
- HERALD-CAP-66: the currency check and the refresh run

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-135 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 152` (ledger key `epic-152`: done).

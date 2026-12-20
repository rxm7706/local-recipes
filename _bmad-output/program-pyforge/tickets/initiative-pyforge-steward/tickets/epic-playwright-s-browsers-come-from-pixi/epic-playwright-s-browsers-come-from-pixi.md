---
type: epic
title: "Playwright's browsers come from pixi (spec-pyforge-steward CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# Playwright's browsers come from pixi (spec-pyforge-steward STEWRD-CAP-5)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator ruling of 2026-11-21: "first Write it up as a Dream entry and a Story, so it's planned but not built yet. then Do steps 1, 2 and 4 now. Settle on one Playwright driver across the estate, add macOS and Windows downloads and checksums to the browser recipes, build them locally, and wire the packages into the environments behind a local channel. All of that lands in a PR; only step 3, publishing to a channel, waits for you. use SelfExplainML to publish". The browser-driving environments fetch Chromium with `playwright install` at run time; the repo's six browser recipes are linux-64 only and pin a driver the estate no longer runs everywhere.
**HARD boundaries:**
- One driver version across every environment; a browser package's `run_constraints` admit only that driver line.
- Publishing to `SelfExplainML` is the operator's act; no agent uploads, and no lock names a package that is not published.
- No recipe here is submitted to conda-forge (Google Chrome for Testing terms).

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator ruling of 2026-11-21: "first Write it up as a Dream entry and a Story, so it's planned but not built yet.

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 131` (ledger key `epic-131`: done).

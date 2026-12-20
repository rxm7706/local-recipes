---
type: epic
title: "A redirection after git push is not read as its remote (spec-pyforge-steward CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# A redirection after git push is not read as its remote (spec-pyforge-steward STEWRD-CAP-5)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date (the operator lands the push half of the hook patch) on the operator rulings of 2026-11-25: "Push half only" (asked what should happen to the DW-steward-134-2-1 patch; the operator applied it with `git apply DW-steward-134-2-1-push-half.patch`) and "Yes, land it". `DW-steward-134-2-1` held two false denials that loosening the hook would remove, a governance act an agent does not take; the operator ruled to keep only the push half and applied it, and this Epic lands it.
**HARD boundaries:**
- The change is the operator's patch, unchanged: a redirection is skipped when the push remote is read, and nothing else is loosened.
- The `submit_pr.sh` half is declined and stays denied; `session_denials` does not change.
- No flag: a gated safety hook is a silent pass.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date (the operator lands the push half of the hook patch) on the operator rulings of 2026-11-25: "Push half only" (asked what should happen to the DW-steward-134-2-1 patch; the operator applied it with `git apply DW-steward-134-2-1-push-half.patch`) and "Yes, land it".

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 140` (ledger key `epic-140`: done).

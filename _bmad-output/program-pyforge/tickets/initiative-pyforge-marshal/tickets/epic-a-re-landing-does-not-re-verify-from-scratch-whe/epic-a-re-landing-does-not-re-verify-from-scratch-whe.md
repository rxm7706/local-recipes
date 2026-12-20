---
type: epic
title: "A re-landing does not re-verify from scratch when only main moved"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-161, MARSHL-REQ-193]
sources: []
companions: []
after: []
status: done
risk: low
---

# A re-landing does not re-verify from scratch when only main moved

## Description

Minted 2026-10-15 from the station Dream's entry of the same date (a landing re-verifies when only main moved), at the
operator's rulings "chain it now and I'll mint the story chain and implement it - we need the speed to market before
we move to wave 2" and "make sure we include this - Optional, marshal: a landing re-verification setting - that saves
time too". When a dispatch's PR conflicts with `main` and `main` is merged into its branch, the land-only path re-runs
the station's whole verification although the story's code did not change: steward 99.6's two re-verifications took 19
and 27 minutes and both refused on load-sensitive commands, and steward 103.1's took about 52. A fix under MARSHL-CAP-161, so
no CAP is minted and no flag is added. It is a new epic because Epic 101 is a different concern.
**HARD boundaries:**
- Never a landing on self-report: only marshal's own full, independent verdict is reused, and only when every
  non-planning path of the story's own diff is byte-identical to what it verified.
- GitHub CI is still awaited on every landing; `dispatch_land.py`'s check wait and `MRS-DISP-056` do not move.
- The setting defaults to today's behaviour (`"always"`); only the four Pages stations opt in.

## Outcome

Minted 2026-10-15 from the station Dream's entry of the same date (a landing re-verifies when only main moved), at the operator's rulings "chain it now and I'll mint the story chain and implement it - we need the speed to market before we move to wave 2" and "make sure we include this - Optional, marshal: a landing re-verification setting - that saves time too".

## Requirements

- MARSHL-CAP-161: a session's self-report is input to verification, never the verdict
- MARSHL-REQ-193 (FR-193): Marshal shall dispatch a single story through a marshal verb, not through a session's discipline ← MARSHL-CAP-159, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-164, MARSHL-CAP-166

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-161 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 102` (ledger key `epic-102`: done).

---
type: epic
title: "`steward keys` reaches GitHub Enterprise with scoped identities (spec-pyforge-steward CAP-164)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-164]
sources: []
companions: []
after: []
status: done
risk: low
---

# `steward keys` reaches GitHub Enterprise with scoped identities (spec-pyforge-steward STEWRD-CAP-164)

## Description

Minted 2026-09-28 (night) from the station Dream's entry *Warden's fleet scan reaches GitHub Enterprise with host-scoped
credentials the key inventory holds* and the operator's rulings of that date: the scan covers the enterprise fleet on GHE,
and a fleet fix PR opens only after the operator approves that proposal. Epic 1 (FR-5, FR-7) is `done`, so this is a new
epic. Warden's Story 16.1 is minted `blocked` on "steward 75.1" in warden's ledger; the operator flips it when 75.1 lands.
**HARD boundaries:** `.claude/skills/conda-forge-expert/scripts/_http.py` does not change (AD-2 amended 2026-09-28 instead:
keys attaches its own issued enterprise identities; host membership stays in `keys.py`), so no CFE retro is owed; no inbound
webhook or listener; no calendar rotation and no provider API call; a token never rides a CLI flag, argv, stdout or a
log; the chart wiring for deployed pods lands with the story that deploys the fleet scan, as secret references only.

## Outcome

Minted 2026-09-28 (night) from the station Dream's entry *Warden's fleet scan reaches GitHub Enterprise with host-scoped credentials the key inventory holds* and the operator's rulings of that date: the scan covers the enterprise fleet on GHE, and a fleet fix PR opens only after the operator approves that proposal.

## Requirements

- STEWRD-CAP-164: `steward keys` learns the GitHub Enterprise host: a read identity for the fleet scan, a PR-draft identity only for an approved proposal

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-164 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 75` (ledger key `epic-75`: done).

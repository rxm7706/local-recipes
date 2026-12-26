---
type: epic
title: "A landing leaves nothing for the operator to finish (spec-pyforge-marshal CAP-229, CAP-277, CAP-261 (a))"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-229, MARSHL-CAP-261, MARSHL-CAP-277]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing leaves nothing for the operator to finish (spec-pyforge-marshal MARSHL-CAP-229, MARSHL-CAP-277, MARSHL-CAP-261 (a))

## Description

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's ruling of that date: the deferral
burn-down's "stop the inflow" changes run before its Phase 2. Defects of shipped capabilities, so no CAP is minted; a new
epic because Epic 78 is `done`. **HARD boundaries:** a promotion never moves a `done` or `blocked` row backwards and never
writes the operator's checkout's tracked files (MARSHL-CAP-233); verification gains `lint-types` in one derived place for every
station, never by editing eight `verify_commands` lists; no `epic_surfaces` entry a done story's follow-up review needs is
removed.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date and the operator's ruling of that date: the deferral burn-down's "stop the inflow" changes run before its Phase 2.

## Requirements

- MARSHL-CAP-229: promotion runs on landing, not on memory
- MARSHL-CAP-261: the dispatch landing pays its own surface tax
- MARSHL-CAP-277: a landing's `done` mark reaches origin/main, and a failed one is never silent

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-229, MARSHL-CAP-261, MARSHL-CAP-277 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.

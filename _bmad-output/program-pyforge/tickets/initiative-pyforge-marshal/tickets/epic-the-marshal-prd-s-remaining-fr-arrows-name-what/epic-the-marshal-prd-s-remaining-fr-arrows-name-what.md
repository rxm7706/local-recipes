---
type: epic
title: "The marshal PRD's remaining FR arrows name what realizes them"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-293, MARSHL-CAP-294, MARSHL-CAP-295, MARSHL-CAP-296, MARSHL-REQ-166, MARSHL-REQ-167, MARSHL-REQ-168, MARSHL-REQ-169]
sources: []
companions: []
after: []
status: done
risk: low
---

# The marshal PRD's remaining FR arrows name what realizes them

## Description

Minted 2026-10-25 from the station Dream's entries of the same date (the seed installer's FRs never got their arrows;
FR-144..FR-147's capabilities were dropped by the fold), at the operator's rulings "Do rows 1-5 in one PR", "Cite the
constraint (Recommended)" and "Restore 4 marshal CAPs (Recommended)". Epic 105 re-mapped the arrows the 2026-09-16
fold counted; this epic finishes the PRD: § 15's 62 seed-installer FRs, which never had arrows, and FR-144..FR-147,
whose capabilities the fold dropped. A chore epic under `spec-one-chain-per-station` CHNSTN-CAP-5 and CHNSTN-CAP-8: no flag is
added. Story 106.1 mints no CAP; Story 106.2 restores four. It is a new epic because the concern is the PRD's
traceability, not any capability epic.
**HARD boundaries:**
- Only arrow text moves on FR lines; no FR title, body or number moves.
- `SPEC.md` changes only by Story 106.2's render of the four restored capabilities from its memlog decision.
- No detector rule change.

## Outcome

Minted 2026-10-25 from the station Dream's entries of the same date (the seed installer's FRs never got their arrows; FR-144..FR-147's capabilities were dropped by the fold), at the operator's rulings "Do rows 1-5 in one PR", "Cite the constraint (Recommended)" and "Restore 4 marshal CAPs (Recommended)".

## Requirements

- MARSHL-CAP-293: the Dream-chain detector is proven by fixtures with known answers
- MARSHL-CAP-294: the drift detector is proven by fixtures with known answers
- MARSHL-CAP-295: every wrong detector answer is logged with the fixture that pins it
- MARSHL-CAP-296: the Dream hygiene mode exists, distinct from chain completeness
- MARSHL-REQ-166 (FR-144): Fixture trees of known-good and known-bad shape shall assert the exact findings of `dream_chain_check.py` ← MARSHL-CAP-293
- MARSHL-REQ-167 (FR-145): Fixture trees shall assert the exact findings of `bmad_drift_check.py` for pin-missing, archive-misplaced, stray-file and spec-status-stale ← MARSHL-CAP-294
- MARSHL-REQ-168 (FR-146): A tracked companion shall record each detector incident: its date, detector, wrong claim and true value ← MARSHL-CAP-295
- MARSHL-REQ-169 (FR-147): The detector shall offer a `--dreams` hygiene mode that reports Dream-tier hygiene findings ← MARSHL-CAP-296

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-293, MARSHL-CAP-294, MARSHL-CAP-295, MARSHL-CAP-296 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 106` (ledger key `epic-106`: done).

---
type: epic
title: "The drift check classifies an attended-smoke record (spec-pyforge-doctor CAP-11 and CAP-12; no capability text moves)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-11, DOCTOR-CAP-12]
sources: []
companions: []
after: []
status: done
risk: low
---

# The drift check classifies an attended-smoke record (spec-pyforge-doctor DOCTOR-CAP-11 and DOCTOR-CAP-12; no capability text moves)

## Description

Minted 2026-12-03 from the station Dream's entry of the same date, "the drift check classifies an attended-smoke record", on the operator ruling of the same day ("Yes, fix both"). The steward effort of that date found `test_bmad_artifacts_integrity` red on any machine that holds an untracked Tier-3 smoke record, and green in CI. No capability text moves.

**HARD boundaries:**
- No capability text moves: DOCTOR-CAP-11 and DOCTOR-CAP-12 already say a new artifact shape ships as one classification rule, with the fail-closed default for a file no rule matches left as it was.
- One `TIER3_RUN_ARTIFACTS` row, its row in the Tier-3 shape meta-test and its writer token, and the same row in the hand-synced reference copy in `scripts/bmad_drift_check.py`. `check_coverage` does not change.
- A look-alike without a date still fails as `uncovered`.
- The operator's file is classified, not deleted: its content is the original of what marshal Story 136.2's spec copies.
- No flag: Story 82.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-12-03 from the station Dream's entry of the same date, "the drift check classifies an attended-smoke record", on the operator ruling of the same day ("Yes, fix both").

## Requirements

- DOCTOR-CAP-11: `classify()` recognizes the spike-report shape
- DOCTOR-CAP-12: the fix ships as one classification rule in the file's dated-comment convention

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-11, DOCTOR-CAP-12 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 82` (ledger key `epic-82`: done).

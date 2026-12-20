---
type: epic
title: "bmad-drift knows the files marshal dispatch writes into Tier-3 (spec-pyforge-doctor CAP-11, CAP-12)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-11, DOCTOR-CAP-12]
sources: []
companions: []
after: []
status: done
risk: low
---

# bmad-drift knows the files marshal dispatch writes into Tier-3 (spec-pyforge-doctor DOCTOR-CAP-11, DOCTOR-CAP-12)

## Description

Minted 2026-10-12 from the station Dream's entry of the same date (bmad-drift knows dispatch run artifacts), on the
operator's ask "Do this task here: Teach bmad-drift about dispatch recall-feedback files". Marshal dispatch writes a
recall-feedback pair into a dispatch worktree's gitignored `implementation-artifacts/`, and `classify()` has no rule
for it, so `detectors-ci` exits 1 in that worktree while CI's fresh clone stays green. Marshal and the session it
dispatches write six more Tier-3 shapes no rule covers, and `--fix` deletes a seventh, a blocked session's attempted-change
patch. This epic gives the classifier one declared list of them, and a meta-test that fails when marshal writes a shape
the list lacks. A fix under DOCTOR-CAP-12 with DOCTOR-CAP-11, so no CAP is minted.
**HARD boundaries:**
- A file no rule names still fails `uncovered` (DOCTOR-CAP-12's fail-closed default).
- The classifier never imports `pyforge.marshal` (the bmad-drift Dream's independence constraint).
- No existing classification string, finding kind or exit code changes, except that a Tier-3 `*attempted-change*.patch` is not a `stray-file` and `--fix` keeps it.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date (bmad-drift knows dispatch run artifacts), on the operator's ask "Do this task here: Teach bmad-drift about dispatch recall-feedback files".

## Requirements

- DOCTOR-CAP-11: `classify()` recognizes the spike-report shape
- DOCTOR-CAP-12: the fix ships as one classification rule in the file's dated-comment convention

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-11, DOCTOR-CAP-12 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 43` (ledger key `epic-43`: done).

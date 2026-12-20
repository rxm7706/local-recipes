---
type: epic
title: "The repo-scope detectors and the doctor suite answer in seconds (fixes under spec-pyforge-doctor CAP-20 and CAP-42; relay of spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-20, DOCTOR-CAP-42]
sources: []
companions: []
after: []
status: done
risk: low
---

# The repo-scope detectors and the doctor suite answer in seconds (fixes under spec-pyforge-doctor DOCTOR-CAP-20 and DOCTOR-CAP-42; relay of spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-10-27 from the station Dream's entry of the same date and the steward Dream's fleet picture (operator rulings D1–D4, 2026-10-27): `detectors-ci` is 481 s at the median locally and 343 s in CI, and two of its 48 detectors are the time — `bmad-output-hygiene` (190 s; ~238 full-tree `git grep`s, two per candidate) and `chain_currency_sweep_check` (49 s; eight serial subprocesses re-importing `fleet_scan` where AD-1 asks for a library call); `pyforge-doctor-test` pins four xdist workers in its own cmd and so overrides the preflight's share (487 s in a full run; 62 s on 2026-09-27); and the suite runs on every planning, dreams, governance, archive, recipe, skills and `src/**` edit because Story 98.1 derives `doctor_paths` from the readers in it. Doctor mints no CAP and registers no FR: 55.1 and 55.2 are fixes under DOCTOR-CAP-42 and DOCTOR-CAP-20, 55.3 and 55.4 relay spec-pyforge-steward:STEWRD-CAP-175 (Stories 117.3 and 117.4) into doctor's tree. **HARD boundaries:** no finding changes shape or verdict; Doctor's closed exit-code space (AD-2) is unchanged; `run_git` stays the one subprocess site for grep (AD-5); a Doctor source is a library call, never a subprocess reimplementation (AD-1); no test is deleted, skipped or re-marked to meet a time; `doctor_paths` in `pyforge-station-tests.yml` is never narrowed by hand (Story 98.1, rulings 2026-10-12); `SPEC.md` is never hand-edited.

## Outcome

Minted 2026-10-27 from the station Dream's entry of the same date and the steward Dream's fleet picture (operator rulings D1–D4, 2026-10-27): `detectors-ci` is 481 s at the median locally and 343 s in CI, and two of its 48 detectors are the time — `bmad-output-hygiene` (190 s; ~238 full-tree `git grep`s, two per candidate) and `chain_currency_sweep_check` (49 s; eight serial subprocesses re-importing `fleet_scan` where AD-1 asks for a library call); `pyforge-doctor-test` pins four xdist workers in its own cmd and so overrides the preflight's share (487 s in a full run; 62 s on 2026-09-27); and the suite runs on every planning, dreams, governance, archive, recipe, skills and `src/` edit because Story 98.1 derives `doctor_paths` from the readers in it.

## Requirements

- DOCTOR-CAP-20: the sweep detector
- DOCTOR-CAP-42: a fleet-wide hygiene sweep, generalizing the warden-only precedent
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-20, DOCTOR-CAP-42 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 55` (ledger key `epic-55`: done).

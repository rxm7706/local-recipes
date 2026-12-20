---
type: epic
title: "A PR is judged at its merge-base, and a merge subject names its station (spec-pyforge-doctor CAP-78)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-78, DOCTOR-CAP-79, DOCTOR-CAP-80]
sources: []
companions: []
after: []
status: done
risk: low
---

# A PR is judged at its merge-base, and a merge subject names its station (spec-pyforge-doctor DOCTOR-CAP-78)

## Description

Minted 2026-09-18 from `spec-pyforge-doctor` DOCTOR-CAP-78, seeded the same day in `docs/dreams/pyforge-doctor.md`'s
Realization log (Dream-append-first). Two false regressions in one day, both from Doctor's merge-history
sources asking the right question against the wrong base or the wrong station: herald PR #1465's blocking
`ledger-regression` step redded two minutes *after* `marshal factory dispatch` had merged it unattended and
promoted `23-6 → done` on `main` (the PR head, compared to the tip of `main`, "un-finished" a row it never
touched); and `ledger-direction` reported atlas 13-5/14-4/15-3 `landed-but-unpromoted` all day because
`sources/marshal.py:87` hardcodes `Merge {key} into main`, so a sibling station's merge reads as atlas's.
Marshal is closing its own side of the second finding as `spec-pyforge-marshal:MARSHL-CAP-247` (Story 50.4);
this epic makes Doctor read the station's own template rather than wait for it. **HARD boundaries:**
`ledger-regression` stays the one blocking Doctor step in CI (ruling 2026-09-14) — a branch that genuinely
moves a `done` key still FAILs; Doctor reads a station's `marshal-policy.toml` as TOML, never imports
`pyforge.marshal`; every other source stays advisory.

## Outcome

Minted 2026-09-18 from `spec-pyforge-doctor` DOCTOR-CAP-78, seeded the same day in `docs/dreams/pyforge-doctor.md`'s Realization log (Dream-append-first).

## Requirements

- DOCTOR-CAP-78: a PR is judged at its merge-base, and a merge subject is attributed to the station it names
- DOCTOR-CAP-79: `ledger-direction` reads the station's rekey map
- DOCTOR-CAP-80: a station's legacy-template history stays attributed after its template changes

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-78, DOCTOR-CAP-79, DOCTOR-CAP-80 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 27` (ledger key `epic-27`: done).

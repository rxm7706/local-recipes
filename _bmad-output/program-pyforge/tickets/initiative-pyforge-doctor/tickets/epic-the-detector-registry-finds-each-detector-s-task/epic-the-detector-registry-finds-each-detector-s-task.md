---
type: epic
title: "The detector registry finds each detector's task by its path (spec-pyforge-doctor FR-15)"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The detector registry finds each detector's task by its path (spec-pyforge-doctor FR-15)

## Description

Minted 2026-10-17 from the station Dream's entry of the same date. It closes `DW-doctor-103-3-1`, which steward Story
103.3's independent review filed with Doctor because Doctor owns the registry's task mapping (FR-15, Story 6.2).
`scripts/detectors.py`'s `discover()` gives a detector the first pixi task whose `cmd` contains its file name, so a task
that names `tests/scripts/test_<detector>.py` takes the detector. Measured at `ab38be642f`: with the 36 files of
`tests/scripts/scripts-lib-test.txt` inline in one task ahead of the others, nine of the 28 detectors map to it; today
all 28 map to their own tasks. A fix of the registry Doctor owns, so no CAP and no flag; a new epic because Epic 6,
which built the registry, is `done`, and no open doctor epic covers it.
**HARD boundaries:**
- Every one of the 28 live detectors keeps the task it maps to at `ab38be642f`; no detector is added or dropped, and no
  registry finding appears or disappears on the live tree.
- `run_one`, the scope split, the `--json` task skip, `_DOCTOR_SOURCE_TASKS` and `_run_doctor_sources` do not change.
- `scripts/detectors.py` and the new test stay stdlib-only (steward Story 103.3), so the test runs in `pyforge-ci`.
- `pixi.toml`, `.github/workflows/` and `docs/reference/detectors.md` are not edited.

## Outcome

Minted 2026-10-17 from the station Dream's entry of the same date.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 49` (ledger key `epic-49`: done).

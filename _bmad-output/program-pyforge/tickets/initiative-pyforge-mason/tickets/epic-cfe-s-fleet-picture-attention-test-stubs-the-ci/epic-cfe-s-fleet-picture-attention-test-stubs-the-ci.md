---
type: epic
title: "CFE's fleet-picture ATTENTION test stubs the CI-pause probe (fix under spec-pyforge-mason CAP-23)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# CFE's fleet-picture ATTENTION test stubs the CI-pause probe (fix under spec-pyforge-mason MASON-CAP-23)

## Description

Minted 2026-10-14 from the station Dream's entry of the same date, on a test failure measured on clean `main`: doctor
Story 45.1 (`pyforge-doctor:DOCTOR-CAP-89`) added `ci_pause_drift_findings()` to `scripts/fleet_picture.py`'s `main()`, and
`tests/meta/test_fleet_picture_main_attention.py` did not stub it. The fix was implemented before the chain was
written, so the story is minted at `done`, as Story 24.1 was (operator ruling 2026-09-29). **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its test change, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- Tests only: `scripts/fleet_picture.py` and every CFE script stay unchanged.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 31.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-10-14 from the station Dream's entry of the same date, on a test failure measured on clean `main`: doctor Story 45.1 (`pyforge-doctor:DOCTOR-CAP-89`) added `ci_pause_drift_findings()` to `scripts/fleet_picture.py`'s `main()`, and `tests/meta/test_fleet_picture_main_attention.py` did not stub it.

## Requirements

- MASON-CAP-23: recipe lifecycle machinery

## Done when

- Every story of this epic is done and requirements MASON-CAP-23 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 31` (ledger key `epic-31`: done).

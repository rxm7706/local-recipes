---
type: epic
title: "Doctor judges whether herald's outputs are current (spec-pyforge-doctor CAP-101; CAP-84 amended)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-101, DOCTOR-REQ-34]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor judges whether herald's outputs are current (spec-pyforge-doctor DOCTOR-CAP-101; DOCTOR-CAP-84 amended)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date (doctor judges whether herald's outputs are current) on the operator's rulings of that day ("all of heralds work needs refresh = and this should became a repeatable task"; "laptop plus cloud routine for check"; "include the herald docs pages too"; "Everything in one PR"), beside herald Epic 67, which ships the check script, the rewritten docs pages and the roadmap.
**HARD boundaries:**
- Doctor judges and never builds: the source runs herald's script from Doctor's own checkout and imports no `pyforge.herald` module (Charter §5). It is advisory, never a PR gate, and not in `detectors-ci`, `doctor check`'s default set or `monitor --fleet`'s axes. No schedule, no publish, no status artifact, no notification: the weekly routine is the operator's act on herald's chain.
- Each story lands after the herald stories its Deps name, in the one PR; a cross-station Deps line is a reading order, never a ledger `blocked` flip.

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date (doctor judges whether herald's outputs are current) on the operator's rulings of that day ("all of heralds work needs refresh = and this should became a repeatable task"; "laptop plus cloud routine for check"; "include the herald docs pages too"; "Everything in one PR"), beside herald Epic 67, which ships the check script, the rewritten docs pages and the roadmap.

## Requirements

- DOCTOR-CAP-101: doctor judges whether herald's outputs are current
- DOCTOR-REQ-34 (FR-34): Doctor shall judge whether herald's outputs are current. ← DOCTOR-CAP-101

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-101 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 74` (ledger key `epic-74`: done).

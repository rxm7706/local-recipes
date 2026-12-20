---
type: epic
title: "Doctor names the CI surfaces that drifted, stuck or outlived their review date (spec-pyforge-doctor CAP-89)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-89, DOCTOR-REQ-22]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor names the CI surfaces that drifted, stuck or outlived their review date (spec-pyforge-doctor DOCTOR-CAP-89)

## Description

Minted 2026-10-14 from the station Dream's entries of 2026-10-12 and 2026-10-14 (ci pause drift) and the plan
`docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` (§ 4.4, § 5, § 6), once steward Story 99.3 had landed
`pyforge steward ci status --json` (`spec-pyforge-steward:STEWRD-CAP-166`). The plan reserved this epic number for the
source, and Stories 44.1 and 46.1 kept it free. The Pages deploy sat `waiting` from 2026-10-06 to 2026-10-12 with
nothing reporting it; steward's report now carries one verdict per CI surface, and this epic puts the ones that need
the operator where the operator already looks. DOCTOR-CAP-89 / FR-22.
**HARD boundaries:**
- The source reads `pyforge steward ci status --json` and nothing else of steward's: no `pyforge.steward` import, no
  `gh` call, no read of `docs/governance/ci-surfaces.yaml`, no copy of steward's verdict rules.
- Every finding is a WARN, including "could not read"; no exit code moves (AD-2), and a report the source cannot read
  is never an OK.
- Read-only (NFR-1); not in `detectors-ci` or `doctor check`'s default set; `monitor --fleet` gains no axis.
- Steward's report schema, the registry and every steward file stay as they are.

## Outcome

Minted 2026-10-14 from the station Dream's entries of 2026-10-12 and 2026-10-14 (ci pause drift) and the plan `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` (§ 4.4, § 5, § 6), once steward Story 99.3 had landed `pyforge steward ci status --json` (`spec-pyforge-steward:STEWRD-CAP-166`).

## Requirements

- DOCTOR-CAP-89: a CI surface that drifted, stuck or outlived its review date is a Doctor finding where the operator already looks
- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- DOCTOR-REQ-22 (FR-22): Doctor shall name each CI surface that drifted, stuck or outlived its review date, from steward's `ci status` report. (spec-pyforge-doctor DOCTOR-CAP-89)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-89 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 45` (ledger key `epic-45`: done).

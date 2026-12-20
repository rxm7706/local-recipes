---
type: epic
title: "Capability-ledger's post-PIN check reads only live Specs (spec-pyforge-doctor CAP-87)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-87, DOCTOR-REQ-20]
sources: []
companions: []
after: []
status: done
risk: low
---

# Capability-ledger's post-PIN check reads only live Specs (spec-pyforge-doctor DOCTOR-CAP-87)

## Description

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's ruling of that night. The
capability-ledger source (`fcl:CAPBLT-CAP-2`, Story 55.2) inventories only `ready` and `in-progress` Specs, but its post-PIN check
warned for every `SPEC.md` added after the ledger's PIN, whatever its status: eight permanent WARNs on `main`, seven
`absorbed` and one `draft`. A new epic, because Epic 33's only story is `blocked` and Epic 34 is the Guild's relay.
**HARD boundaries:** the HARD findings and the per-CAP post-PIN `--append` WARN do not change; the finding keeps its
message and `kind: append`; the source stays read-only and writes no ledger row; `docs/foundry/capability-ledger.yaml` is
not edited to silence it; no station's internals are imported. **FRs covered:** FR-20 (minted 2026-09-28 (night) on the
PRD, citing DOCTOR-CAP-87). The story is `flag-exempt: detector-or-gate`.

## Outcome

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's ruling of that night.

## Requirements

- DOCTOR-CAP-87: capability-ledger's post-PIN check reads only live Specs
- DOCTOR-REQ-20 (FR-20): Doctor's capability-ledger check shall read only live Specs when it looks for a post-PIN Spec without a ledger row. (spec-pyforge-doctor DOCTOR-CAP-87)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-87 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 35` (ledger key `epic-35`: done).

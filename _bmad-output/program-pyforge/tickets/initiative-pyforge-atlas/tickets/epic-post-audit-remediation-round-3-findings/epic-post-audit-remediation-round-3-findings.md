---
type: epic
title: "Post-Audit Remediation — Round-3 Findings"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-4, ATLAS-REQ-13, ATLAS-REQ-21]
sources: []
companions: []
after: []
status: done
risk: low
---

# Post-Audit Remediation — Round-3 Findings

## Description

Added 2026-07-27 by `sprint-change-proposal-2026-07-27.md`, after the migration
shipped. An independent spec-to-code audit (a different model, run against main)
raised 49 findings; the atlas-owned subset was re-verified claim by claim, and the
survivors are closed here. The audit branch (PR #131) is abandoned and will never merge.

Two conventions govern this epic:

- **Verify-gate order, not wave order.** I3 runs first because `kedro-test` is red
  on main until it lands (6 failures). Any other story would inherit a failing gate
  and could not prove its own change.
- **Findings are closed at their source.** A claim that drifted from its code is
  fixed in whichever is wrong — the audit's value was in the disagreement, not in
  assuming the code was right.

## Outcome

Added 2026-07-27 by `sprint-change-proposal-2026-07-27.md`, after the migration shipped.

## Requirements

- ATLAS-REQ-4 (FR-4): `phase_state` removed; resumability via runner + persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7
- ATLAS-REQ-13 (FR-13): Universal SBOM ingestion normalized to CycloneDX ← ATLAS-CAP-13
- ATLAS-REQ-21 (FR-21): Migration-readiness source — conda-forge-bot-data status datasets ← ATLAS-CAP-14

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-4, ATLAS-REQ-13, ATLAS-REQ-21 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Parked: ATLAS-REQ-4, ATLAS-REQ-13, ATLAS-REQ-21 — this Epic claims no requirement of its own, none of its entries covers them, and other epics cover them; operator ruling 2026-12-19 (du), 'Parked (Recommended)'.

---
type: epic
title: "Doctor's verdict takes its exit codes from the declaration (spec-pyforge-steward:CAP-184)"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor's verdict takes its exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real". Steward Story 137.1 declares the exit-code domains in `docs/governance/guild-roster.json` and `pyforge.core.exit_domains`; this Epic makes doctor's `verdict.py` read its domain from there.
**HARD boundaries:**
- No exit code doctor returns changes, and `verdict.py` stays the sole owner of the projection.
- No flag.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real".

## Requirements

- STEWRD-CAP-184: one declaration names every exit-code domain, and each verdict module reads it

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 63` (ledger key `epic-63`: done).

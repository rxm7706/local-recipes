---
type: epic
title: "Warden's verdict takes its exit codes from the declaration (spec-pyforge-steward:CAP-184)"
parent: initiative-pyforge-warden
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden's verdict takes its exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real". Steward Story 137.1 declares the exit-code domains; this Epic makes warden's `verdict.py` read its domain from there.
**HARD boundaries:**
- No exit code warden returns changes, `--warn-is-error` and `--allow-empty` included, and `verdict.py` stays the sole owner of the projection.
- No flag.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real".

## Requirements

- STEWRD-CAP-184: one declaration names every exit-code domain, and each verdict module reads it

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 30` (ledger key `epic-30`: done).

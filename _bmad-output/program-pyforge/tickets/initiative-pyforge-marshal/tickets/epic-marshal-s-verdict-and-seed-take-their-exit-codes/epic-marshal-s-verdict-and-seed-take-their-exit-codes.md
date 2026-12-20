---
type: epic
title: "Marshal's verdict and seed take their exit codes from the declaration (spec-pyforge-steward:CAP-184, spec-pyforge-marshal:CAP-304)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-304]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's verdict and seed take their exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184, spec-pyforge-marshal:MARSHL-CAP-304)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real". Steward Story 137.1 declares the exit-code domains; this Epic makes marshal's `core/verdict.py` and `seed/errors.py` read their two domains from there.
**HARD boundaries:**
- No exit code marshal returns changes, AD-7's frozen domain gains no code, and `contract.md` does not move.
- No flag.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real".

## Requirements

- MARSHL-CAP-304: marshal's public contract is one companion, and a meta-test keeps it complete
- STEWRD-CAP-184: one declaration names every exit-code domain, and each verdict module reads it

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-304 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 122` (ledger key `epic-122`: done).

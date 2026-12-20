---
type: epic
title: "The session hook reads the commands inside a substitution (spec-pyforge-steward CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# The session hook reads the commands inside a substitution (spec-pyforge-steward STEWRD-CAP-5)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date (the session hook reads the commands inside a substitution) on the operator rulings of 2026-11-25: "Fix it as a Story" (asked whether the hook's gap inside command substitution should be fixed) and "do the hook-gap tightening story". The analysis of `DW-steward-134-2-1`'s hook patch found, on `main` and apart from that patch, that the hook never reads inside a command substitution.
**HARD boundaries:**
- The change only tightens: no form the hook denies today is allowed after it, and `session_denials` does not change.
- A here-document body is text, not a command line, and is not read for substitutions.
- No flag: a gated safety hook is a silent pass.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date (the session hook reads the commands inside a substitution) on the operator rulings of 2026-11-25: "Fix it as a Story" (asked whether the hook's gap inside command substitution should be fixed) and "do the hook-gap tightening story".

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 139` (ledger key `epic-139`: done).

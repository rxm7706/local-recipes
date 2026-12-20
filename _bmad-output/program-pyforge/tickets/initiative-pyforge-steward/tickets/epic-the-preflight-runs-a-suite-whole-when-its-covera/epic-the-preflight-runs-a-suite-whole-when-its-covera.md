---
type: epic
title: "The preflight runs a suite whole when its coverage gate only judges reports (spec-pyforge-steward CAP-159)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight runs a suite whole when its coverage gate only judges reports (spec-pyforge-steward STEWRD-CAP-159)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date. Since Stories 117.2 and 117.4 a coverage gate with `--report` judges the reports the station's test lanes wrote and runs no test; the suite reduction of Story 71.4 still assumed the gate runs the unit tests, so a reduced lane selected nothing and wrote the empty report the gate judged.
**HARD boundaries:**
- A fix: no flag, and no capability text moves.
- The reduction stays for a gate that runs its own tests.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date.

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 145` (ledger key `epic-145`: done).

---
type: epic
title: "The declaration names five more exit-code domains (spec-pyforge-steward:CAP-184, amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-184, STEWRD-REQ-57]
sources: []
companions: []
after: []
status: done
risk: low
---

# The declaration names five more exit-code domains (spec-pyforge-steward:STEWRD-CAP-184, amended)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them". Epic 137 declared five domains and left herald, scribe, mason, steward and atlas out by a stated boundary; that ruling supersedes it. This Epic declares the five; mason, herald, scribe and atlas bind their own suites under their stations' Epics 43, 56, 36 and 54.
**HARD boundaries:**
- No exit number changes on any surface.
- The five stations have no verdict module and keep spelling their own numbers, which their `contract.md` tests read as literals; a meta-test holds each to its declared domain.
- An installed package never reads `docs/governance/guild-roster.json`; in-process code reads `pyforge.core.exit_domains`.
- No flag: the declaration holds numbers the code already uses.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them".

## Requirements

- STEWRD-CAP-184: one declaration names every exit-code domain, and each verdict module reads it
- CORE-CAP-3: the verdict lattice is declared once, and narrowing is expressed, not asserted.
- STEWRD-REQ-57 (FR-58): Each verdict module shall read one machine-readable declaration that names every exit-code domain. ← STEWRD-CAP-184

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-184 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 142` (ledger key `epic-142`: done).

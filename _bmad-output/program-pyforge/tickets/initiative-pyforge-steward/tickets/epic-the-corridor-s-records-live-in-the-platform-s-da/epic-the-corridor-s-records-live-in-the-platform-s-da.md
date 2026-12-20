---
type: epic
title: "The corridor's records live in the platform's database (spec-pyforge-steward CAP-139, CAP-141, CAP-143)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-139, STEWRD-CAP-141, STEWRD-CAP-143]
sources: []
companions: []
after: []
status: done
risk: low
---

# The corridor's records live in the platform's database (spec-pyforge-steward STEWRD-CAP-139, STEWRD-CAP-141, STEWRD-CAP-143)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator ruling of 2026-11-21 on `DW-steward-126-3-1`: "Platform host". Steward's corridor duties had no configured Django project; the platform host becomes their home, so the corridor's tables migrate into the platform's PostgreSQL 17.
**HARD boundaries:**
- `src/platform/` imports no `pyforge.*`; it reads a portal package's declared apps by name.
- No PostgreSQL or driver pin moves (the estate holds PostgreSQL 17).
- The SQLite setup stays documented as a laptop fallback; nothing that runs today stops running.

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator ruling of 2026-11-21 on `DW-steward-126-3-1`: "Platform host".

## Requirements

- STEWRD-CAP-139: extract corridor and transports
- STEWRD-CAP-141: as-of glass (standup and shipped)
- STEWRD-CAP-143: quarantine (no auto-link)

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-139, STEWRD-CAP-141, STEWRD-CAP-143 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 127` (ledger key `epic-127`: done).

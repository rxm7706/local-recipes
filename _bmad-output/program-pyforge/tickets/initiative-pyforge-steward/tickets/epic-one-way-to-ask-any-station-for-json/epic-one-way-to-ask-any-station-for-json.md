---
type: epic
title: "One way to ask any station for JSON (spec-pyforge-steward:CAP-185)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-185, STEWRD-REQ-58]
sources: []
companions: []
after: []
status: done
risk: low
---

# One way to ask any station for JSON (spec-pyforge-steward:STEWRD-CAP-185)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station). Doctor, herald and steward take `--json`, mason and warden take `--format json`, and marshal is mixed. This Epic adds the shared helper and aligns steward; doctor, herald, marshal, mason and warden align under their own Epics 65, 57, 124, 44 and 32.
**HARD boundaries:**
- Nothing is renamed or removed: every invocation that parsed before parses the same way.
- A `--format` that takes anything but `text` and `json` is another option and is left alone.
- Scribe and atlas are not aligned; the test names them with the reason.
- No flag, and the compiled station skills are not edited.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station).

## Requirements

- STEWRD-CAP-185: every station verb that prints JSON accepts both spellings
- CORE-CAP-3: the verdict lattice is declared once, and narrowing is expressed, not asserted.
- STEWRD-REQ-58 (FR-59): Every station verb that prints JSON shall accept both `--json` and `--format json` and give the same result. ← STEWRD-CAP-185

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-185 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 144` (ledger key `epic-144`: done).

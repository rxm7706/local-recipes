---
type: epic
title: "The steward suite is an oracle a second root can run (spec-pyforge-steward CAP-181, CAP-182)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-167, STEWRD-CAP-181, STEWRD-CAP-182, STEWRD-REQ-54, STEWRD-REQ-55]
sources: []
companions: []
after: []
status: done
risk: low
---

# The steward suite is an oracle a second root can run (spec-pyforge-steward STEWRD-CAP-181, STEWRD-CAP-182)

## Description

Minted 2026-11-10 with Epic 122 from the same Dream section. A second root can rebuild a steward capability only if it can tell which modules realize it and which tests judge it, and only if steward's source does not hard-code this root: STEWRD-CAP-181 (the oracle map) and STEWRD-CAP-182 (one root-layout module) were minted at mint with FR-55 and FR-56. `steward ci`'s default repository, `bootstrap --url`'s default and the marketplace URL stay this checkout's, one constant each in `root_layout.py` (operator ruling 2026-11-10). `steward session check` finding (2) takes `bmad-drift-check`'s verdict everywhere (operator ruling 2026-11-10, Story 123.3), so no cross-station import remains for STEWRD-CAP-182's test to except. No AD moves; no retrofit kill switch is added (second addendum ruling 5).

## Outcome

Minted 2026-11-10 with Epic 122 from the same Dream section.

## Requirements

- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-181: every capability names its source modules and the tests that prove it, and every test names a capability
- STEWRD-CAP-182: one module names this root's layout and repository, and a test holds the rest of steward's source to it
- CORE-CAP-13: one function answers the root of record and the forge slug.
- STEWRD-REQ-54 (FR-55): `oracle-map.md` shall name, for every steward capability, its source modules and proving tests, and for every test module a capability or a reason. ← STEWRD-CAP-181
- STEWRD-REQ-55 (FR-56): A test shall hold steward's source to one module, `root_layout.py`, that names this root's packages directory and repository identity. ← STEWRD-CAP-182

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-167, STEWRD-CAP-181, STEWRD-CAP-182 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 123` (ledger key `epic-123`: done).

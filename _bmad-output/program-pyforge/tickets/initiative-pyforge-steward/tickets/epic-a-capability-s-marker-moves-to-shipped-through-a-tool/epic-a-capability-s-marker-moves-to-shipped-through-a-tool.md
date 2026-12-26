---
type: epic
title: "A capability's marker moves to shipped through a tool (STEWRD-CAP-215)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-215, STEWRD-REQ-86, STEWRD-REQ-87]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# A capability's marker moves to shipped through a tool (STEWRD-CAP-215)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "A capability's marker moves to shipped through a tool, and a check holds it". Under BMAD v7 a capability's dated marker is a field of the capability id map, and nothing has moved one from `ready` to `shipped` since the move, though `AGENTS.md` and the chain standard say a capability reads `shipped` once it is met. The operator ruled "Tool plus check".

## Outcome

A capability built by Stories that all read `done` reads `shipped` in the id map, written by one tool, and the cutover check fails when a marker stays `ready` after that.

## Requirements

- STEWRD-CAP-215: Steward shall move a capability's id-map marker from `ready` to `shipped` through one tool, a check failing on a marker the Stories contradict.
- STEWRD-REQ-86 (FR-87): `scripts/capability_id_map.py --ship` shall write a capability's `shipped` marker into the id map, refusing one whose covering Stories do not all read `done`. ← STEWRD-CAP-215
- STEWRD-REQ-87 (FR-88): `steward cutover plan --check` shall fail on a `ready` marker whose covering Stories all read `done`. ← STEWRD-CAP-215

## Done when

- Story 179.1 is done.
- `steward cutover plan --check` fails on a `ready` marker whose covering Stories all read `done`; the test that says so fails on the check as it stood.
- The id-map tool writes a capability's `shipped` marker and refuses one with a covering Story that does not read `done`.
- On the tree the check exits 0, every marker it would report having been moved through the tool.

## Boundaries

- Non-goal: deriving a capability's status from its Stories alone; the operator chose the tool and the check.
- A capability that no Story of the live ticket tree covers is not reported and keeps the marker its row holds.
- The `not met` and `superseded` qualifiers of the chain standard keep their forms; the tool keeps a qualifier it finds.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-24, "A capability's marker moves to shipped through a tool, and a check holds it"

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.

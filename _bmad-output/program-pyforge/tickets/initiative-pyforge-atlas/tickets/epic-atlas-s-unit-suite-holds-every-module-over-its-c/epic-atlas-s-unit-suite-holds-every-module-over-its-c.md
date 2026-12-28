---
type: epic
title: "Atlas's unit suite holds every module over its coverage floor"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-5, ATLAS-REQ-17, ATLAS-REQ-68, ATLAS-REQ-76]
sources: [docs/dreams/pyforge-atlas.md]
companions: []
after: []
risk: low
refined: true
---

# Atlas's unit suite holds every module over its coverage floor

## Description

Minted from the station Dream's entry of 2026-12-27, "Atlas's unit suite holds every module over its coverage floor". Pull
request 60's coverage gate judged all of atlas against the 80% unit floor and found seven modules under it that the unit
suite had never measured there. The operator ruled to raise them with new tests.

## Outcome

`pyforge-atlas-coverage-gate` passes on pull request 60 with no threshold lowered and no floor exception added.

## Requirements

- ATLAS-REQ-5 (FR-5): Atlas shall use DuckDB in place of SQLite and all fragmented compute proposals ← ATLAS-CAP-6
- ATLAS-REQ-17 (FR-14): Atlas shall run its intelligence surface in a browser through WASM, against a static host ← ATLAS-CAP-16
- ATLAS-REQ-68 (FR-68): Atlas shall hand a selected candidate to Mason's packaging flow as structured data ← ATLAS-CAP-57
- ATLAS-REQ-76 (FR-76): A named Atlas node shall produce the query-plane estate source ← ATLAS-CAP-68

## Done when

- Story 61.1 is done.
- Each of the seven modules reads 80% or more in atlas's unit report.
- Both halves of atlas's suite pass in `-e pyforge-atlas`.

## Boundaries

- Non-goal: a change of the coverage gate, of a threshold or of any module's behaviour.

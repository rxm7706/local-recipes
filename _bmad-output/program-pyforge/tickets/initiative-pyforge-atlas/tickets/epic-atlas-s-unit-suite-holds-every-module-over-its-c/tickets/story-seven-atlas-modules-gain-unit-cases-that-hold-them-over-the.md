---
id: 1
type: story
title: "Seven atlas modules gain unit cases that hold them over the coverage floor"
parent: epic-atlas-s-unit-suite-holds-every-module-over-its-c
covers: [ATLAS-REQ-5, ATLAS-REQ-17, ATLAS-REQ-68, ATLAS-REQ-76]
after: []
hitl: false
risk: low
flag-exempt: no-new-user-surface   # tests only; no module, flag or command changes
---

# Seven atlas modules gain unit cases that hold them over the coverage floor

## Description

Unit cases, offline and without DuckDB's vss extension, for publish (its package, entry point and emitter), the query-plane vectors writer, the legacy-surface registry's helpers, the query-plane cache node and the trending hand-off entry point, so each reads 80% or more in atlas's unit report.

## Requirements

Verify: pyforge-atlas-coverage-gate on pull request 60 exits 0; the unit report lists each of the seven modules at 80% or more; both halves of atlas's suite pass in -e pyforge-atlas

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-unit-suite-holds-every-module-over-its-c/epic-atlas-s-unit-suite-holds-every-module-over-its-c.md

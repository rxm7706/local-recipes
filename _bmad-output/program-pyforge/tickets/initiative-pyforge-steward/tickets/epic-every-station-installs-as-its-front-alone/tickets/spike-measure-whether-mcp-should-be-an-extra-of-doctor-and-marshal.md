---
id: 4
type: spike
title: "Measure whether mcp should be an extra of doctor and marshal"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-4]
after: [1]
refined: true
hitl: true
risk: low
surface: ["tests/packaging/test_dependency_completeness.py", "src/shared/packages/pyforge-herald/pyproject.toml", "src/shared/packages/pyforge-scribe/pyproject.toml", "src/shared/packages/pyforge-steward/pyproject.toml", "src/shared/packages/pyforge-doctor/pyproject.toml", "src/shared/packages/pyforge-atlas/pyproject.toml", "pixi.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# Measure whether mcp should be an extra of doctor and marshal

## Description

Measure doctor and marshal with mcp in the base and as an extra, then record the operator decision.

## Requirements

Verify: A written measurement names help cost and install size for both stations, and the operator decision is recorded.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md

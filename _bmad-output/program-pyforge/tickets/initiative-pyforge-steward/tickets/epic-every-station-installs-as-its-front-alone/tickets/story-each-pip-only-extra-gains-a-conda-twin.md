---
id: 3
type: story
title: "Each pip-only extra gains a conda twin"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-3]
after: [2]
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # extras already exist for pip; the Story adds conda twins
surface: ["tests/packaging/test_dependency_completeness.py", "src/shared/packages/pyforge-herald/pyproject.toml", "src/shared/packages/pyforge-scribe/pyproject.toml", "src/shared/packages/pyforge-steward/pyproject.toml", "src/shared/packages/pyforge-doctor/pyproject.toml", "src/shared/packages/pyforge-atlas/pyproject.toml", "pixi.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# Each pip-only extra gains a conda twin

## Description

Scribe postgres, graphify and cocoindex, steward dashboard, herald webhook-host, and doctor and atlas gate each gain a conda twin. The parity test reads both directions.

## Requirements

Verify: The parity test fails when a pip extra has no conda twin, and when a conda extra has no pip twin.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md

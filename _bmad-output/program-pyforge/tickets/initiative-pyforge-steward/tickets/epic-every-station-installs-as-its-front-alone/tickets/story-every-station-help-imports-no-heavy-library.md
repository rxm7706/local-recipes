---
id: 1
type: story
title: "Every station help imports no heavy library"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-1]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # the Story adds a check that judges --help imports
surface: ["tests/packaging/test_dependency_completeness.py", "src/shared/packages/pyforge-herald/pyproject.toml", "src/shared/packages/pyforge-scribe/pyproject.toml", "src/shared/packages/pyforge-steward/pyproject.toml", "src/shared/packages/pyforge-doctor/pyproject.toml", "src/shared/packages/pyforge-atlas/pyproject.toml", "pixi.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# Every station help imports no heavy library

## Description

One shared test runs each station CLI with --help and fails when a heavy library loads. No packaging change.

## Requirements

Verify: The shared --help test exits 0 on all eight stations, and a planted heavy import makes it fail.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md

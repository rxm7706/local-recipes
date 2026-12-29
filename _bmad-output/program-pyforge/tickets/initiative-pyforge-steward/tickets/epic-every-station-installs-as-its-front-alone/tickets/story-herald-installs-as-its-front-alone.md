---
id: 2
type: story
title: "Herald installs as its front alone"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-2]
after: [1]
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # herald keeps its verbs; heavy parts move behind extras
surface: ["tests/packaging/test_dependency_completeness.py", "src/shared/packages/pyforge-herald/pyproject.toml", "src/shared/packages/pyforge-scribe/pyproject.toml", "src/shared/packages/pyforge-steward/pyproject.toml", "src/shared/packages/pyforge-doctor/pyproject.toml", "src/shared/packages/pyforge-atlas/pyproject.toml", "pixi.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# Herald installs as its front alone

## Description

A plain herald install answers --help without rendering, slide, publishing or webhook libraries. Those parts are extras, the same in pyproject.toml and the member pixi.toml.

## Requirements

Verify: A plain pyforge-herald install answers --help with no heavy herald library loaded, and each named extra installs its part.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md

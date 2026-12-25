---
id: 1
type: story
title: "the atlas member's floors and the lock hold the newest Kedro and Vizro"
parent: epic-atlas-environments-lock-newest-kedro-and-vizro
covers: [STEWRD-REQ-88]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # dependency floors and the lock
---

# the atlas member's floors and the lock hold the newest Kedro and Vizro

## Description

The atlas member's two manifests floor `kedro` at 1.9.0, `vizro` at 1.0.1, `kedro-datasets` at 9.6.0, `kedro-dagster` at 0.8.1, `duckdb` at 2.0.1 and `dagster` at 1.13.28, and the atlas feature floors `kedro-telemetry` at 0.9.0. `pixi.lock` is written with the pinned pixi and `environment.yaml` regenerated, and a test reads the lock and holds the four environments that carry atlas to the three floors.

## Requirements

Verify: a test that reads `pixi.lock` and the atlas member's manifests fails on the lock as it stood and passes after the move: each of `pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack` holds `kedro` 1.9.0, `vizro` 1.0.1 and `kedro-telemetry` 0.9.0 or later on each platform it locks, and the member's `pixi.toml` and `pyproject.toml` name one floor for each library both declare; the lock's diff, read by environment, holds `kedro`, `vizro`, `kedro-telemetry` and `flask-caching` and no other mover; `pixi lock --check` exits 0 under the pinned pixi and `pixi install --locked -e pyforge-atlas` passes in a clean clone; `environment.yaml` is as its export writes it; `pin-policy-check` and `pixi-version-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-atlas-environments-lock-newest-kedro-and-vizro/epic-atlas-environments-lock-newest-kedro-and-vizro.md

---
id: 7
type: bug
title: "the lists of the stations in pixi.toml are held to the roster"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: low
---

# the lists of the stations in pixi.toml are held to the roster

## Description

Five lists in `pixi.toml` name every station: the features of the environments `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack`, and the legs of the tasks `pyforge-station-tests` and `pyforge-station-coverage-gates`. The scans of Stories 89.1 and 89.5 do not read that file, and no test compares `pyforge-station-tests` or the two foundry environments with the roster, so a station missing from that task would run no suite in a local run of it. Steward's `test_preflight_selection.py` already fails on a missing coverage-gate leg. Found by the closure check of guild Epic 1.

## Requirements

Verify: a test compares each of the five lists with `docs/governance/guild-roster.json` both ways; it is red on a `pixi.toml` with one station's leg taken out of either task, and on a roster with a station more or a station less

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md

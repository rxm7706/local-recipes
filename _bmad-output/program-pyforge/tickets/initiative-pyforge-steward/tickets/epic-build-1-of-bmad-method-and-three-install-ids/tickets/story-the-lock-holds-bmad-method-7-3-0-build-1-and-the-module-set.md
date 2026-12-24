---
id: 1
type: story
title: "the lock holds bmad-method 7.3.0 build 1, and the module set names the locked records"
parent: epic-build-1-of-bmad-method-and-three-install-ids
covers: [STEWRD-REQ-80]
after: []
refined: false
hitl: false
risk: low
---

# the lock holds bmad-method 7.3.0 build 1, and the module set names the locked records

## Description

`pixi.lock` moves every `bmad-method` record from build 0 to build 1 of 7.3.0, by a spec that leaves out build 0 while the lock is solved and is taken back afterwards. The module set's Skills CLI table names the records the lock then holds, and a test reads both files and holds them together.

## Requirements

Verify: a test that reads `pixi.lock` and the module set fails on the lock at build 0 and passes after the move: no `bmad-method` record is below 7.3.0 build 1, and the table's record names are the lock's; `pixi lock --check` exits 0 with the pinned pixi; `pixi.toml` keeps `>=7.3.0,<8` at both sites; `environment.yaml` is as its export writes it; `skill-lock-check`, `pin-policy-check` and `bmad-estate-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/epic-build-1-of-bmad-method-and-three-install-ids.md

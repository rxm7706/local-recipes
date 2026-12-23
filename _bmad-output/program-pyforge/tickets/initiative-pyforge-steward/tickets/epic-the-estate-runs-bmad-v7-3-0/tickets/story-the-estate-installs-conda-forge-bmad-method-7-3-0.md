---
id: 4
type: story
title: "the estate installs conda-forge bmad-method 7.3.0"
parent: epic-the-estate-runs-bmad-v7-3-0
covers: [STEWRD-CAP-196]
after: [2]
refined: true
hitl: false
risk: medium
---

# the estate installs conda-forge bmad-method 7.3.0

## Description

conda-forge published `bmad-method` 7.3.0 on 2026-12-23. The operator asked the estate to install it. This story raises the pin, re-locks, and records the Skills CLI the new package carries. Builds after Story 170.2.

## Requirements

- **STEWRD-CAP-196 — pin:** Both `bmad-method` declarations in `pixi.toml` shall read `>=7.3.0,<8`.
- **STEWRD-CAP-196 — lock:** Every environment that composes `python` shall lock `bmad-method` 7.3.0 on each platform it locks.
- **STEWRD-CAP-196 — export:** `environment.yaml` shall carry the same `bmad-method` clause as the declarations.
- **STEWRD-CAP-196 — catalogs:** The library catalog and the BMAD estate catalog shall name the new floor.
- **STEWRD-CAP-196 — skills cli:** The module set shall name the Skills CLI version and the conda records the locked 7.3.0 package carries.

## Invariants & Boundaries

- Must not change: the TEA, bmad-loop and Skill Forge rows, the `<8` ceiling, or a tracked override's meaning.
- Must not open a feedstock or conda-forge pull request.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| pin | `pixi.toml` | both sites `>=7.3.0,<8` | read |
| lock | `pixi.lock` | `bmad-method` 7.3.0 in every python environment | read |
| installed | `pixi list -e pyforge-guild bmad-method` | 7.3.0 | run |
| export | `environment.yaml` | `bmad-method >=7.3.0,<8` | read |
| checks | `pin-policy-check`, `skill-lock-check`, `bmad-estate-check`, `llms-full-check` | exit 0 | run, read the exit code |

Verify: `pixi.lock` holds `bmad-method` 7.3.0 in every python environment; `pixi list -e pyforge-guild bmad-method` shows 7.3.0; `pin-policy-check`, `skill-lock-check`, `bmad-estate-check` and `llms-full-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/epic-the-estate-runs-bmad-v7-3-0.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-23
- conda-forge — https://anaconda.org/channels/conda-forge/packages/bmad-method/overview

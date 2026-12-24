---
id: 1
type: story
title: "Skill Forge 14 is locked, and its skills are laid again"
parent: epic-the-estate-s-bmad-packages-come-from-conda-forge
covers: [STEWRD-REQ-83, STEWRD-CAP-193]
after: []
refined: false
hitl: false
risk: medium
---

# Skill Forge 14 is locked, and its skills are laid again

## Description

The spec of `bmad-module-skill-forge` moves from `>=12.0.0,<13` to `>=14.0.2,<15` at both sites, the pin policy's cap moves to below 15 on the operator's ruling of 2026-12-24, and the lock moves one record, 12.0.0 to 14.0.2. Steward's own step lays the sixteen `skf-*` folders, `shared` and `knowledge` from the locked package; the module tree `_bmad/skf/` and its manifest follow by Skill Forge's own update; each exported station skill still validates.

## Requirements

Verify: a test that reads `pixi.lock` and the pin policy fails on the lock at 12.0.0 and passes after the move; `python -m pyforge.steward.skill_forge verify` exits 0 on the laid tree; `skill-lock-check` exits 0; `pixi lock --check` exits 0 with the pinned pixi; each of the eight `pyforge-*` station skills passes the check it passed before the move

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/epic-the-estate-s-bmad-packages-come-from-conda-forge.md

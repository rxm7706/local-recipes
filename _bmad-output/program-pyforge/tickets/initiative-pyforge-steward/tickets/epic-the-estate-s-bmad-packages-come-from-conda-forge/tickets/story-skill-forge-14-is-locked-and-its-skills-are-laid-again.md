---
id: 1
type: story
title: "Skill Forge 14 is a row of the module set, and its skills are laid from it"
parent: epic-the-estate-s-bmad-packages-come-from-conda-forge
covers: [STEWRD-REQ-83, STEWRD-CAP-193, STEWRD-REQ-66, STEWRD-CAP-15]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # an installed dependency moves to its next major version; `provision --module` reads a new row and has no new option
---

# Skill Forge 14 is a row of the module set, and its skills are laid from it

## Description

Skill Forge joins `docs/governance/bmad-module-set.toml` as a row at a v14 release tag, its source the module's own repository, and `skills-lock.json` holds each of its skills at that ref. Its skills are laid through the Skills CLI as every other module's are, and v7's own setup and migration bring its settings and what was under `_bmad/skf/` to the v14 form. Steward's step that laid the skills from the conda package is retired, the pin policy's row follows the operator's ruling of 2026-12-24, and the Story says, with the callers it found, whether any environment still needs the conda package's command line. Each of the eight compiled station skills still validates, by the validators v14 ships.

## Requirements

Verify: a test that reads the module set and `skills-lock.json` fails while no Skill Forge row exists and passes after, each locked Skill Forge skill at the row's ref; `skill-lock-check` exits 0; `steward provision --list-modules` names the row; no `skf-*` folder under `.agents/skills/` differs from what the lock pins; each of the eight `pyforge-*` station skills passes v14's validator; `pixi lock --check` exits 0 with the pinned pixi; no test passes by skipping because the conda package has no skill folder

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/epic-the-estate-s-bmad-packages-come-from-conda-forge.md

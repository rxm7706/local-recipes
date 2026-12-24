---
type: epic
title: "The estate's bmad packages come from conda-forge (STEWRD-CAP-214)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-214, STEWRD-REQ-82, STEWRD-REQ-83, STEWRD-REQ-84, STEWRD-REQ-85, STEWRD-CAP-193, STEWRD-CAP-30, STEWRD-CAP-191]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
---

# The estate's bmad packages come from conda-forge (STEWRD-CAP-214)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "The estate's bmad packages come from conda-forge, and the operator rules the rest of the v7.3.0 move". The lock takes ten bmad packages from the channel SelfExplainML, Skill Forge sits two majors behind conda-forge under a cap that waited for the operator's ruling, the adoption register and the install texts name versions and commands the tree no longer has, and no path filter names the `.devin/skills` links. The operator ruled on 2026-12-24 that the four groups of SelfExplainML-only bmad packages leave the lock, that Skill Forge moves to 14, and that nothing is uploaded or mirrored.

## Outcome

`pixi.lock` holds no bmad package from a channel other than conda-forge, and Skill Forge at 14.0.2 with its skills laid from that record. The adoption register, the install playbook and the install matrix name what the tree holds and commands that run on it. A change to a `.devin/skills` link starts the CI lanes its `.claude/skills` twin starts.

## Requirements

- STEWRD-CAP-214: Steward shall lock every bmad package from conda-forge, no environment naming one that conda-forge lacks.
- STEWRD-REQ-82 (FR-83): `pixi.lock` shall hold no `bmad-*` or `mybmad-*` record from a channel other than conda-forge. ← STEWRD-CAP-214
- STEWRD-REQ-83 (FR-84): `pixi.lock` shall hold `bmad-module-skill-forge` at 14.0.2 or later below 15, the `skf-*` skill folders equal to that record's. ← STEWRD-CAP-193
- STEWRD-REQ-84 (FR-85): Each adoption-register row shall name the version the tree holds and a provisioning command that runs on the tree. ← STEWRD-CAP-30
- STEWRD-REQ-85 (FR-86): A change to a `.devin/skills` link shall start every CI lane that its `.claude/skills` twin's change starts. ← STEWRD-CAP-191
- STEWRD-CAP-193: Skill Forge shall keep working on a v7 tree, its module tree `_bmad/skf/` staying outside the lock, and each station skill still validating.
- STEWRD-CAP-30: `adoption-register.md` shall record, for every suite member, a verdict, wielding station, provisioning path, hazards and status, wiring changing only through its row.
- STEWRD-CAP-191: Every BMAD skill in the skill folders shall come from one tracked module set naming each source, its ref, its skills and its harnesses.

## Done when

- Stories 173.1 to 173.4 are done.
- `pixi.lock` holds no `bmad-*` or `mybmad-*` record from a channel other than conda-forge; the test that says so fails on the lock as it stood.
- `pixi.lock` holds `bmad-module-skill-forge` at 14.0.2 or later below 15, and `python -m pyforge.steward.skill_forge verify` exits 0.
- No adoption-register row names a version the tree does not hold or a provisioning command that fails on the tree.
- Each filter that names `.claude/skills` names `.devin/skills`.

## Boundaries

- Non-goal: the seven packages from SelfExplainML that are not bmad packages; any submission to conda-forge; a copy of a conda-forge build on SelfExplainML.
- Skill Forge 14.1 and later need `nodejs >=24.24.0`, which the estate cannot lock while `zstd` 1.6 is shut out; the cap below 15 lets the lock follow when it can.
- TEA's nine skills and its record stay as the module set pins them; only the conda package of TEA's command-line tools leaves.
- The roster `recipes/bmad-suite/suite-members.yaml` and every recipe under `recipes/` stay; `recipes/` changes ride this effort without a Story of their own.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-24, "The estate's bmad packages come from conda-forge, and the operator rules the rest of the v7.3.0 move"

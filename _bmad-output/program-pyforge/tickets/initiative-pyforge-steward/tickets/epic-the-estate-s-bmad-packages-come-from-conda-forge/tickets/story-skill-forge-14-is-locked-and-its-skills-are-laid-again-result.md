---
title: "Skill Forge 14 is locked, and its skills are laid again"
ticket: 1
status: in-progress
---

## Outcome

The build stopped on 2026-12-24 without moving Skill Forge. The conda package `bmad-module-skill-forge` 14.0.2 holds no skill folders, so steward's lay step has nothing to lay from it, and Skill Forge 14's own `update` changes nothing: it prints steps. `pixi.toml`, `pixi.lock`, the pin policy, `.agents/skills/` and `_bmad/skf/` are as they were, at 12.0.0. This file is the only change in the repository.

## What was found

- **The package lost its source.** The 12.0.0 package holds `src/` with the sixteen `skf-*` folders, `shared` and `knowledge`. The 14.0.2 package holds the command line under `tools/`, one docs file and no `src/`. Upstream's `tools/cli/lib/v13-defaults.js` in that package says so: "the npm package ships the CLI alone, without the record".
- **Skill Forge 13 and later is a BMAD v7 module.** The Skills CLI installs its skills from the GitHub repository at a tag, `bmad setup skf` writes its scripts under `_bmad/skf/scripts/`, and `migrate` moves the version 12 files into a backup folder. `migrate` refuses until that setup has run.
- **The layout changed.** At the tag `v14.0.2` the skills are under `skills/`. `skf-setup` is gone and `skf-init-forge` is new; the record folder `bmod-skf` is new; there is no `shared` and no `knowledge` folder, and the validators, schemas and knowledge pages are now under `skills/bmod-skf/scripts/`.
- **The lock itself moves cleanly.** With both specs at `>=14.0.2,<15` and the policy's cap below 15, the pinned pixi moved the one record 12.0.0 to 14.0.2 in six environments. It also changed the `source=` label of two package URLs, of `lxml` and `markupsafe`.
- **The existing equality tests do not catch this.** With 14.0.2 installed, the two tests of `test_skill_forge_beside_v7.py` that compare the tree with the package skip, because they skip whenever the package's `src/` is absent. The file reads 34 passed and 2 skipped, exit 0.

## What this rests on

- Operator ruling 2026-12-07 (y), "Outside, from conda package (Recommended)", keeps Skill Forge outside the Skills CLI lock and lays it from the conda package. That cannot be done at 13 or later.
- STEWRD-REQ-83 asks for the `skf-*` folders to equal the locked record's, and STEWRD-REQ-66 for the module tree and sixteen skills to equal the pinned conda package. No 14.0.2 record holds such folders.
- STEWRD-CAP-193 asks that Skill Forge keep working on a v7 tree with its module tree `_bmad/skf/` outside the lock, each station skill still validating. That holds today at 12.0.0.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test of `pixi.lock` and the pin policy fails at 12.0.0 | Not committed; kept with the lock move as a patch outside the repository | `python -m pytest test_skill_forge_pin.py -q` on the lock at 12.0.0 | Exit 1, 3 failed and 1 passed: "the locked bmad-module-skill-forge 12.0.0 is below 14.0.2 (STEWRD-REQ-83)" |
| The same test after the lock move | As above | The same command on the lock at 14.0.2 | Exit 1, 1 failed and 3 passed: the module tree and its manifest still read 12.0.0 |
| `skill_forge verify` exits 0 on the laid tree | `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py:118` | `python -m pyforge.steward.skill_forge verify`, then `lay`, with 14.0.2 installed | Not met: each exits 2, "cannot judge: no packaged source at .pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src" |
| Skill Forge's own update moves `_bmad/skf/` | None | `bmad-module-skill-forge update` of 14.0.2, in a scratch copy of the tree | Not met: exit 0, "This command changed nothing."; every file's sha256 is the same before and after |
| `migrate` | None | `bmad-module-skill-forge migrate --dry-run` of 14.0.2, in the same copy | Exit 1: Skill Forge 13 or later is not set up, run `bmad setup skf` first |
| `pixi lock --check` exits 0 with the pinned pixi | None | `.pixi/envs/pyforge-guild/bin/pixi lock --check` | Exit 0 with the lock at 14.0.2, and exit 0 on the tree as it is, at 12.0.0 |
| Each of the eight station skills passes its check | None | Skill Forge 12.0.0's three validators over the eight, from `_bmad/skf/shared/scripts` and from `.agents/skills/shared/scripts` | Exit 0 for both, before the move only; there is no moved tree to run them on |

Not run: `skill-lock-check` against a moved tree, and the station suites, since no station code changed.

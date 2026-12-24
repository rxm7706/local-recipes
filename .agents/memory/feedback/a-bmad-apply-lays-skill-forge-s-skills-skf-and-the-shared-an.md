---
name: "a-bmad-apply-lays-skill-forge-s-skills-skf-and-the-shared-an"
description: "Skill Forge is a module-set row: move its ref with steward's apply, and hand-edit neither its skills nor its scripts"
metadata:
  type: feedback
---

Skill Forge is the row `skf` of `docs/governance/bmad-module-set.toml` (operator ruling 2026-12-24, steward Story 173.1): the Skills CLI lays `bmod-skf` and the `skf-*` skills under `.agents/skills/` at the row's ref, and v7's setup copies the module's scripts from `bmod-skf` to `_bmad/skf/scripts/`. No conda package supplies them.

**Why:** from version 13 on Skill Forge's conda package holds its command line and no skill, so the step that laid the folders from the package `pixi.lock` pinned had nothing to lay. Before that, on 2026-12-06, an apply of core 6.12.4 had written Skill Forge 12.0.0 skills over a module pinned at 3.0.0.

**How to apply:** move it with `pyforge steward upgrade bmad-core --target <tag> --source skf`, report-only first and then with `--apply`; never edit a file under `.agents/skills/bmod-skf/`, `.agents/skills/skf-*` or `_bmad/skf/scripts/`, since the lock check reds the first two and setup rewrites the third; its settings are `[modules.skf]` in `_bmad/custom/config.toml`.

**Source:** archive/.claude/memory/feedback/the-bmad-6-12-core-installer-clones-a-custom-module-s-reposi.md

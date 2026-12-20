---
name: "a-bmad-apply-lays-skill-forge-s-skills-skf-and-the-shared-an"
description: "An apply lays Skill Forge's skills and shared/knowledge folders under .agents/skills from the pixi.lock package pins"
metadata:
  type: feedback
---

A BMAD apply lays Skill Forge's skills (`skf-*`) and the `shared` and `knowledge` folders beside them under `.agents/skills/` from the Skill Forge package that `pixi.lock` pins (`SKILL_FORGE_MODULE` in `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py`); a folder that differs from the packaged source, or is missing, is replaced whole.

**Why:** on 2026-12-06 an apply of core 6.12.4 wrote Skill Forge 12.0.0 skills over a module pinned at 3.0.0, and `shared/` beside the skills held 2.x helpers that 12.0.0 skill scripts load. That was the 6.12 core installer cloning the module's repository at a ref of its own; the installer drive is gone since steward Story 165.1, and the lay step remains.

**How to apply:** move the `bmad-module-skill-forge` pin in `pixi.toml` and `pixi.lock` to one release before an apply; never edit a file in those folders, the next apply replaces it; a new folder a module's scripts load from beside the skills goes in `beside_skills` of `SKILL_FORGE_MODULE`.

**Source:** archive/.claude/memory/feedback/the-bmad-6-12-core-installer-clones-a-custom-module-s-reposi.md

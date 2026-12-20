---
name: "the-bmad-6-12-core-installer-clones-a-custom-module-s-reposi"
description: "A core apply fetches a custom module's skills from upstream's default branch; the apply lays them from the lock"
metadata:
  type: feedback
---

The BMAD 6.12 core installer clones a custom module's repository at the ref its own cache record names and does not apply `--pin CODE=TAG` to it, so a core apply can write a custom module's skills at a release other than the pinned one. Since steward Story 100.12 the upgrade duty's apply then replaces each `.claude/skills/<module>-*` folder, and each folder the release catalog names in `beside_skills` (for Skill Forge: `shared`, `knowledge`), from the packaged source the lock pins. That step has run in unit tests only: a same-version apply is refused as a no-op, so the next apply is its first run beside the real installer; read the apply's notes for what it laid. **Why:** on 2026-12-06 an apply of core 6.12.4 wrote Skill Forge 12.0.0 skills over a module pinned at 3.0.0, and `shared/` beside the skills held 2.x helpers that 12.0.0 skill scripts load. **How to apply:** move the pin, the lock and the release catalog to one release before an apply; never edit a file in those folders, the next apply replaces it; a new folder a module's scripts load from beside the skills goes in the catalog's `beside_skills`.

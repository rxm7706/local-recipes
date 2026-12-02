---
name: "renumber-a-cfe-retro-that-lands-second-on-one-version"
description: "When two conda-forge-expert retros take one version, the one landing second renumbers in its own retro(cfe) commit"
metadata:
  type: feedback
---

Conda-forge-expert retros prepared in parallel take the same PATCH version, even across stations, because each bumps from the version main held when it started. Whoever lands second renumbers, after merging main.

**Why:** on 2026-10-10 steward 67.9 and doctor 37.1 both took v8.99.11. History holds the fixes as separate commits, among them "retro(cfe): renumber doctor 37.1's retro to v8.99.12" and the same for mason 25.9 at v8.99.13.

**How to apply:** merge main; resolve `.claude/skills/conda-forge-expert/CHANGELOG.md` with your entry renumbered and on top; commit the merge with main's version files. Then make a separate `retro(cfe): renumber ...` commit that bumps the version in `.claude/skills/conda-forge-expert/MANIFEST.yaml`, `.claude/skills/conda-forge-expert/SKILL.md` (the `version:` frontmatter and the history line) and `.claude/skills/conda-forge-expert/config/skill-config.yaml`, all to one value.

---
name: "upgrade-bmad-core-and-the-skf-custom-module-only-through-pix"
description: "Move BMAD only through pyforge steward upgrade bmad-core --target <ref>, never a raw bmad-method or skf update"
metadata:
  type: feedback
---

Move BMAD and the skf custom module only through `pixi run -e pyforge-guild pyforge steward upgrade bmad-core --target <ref>` (a release tag or a full commit, never a branch), report-only first and then with `--apply` on a committed tree off `main`; never a raw `bmad-method`, Skills CLI or `bmad-module-skill-forge update`. The apply installs through the Skills CLI the locked `bmad-method` package carries, writes the moved rows into `docs/governance/bmad-module-set.toml`, lays Skill Forge's folders under `.agents/skills/` from the package `pixi.lock` pins and stops at the lock check, on a new review branch.

**Why:** under 6.x the raw skf 3.0.0 update dropped Mason Story 27.1's local edits to installer-owned files, which steward's apply then three-way re-applied from a curated catalog (`--package-root`, `bmad_core_releases/<v>.yaml`; Story 100.7 added 6.12.2). Both are gone since steward Story 165.1: v7 keeps no manifest, ships no shims and re-applies no local edit.

**How to apply:** run the pre-flight (`--target REF`, no `--apply`) first, then `--apply`, `--restore` or `--update` as `.agents/skills/pyforge-steward/SKILL.md` gives them; read the apply's notes and its lock check before committing.

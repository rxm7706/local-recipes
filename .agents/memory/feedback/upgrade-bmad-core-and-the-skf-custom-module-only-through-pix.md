---
name: "upgrade-bmad-core-and-the-skf-custom-module-only-through-pix"
description: "Move BMAD only through pyforge steward upgrade bmad-core --target <ref>, never a raw bmad-method or skf update"
metadata:
  type: feedback
---

Move BMAD and the Skill Forge module (`--source skf`) only through `pixi run -e pyforge-guild pyforge steward upgrade bmad-core --target <ref>` (a release tag or a full commit, never a branch), report-only first and then with `--apply` on a committed tree off `main`; never a raw `bmad-method`, Skills CLI or `bmad-module-skill-forge update`. The apply installs through the Skills CLI the locked `bmad-method` package carries, writes the moved rows into `docs/governance/bmad-module-set.toml` and stops at the lock check, on a new review branch.

**Why:** a raw update leaves the module set and the skills lock behind, and no local edit of an installer-owned file survives an install: a raw Skill Forge update once dropped the edits of Mason Story 27.1. The estate's own rules live in `_bmad/custom/`.

**How to apply:** run the pre-flight (`--target REF`, no `--apply`) first, then `--apply`, `--restore` or `--update` as `.agents/skills/pyforge-steward/SKILL.md` gives them; read the apply's notes and its lock check before committing.

Enforcement: prose — this record

---
name: "verify-bmad-ownership-against-current-docs"
description: "Before moving a BMAD artifact that looks misfiled, check the current Dream, Spec and script docs; frontmatter goes stale"
metadata:
  type: feedback
---

A `project_name:` or `project_slug:` frontmatter field that does not match a planning artifact's directory is not evidence the file is misfiled. Projects are dissolved, split and re-owned on purpose, and frontmatter is rarely updated afterwards (marshal's `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/PRD.md` still reads `project_name: local-recipes`).

**Why:** on 2026-08-02 two near-misses in one session, both caught before commit: the marshal PRD set looked like contamination to move back to a `local-recipes` project that was dissolved on purpose, and a PRD looked misfiled against another station's epics while a Dream of the same day said the opposite. One move had already been made and had to be reverted.

**How to apply:** before moving or merging a BMAD artifact on a frontmatter or path mismatch, grep the station Dream (§ *What it owns*, the Realization log), the owning Spec's `owner-dream:` / `covers-dreams:` lines and any script header that names the path. Prefer the most recent and most specific source: a dated Dream entry beats an older doc's prose, which beats a frontmatter field. If two current sources disagree, ask rather than pick one.

Enforcement: prose — this record

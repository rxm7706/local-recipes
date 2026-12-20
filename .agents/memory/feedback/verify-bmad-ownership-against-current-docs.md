---
name: "verify-bmad-ownership-against-current-docs"
description: "Before moving a BMAD artifact that looks misfiled, check the current Dream, Spec and script docs; frontmatter goes stale"
metadata:
  type: feedback
---

A `project_name:` or `project_slug:` frontmatter field that does not match a planning artifact's directory is not evidence the file is misfiled. Projects are dissolved, split and re-owned on purpose, and frontmatter is rarely updated afterwards (marshal's `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/PRD.md` still reads `project_name: local-recipes`).

**Why:** on 2026-08-02 two near-misses in one session, both caught before commit: the marshal PRD set looked like contamination to move back to the `local-recipes` project, but comments in `scripts/bmad_drift_check.py` record that project as deliberately dissolved (2026-07-28) and the doc set as marshal's own; and the genesis-installer PRD looked misfiled against another project's `epics.md`, but a same-day Dream (now `archive/docs/dreams/genesis-installer.md`) said the opposite. One move had already been made and had to be reverted.

**How to apply:** before moving or merging a BMAD artifact on a frontmatter or path mismatch, grep the station Dream (§ *What it owns*, the Realization log), the owning Spec's `owner-dream:` / `covers-dreams:` lines and any script header that names the path. Prefer the most recent and most specific source: a dated Dream entry beats an older doc's prose, which beats a frontmatter field. If two current sources disagree, ask rather than pick one.

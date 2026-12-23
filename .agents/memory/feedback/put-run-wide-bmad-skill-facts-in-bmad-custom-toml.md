---
name: "put-run-wide-bmad-skill-facts-in-bmad-custom-toml"
description: "Put run-wide text for an installed bmad-* skill in _bmad/custom/<skill>.toml persistent_facts, never in its SKILL.md"
metadata:
  type: feedback
---

Run-wide text an installed `bmad-*` skill must carry (a fact every run should know, an extra activation step) goes in _bmad/custom/<skill>.toml (`[workflow] persistent_facts`, or `activation_steps_prepend` / `_append`), never into the installed .agents/skills/bmad-<skill>/SKILL.md. The installer owns that file and an update overwrites it; the skill's own `customize.toml` opens with "DO NOT EDIT -- overwritten on every update" and names the `_bmad/custom/` override as the place to change it.

**Why:** on 2026-09-20 a marshal Story 46.7 session wrote a paragraph into the installer-owned SKILL.md of `bmad-build-auto`, the build skill of that day, which the next update would erase. The sanctioned layer already carries this repo's facts (`_bmad/custom/bmad-agent-dev.toml` sets the build facts; the estate carries neither deprecated Build skill nor its override file since steward Story 170.5).

**How to apply:** before editing anything under `.agents/skills/bmad-*/`, look for its `customize.toml`; add the text to the override and check the merge with `python _bmad/scripts/resolve_customization.py --skill <abs-skill-dir> --project-root . --key workflow.persistent_facts`. A change to a step file's own prose has no override layer: a different step is a new skill (`.claude/docs/bmad-v7-knowledge-base.md` § 15.3).

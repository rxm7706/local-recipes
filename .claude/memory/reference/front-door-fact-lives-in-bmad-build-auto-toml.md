---
name: "front-door-fact-lives-in-bmad-build-auto-toml"
description: "The bmad-build-auto front-door fact lives in _bmad/custom/bmad-build-auto.toml persistent_facts, not in a SKILL.md"
metadata:
  type: reference
---

Inside the bmad-build-auto skill, the fact that `marshal factory dispatch` / `spin` is the default execution path lives in `_bmad/custom/bmad-build-auto.toml`, under `[workflow] persistent_facts`, not in any `SKILL.md`. AGENTS.md § Dream-first workflow item 3 states the same front door for every harness. A story whose Approach cites "the docs that name the execution front door" means those two, not a station's SKF `SKILL.md`.

**Why:** marshal Story 46.7 first wrote the fact into the installer-owned `.claude/skills/bmad-build-auto/SKILL.md`. On 2026-09-20 it moved to the team-override TOML, because `bmad-method install --action update` overwrites installer-owned skill files; the TOML's header records the move. A later dispatch for Story 46.3 put a front-door pointer into the marshal and scribe SKF `[MANUAL]` sections instead, and review caught it.

**How to apply:** grep `_bmad/custom/bmad-build-auto.toml` before editing any front-door wording. No test checks that fact's wording: `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` reads the file only for its flag-governance snippet, so a wording regression there goes unnoticed.

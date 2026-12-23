---
name: "front-door-fact-lives-in-bmad-build-auto-toml"
description: "The live front-door fact lives in _bmad/custom/bmad-agent-dev.toml persistent_facts, not in a SKILL.md"
metadata:
  type: reference
---

The fact that `marshal factory dispatch` is the default execution path, with `marshal factory spin` parked, lives in `_bmad/custom/bmad-agent-dev.toml`, not in any `SKILL.md`. The estate carries neither `bmad-build` nor `bmad-build-auto` since steward Story 170.5, so no other override file holds the fact. AGENTS.md § Dream-first workflow item 3 states the same front door for every harness. A story whose Approach cites "the docs that name the execution front door" means those two, not a station's SKF `SKILL.md`.

**Why:** marshal Story 46.7 first wrote the fact into the installer-owned SKILL.md of `bmad-build-auto`, the build skill of that day. On 2026-09-20 it moved to the team-override TOML, because `bmad-method install --action update` overwrites installer-owned skill files. Steward Story 170.3 restated the team's build settings in `_bmad/custom/bmad-agent-dev.toml` because v7.3.0 builds through that skill.

**How to apply:** grep `_bmad/custom/bmad-agent-dev.toml` before editing any front-door wording. No test checks that fact's wording: `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` reads the override files for their flag-governance snippet, so a wording regression there goes unnoticed.

---
name: "front-door-fact-lives-in-bmad-agent-dev-toml"
description: "The live front-door fact lives in _bmad/custom/bmad-agent-dev.toml persistent_facts, not in a SKILL.md"
metadata:
  type: reference
---

The fact that `marshal factory dispatch` is the default execution path, with `marshal factory loop` parked, lives in `_bmad/custom/bmad-agent-dev.toml`, not in any `SKILL.md`: an installer overwrites the skill's own files. AGENTS.md § Dream-first workflow item 3 states the same front door for every harness. A story whose Approach cites "the docs that name the execution front door" means those two, not a station's SKF `SKILL.md`.

**How to apply:** grep `_bmad/custom/bmad-agent-dev.toml` before editing any front-door wording. `tests/scripts/test_bmad_agent_dev_override.py` holds the fact's opening words in a rendered session; no test reads the rest of its wording.

---
name: "a-pyproject-edit-needs-a-station-retro"
description: "Budget a station retro whenever a package pyproject.toml moves; chain-currency dates the code stage by it"
metadata:
  type: feedback
---

chain-currency dates a station's code stage by the last commit to its package `pyproject.toml`, so any edit there (an entry point, a mypy override, a dependency) makes code newer than the station's last retro and the sweep reds `code->retro` until a real retro (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/retros/retro-<station>-<date>.md`) covers everything since the previous one.

**Why:** 2026-10-07 (a hand-landed story whose pyproject moved) and PR #2399 on 2026-11-26, where three stations (steward, marshal, mason) each needed a retro.

**How to apply:** Before pushing, list the stations whose pyproject.toml the branch moves and write one retro per station in the same change.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-registration-names-across-four-packages-2.md item (1), archive/.claude/memory/feedback/dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md item (4)

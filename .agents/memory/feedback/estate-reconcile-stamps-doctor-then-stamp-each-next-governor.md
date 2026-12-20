---
name: "estate-reconcile-stamps-doctor-then-stamp-each-next-governor"
description: "After a pixi.toml edit run steward estate reconcile, then name and stamp each Spec spec-surface still reports drifting"
metadata:
  type: feedback
---

Any `pixi.toml` edit, a task description included, is shared surface. `pixi run -e pyforge-steward pyforge steward estate reconcile` regenerates environment.yaml, `docs/how-to/pixi-tasks.md` and `docs/reference/environments.md` (each page only when its body moves; since doctor Story 30.6, 2026-12-17, no generator writes `docs/map.yaml`) and the unifying-strategy Dream's environment matrix, appends one memlog line to `spec-pyforge-doctor` and scoped-stamps it. It exits 3 while any other Spec still drifts, and its doctor stamp can baseline a file its memlog line never named (`scripts/detectors.py` on 2026-11-26).

**Why:** Four landings in two days (PRs #2405, #2417, #2431, #2434) each needed several full-preflight runs to find the next governor: pixi.toml alone is governed by steward, core, unifying-strategy and marshal, and `docs/map.yaml`'s stamp then needed its own doctor memlog line (until doctor Story 30.6 removed the map's stamps).

**How to apply:** 1. Run estate reconcile. 2. Run `pixi run -e pyforge-guild spec-surface-check`; for each Spec it names, append a 'Surface reconcile <date>: <full path> …' memlog line naming every path the stamp moved, including files the reconcile regenerated. 3. `git add`, then stamp that Spec scoped. 4. Repeat until spec-surface-check exits 0; a loop over its first drift line stamps them one at a time.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (5), archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (7), archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (6), archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (11)

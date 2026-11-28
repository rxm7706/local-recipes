---
name: "coverage-gates-run-per-station-in-that-station-s-own-pixi-en"
description: "Run coverage gates per station in that station's own pixi environment; one env measures nothing for another"
metadata:
  type: feedback
---

Coverage gates run per station in that station's OWN pixi environment: scripts/coverage_gates_ci.py evaluates only the modules a branch touches, and the pyforge-station-coverage-gates task walks every station with COVERAGE_GATES_STATIONS=<station> in -e pyforge-<station>. A single invocation from one env (e.g. -e pyforge-steward for a marshal change) measures nothing for the other station and reports a false green. Run PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight (a bare run follows pyforge.steward.preflight_ci_arbitrates, on in dev, and runs only the touched lanes; corrected 2026-11-28), or COVERAGE_GATES_STATIONS=<station> pixi run --frozen -e pyforge-<station> python scripts/coverage_gates_ci.py --base origin/main --head HEAD --suites unit for one station.

Seen again: archive/.claude/memory/feedback/traps-met-closing-eleven-defect-stories-across-eight-station.md item (3) (2026-11-25, no PR): touching one line puts the whole module under the 80 percent touched-module floor in that station's own environment; a module whose real tests skip there needs tests on an in-memory stand-in.

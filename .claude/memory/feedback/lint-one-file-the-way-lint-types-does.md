---
name: "lint-one-file-the-way-lint-types-does"
description: "Lint one file as lint-types does: package code from its package dir, _bmad/scripts with --config from the root"
metadata:
  type: feedback
---

scripts/lint_types.py runs ruff with each package's own `[tool.ruff]` from inside that package (`cwd=<package>`), and the repository's own `_bmad/scripts/` files from the root with `--config src/shared/packages/pyforge-marshal/pyproject.toml`. So for one file: package code, `cd src/shared/packages/<pkg> && <root>/.pixi/envs/pyforge-guild/bin/ruff check <file>` (from the repo root a --config sorts first-party imports differently); files outside packages, the --config form, never ruff's defaults (which report EXE001, UP035, ISC004 that the estate rules do not). The `ruff` pixi task (`python scripts/lint_types.py ruff`) takes no file arguments. When unsure, run `pixi run -e pyforge-guild lint-types`.

**Why:** 2026-11-24, PR #2423 and PR #2434 (2026-11-27). Settled 2026-11-28 against scripts/lint_types.py: the three older notes were each right for their own case.

**How to apply:** Prefer lint-types; use the per-file forms above only for a quick check.

**Source:** archive/.claude/memory/feedback/traps-met-landing-a-documentation-fix-with-two-code-stories.md item (7), archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (2), archive/.claude/memory/feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md item (7)

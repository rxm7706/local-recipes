---
name: "commit-cfe-surface-changes-alone-under-a-retro-subject"
description: "Commit a conda-forge-expert change alone, under a retro: or retro(cfe): subject, with the CFE CHANGELOG in that commit"
metadata:
  type: feedback
---

Every non-merge commit on `origin/main..HEAD` that touches `.agents/skills/conda-forge-expert/` must have a subject starting `retro:` or `retro(<scope>):` and must move `.agents/skills/conda-forge-expert/CHANGELOG.md` in the same commit. Otherwise `unsanctioned_commits` in `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/branch_diff_guard.py` lists it, and the stations' `test_conda_forge_expert_not_replaced` meta-tests red the pre-push preflight.

**Why:** on 2026-09-25 (PR #1607) a single "bump three recipes + CFE v8.90.6" commit was refused even though the CHANGELOG moved: the subject was the miss. It cost a full preflight round, and nothing else shows it: not the CFE suites, the recipe builds or spec-surface-check.

**How to apply:** when a recipe change also carries a CFE retro, `git reset --soft` to the base, commit the CFE version carriers and their Spec memlogs first under `retro(cfe): vX.Y.Z ...`, then the recipes in a second commit. Prove the split before pushing with `pixi run -e pyforge-atlas python -m pytest src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py -k not_replaced`. A commit that also touches `src/shared/packages/pyforge-mason/` is judged by mason's live seam tests; `scripts/mason_cfe_surface_check.py` no longer runs in detectors-ci.

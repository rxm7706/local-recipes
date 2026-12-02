---
name: "mason-cfe-surface-check-judges-every-commit"
description: "A commit touching both pyforge-mason and the CFE surface reds mason-cfe-surface-check, even if a later commit undoes it"
metadata:
  type: feedback
---

`scripts/mason_cfe_surface_check.py` (in `detectors-ci`) judges each commit's authored diff, not the branch's net diff. Any non-sanctioned commit that touches `src/shared/packages/pyforge-mason/` and the CFE surface (`.claude/skills/conda-forge-expert/`, `.claude/scripts/conda-forge-expert/`, `.claude/tools/conda_forge_server.py`) is an `unsanctioned-cfe-touch`, and once merged it stays in main's history.

**Why:** on 2026-09-19 (PR #1529, doctor Story 30.1) a branch whose first commit added a CFE file beside a mason README, and whose review commit removed it, had no net CFE diff yet two findings.

**How to apply:** keep mason edits and CFE edits in separate commits, the CFE half under its own `retro(cfe):` commit. To clear an add-then-remove pair, rebuild the branch as one commit with the identical tree (`git reset --soft origin/main`, commit, check that `git rev-parse HEAD^{tree}` is unchanged), then check for unintended deletions against `origin/main` before pushing. The force-push that follows is the operator's to run.

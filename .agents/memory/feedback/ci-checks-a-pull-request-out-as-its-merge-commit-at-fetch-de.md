---
name: "ci-checks-a-pull-request-out-as-its-merge-commit-at-fetch-de"
description: "CI checks a PR out at depth 2 with no origin/main; a git-history test must skip loudly there and be run so first"
metadata:
  type: feedback
---

CI checks a pull request out as its merge commit at fetch-depth 2 (`.github/workflows/pyforge-station-tests.yml`), with no refs/remotes/origin/main, so a test that reads git history (git merge-base origin/main HEAD, an older commit) cannot see it there. Such a test skips loudly with its reason, and on a pull request HEAD^1 stands for main.

**Why:** tests that read origin/main passed locally and went red only in CI; a quiet skip would instead hide them.

**How to apply:** in scribe, every skip site is on the closed list SKIP_SITES (`src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py`), which needs the entry. Before review, run every such test once in a depth-2 clone (git clone --depth 2), and reviewers do the same.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py

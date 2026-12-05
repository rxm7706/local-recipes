---
name: "to-hand-each-test-a-copy-of-a-fixture-git-repository-copy-th"
description: "Copy a fixture git repo whole; git clone --local drops its identity, gpgsign and hooksPath"
metadata:
  type: feedback
---

To hand each test a copy of a fixture git repository, copy the directory (shutil.copytree with symlinks=True), not git clone --local. A clone keeps no local config (user.email, user.name, commit.gpgsign, core.hooksPath) and no local branch besides HEAD's, so a test that commits in it passes on a machine with a global git identity and fails in CI with git commit ... returned non-zero exit status 128.

**Why:** 2026-12-05, steward Story 117.52's dispatched prove-row history cache was green locally and red in CI (steward-test (1)); its story spec had warned of exactly this.

**How to apply:** copy a shared or cached fixture repository whole, and prove the copy in a test run with GIT_CONFIG_GLOBAL=/dev/null so no global identity masks a missing local one.

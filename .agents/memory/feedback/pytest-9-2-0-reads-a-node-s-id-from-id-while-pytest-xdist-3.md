---
name: "pytest-9-2-0-reads-a-node-s-id-from-id-while-pytest-xdist-3"
description: "Never let a test's correctness rest on xdist_group: pytest 9.2.0 ignores pytest-xdist 3.8.0's group"
metadata:
  type: feedback
---

pytest 9.2.0 reads a node's id from `_id`, while pytest-xdist 3.8.0 (the latest on conda-forge) still puts a test in its `xdist_group` by rewriting `item._nodeid`. So `--dist loadgroup` silently acts as `--dist load`: under `-n 4`, the stdio translator module's one group ran on gw0 to gw3, and its tests raced on a shared journal file.

**Why:** steward Story 161.1 (PR #2493, 2026-12-04). The estate refresh of that day moved pytest from 9.1.1 to 9.2.0. `pyforge-doctor-scripts-test` went red in `estate verify` and at the worktree root, and the preflight passed only because its per-lane worker share is small. The operator ruled on 2026-12-04 to stay on the latest pytest rather than hold it.

**How to apply:** give each test its own state (a `tmp_path` file, an env var naming it) and do not rely on the group to keep two tests apart. Treat a group as a speed-up only, until a pytest-xdist release after 3.8.0 follows pytest 9.2. To see whether a group holds, run the module under `-n 4 --dist loadgroup -v` and read the `[gwN]` of each test.

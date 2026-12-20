---
name: "pf-a-regression-test-drives-the-real-mechanism-not-a-stub-of-it"
description: "A regression test drives the real mechanism (real git, the shipped fixture), never a stub that restates it"
metadata:
  type: feedback
---

When a test guards how a mechanism is ordered or wired, run it against the real mechanism. A gate that reads git state is tested with real git: build the repository state, then assert the gate before and after the fetch. A guard over a child process execs the fixture the suite already ships on `PYTHONPATH` and wraps only the network edge. A stub that restates the mechanism inside the test stays green when the mechanism breaks.

**Why:** In marshal Story 79.1 (2026-10-01), `dispatch_land_finalize`'s `_scan_promotions` read the `origin/main` and local `main` subjects before finalize's first fetch, so a gate fed only by the scan stayed closed right after a GitHub merge. A test that stubbed the scan could not see this; a real-git test showed the key uncorroborated before the fetch and corroborated after it. In mason Story 26.1 (CFE v8.91.3), the child-path guard re-implemented the conda-smithy stub inside its own sitecustomize, so emptying `sitecustomize_source()` left the regression green while `test_workflow_npm.py` called GitHub again (spec-26-1, review finding).

**How to apply:** (1) For a gate over git state, create the commits, refs and fetch with real git in `tmp_path`; do not stub the scan the gate reads. (2) For a guard over a subprocess, exec the production fixture already on `PYTHONPATH` instead of a copy written in the test. (3) Prove the test once by breaking the real mechanism (empty it, reorder it) and watching it go red.

**Source:** archive/.claude/memory/project/2026-10-01-marshal-story-79-1-dispatch-land-finalize-s-scan.md; archive/.claude/memory/project/mason-story-26-1-done-cfe-tests-stub-conda-smithy-maintainer.md

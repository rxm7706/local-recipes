---
name: "a-ci-job-that-runs-on-the-push-to-main-and-never-on-a-pull-r"
description: "A job run only on main needs trigger: main plus a bare twin some lane runs, or a local_twin_waived reason"
metadata:
  type: feedback
---

A CI job that runs on the push to `main` and never on a pull request needs, on its `kind: ci-job` row in `docs/governance/ci-surfaces.yaml`, `trigger: main` and one of two things: a bare-task `local_twin` that a lane of `pr-preflight-lanes` runs, or a `local_twin_waived` reason no lane can (a container engine it needs, or something it publishes). A job leaves the pull-request path when its workflow has no `pull_request` trigger, when its `if:` excludes the event, or when it needs a job that does.

**Why:** the full CFE net runs only on `main` (ruling D1) and no lane ran it, so its `TestReadPixiConfig` failure sat on `main` through five pushes (fixed in PR #2471). Steward Story 117.48 (PR #2489) added the rule. `preflight_ci.main_only_jobs` reads the set from the workflows, and two steward live-half meta-tests red a row whose mark or answer is missing: `src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py` and `src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py`.

**How to apply:** when a workflow edit moves a job off the pull-request path, or adds a main-only job, update its row in the same change. A twin with arguments (`platform-ci-local --images --container`) is never a lane, so such a row needs the waiver. A new waiver also changes the pinned set in `test_the_registry_s_not_covered_rows_are_the_waived_main_only_jobs`.

Enforcement: detector — src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py

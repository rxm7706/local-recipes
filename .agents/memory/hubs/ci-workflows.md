# CI workflows

Read when: editing a workflow under .github/workflows/ or reading a CI run's timing.

## Entries

- [a-ci-job-that-sets-playwright-browsers-path-overrides-the-pl](../feedback/a-ci-job-that-sets-playwright-browsers-path-overrides-the-pl.md) — Never set PLAYWRIGHT_BROWSERS_PATH or run playwright install in CI or tests; the browsers come from the lock
- [a-ci-lane-paused-while-a-pr-touches-its-paths-runs-again-onl](../feedback/a-ci-lane-paused-while-a-pr-touches-its-paths-runs-again-onl.md) — Before merging a PR that touches a CI-paused lane's paths, run that lane's local twin
- [test-a-partial-clone-locally-before-proposing-one](../feedback/test-a-partial-clone-locally-before-proposing-one.md) — Run detectors-ci in a local blob-less clone and count on-demand fetches before proposing a partial clone for CI
- [measure-a-jobs-anatomy-on-the-runner-first](../feedback/measure-a-jobs-anatomy-on-the-runner-first.md) — Split a CI job's time into setup, start-up and tests on the runner before sharding or trimming it
- [a-lock-changing-pr-runs-ci-cold](../feedback/a-lock-changing-pr-runs-ci-cold.md) — Never read a pixi.lock-changing PR's CI times as warm; every pixi cache key carries the lock hash
- [gh-run-commands-need-the-full-sha](../feedback/gh-run-commands-need-the-full-sha.md) — Pass the full SHA to gh run list --commit; gh run rerun <run> --failed re-runs only the failed jobs
- [use-docker-health-start-period-for-ci-services](../feedback/use-docker-health-start-period-for-ci-services.md) — Give CI service containers --health-start-period 30s --health-start-interval 1s; never just lower --health-interval
- [mark-opt-in-ci-jobs-dispatch-pause-only](../feedback/mark-opt-in-ci-jobs-dispatch-pause-only.md) — Mark every ci-surfaces.yaml row of an opt-in job dispatch: pause-only, then check with a bare gh workflow run
- [dispatch-guild-container-before-merging-image-changes](../feedback/dispatch-guild-container-before-merging-image-changes.md) — Dispatch guild-container on the branch before merging a change to anything the guild image ships
- [deepen-history-in-dispatch-checkouts-for-merge-base](../feedback/deepen-history-in-dispatch-checkouts-for-merge-base.md) — In a workflow_dispatch checkout fetch main shallowly and deepen until git merge-base resolves
- [the-account-runs-at-most-40-ci-jobs-at-once](../feedback/the-account-runs-at-most-40-ci-jobs-at-once.md) — Budget about 29 station-test jobs per PR; the account runs at most 40 CI jobs at once across workflows
- [keep-the-changes-job-free-of-step-conditions](../feedback/keep-the-changes-job-free-of-step-conditions.md) — Keep the changes job free of step if: and non-github expressions; compute matrix outputs in its filter step
- [preflight-reads-only-matrix-equality-step-conditions](../feedback/preflight-reads-only-matrix-equality-step-conditions.md) — Write a step if: as matrix.<key> == '<value>' only; preflight selection understands no other form
- [install-test-environments-at-job-setup](../feedback/install-test-environments-at-job-setup.md) — Install a pixi environment a suite needs at job setup, not in a fixture mid-suite under a lock
- [build-run-only-ci-images-uncompressed](../feedback/build-run-only-ci-images-uncompressed.md) — Build a CI image that is only run on the runner with compression=uncompressed; never one that is pushed
- [consolidating-ci-lanes-diff-the-trigger-union](../feedback/consolidating-ci-lanes-diff-the-trigger-union.md) — When merging CI workflows into one, compute the union of their path triggers per event by script and diff the new file
- [gh-run-list-limit-caps-counts](../feedback/gh-run-list-limit-caps-counts.md) — Never count workflow runs or success ratios with gh run list --limit; it returns only the newest N. Read total_count
- [a-quiet-pytest-run-q-under-pytest-xdist-prints-no-created-n](../feedback/a-quiet-pytest-run-q-under-pytest-xdist-prints-no-created-n.md) — Read an xdist job's worker count from the step env in the CI log; a -q run prints no created: line
- [a-claim-that-ci-will-build-solve-or-test-something-is-a-clai](../feedback/a-claim-that-ci-will-build-solve-or-test-something-is-a-clai.md) — Before writing that a CI lane will run for a change, read the workflow's on: block and the PR's own checks
- [a-ci-job-that-runs-on-the-push-to-main-and-never-on-a-pull-r](../feedback/a-ci-job-that-runs-on-the-push-to-main-and-never-on-a-pull-r.md) — A job run only on main needs trigger: main plus a bare twin some lane runs, or a local_twin_waived reason
- [ci-checks-a-pull-request-out-as-its-merge-commit-at-fetch-de](../feedback/ci-checks-a-pull-request-out-as-its-merge-commit-at-fetch-de.md) — CI checks a PR out at depth 2 with no origin/main; a git-history test must skip loudly there and be run so first
- [a-path-filtered-workflow-that-a-ruleset-will-require-must-st](../feedback/a-path-filtered-workflow-that-a-ruleset-will-require-must-st.md) — A required path-filtered workflow reports one summary check on every pull request
- [never-pipe-print-n-join-items-into-while-read-under-set-euo](../feedback/never-pipe-print-n-join-items-into-while-read-under-set-euo.md) — Never pipe an empty-join list into while-read under pipefail; capture it and skip blanks
- [prefix-dev-setup-pixi-splits-the-environments-input-on-space](../feedback/prefix-dev-setup-pixi-splits-the-environments-input-on-space.md) — Write setup-pixi environments as space-separated names; a comma becomes part of the first environment

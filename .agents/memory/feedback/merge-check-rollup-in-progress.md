---
name: "merge-check-rollup-in-progress"
description: "Before merging, count unfinished checks by .status; a (.conclusion // .state) summary hides an IN_PROGRESS check"
metadata:
  type: feedback
---

Before every merge, count the PR's checks that have not finished. A jq summary keyed on `(.conclusion // .state)` hides a running CheckRun: its `conclusion` is the empty string, not null, so `//` keeps it and it lands in a nameless bucket that reads as "not failing".

**Why:** on 2026-10-17 PR #2250 was merged while `detectors`, `doctor-test`, `steward-test` and `guild-container (podman)` were still running. They finished green, but the merge was unverified. Since 2026-11-30 only `detectors` and `lint-types` are required on main (`docs/governance/rulesets/required-checks.json`), so `gh pr merge` still waits for no other check, and an app's cached "green" can predate the last push.

**How to apply:** run `gh pr view <n> --repo rxm7706/local-recipes --json statusCheckRollup --jq '[.statusCheckRollup[] | select((.status // "COMPLETED") != "COMPLETED" or .state == "PENDING" or .state == "EXPECTED")] | length'` and merge only when it prints 0 and no conclusion is FAILURE or CANCELLED. The `//` default matters: a commit status such as `pyforge/preflight-full` is a StatusContext with no `.status`, so a bare `.status != "COMPLETED"` never reaches 0 (checked on PR #2468, 2026-12-02). If someone says "green" while checks still run, say so and wait. Pairs with `archive/.agents/memory/feedback/read-the-checks-then-merge-auto-merge-is-off.md`.

---
name: "read-the-checks-then-merge-auto-merge-is-off"
description: "Auto-merge is off; main requires only detectors and lint-types: read every check, then merge with the marshal subject"
metadata:
  type: feedback
---

GitHub auto-merge is off on this repository, so the app's set_auto_merge cannot wait for green. Since 2026-11-30 the ruleset `required-checks-main` (`docs/governance/rulesets/required-checks.json`) requires only `detectors` and `lint-types` on main; GitHub treats every other check as advisory. Read every check once (`gh pr checks <n> --repo rxm7706/local-recipes`) and merge with `gh pr merge <n> --merge --subject 'Merge <station>/<key> into main'`.

**Why:** PR #2448 (2026-11-28), before the ruleset existed; corrected 2026-12-02 (scribe Story 43.5), when the ruleset was read live.

**How to apply:** Never rely on auto-merge to hold a PR for CI.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (10)

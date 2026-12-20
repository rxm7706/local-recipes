---
name: "re-verify-every-page-that-lists-a-changed-source"
description: "After committing a file a docs page lists under sources:, re-read the page, move its verified: date, reconcile doctor"
metadata:
  type: feedback
---

docs-currency judges an authored page by the commit date of each file in its `sources:` list, so `detectors-ci` is green before the commit and red after it, even when the net diff against main is empty (a flag added in one commit and removed in the next). Touching `pixi.toml`, `pixi.lock`, a workflow, a generator or any module a page cites stales every page with an earlier `verified:` date. Re-verifying a page moves its date, which stales every page that lists it in turn (second hop). The touched-scope preflight defers detectors-ci to CI, so run it yourself.

**Why:** Ten changes between 2026-11-24 and 2026-11-28 met it; PR #2396 re-verified fifteen pages, PR #2415 nineteen, PR #2425 fifteen.

**How to apply:** 1. Commit the source change. 2. Run `pixi run -e pyforge-guild detectors-ci` and read its exit code. 3. For each stale page, re-read it against the diff, fix its text, set `verified:` to today. 4. Append one 'Surface reconcile' memlog line on spec-pyforge-doctor naming the pages, `git add`, stamp scoped. 5. Commit and repeat until docs-currency is clean.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-ci-and-preflight-lever.md item (3), archive/.claude/memory/feedback/traps-met-closing-eleven-defect-stories-across-eight-station.md item (5), archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (7), archive/.claude/memory/feedback/traps-met-landing-a-documentation-fix-with-two-code-stories.md item (5), archive/.claude/memory/feedback/traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md item (7), archive/.claude/memory/feedback/traps-met-extending-one-declaration-across-five-stations-in.md item (1), archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (9), archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (8), archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (7), archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (8), archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (5)

# Local pr-preflight

Read when: running, reading or changing the local pr-preflight before a push.

## Entries

- [coverage-gates-run-per-station-in-that-station-s-own-pixi-en](../feedback/coverage-gates-run-per-station-in-that-station-s-own-pixi-en.md) — Run coverage gates per station in that station's own pixi environment; one env measures nothing for another
- [pre-run-slow-to-find-lanes-before-a-full-preflight](../feedback/pre-run-slow-to-find-lanes-before-a-full-preflight.md) — Pre-run the touched station's halves and setup steps before a full preflight, or pass -- --keep-going
- [judge-preflight-load-by-summed-cpu-seconds](../feedback/judge-preflight-load-by-summed-cpu-seconds.md) — Judge preflight speed by the lanes' summed cpu_seconds in .steward/preflight-runs.jsonl, not wall time
- [regenerate-preflight-budgets-keeping-red-lane-rows](../feedback/regenerate-preflight-budgets-keeping-red-lane-rows.md) — Regenerating preflight-budgets.toml: keep a red lane's old rows and carry only the header's comment lines
- [push-with-tmpdir-off-tmpfs](../feedback/push-with-tmpdir-off-tmpfs.md) — Push with TMPDIR off tmpfs; herald's built-site tests fail with EXDEV when the preflight's scratch is on tmpfs
- [cfe-meta-runs-in-pyforge-guild](../feedback/cfe-meta-runs-in-pyforge-guild.md) — Replay a CI lane locally in the exact pixi env its workflow job names; cfe-meta is pyforge-guild test-ci-meta
- [a-full-pr-preflight-run-as-its-own-systemd-run-user-collect](../feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect.md) — Push before a systemd-unit full preflight, or post its receipt by hand after; the unit kills the waiter
- [the-detectors-job-s-last-step-waits-preflight-receipt-wait-6](../feedback/the-detectors-job-s-last-step-waits-preflight-receipt-wait-6.md) — A full preflight longer than the Detectors 600 s receipt wait reds the job; re-run only that job after the receipt posts
- [a-full-pr-preflight-measures-only-the-lanes-ci-s-rules-selec](../feedback/a-full-pr-preflight-measures-only-the-lanes-ci-s-rules-selec.md) — To measure a lane the branch's diff does not fire, append an uncommitted comment to pixi.toml and run a full preflight
- [scripts-ad-citation-baseline-json-and-scripts-cap-citation-b](../feedback/scripts-ad-citation-baseline-json-and-scripts-cap-citation-b.md) — Never add a row to the ad- or cap-citation baselines; fix the citation or the checker
- [operator-rulings-dk-and-ei-2026-12-18-while-no-pr-is-open-ch](../feedback/operator-rulings-dk-and-ei-2026-12-18-while-no-pr-is-open-ch.md) — Push an integration PR's final head with the journaled skip only when a full preflight exited 0 at that same SHA
- [pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s](../feedback/pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s.md) — A full pr-preflight runs the lanes CI's rules select for the diff, not every lane; prove a new lane by a test
- [four-working-rules-for-every-change-from-the-churn-analysis](../project/four-working-rules-for-every-change-from-the-churn-analysis.md) — Fast lane first, red lanes alone, one closeout per push, one full preflight per review round (2026-12-17)
- [after-a-host-reboot-run-a-short-checklist-before-trusting-an](../feedback/after-a-host-reboot-run-a-short-checklist-before-trusting-an.md) — After a host reboot, rebuild lost scratch, start scribe's Postgres and clear lint caches before trusting any red
- [the-full-preflight-s-blocking-lane-preflight-prove-rows-prov](../feedback/the-full-preflight-s-blocking-lane-preflight-prove-rows-prov.md) — Write a deferral row's fixed: line in the commit that fixes the code; run prove-row right after it
- [on-2026-12-24-two-branches-in-two-worktrees-each-red-a-full](../feedback/on-2026-12-24-two-branches-in-two-worktrees-each-red-a-full.md) — Run the full pr-preflight at --jobs 2; at --jobs 4 its own lanes time out on the ticket-store lock
- [sessions-that-share-a-machine-agree-on-an-order-for-their-fu](../feedback/sessions-that-share-a-machine-agree-on-an-order-for-their-fu.md) — Sessions on one machine take turns with full gates, and none merges to main while another's gate runs
- [prove-row-per-hunk-asks-a-test-to-fail-for-every-hunk-of-the](../feedback/prove-row-per-hunk-asks-a-test-to-fail-for-every-hunk-of-the.md) — Split a row's fix into three commits: new helpers first, then the fix, then the clean-up
- [the-gate-runs-record-loss-check-without-strict-so-a-reworded](../feedback/the-gate-runs-record-loss-check-without-strict-so-a-reworded.md) — Run record-loss-check --strict on a rename or bulk-rewrite branch
- [story-241-4-the-pre-push-hook-honors-pyforge-preflight-off-t](../feedback/story-241-4-the-pre-push-hook-honors-pyforge-preflight-off-t.md) — The pre-push hook honors PYFORGE_PREFLIGHT, touched by default, and journals each opt-out
- [no-session-hook-denies-a-skipped-local-preflight-the-pre-pus](../feedback/no-session-hook-denies-a-skipped-local-preflight-the-pre-pus.md) — No session hook denies a skipped local preflight
- [ci-holds-the-merge-gate-a-full-local-pr-preflight-before-a-p](../feedback/ci-holds-the-merge-gate-a-full-local-pr-preflight-before-a-p.md) — CI holds the merge gate; a full local preflight before a push is optional
- [a-skip-of-local-preflight-is-not-denied-by-the-session-hook](../feedback/a-skip-of-local-preflight-is-not-denied-by-the-session-hook.md) — A skip of local preflight is not denied by the session hook
- [the-detectors-job-no-longer-waits-for-the-pyforge-preflight](../feedback/the-detectors-job-no-longer-waits-for-the-pyforge-preflight.md) — The Detectors job no longer waits for pyforge/preflight-full; the receipt is optional evidence
- [a-green-full-pr-preflight-on-a-clean-tree-still-posts-its-py](../feedback/a-green-full-pr-preflight-on-a-clean-tree-still-posts-its-py.md) — A systemd-unit full preflight still posts its receipt; Detectors no longer waits for it

# Local pr-preflight

Read when: running, reading or changing the local pr-preflight before a push.

## Entries

- [before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t](../feedback/before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t.md) — Before pushing, run the full-scope pr-preflight and hand-run the lanes it does not cover; read exit codes
- [coverage-gates-run-per-station-in-that-station-s-own-pixi-en](../feedback/coverage-gates-run-per-station-in-that-station-s-own-pixi-en.md) — Run coverage gates per station in that station's own pixi environment; one env measures nothing for another
- [pre-run-slow-to-find-lanes-before-a-full-preflight](../feedback/pre-run-slow-to-find-lanes-before-a-full-preflight.md) — Pre-run the touched station's halves and setup steps before a full preflight, or pass -- --keep-going
- [judge-preflight-load-by-summed-cpu-seconds](../feedback/judge-preflight-load-by-summed-cpu-seconds.md) — Judge preflight speed by the lanes' summed cpu_seconds in .steward/preflight-runs.jsonl, not wall time
- [regenerate-preflight-budgets-keeping-red-lane-rows](../feedback/regenerate-preflight-budgets-keeping-red-lane-rows.md) — Regenerating preflight-budgets.toml: keep a red lane's old rows and carry only the header's comment lines
- [push-with-tmpdir-off-tmpfs](../feedback/push-with-tmpdir-off-tmpfs.md) — Push with TMPDIR off tmpfs; herald's built-site tests fail with EXDEV when the preflight's scratch is on tmpfs
- [cfe-meta-runs-in-pyforge-guild](../feedback/cfe-meta-runs-in-pyforge-guild.md) — Replay a CI lane locally in the exact pixi env its workflow job names; cfe-meta is pyforge-guild test-ci-meta
- [a-full-pr-preflight-run-as-its-own-systemd-run-user-collect](../feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect.md) — Push before a systemd-unit full preflight, or post its receipt by hand after; the unit kills the waiter
- [pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s](../feedback/pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s.md) — A full pr-preflight runs the lanes CI's rules select for the diff, not every lane; prove a new lane by a test
- [the-detectors-job-s-last-step-waits-preflight-receipt-wait-6](../feedback/the-detectors-job-s-last-step-waits-preflight-receipt-wait-6.md) — A full preflight longer than the Detectors 600 s receipt wait reds the job; re-run only that job after the receipt posts
- [2026-12-05-story-117-50-bmad-build-auto-unrecorded-weights-f](../feedback/2026-12-05-story-117-50-bmad-build-auto-unrecorded-weights-f.md) — 2026-12-05 Story 117.50 bmad-build-auto: unrecorded weights for all 53 lanes at R=f7f6f9a55b live in implementation-art…

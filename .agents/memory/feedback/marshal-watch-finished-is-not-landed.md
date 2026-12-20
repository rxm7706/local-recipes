---
name: "marshal-watch-finished-is-not-landed"
description: "Read marshal watch's finished as run ended, not landed; report each story from its completion and landing verdicts"
metadata:
  type: feedback
---

`marshal watch --fleet` reports a dispatch run `finished` as soon as its completion verdict is terminal, `failed` and `stopped_externally` included (`_dispatch_verdict_is_terminal` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py`). Finished is the run state, not a landing.

**Why:** on 2026-10-05 five single-story dispatches all read `finished` and were reported done; two (atlas 25.2, warden 14.1) had `dispatch_completion_verdict: failed` and a refused verification (MRS-GATE-001, MRS-GATE-015), and the operator found the missing PRs. Marshal gives a refused verification one fix turn, which can time out (MRS-DISP-059) or fix one gate and refuse on the next (MRS-DISP-060), parking the story.

**How to apply:** after a dispatch, read `pixi run -e pyforge-guild marshal status --format json` and report each story as landed, refused or failed from `dispatch_completion_verdict`, `dispatch_verification_verdict`, `dispatch_verification_failed_gate` and `dispatch_landing_verdict`. For a refused story, read the run's `journal.jsonl` (its `dispatch-verification` and `dispatch-verify-fix` rows) and `verify-fix.log` under `<slug>/implementation-artifacts/dispatch-runs/<run_id>/`; the work is already committed in `.worktrees/dispatch-<slug>-<key>`.

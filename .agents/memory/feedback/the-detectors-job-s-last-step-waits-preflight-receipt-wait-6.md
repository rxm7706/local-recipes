---
name: "the-detectors-job-s-last-step-waits-preflight-receipt-wait-6"
description: "A full preflight longer than the Detectors 600 s receipt wait reds the job; re-run only that job after the receipt posts"
metadata:
  type: feedback
---

The Detectors job's last step waits `PREFLIGHT_RECEIPT_WAIT` (600 s) for the `pyforge/preflight-full` commit status. A full preflight started after the push that runs every lane takes longer than that, so the job fails with `no pyforge/preflight-full receipt on <sha> within 600 s` while the preflight is still green and about to post.

**Why:** PR #2494 (2026-12-04): its 53-of-53-lane preflight posted the receipt at 04:04:51 and the Detectors job gave up at 04:03:56. PR #2495, with 33 lanes, finished inside the wait.

**How to apply:** after the unit's log ends with `receipt for <sha>: posted`, check the status (`gh api repos/<repo>/commits/<sha>/statuses`), then `gh run rerun <run-id> --failed --repo <repo>`. Never re-run before the receipt is posted. Related: [[a-full-pr-preflight-run-as-its-own-systemd-run-user-collect]].

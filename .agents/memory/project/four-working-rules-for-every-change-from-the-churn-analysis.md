---
name: "four-working-rules-for-every-change-from-the-churn-analysis"
description: "Fast lane first, red lanes alone, one closeout per push, one full preflight per review round (2026-12-17)"
metadata:
  type: project
---

Four working rules for every change, from the churn analysis behind operator ruling (cn) of 2026-12-17, 'Full 50% set' (steward Dream, entry of 2026-12-17). The Dream records them as decisions of the lead session under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate (Recommended)', not as the operator's words.

1. Fast lane first: before a full pr-preflight, run `pixi run --frozen -e pyforge-guild detectors-ci`, doctor's `src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py`, scribe's `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`, `lint-types` after a code edit, and a service probe.
2. Red lanes alone: when a full run is red, re-run only the red lanes by their pixi task until they pass, then one full run.
3. One closeout per push: batch the bookkeeping (one regeneration of each generated page, one scoped stamp per Spec), then the fast lane.
4. One full run per review round, on the final tip, then push once, so the pre-push hook reuses the verdict.

**Why:** in the history 31% of full runs were red (35.9% of run-minutes); on 2026-12-17, 79% of run-minutes were red, mostly one flipping speed test and bookkeeping loops each followed by a 6 to 9 minute full run.

Enforcement: prose — this record

---
name: "minting-a-story-under-an-epic-whose-ticket-reads-status-done"
description: "A fix-forward Story under a done epic reds doctor's live half until it reads done; run doctor's gates after review"
metadata:
  type: feedback
---

Minting a Story under an epic whose ticket reads status: done (the fix-forward precedent) makes src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py's live case fail ('Epic N: reads done but a Story reads [backlog]') until the Story's plan, or its result file where it has no plan, reads done or dropped; built and in-review are not terminal. Every task that runs doctor's live half reds with it, pyforge-doctor-coverage-gate and the full pr-preflight among them.
**Why:** doctor Story 30.7 under Epic 30 (pull request 60, 2026-12-28): the coverage gate stayed red from the mint until review 2 passed.
**How to apply:** expect that one red while the Story is open; run the coverage gate and the full preflight only after the result file reads done, and never push between.

Enforcement: detector — src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py

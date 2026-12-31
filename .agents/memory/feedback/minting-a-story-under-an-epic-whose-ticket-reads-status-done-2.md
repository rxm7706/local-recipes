---
name: "minting-a-story-under-an-epic-whose-ticket-reads-status-done-2"
description: "A fix-forward Story under a done epic reds doctor live tests until done; full preflight is optional"
supersedes: "feedback/minting-a-story-under-an-epic-whose-ticket-reads-status-done"
metadata:
  type: feedback
---

Minting a Story under an epic whose ticket reads status: done (the fix-forward precedent) makes src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py's live case fail ('Epic N: reads done but a Story reads [backlog]') until the Story's plan, or its result file where it has no plan, reads done or dropped; built and in-review are not terminal. Every task that runs doctor's live half reds with it, pyforge-doctor-coverage-gate among them. Expect that one red while the Story is open; run doctor's coverage gate after the result file reads done. A full local preflight before a push is optional evidence, not a requirement. This record supersedes feedback/minting-a-story-under-an-epic-whose-ticket-reads-status-done.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py, src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py

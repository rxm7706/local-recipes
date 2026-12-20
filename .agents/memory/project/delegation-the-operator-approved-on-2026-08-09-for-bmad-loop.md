---
name: "delegation-the-operator-approved-on-2026-08-09-for-bmad-loop"
description: "Delegation 2026-08-09: two loop-landing conflict kinds and precedented DW ids settle by rule; the rest is the operator's"
metadata:
  type: project
---

Delegation the operator approved on 2026-08-09 for bmad-loop landings at every station, as the lead session recorded it that day (its wording, not the operator's). The recovery half, a non-destructive recovery once per story, is the record recover-a-loop-escalation-at-most-once-per-story.

Settled by rule, each behind a check:
- A conflict in an append-only memlog whose only conflict is the frontmatter updated: stamp: take the later stamp, then parse the frontmatter to prove no entry was lost.
- A conflict in `scripts/.spec-surface-baseline.json`: take the incoming branch's side, run spec-surface-check, and abort on any drift it reports. (Taking a side whole drops the other side's stamps: see the spec-surface hub's record on re-stamping after it.)
- A deferral the deferred-work check names that matches an existing ledger id convention exactly (DW-FU-<story>, for example): promote it that way. With no precedent, stop: inventing an id convention is not mechanical.

Still the operator's, whatever the pass: raising max_dev_attempts or max_review_cycles, merging with a red gate or judging a known failure acceptable, and the diagnosis of a real test failure. Any conflict outside the two classes stops and goes to the operator.

The day's third pre-settled decision, the board generator's source, retired with the generator. The day's list also kept every spec-surface stamp for the operator; AGENTS.md's Pre-PR checklist item 5 now has each change make its own scoped stamp.

Enforcement: prose — this record

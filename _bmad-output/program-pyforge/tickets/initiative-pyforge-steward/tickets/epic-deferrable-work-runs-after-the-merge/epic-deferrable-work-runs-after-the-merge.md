---
type: epic
title: "Deferrable work runs after the merge (STEWRD-CAP-224)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-224]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-29
---

# Deferrable work runs after the merge (STEWRD-CAP-224)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Phase 3 and 4 of the parallel-work effort. Generated pages, live-tree tests and post-land bookkeeping run on each branch and conflict there.

## Outcome

Work that can wait runs on main after the merge, and one workflow writes the state it produces.

## Done when

- A merge to main produces at most one bookkeeping commit, and that commit starts no further run.
- A failed post-merge item opens exactly one issue.
- A capability whose covering Stories are all done reads shipped after the workflow runs.

## Boundaries

- Non-goal: Creating the GitHub App or granting its bypass, which are the operator's acts.
- Non-goal: Pausing a station's landings, which marshal Epic 145 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-224
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-224

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-224 declares the permanent flag `pyforge.steward.post_merge_bookkeeping`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 245 for the timing flags.
- Decision: 2026-12-29 — the operator creates the GitHub App and grants its ruleset bypass.

Planned scope, to be cut into Stories when the epic is refined:

- Live-tree halves run post-merge unless the station's package changed.
- Platform CI on indirect changes runs post-merge.
- The scripts suite is filtered at pull-request time and runs in full post-merge.
- pip-install runs at pull-request time only for manifests.
- Derived capability-ledger rows are written post-merge.
- Durations are measured on a schedule.
- One serialized bookkeeping workflow writes the done mark, the deferred-work intake and capability shipping to main through a GitHub App with a ruleset bypass. The operator creates the App and grants the bypass.
- The workflow skips commits with its own trailer, writes only on change and uses one concurrency group.
- A failed post-merge item opens one issue.
- A capability ships automatically when its covering Stories are done.

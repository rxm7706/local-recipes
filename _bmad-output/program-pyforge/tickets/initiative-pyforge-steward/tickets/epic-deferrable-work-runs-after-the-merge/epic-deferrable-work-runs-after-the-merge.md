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
updated: 2026-12-30
---

# Deferrable work runs after the merge (STEWRD-CAP-224)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Amended 2026-12-30: the GitHub App writer is dropped, and the done mark stays on the existing landing path. Generated pages, live-tree tests and post-land bookkeeping run on each branch and conflict there.

## Outcome

Work that can wait runs on main after the merge, and the done mark stays on the landing path.

## Done when

- The done mark stays on the existing landing path.
- A failed post-merge item opens exactly one issue.
- A capability whose covering Stories are all done reads shipped.

## Boundaries

- Non-goal: Creating a GitHub App or granting its bypass.
- Non-goal: Pausing a station's landings, which marshal Epic 145 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-224
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-224

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-224 declares the permanent flag `pyforge.steward.post_merge_bookkeeping`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 245 for the timing flags.
- Decision: 2026-12-30 — the post-merge GitHub App writer on main is dropped. The done mark stays on the existing landing path. A failed post-merge item opens one issue. Timing is a workflow trigger.
- Decision: 2026-12-30 — this epic waits on Epic 245 for the binary gate switches. Stories are minted when this wave starts.

Planned scope, to be cut into Stories when the epic is refined:

- Live-tree halves run on push to main unless the station's package changed.
- Platform CI on indirect changes runs on push to main.
- The scripts suite is filtered at pull-request time and runs in full on push to main.
- pip-install runs at pull-request time only for manifests.
- Derived capability-ledger rows stay on the landing path.
- Durations are measured on a schedule.
- The done mark stays on the existing landing path.
- A failed post-merge item opens one issue.
- A capability ships when its covering Stories are done.

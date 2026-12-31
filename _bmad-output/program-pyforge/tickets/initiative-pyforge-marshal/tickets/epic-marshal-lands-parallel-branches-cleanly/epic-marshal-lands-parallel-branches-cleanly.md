---
type: epic
title: "Marshal lands parallel branches cleanly (MARSHL-CAP-318)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-318]
sources: [docs/dreams/pyforge-marshal.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-30
---

# Marshal lands parallel branches cleanly (MARSHL-CAP-318)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Marshal lands and dispatches parallel work without manual repair". Phase 3 and 4 of the parallel-work effort. Landing heals only a few shared files and writes the done mark on the existing landing path.

## Outcome

Two dispatch branches land back to back without manual repair, and main stays green.

## Done when

- Replaying the historical conflicts through the sync command leaves only genuine code conflicts.
- detectors-ci passes on main after the done mark lands.
- A new Story is dispatchable without editing marshal-policy.toml.

## Boundaries

- Non-goal: A GitHub merge queue.
- Non-goal: Editing _bmad/method/scripts/tickets.py.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, MARSHL-CAP-318
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-318
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — MARSHL-CAP-318 declares the permanent flag `pyforge.marshal.sync_command`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on steward Epic 241, steward Epic 247. Its Stories carry the matching needs lines when they are cut.
- Decision: 2026-12-31 — operator ruling: this epic waits on steward Epic 241 only for the CI merge gate. Steward Story 241.5 is deferred out of Epic 241.
- Decision: 2026-12-30 — the done mark stays on the existing landing path. Leftover spec-surface stamp, sweep and reconcile scope is pruned. Marshal's stamping still goes.

Planned scope, to be cut into Stories when the epic is refined:

- One sync command merges origin/main, structurally merges memlogs, tickets.toml, initiative requirement lines and ledgers, renumbers a branch's own colliding ids and regenerates tracked derived files (A1, A28, D12).
- Landing uses the sync command and keeps the merge preview and the review-verdict refusals (C9).
- Marshal's spec-surface stamping is removed, and MARSHL-CAP-218, MARSHL-CAP-242 and MARSHL-CAP-261 retire.
- The done mark stays on the existing landing path, and intake takes only the Story's own deferrals.
- A failed post-merge item opens one issue.
- Each Story's own surface replaces the epic_surfaces allowlists.
- The flag registry is split per station and assembled at load time (A19).
- tea_playwright_check and the matrix tests go, and the test architecture is a post-merge artifact.
- followup_review_carried, MRS-GATE-006, MRS-GATE-022, MRS-DISP-030 and deps_parsers_agree_on_the_fleets_epics go.
- The seed oracle runs post-merge.

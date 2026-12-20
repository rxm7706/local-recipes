---
type: epic
title: "A drain can be asked what it would dispatch before it launches anything (spec-pyforge-marshal CAP-274)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-274, MARSHL-REQ-220]
sources: []
companions: []
after: []
status: done
risk: low
---

# A drain can be asked what it would dispatch before it launches anything (spec-pyforge-marshal MARSHL-CAP-274)

## Description

Minted 2026-09-27 (late night) from the station Dream's entry of the same name: reading steward's drain queue by hand found
44.4–44.6 parked only in prose in `epics.md`, 44.4's Deps `done` and its spec without `## Verification`. A drain would have
dispatched it, `MRS-GATE-010` would have refused it after a whole session, and that gate's transient classification would
have re-dispatched it every cycle. There is no dry run: `dispatch_once`'s first write is `git worktree add`. A new epic because
Epic 64 is a different capability and Epic 63 is `done`. **HARD boundaries:** the plan never writes — no worktree, session,
run directory, journal entry or lock; it computes the queue through the same functions the drain uses, never a second
evaluator; environment probes run only behind an explicit flag; the declared skip (`skip_policies`) stays the one park
mechanism — the plan reports a prose park, never honours one; the post-session gate and its transient classification are
unchanged.

## Outcome

Minted 2026-09-27 (late night) from the station Dream's entry of the same name: reading steward's drain queue by hand found 44.4–44.6 parked only in prose in `epics.md`, 44.4's Deps `done` and its spec without `## Verification`.

## Requirements

- MARSHL-CAP-274: a drain can be asked, before it launches anything, whether each queued story would dispatch
- MARSHL-REQ-220 (FR-220): `marshal factory drain --plan` shall compute each station's queue through the same read-only planner as a real drain, launching nothing ← MARSHL-CAP-274

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-274 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 65` (ledger key `epic-65`: done).

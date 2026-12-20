---
type: epic
title: "Marshal names the remote's branch, never a name something local can wear (spec-pyforge-marshal CAP-270)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-270, MARSHL-REQ-216]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal names the remote's branch, never a name something local can wear (spec-pyforge-marshal MARSHL-CAP-270)

## Description

Minted 2026-09-27 (night) from the station Dream's entry of the same name: Stories 57.1 and 59.1 each closed the short-name
shadowing trap in one place; a sweep and two reviews found ten more, one of them a push. A new epic because Epic 59 is `done`. **HARD boundaries:** no
behaviour change when no shadowing ref exists; one helper in `core/`, not eight spellings; messages keep `origin/main`.

## Outcome

Minted 2026-09-27 (night) from the station Dream's entry of the same name: Stories 57.1 and 59.1 each closed the short-name shadowing trap in one place; a sweep and two reviews found ten more, one of them a push.

## Requirements

- MARSHL-CAP-270: every remote-tracking read names the full ref
- MARSHL-REQ-216 (FR-216): Marshal shall name every remote-tracking ref that it hands to git as `refs/remotes/<remote>/<branch>` ← MARSHL-CAP-270

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-270 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 60` (ledger key `epic-60`: done).

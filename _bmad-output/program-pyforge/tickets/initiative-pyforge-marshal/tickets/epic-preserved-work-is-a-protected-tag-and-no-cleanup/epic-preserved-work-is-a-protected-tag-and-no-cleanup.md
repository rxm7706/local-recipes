---
type: epic
title: "Preserved work is a protected tag, and no cleanup destroys it (spec-pyforge-marshal CAP-287)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-287, MARSHL-REQ-234, MARSHL-REQ-68, MARSHL-REQ-39, MARSHL-REQ-193, MARSHL-REQ-60, MARSHL-REQ-62, MARSHL-REQ-8, MARSHL-REQ-26]
sources: []
companions: []
after: []
status: done
risk: low
---

# Preserved work is a protected tag, and no cleanup destroys it (spec-pyforge-marshal MARSHL-CAP-287)

## Description

Minted 2026-10-04 from the station Dream's entry of the same date (later): a hand-rolled cleanup deleted the loop homes,
the `loop/*` branches and 41 `attempt-preserve/*` branches that `scripts/worktree_sweep.py` would have kept, because the
sweeper does not reach remote branches (Story 87.1, a fix). Widened the same day by the Dream's preserved-work-refs entry,
the research `research/preserved-work-refs-2026-10-04.md`, its independent review
(`research/preserved-work-refs-2026-10-04-review.md`) and the operator's ruling accepting every default the review
recommended: MARSHL-CAP-287 / FR-234 / AD-81. Steward's twin is steward Epic 85 (spec-pyforge-steward:STEWRD-CAP-165).
**HARD boundaries:** one grammar module (`pyforge.core.preserve_refs`); a local preserve tag suffices to remove a working
copy and an unpushed one is debt, never a refusal; nothing reaches `origin` past the content gate; no marshal deleter
touches `refs/tags/**`; nothing is deleted without an operator ruling; every outward GitHub settings change is an
operator-gated step, never a dispatched session's. Feature stories sit behind `pyforge.marshal.preserve_refs` (OFF in
every environment until the operator turns it on); 87.2, 87.6, 87.10, 87.13 and 87.14 are unflagged fixes, and so are
87.17 to 87.24 (added later).
**Numbering:** 87.2–87.12 keep the research drafts' numbers; 87.13–87.16 are the review's splits (87.13: `preserve_keep
= 0` and the fleet poll's rebase; 87.14: the sweeper's stale-lock and orphan-directory fix; 87.15: the content gate and
the push; 87.16: the drafts' 87.12a). The Deps fields order the drain: the unflagged fixes and 87.3 are ready
first.

## Outcome

Minted 2026-10-04 from the station Dream's entry of the same date (later): a hand-rolled cleanup deleted the loop homes, the `loop/*` branches and 41 `attempt-preserve/*` branches that `scripts/worktree_sweep.py` would have kept, because the sweeper does not reach remote branches (Story 87.1, a fix).

## Requirements

- MARSHL-CAP-287: preserved work is an annotated tag, and nothing removes a working copy it does not hold
- MARSHL-REQ-234 (FR-234): Marshal shall preserve work in every mode as an annotated tag, and never remove a working copy it does not hold ← MARSHL-CAP-287
- MARSHL-REQ-68 (FR-62): `marshal status` shall report unpushed work as a finding on the owning row ← MARSHL-CAP-91
- MARSHL-REQ-39 (FR-189): Marshal shall preserve the work an intent-gap revert discards, as a branch or a patch, at the adapter seam ← MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-63
- MARSHL-REQ-193 (FR-193): Marshal shall dispatch a single story through a marshal verb, not through a session's discipline ← MARSHL-CAP-159, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-164, MARSHL-CAP-166
- MARSHL-REQ-60 (FR-59): Marshal shall compose the rules a repository demands for landing from the policy layers, with per-key provenance ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-208
- MARSHL-REQ-62 (FR-63): Marshal shall propose which station and story branches the whole fleet may release, not only the branch a landing just merged ← MARSHL-CAP-92
- MARSHL-REQ-8 (FR-8): Marshal shall list all loop homes with each home's resolved active project ← MARSHL-CAP-1
- MARSHL-REQ-26 (FR-176): Marshal shall surface a `changes.patch` left by a killed story, so a patch holding unlanded work does not sit unnoticed ← MARSHL-CAP-4, MARSHL-CAP-91

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-287 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 87` (ledger key `epic-87`: done).

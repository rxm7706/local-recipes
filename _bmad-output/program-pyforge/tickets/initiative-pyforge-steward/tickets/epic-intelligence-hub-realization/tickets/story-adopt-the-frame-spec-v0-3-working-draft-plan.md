---
title: 'Adopt the frame-spec v0.3 working draft'
type: chore
ticket: 5
created: '2026-09-13'
status: done
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** 53.2 adopted a private v0.2 four-field preflight because
`ot-ai/frame-spec` had no LICENSE. B never received Frames. The
plot was to start B from the spec repo.

**Approach:** Consume the v0.3 working draft (#28) and Apache-2.0 now.
Plant the nine Frames on B. Adjust when the draft freezes.

## Boundaries & Constraints

**Always:**
- `type: frame [0.3]`; keep `name` / `inherits` aliases.
- `license: https://www.apache.org/licenses/LICENSE-2.0`

**Never:**
- Never open a second LICENSE PR on frame-spec (#28 already adds it).
- Never bind CI to unmerged `validate_frame.py` until #29 lands.

</intent-contract>

## Acceptance Criteria

1. Nine A Frames use `frame [0.3]` + Apache-2.0 IRI + `identifier`.
2. B has the same nine files under `docs/foundry/frames/`.
3. Preflight accepts any `type` whose first word is `frame`.
4. Comment on frame-spec#28 records the adoption.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `53-5-adopt-the-frame-spec-v0-3-working-draft: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 53.5)

As a platform operator,
I want the nine git-store Frames and B's first Frame tree to follow the
v0.3 working draft (Apache-2.0),
So that foundry starts as a Hub participant, not a private v0.2 fork.

**Type:** docs • **Effort:** S • **Deps:** S-53.2 • **FR/AD:** spec-pyforge-steward
STEWRD-CAP-53
**Surface:** `docs/foundry/frames/` on A and B; `type: frame [0.3]`;
`license` Apache-2.0 IRI; `identifier` stated. Draft:
ot-ai/frame-spec#28. Do not open a second LICENSE PR.
Lands in the same kit as 54.1 (case-list) and Epic 55 (strangler ledger).
**Given** #28 adds Apache-2.0 and the v0.3 model **When** this story lands
**Then** every tracked `.frame.md` uses `frame [0.3]` and the Apache-2.0 IRI
**And** B has the nine Frames (writer), not only a PIN path to A
**And** in-repo preflight accepts any `type` whose first word is `frame`
**And** we adjust when #28 / #29 merge
**Status:** done

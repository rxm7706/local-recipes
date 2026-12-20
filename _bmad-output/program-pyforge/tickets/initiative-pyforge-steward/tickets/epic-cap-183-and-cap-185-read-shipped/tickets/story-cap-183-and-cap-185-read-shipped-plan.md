---
title: '147.1: CAP-183 and CAP-185 read shipped'
type: chore
ticket: 1
created: '2026-11-26'
status: done
story: 147-1-cap-183-and-cap-185-read-shipped
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a removal, a type fix, a skill regeneration or a planning record; nothing is switched
surface:
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/.memlog.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-183 and STEWRD-CAP-185 read `ready` though every story that builds them landed: Epic 135 through 6db8d6e60f on 2026-11-25, Story 144.1 and its five relays through 3556bd1f2e on 2026-11-26.

**Approach:** Append a memlog decision naming each landing and re-render the two markers by an anchored render.

Ledger key: `147-1-cap-183-and-cap-185-read-shipped`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-183 and STEWRD-CAP-185 (markers).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Cite the merge commit of each landing.

**Never:**
- Never move an intent or a success.

## Acceptance Criteria

**Given** two capabilities read `ready`
**When** their markers are re-rendered
**Then** STEWRD-CAP-183 reads (shipped 2026-11-25) and STEWRD-CAP-185 (shipped 2026-11-26)
**And** no other line of the Spec moves

- **AC1 — The chain detectors pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild detectors-ci
  ```

</intent-contract>

## Review (2026-11-26)

An independent `bmad-review` pass read the diff against the stated intent only (the skill files excluded, being regenerated). It found nothing blocking; it checked both markers against `git log origin/main`: STEWRD-CAP-183 against `02c15042b5` (steward 135.1 to 135.3) merged as `6db8d6e60f` on 2026-11-25, STEWRD-CAP-185 against Story 144.1 merged as `3556bd1f2e` on 2026-11-26.

## Criteria from v6 epics.md (Story 147.1)

As a reader of the steward Spec,
I want each capability's marker to say whether it is built,
So that a shipped capability does not read as planned work.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-183 and STEWRD-CAP-185 (markers re-rendered); no AD moves
**Flag:** none (a status marker)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md`
**Spec:** `planning-artifacts/specs/spec-147-1-cap-183-and-cap-185-read-shipped.md`
**Given** STEWRD-CAP-183 and STEWRD-CAP-185 read `ready` though their stories landed (6db8d6e60f, 3556bd1f2e)
**When** a memlog decision and a render set their markers
**Then** STEWRD-CAP-183 reads (shipped 2026-11-25) and STEWRD-CAP-185 (shipped 2026-11-26)
**And** no other line of the Spec moves
**Status:** done

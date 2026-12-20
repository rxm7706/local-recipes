---
title: "130.1: The challenge prompt maps a persona's Blocker, Major and Nit to a severity"
type: bugfix
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 130-1-the-challenge-prompt-maps-a-persona-s-blocker-major-and-nit-to-a-severity
spec: spec-pyforge-marshal
surface:
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py
  - src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-130-1-the-challenge-prompt-maps-a-persona-s-blocker-major-and-nit-to-a-severity.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding(s) S20 (2026-11-28, accepted by the operator the same day): the challenge prompt never states how a reviewer persona's Blocker, Major and Nit map to the report's high, medium and low, so the orchestrator guesses.

**Approach:** `render_prompt` states the map, and MARSHL-CAP-298's report shape names it. Each finding is re-verified against the tree before it is fixed.

Ledger key: `130-1-the-challenge-prompt-maps-a-persona-s-blocker-major-and-nit-to-a-severity`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-298 (amended 2026-11-28).

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** A test fails when the rendered prompt omits the map.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 130. Ledger key `130-1-the-challenge-prompt-maps-a-persona-s-blocker-major-and-nit-to-a-severity`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".

## Criteria from v6 epics.md (Story 130.1)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S20 fixed,
So that the text and the code say what is true.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-298 (amended 2026-11-28); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py`
**Spec:** `planning-artifacts/specs/spec-130-1-the-challenge-prompt-maps-a-persona-s-blocker-major-and-nit-to-a-severity.md`
**Given** the challenge prompt never states how a reviewer persona's Blocker, Major and Nit map to the report's high, medium and low, so the orchestrator guesses
**When** `render_prompt` states the map, and MARSHL-CAP-298's report shape names it
**Then** a test fails when the rendered prompt omits the map
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

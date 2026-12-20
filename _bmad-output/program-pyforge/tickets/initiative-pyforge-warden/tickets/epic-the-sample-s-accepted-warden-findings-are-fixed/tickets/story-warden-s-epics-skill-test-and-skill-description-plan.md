---
title: "35.3: Warden's epics, skill test and skill description say what is true"
type: chore
ticket: 3
created: '2026-11-28'
status: done
difficulty: 'small'
story: 35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true
spec: spec-pyforge-warden
surface:
  - _bmad-output/projects/pyforge-warden/planning-artifacts/epics.md
  - .claude/skills/pyforge-warden/**
  - src/shared/packages/pyforge-warden/tests/**
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true.md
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

**Problem:** EGM sample finding(s) S55, S59, S60 (2026-11-28, accepted by the operator the same day): Epic 16's preamble says it closes when Story 16.5 lands, the skill test checks only that a provenance line is in range, and the skill description reads as telling the persona not to use it.

**Approach:** the preamble, the test and the description are corrected. Each finding is re-verified against the tree before it is fixed.

Ledger key: `35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** The strengthened test fails when an export name is not at its source line.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-warden pyforge-warden-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-warden.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 35. Ledger key `35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the compiled skill was edited by hand, not rebuilt: the frontmatter `description` (and, where named, the [MANUAL] notes), with a Carry note in the skill's `skill-brief.yaml` so the next `skf-update-skill` run keeps the change. No compiled section moved, so every citation still holds.

## Criteria from v6 epics.md (Story 35.3)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S55, S59, S60 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md`, `.claude/skills/pyforge-warden/**`, `src/shared/packages/pyforge-warden/tests/**`
**Spec:** `planning-artifacts/specs/spec-35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true.md`
**Given** Epic 16's preamble says it closes when Story 16.5 lands, the skill test checks only that a provenance line is in range, and the skill description reads as telling the persona not to use it
**When** the preamble, the test and the description are corrected
**Then** the strengthened test fails when an export name is not at its source line
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

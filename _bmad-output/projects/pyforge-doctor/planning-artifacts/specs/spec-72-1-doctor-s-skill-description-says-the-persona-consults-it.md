---
title: "72.1: Doctor's skill description says the persona consults it"
type: 'chore'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'small'
story: 72-1-doctor-s-skill-description-says-the-persona-consults-it
spec: spec-pyforge-doctor
surface:
  - .claude/skills/pyforge-doctor/**
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-72-1-doctor-s-skill-description-says-the-persona-consults-it.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding(s) S60 (2026-11-28, accepted by the operator the same day): the description reads as telling the persona not to use the skill.

**Approach:** it says the skill is not for authoring personas and the persona consults it. Each finding is re-verified against the tree before it is fixed.

Ledger key: `72-1-doctor-s-skill-description-says-the-persona-consults-it`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Doctor's suites pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-doctor pyforge-doctor-test` and `pixi run -e pyforge-doctor pyforge-doctor-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 72. Ledger key `72-1-doctor-s-skill-description-says-the-persona-consults-it`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the compiled skill was edited by hand, not rebuilt: the frontmatter `description` (and, where named, the [MANUAL] notes), with a Carry note in the skill's `skill-brief.yaml` so the next `skf-update-skill` run keeps the change. No compiled section moved, so every citation still holds.

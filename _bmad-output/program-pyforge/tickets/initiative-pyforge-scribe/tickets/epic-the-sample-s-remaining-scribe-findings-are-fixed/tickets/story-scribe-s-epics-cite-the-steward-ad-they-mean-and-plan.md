---
title: "39.1: Scribe's epics cite the steward AD they mean, and its skill test and description are corrected"
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 39-1-scribe-s-epics-cite-the-steward-ad-they-mean-and-its-skill-test-and-description-are-corrected
spec: spec-pyforge-scribe
surface:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/tickets.toml
  - .claude/skills/pyforge-scribe/**
  - src/shared/packages/pyforge-scribe/tests/**
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-sample-s-remaining-scribe-findings-are-fixed/tickets/story-scribe-s-epics-cite-the-steward-ad-they-mean-and-plan.md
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

**Problem:** EGM sample finding(s) S42, S59, S60 (2026-11-28, accepted by the operator the same day): Epic 24's boundary cites a bare AD-2 that means steward's `suite:AD-2`, the skill test checks only that a provenance line is in range, and the description reads as telling the persona not to use the skill.

**Approach:** the citation is qualified, the test checks each export name at its line, and the description says the persona consults the skill. Each finding is re-verified against the tree before it is fixed.

Ledger key: `39-1-scribe-s-epics-cite-the-steward-ad-they-mean-and-its-skill-test-and-description-are-corrected`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Scribe's suites pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 39. Ledger key `39-1-scribe-s-epics-cite-the-steward-ad-they-mean-and-its-skill-test-and-description-are-corrected`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the compiled skill was edited by hand, not rebuilt: the frontmatter `description` (and, where named, the [MANUAL] notes), with a Carry note in the skill's `skill-brief.yaml` so the next `skf-update-skill` run keeps the change. No compiled section moved, so every citation still holds.

## Criteria (Story 39.1)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S42, S59, S60 fixed,
So that the text and the code say what is true.


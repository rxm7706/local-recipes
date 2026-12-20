---
title: "130.2: Marshal's skill and glossary say what the challenge and the harness flag do"
type: chore
ticket: 2
created: '2026-11-28'
status: done
difficulty: 'small'
story: 130-2-marshal-s-skill-and-glossary-say-what-the-challenge-and-the-harness-flag-do
spec: spec-pyforge-marshal
surface:
  - .claude/skills/pyforge-marshal/**
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/glossary.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-130-2-marshal-s-skill-and-glossary-say-what-the-challenge-and-the-harness-flag-do.md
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

**Problem:** EGM sample finding(s) S25, S28, S29, S30 (2026-11-28, accepted by the operator the same day): the skill omits that drift refuses a spin-session model and what `challenge resolve` records, its description names verbs the body does not centre on, and the glossary never glosses `--harness`.

**Approach:** the [MANUAL] notes, the description (and the brief that keeps it) and the glossary are corrected by hand. Each finding is re-verified against the tree before it is fixed.

Ledger key: `130-2-marshal-s-skill-and-glossary-say-what-the-challenge-and-the-harness-flag-do`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-298 (realized, no text change).

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** The marshal skill's meta-tests pass and no compiled section moves.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 130. Ledger key `130-2-marshal-s-skill-and-glossary-say-what-the-challenge-and-the-harness-flag-do`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the compiled skill was edited by hand, not rebuilt: the frontmatter `description` (and, where named, the [MANUAL] notes), with a Carry note in the skill's `skill-brief.yaml` so the next `skf-update-skill` run keeps the change. No compiled section moved, so every citation still holds.

## Criteria from v6 epics.md (Story 130.2)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S25, S28, S29, S30 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-298 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/pyforge-marshal/**`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/glossary.md`
**Spec:** `planning-artifacts/specs/spec-130-2-marshal-s-skill-and-glossary-say-what-the-challenge-and-the-harness-flag-do.md`
**Given** the skill omits that drift refuses a spin-session model and what `challenge resolve` records, its description names verbs the body does not centre on, and the glossary never glosses `--harness`
**When** the [MANUAL] notes, the description (and the brief that keeps it) and the glossary are corrected by hand
**Then** the marshal skill's meta-tests pass and no compiled section moves
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

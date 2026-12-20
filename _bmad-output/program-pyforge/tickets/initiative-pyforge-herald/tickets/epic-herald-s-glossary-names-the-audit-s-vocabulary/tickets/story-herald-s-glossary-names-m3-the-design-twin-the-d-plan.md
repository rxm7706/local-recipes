---
title: "65.1: Herald's glossary names M3, the design twin, the dev overlay and the token stream"
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream
spec: spec-pyforge-herald
surface:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/glossary.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream.md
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

**Problem:** EGM sample finding(s) S15 (2026-11-28, accepted by the operator the same day): the glossary lacks M3, design twin, dev overlay and token stream, and nothing maps the HER-M-*/HER-D-* ids to the 2026-11-01 audit research file.

**Approach:** pointer lines and the id mapping are added. Each finding is re-verified against the tree before it is fixed.

Ledger key: `65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Herald's suites pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-herald pyforge-herald-test` and `pixi run -e pyforge-herald pyforge-herald-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 65. Ledger key `65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".

## Criteria from v6 epics.md (Story 65.1)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S15 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/glossary.md`
**Spec:** `planning-artifacts/specs/spec-65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream.md`
**Given** the glossary lacks M3, design twin, dev overlay and token stream, and nothing maps the HER-M-*/HER-D-* ids to the 2026-11-01 audit research file
**When** pointer lines and the id mapping are added
**Then** herald's suites pass
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

---
title: "150.1: Steward's skill test checks each citation's line, and its description welcomes the persona"
type: 'chore'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'small'
story: 150-1-steward-s-skill-test-checks-each-citation-s-line-and-its-description-welcomes-the-persona
spec: spec-pyforge-steward
surface:
  - .claude/skills/pyforge-steward/**
  - .claude/skills/.export-manifest.json
  - .claude/skills/export-skill-result-latest.json
  - AGENTS.md
  - src/shared/packages/pyforge-steward/tests/**
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-150-1-steward-s-skill-test-checks-each-citation-s-line-and-its-description-welcomes-the-persona.md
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

**Problem:** EGM sample finding(s) S59, S60 (2026-11-28, accepted by the operator the same day): the skill test checks only that a provenance line is in range, and the description reads as telling the persona not to use the skill.

**Approach:** the test checks the export name at its line and the description says the persona consults the skill. Each finding is re-verified against the tree before it is fixed.

Ledger key: `150-1-steward-s-skill-test-checks-each-citation-s-line-and-its-description-welcomes-the-persona`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Steward's suites pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 150. Ledger key `150-1-steward-s-skill-test-checks-each-citation-s-line-and-its-description-welcomes-the-persona`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the strengthened test (S59) failed on the live skill, built at `2e2ceaba98`: 21 provenance exports and 27 anchors in `cli.py`, `machine.py` and `preflight_verify.py` sat on wrong lines. The skill was rebuilt with `skf-update-skill` and exported as pyforge-steward 0.1.3 (0 of 86 entries and 0 of 101 anchors off), keeping the S60 description through a Carry note in the brief. Surface gains the AGENTS.md SKF block and the export files.

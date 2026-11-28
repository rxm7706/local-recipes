---
title: "49.1: Mason's skill shows the environment and the credentials its commands need, and its test checks each citation's line"
type: 'chore'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'small'
story: 49-1-mason-s-skill-shows-the-environment-and-the-credentials-its-commands-need-and-its-test-checks-each-citation-s-line
spec: spec-pyforge-mason
surface:
  - .claude/skills/pyforge-mason/**
  - src/shared/packages/pyforge-mason/tests/**
  - _bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-49-1-mason-s-skill-shows-the-environment-and-the-credentials-its-commands-need-and-its-test-checks-each-citation-s-line.md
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

**Problem:** EGM sample finding(s) S40, S59 (2026-11-28, accepted by the operator the same day): the Quick Start runs bare `pyforge mason`, nothing names the credentials `ship` and `submit` need, and the skill test checks only that a provenance line is in range.

**Approach:** the Quick Start runs through `pixi run -e pyforge-guild`, a [MANUAL] note names the credentials, and the test checks each export name at its line. Each finding is re-verified against the tree before it is fixed.

Ledger key: `49-1-mason-s-skill-shows-the-environment-and-the-credentials-its-commands-need-and-its-test-checks-each-citation-s-line`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- no capability text moves.

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Mason's suites pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-mason pyforge-mason-test` and `pixi run -e pyforge-mason pyforge-mason-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-mason.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 49. Ledger key `49-1-mason-s-skill-shows-the-environment-and-the-credentials-its-commands-need-and-its-test-checks-each-citation-s-line`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build): the Quick Start runs through `pixi run -e pyforge-mason`, not `-e pyforge-guild` as the finding's fix said: under `pyforge-guild`, `pyforge mason self-check` lists `recipe` among its unavailable verbs (the guild env lacks `conda_forge_metadata`). The [MANUAL] credentials note and the Quick Start are hand edits; the brief's Carry note keeps the Quick Start through a rebuild.

## Review findings (round 1, 2026-11-28)

- **Minor.** The `-e pyforge-mason` choice was not recorded, and the title lost its apostrophes. Both fixed (Spec Change Log above; frontmatter title).

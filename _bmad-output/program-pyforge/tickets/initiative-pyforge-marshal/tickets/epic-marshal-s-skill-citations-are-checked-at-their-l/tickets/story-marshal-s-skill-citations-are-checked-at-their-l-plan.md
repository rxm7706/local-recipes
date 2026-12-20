---
title: "131.1: Marshal's skill citations are checked at their lines"
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 131-1-marshal-s-skill-citations-are-checked-at-their-lines
spec: spec-pyforge-marshal
surface:
  - .claude/skills/pyforge-marshal/**
  - src/shared/packages/pyforge-marshal/tests/meta/**
  - .claude/skills/.export-manifest.json
  - .claude/skills/export-skill-result-latest.json
  - AGENTS.md
  - docs/reference/skills-catalog.md
  - docs/reference/bmad-estate-llms-full.md
  - docs/map.yaml
  - .github/workflows/pyforge-station-tests.yml
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/marshal-policy.toml
  - src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-131-1-marshal-s-skill-citations-are-checked-at-their-lines.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - .claude/memory/feedback/running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding S59's fix (PR #2453) made the warden, steward, mason and scribe skill tests check each
provenance export name at its `source_line` and each `[AST:…]` anchor on a `def` or `class`; it found 48 stale
citations in the steward skill. Marshal's skill test still checks only that a line is in range.

**Approach:** Strengthen marshal's skill test the same way. Where it fails on the live skill, rebuild the skill with
`skf-update-skill` from the module copy and export it, bumping its version and moving every pin of its versioned path;
regenerate the skills catalog (and the BMAD-estate page, which here came out unchanged: it carries no skill version).

Ledger key: `131-1-marshal-s-skill-citations-are-checked-at-their-lines`. Type / Effort / Deps: chore / M / none.

### Living CAP citations

- No capability text moves.

## Boundaries & Constraints

**Never:** weaken the test; lose a [MANUAL] block or a Carry-noted hand edit.

</intent-contract>

## Acceptance Criteria

- **AC1 — The stricter test passes.** `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` exit 0, with the export-name and anchor checks in the skill test.
- **AC2 — The surfaces agree.** `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta -q` and `pixi run -e pyforge-guild bmad-estate-check` exit 0.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry on the skill's citations.
- Epic: Epic 131. Ledger key `131-1-marshal-s-skill-citations-are-checked-at-their-lines`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "Yes, one PR".

## Review findings (round 1, 2026-11-28)

- Pass. Minors fixed: the surface list now names the files the rebuild touched (`docs/map.yaml`, and for marshal the moved pins in the station-tests workflow, `marshal-policy.toml` and scribe's parity test), and the Approach says the BMAD-estate page came out unchanged.

## Criteria from v6 epics.md (Story 131.1)

As an agent reading the marshal station skill,
I want its test to check each citation at its line, and the skill rebuilt where it drifted,
So that a cited line is the line the skill means.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/pyforge-marshal/**`, `src/shared/packages/pyforge-marshal/tests/meta/**`, the files that pin the skill's versioned path, `.claude/skills/.export-manifest.json`, the SKF block of `AGENTS.md`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`
**Spec:** `planning-artifacts/specs/spec-131-1-marshal-s-skill-citations-are-checked-at-their-lines.md`
**Given** the skill test checks only that a provenance line is in range
**When** it also checks each export name at its `source_line` and each `[AST:…]` anchor on a `def` or `class`, and the skill is rebuilt with `skf-update-skill` where that check finds drift
**Then** the stricter test passes on the live skill
**And** the station's suites, scribe's instruction-surface parity test and `bmad-estate-check` pass
**Status:** done

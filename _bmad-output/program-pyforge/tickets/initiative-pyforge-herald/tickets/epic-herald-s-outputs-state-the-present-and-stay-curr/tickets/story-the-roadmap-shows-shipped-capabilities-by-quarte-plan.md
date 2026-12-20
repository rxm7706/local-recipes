---
title: '67.8: The roadmap shows shipped capabilities by quarter and what is next, from repository data'
type: chore
ticket: 8
created: '2026-11-28'
status: done
story: 67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/docs_roadmap.py'
  - 'docs/reference/roadmap.md'
  - 'pixi.toml'
  - 'docs-site/src/pages/status/**'
  - 'docs-site/src/lib/status.ts'
  - 'docs-site/scripts/verify_claims.py'
  - 'docs-site/src/content/dossier/dossier.yml'
  - 'docs-site/**'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Nothing shows the fleet's progression or plan, and the one roadmap deck was typed by hand and never built.

**Approach:** Generate one registered roadmap page from CAP markers and ledgers, show it on `/status/` and in the dossier, and generate a roadmap deck from the same data.

Ledger key: `67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data`. Type / Effort / Deps: docs / L / S-67.7. Flag: none (`spec-feature-flag-governance` Q1: documentation, counted at build from data the build already reads).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28).
- FR-16.2 ← HERALD-CAP-65.
- pyforge-herald:AD-23.

## Boundaries & Constraints

**Always:**
- Generate every figure from tracked files; the page is never hand-edited.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never add a second roadmap page or a hand-kept roadmap.
- Never type a count.
- Never edit `docs/map.yaml` here: spec-pyforge-doctor Story 74.2 registers the row.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** no page shows what shipped by quarter or what comes next, and the never-built six-quarter-roadmap deck was typed by hand
**When** `scripts/docs_roadmap.py` generates one docs page, `docs/reference/roadmap.md`: the capabilities shipped per quarter from each Spec's `(shipped <date>)` markers, beside now, next and blocked from the tracked ledgers and the `ready` capabilities; `/status/` and the dossier's campaign verbs show it, and a roadmap deck is generated from the same data
**Then** every figure is counted at build, and the history test exempts only this progression
**And** the page is registered in `docs/map.yaml` as `kind: generated` naming its generator (the row is spec-pyforge-doctor Story 74.2's), doctor's `docs-currency` passes on it (spec-pyforge-doctor:DOCTOR-CAP-84), the dossier's `asserts:` still resolve true and `pages-check` passes

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/docs_roadmap.py --check` -- expected: exit 0
- `pixi run -e pyforge-guild docs-currency-check` -- expected: exit 0
- `pixi run -e site pages-check` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.8. Ledger key `67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.8)

As the operator and a newcomer to the fleet,
I want one roadmap that shows progression and plan from the repository,
So that the plan and what shipped are read from the ledgers and Specs, never typed.

**Type:** docs • **Effort:** L • **Deps:** S-67.7 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28); FR-16.2 ← HERALD-CAP-65; pyforge-herald:AD-23
**Flag:** none (`spec-feature-flag-governance` Q1: documentation, counted at build from data the build already reads)
**Surface:** `scripts/docs_roadmap.py`, `docs/reference/roadmap.md`, `pixi.toml` (its `docs-roadmap` task), `docs-site/src/pages/status/**`, `docs-site/src/lib/status.ts`, `docs-site/scripts/verify_claims.py`, `docs-site/src/content/dossier/dossier.yml`, `docs-site/**` (the generated roadmap deck), `src/shared/packages/pyforge-herald/tests/**`
**Spec:** `planning-artifacts/specs/spec-67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data.md`
**Given** no page shows what shipped by quarter or what comes next, and the never-built six-quarter-roadmap deck was typed by hand
**When** `scripts/docs_roadmap.py` generates one docs page, `docs/reference/roadmap.md`: the capabilities shipped per quarter from each Spec's `(shipped <date>)` markers, beside now, next and blocked from the tracked ledgers and the `ready` capabilities; `/status/` and the dossier's campaign verbs show it, and a roadmap deck is generated from the same data
**Then** every figure is counted at build, and the history test exempts only this progression
**And** the page is registered in `docs/map.yaml` as `kind: generated` naming its generator (the row is spec-pyforge-doctor Story 74.2's), doctor's `docs-currency` passes on it (spec-pyforge-doctor:DOCTOR-CAP-84), the dossier's `asserts:` still resolve true and `pages-check` passes
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-55` (FR-16.2). Restored on the evidence of `archive-v6/epics.md` line 3282, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65 (minted 2026-11-28); FR-16.2 ← CAP-65; pyforge-herald:AD-23

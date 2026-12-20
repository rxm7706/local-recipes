---
title: '67.2: Five decks retire to archive/presentations/'
type: chore
ticket: 2
created: '2026-11-28'
status: done
story: 67-2-five-decks-retire-to-archive-presentations
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/deckcraft/**'
  - 'presentations/presenton-pixi-image/**'
  - 'presentations/unity-data-stack/**'
  - 'presentations/wasm-analytics-stack/**'
  - 'presentations/six-quarter-roadmap/**'
  - 'archive/presentations/**'
  - 'presentations/README.md'
  - '.gitignore'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - 'tests/durations/pyforge-herald.json'
  - 'docs-site/**'
  - '_bmad-output/PROJECTS.md'
  - '_bmad-output/EXEMPLAR-STANDARD.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-2-five-decks-retire-to-archive-presentations.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Five decks under `presentations/` belong to no station and are not kept current, yet the code, tests and docs that read the family name them.

**Approach:** Update every reader, then `git mv` each deck to `archive/presentations/<slug>/`.

Ledger key: `67-2-five-decks-retire-to-archive-presentations`. Type / Effort / Deps: chore / M / — (cross-station: marshal Story 132.1, same PR: `scripts/fleet_scan.py` stops mapping and scoring the five). Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-23 (amended 2026-11-28).
- FR-16.5 ← HERALD-CAP-1, HERALD-CAP-30.
- pyforge-herald:AD-4 (amended).

## Boundaries & Constraints

**Always:**
- Move by `git mv`, so `archive/X` was `X`.
- Update each reader in the same story, before the move.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never delete a retired deck outright.
- Never edit `scripts/fleet_scan.py` here: marshal Story 132.1 carries it.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** five decks under `presentations/` belong to no station (deckcraft, presenton-pixi-image, unity-data-stack, wasm-analytics-stack and six-quarter-roadmap), and herald's code, tests and docs read them by name
**When** every reader `git grep` finds is updated first and each deck moves to `archive/presentations/<slug>/` by `git mv` (CHAIN-STANDARD § 11)
**Then** `presentations/` holds none of the five, `git ls-files archive/presentations` lists each, and herald's suites pass
**And** no page, poster or test types the family's deck count

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0
- `git ls-files archive/presentations` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.2. Ledger key `67-2-five-decks-retire-to-archive-presentations`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: implemented. The five decks moved to `archive/presentations/<slug>/` (195 tracked paths); readers updated: `presentations/README.md`, `docs-site/src/content/site.yml`, `tests/durations/pyforge-herald.json`, and `test_pptx_native_live_decks.py` (its typed count of 15 Marp decks became a non-empty assertion). Herald's two suites, the doctor pitch-roster test and the CFE `test_dashboard_resolve_project.py` pass; status `in-review`.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.2)

As a reader of the deck family,
I want the decks no station carries out of `presentations/`,
So that every deck the family lists is one someone keeps current.

**Type:** chore • **Effort:** M • **Deps:** — (cross-station: marshal Story 132.1, same PR: `scripts/fleet_scan.py` stops mapping and scoring the five) • **FR/AD:** spec-pyforge-herald HERALD-CAP-23 (amended 2026-11-28); FR-16.5 ← HERALD-CAP-1, HERALD-CAP-30; pyforge-herald:AD-4 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `presentations/{deckcraft,presenton-pixi-image,unity-data-stack,wasm-analytics-stack,six-quarter-roadmap}/**`, `archive/presentations/**`, `presentations/README.md`, `.gitignore`, `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py`, `src/shared/packages/pyforge-herald/tests/**`, `tests/durations/pyforge-herald.json`, `docs-site/**`, `_bmad-output/PROJECTS.md`, `_bmad-output/EXEMPLAR-STANDARD.md`
**Spec:** `planning-artifacts/specs/spec-67-2-five-decks-retire-to-archive-presentations.md`
**Given** five decks under `presentations/` belong to no station (deckcraft, presenton-pixi-image, unity-data-stack, wasm-analytics-stack and six-quarter-roadmap), and herald's code, tests and docs read them by name
**When** every reader `git grep` finds is updated first and each deck moves to `archive/presentations/<slug>/` by `git mv` (CHAIN-STANDARD § 11)
**Then** `presentations/` holds none of the five, `git ls-files archive/presentations` lists each, and herald's suites pass
**And** no page, poster or test types the family's deck count
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-58` (FR-16.5). Restored on the evidence of `archive-v6/epics.md` line 3186, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-23 (amended 2026-11-28); FR-16.5 ← CAP-1, CAP-30; pyforge-herald:AD-4 (amended)

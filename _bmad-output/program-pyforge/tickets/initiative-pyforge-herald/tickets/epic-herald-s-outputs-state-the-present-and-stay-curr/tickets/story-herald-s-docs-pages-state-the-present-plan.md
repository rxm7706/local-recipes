---
title: '67.9: Herald''s docs pages state the present'
type: chore
ticket: 9
created: '2026-11-28'
status: done
story: 67-9-herald-s-docs-pages-state-the-present
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'docs/how-to/presentation-deck.md'
  - 'docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md'
  - 'docs/how-to/run-herald-live-backend-locally.md'
  - 'docs/how-to/record-progress-claims-and-notices-with-herald.md'
  - 'docs/how-to/troubleshoot-herald-moments.md'
  - 'docs/reference/herald-web-dashboard.md'
  - 'docs/reference/herald-webhook-endpoint.md'
  - 'docs/explanation/herald-four-moments.md'
  - 'docs-site/README.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-9-herald-s-docs-pages-state-the-present.md'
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

**Problem:** Herald's docs pages teach the retiring Design round trip and tell dated history.

**Approach:** Re-read each page against the tree and rewrite it to the present and the repository-first workflow.

Ledger key: `67-9-herald-s-docs-pages-state-the-present`. Type / Effort / Deps: docs / M / S-67.3, S-67.4, S-67.5. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28).
- FR-16.1 ← HERALD-CAP-65.
- FR-16.3, FR-16.4 ← HERALD-CAP-66.
- no AD moves.
- co-governed by spec-pyforge-doctor:DOCTOR-CAP-84.

## Boundaries & Constraints

**Always:**
- Check each claim against the tree on the day of the rewrite.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never cite a path that the bridge's retirement deleted.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** herald's docs pages teach the Design seed and pull, name retired verbs and tell dated history, and `presentation-deck.md` round-trips decks through the `claude-design` MCP server
**When** each page is re-read against the tree and rewritten to the present, `presentation-deck.md` to the repository-first workflow (author in the repository, the refresh run, the check, the operator's publish)
**Then** `test_deck_history.py` passes for each page, doctor's `docs-currency` passes on the eight `docs/map.yaml` registers (spec-pyforge-doctor:DOCTOR-CAP-84), and doctor's deck-currency source passes on `docs-site/README.md` (spec-pyforge-doctor:DOCTOR-CAP-101)
**And** each page's `verified:` and `sources:` stamps name the files it was checked against

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0
- `pixi run -e pyforge-guild docs-currency-check` -- expected: exit 0
- `pixi run -e site pages-check` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.9. Ledger key `67-9-herald-s-docs-pages-state-the-present`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.9)

As a reader of herald's docs,
I want herald's docs pages to say what the tree does today,
So that a how-to never sends a reader to a retired verb or a Design round trip.

**Type:** docs • **Effort:** M • **Deps:** S-67.3, S-67.4, S-67.5 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; FR-16.3, FR-16.4 ← HERALD-CAP-66; no AD moves; co-governed by spec-pyforge-doctor:DOCTOR-CAP-84
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `docs/how-to/presentation-deck.md`, `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md`, `docs/how-to/run-herald-live-backend-locally.md`, `docs/how-to/record-progress-claims-and-notices-with-herald.md`, `docs/how-to/troubleshoot-herald-moments.md`, `docs/reference/herald-web-dashboard.md`, `docs/reference/herald-webhook-endpoint.md`, `docs/explanation/herald-four-moments.md`, `docs-site/README.md`
**Spec:** `planning-artifacts/specs/spec-67-9-herald-s-docs-pages-state-the-present.md`
**Given** herald's docs pages teach the Design seed and pull, name retired verbs and tell dated history, and `presentation-deck.md` round-trips decks through the `claude-design` MCP server
**When** each page is re-read against the tree and rewritten to the present, `presentation-deck.md` to the repository-first workflow (author in the repository, the refresh run, the check, the operator's publish)
**Then** `test_deck_history.py` passes for each page, doctor's `docs-currency` passes on the eight `docs/map.yaml` registers (spec-pyforge-doctor:DOCTOR-CAP-84), and doctor's deck-currency source passes on `docs-site/README.md` (spec-pyforge-doctor:DOCTOR-CAP-101)
**And** each page's `verified:` and `sources:` stamps name the files it was checked against
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1), `HERALD-REQ-56` (FR-16.3) and `HERALD-REQ-57` (FR-16.4). Restored on the evidence of `archive-v6/epics.md` line 3298, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.3, FR-16.4 ← CAP-66; no AD moves; co-governed by spec-pyforge-doctor:CAP-84

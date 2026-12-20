---
title: '67.1: The Design-only files herald keeps land in the repository'
type: chore
ticket: 1
created: '2026-11-28'
status: done
story: 67-1-the-design-only-files-herald-keeps-land-in-the-repository
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/pyforge-warden/project/Warden Deck.dc.html'
  - 'presentations/_design-systems/*/assets/**'
  - 'presentations/_design-systems/_generator/**'
  - 'presentations/agentic-sdlc/UPDATE-PLAN.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-1-the-design-only-files-herald-keeps-land-in-the-repository.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Standalone Claude Design closes on 2026-12-14. The 2026-11-28 backup found files that exist in no git history, and herald keeps some of them: a newer Warden deck draft, four design-system photos, the generator scripts that build the Design System artifacts from the repository mirror, and agentic-sdlc's update plan.

**Approach:** Land exactly those files, each audited for secrets and cleaned of local user names, the Warden draft replacing the tracked copy. Nothing else moves.

Ledger key: `67-1-the-design-only-files-herald-keeps-land-in-the-repository`. Type / Effort / Deps: chore / M / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-1, HERALD-CAP-30 (amended 2026-11-28).
- FR-16.5 ← HERALD-CAP-1, HERALD-CAP-30.
- pyforge-herald:AD-1 (amended).

## Boundaries & Constraints

**Always:**
- Run the secret audit on the staged diff before the commit; the repository is public.
- Remove local user names and e-mail-like strings from every landed text file.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never land a file under `archive/` here, and never land an image beyond the four design-system photos.
- Never edit `presentations/llm-knowledge-bases/README.md`: scribe Story 40.1 owns that wording.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** the files herald keeps from the 2026-11-28 Design backup exist in no git history: the Warden deck draft newer than the tracked `Warden Deck.dc.html`, four design-system photos, the design-system generator scripts and agentic-sdlc's `UPDATE-PLAN.md`
**When** they land after a staged-diff secret audit with local user names and e-mail-like strings removed, the Warden draft replacing the tracked copy
**Then** each path is tracked and equals the fetched copy apart from the removed names, and the generator regenerates each Design System artifact's sources from the mirror
**And** no deck moves, and no `pixi.toml`, code or test changes in this story

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-steward pyforge steward keys audit --secrets "presentations/pyforge-warden/project/Warden Deck.dc.html"` -- expected: exit 0
- `pixi run -e pyforge-steward pyforge steward keys audit --secrets presentations/_design-systems` -- expected: exit 0
- `pixi run -e pyforge-steward pyforge steward keys audit --secrets presentations/agentic-sdlc/UPDATE-PLAN.md` -- expected: exit 0 (the audit takes one path per run)
- `git ls-files 'presentations/_design-systems/*/assets/*' 'presentations/agentic-sdlc/UPDATE-PLAN.md'` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.1. Ledger key `67-1-the-design-only-files-herald-keeps-land-in-the-repository`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: scope widened on the operator's ruling of the same day ("Land them"): the three Design System artifacts' published project/ trees land under presentations/_design-systems/<name>/artifact/ (text only; photos stay in assets/), because the generator alone rebuilds only part of each artifact (Modernist 9/33, Broadsheet 7/39, Nocturne 21/41).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.1)

As an operator who keeps the decks after Claude Design closes,
I want the Design-only files herald keeps to be tracked in the repository,
So that nothing herald needs is lost when standalone Claude Design closes on 2026-12-14.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald HERALD-CAP-1, HERALD-CAP-30 (amended 2026-11-28); FR-16.5 ← HERALD-CAP-1, HERALD-CAP-30; pyforge-herald:AD-1 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `presentations/pyforge-warden/project/Warden Deck.dc.html`, `presentations/_design-systems/*/assets/**`, `presentations/_design-systems/_generator/**`, `presentations/agentic-sdlc/UPDATE-PLAN.md`
**Spec:** `planning-artifacts/specs/spec-67-1-the-design-only-files-herald-keeps-land-in-the-repository.md`
**Given** the files herald keeps from the 2026-11-28 Design backup exist in no git history: the Warden deck draft newer than the tracked `Warden Deck.dc.html`, four design-system photos, the design-system generator scripts and agentic-sdlc's `UPDATE-PLAN.md`
**When** they land after a staged-diff secret audit with local user names and e-mail-like strings removed, the Warden draft replacing the tracked copy
**Then** each path is tracked and equals the fetched copy apart from the removed names, and the generator regenerates each Design System artifact's sources from the mirror
**And** no deck moves, and no `pixi.toml`, code or test changes in this story
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-58` (FR-16.5). Restored on the evidence of `archive-v6/epics.md` line 3170, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-1, CAP-30 (amended 2026-11-28); FR-16.5 ← CAP-1, CAP-30; pyforge-herald:AD-1 (amended)

---
title: "69.2: Each published infographic has a History page on the site"
type: feature
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 69-2-each-published-infographic-has-a-history-page-on-the-site
spec: spec-pyforge-herald
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
warnings: []
deferred: []
declared_low_risk: false
flag:
  key: pyforge.herald.deck_history
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: 'the Pages build writes no History page and no History link, and herald deck history refuses with exit 2'
  cleanup: '90 days after the flag is on in every environment, by 2027-02-27 (on_everywhere 2026-11-29 + 90 days); herald files the removal story'
---

<intent-contract>

## Intent

**Problem:** an older version of a deck's poster, deck or exports exists only in git; GitHub shows it as raw text, and Pages serves the newest build only (its deploy artifacts expire after 14 days). The operator asked to view or download an older version, for example the genesis infographic.

**Approach:** see Epic 69's Story 69.2 in `epics.md` for the Given/When/Then and the surface; spec-pyforge-herald HERALD-CAP-67 and PRD FR-16.7 for the contract. Behind `pyforge.herald.deck_history` (on in every environment from landing; cleanup by 2027-02-27).

## Boundaries & Constraints

**Always:** git is the history; read it through `pyforge.core.process` (herald) or at build time (Pages); keep the current outputs present-tense (HERALD-CAP-65).

**Never:** copy an older version into the tracked tree; add a subprocess call site outside `pyforge.core.process`.

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` and `pyforge-herald-live-test` -- expected: exit 0.
- `pixi run -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/meta/test_poster_history.py -q` -- expected: exit 0; it judges the built site with `PYFORGE_DECK_HISTORY` 0 and 1.
- `pixi run -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/unit/test_history.py -q -k follow_the_flag_state` -- expected: exit 0; with `pyforge.herald.deck_history` on and off, the Guild step exports `PYFORGE_DECK_HISTORY` 1 and 0 to the Pages build.
- `pixi run -e pyforge-guild flag-gate-check` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "every version of a deck stays reachable" and the operator's rulings of the same date ("add to this pr itself", "Both", "Approve the render").
- 2026-11-29: review findings fixed. (1) The jobs that build the History pages, the Pages build and the herald live-test job, check out every commit and tree and no blob (`fetch-depth: 0`, `filter: blob:none`; the live job had two commits, so its History tests met a shallow clone); a blobless clone is not shallow, and `git show` fetches an older poster's blob from the promisor remote. On a shallow checkout the History tests now fail naming the checkout. (2) `poster-history.ts` stops `git log --follow` where the poster's path leaves its deck folder or stops being the same output (`sameOutput`, the CLI's `same_output`), so a poster moved in from another deck lists only its versions in its own deck. (3) The log is read NUL-separated (`-z`), with literal pathspecs and no signature lines, so a path git would C-quote (a `"`, `\`, tab or newline) reaches `git show` whole. (4) The `pages.yml` comments state the new checkout and its cost.
- 2026-11-29: done. The review's findings on this story (a shallow CI checkout under the History build, a rename followed into another deck, paths read without `-z`, a stale workflow comment) are fixed as the line above records; herald's package and live suites, `pages-check` with the history flag on, steward's workflow tests and `lint-types` exit 0.
- 2026-11-29: the Verification names the test that runs `pyforge.herald.deck_history` in both states (`test_history.py`'s `flag_states` test, added at the close-out), as flag-gate-check asks of a done flagged story.

## Criteria from v6 epics.md (Story 69.2)

As a reader of the Pages site,
I want each infographic to link to its History, where every committed version of the poster renders and downloads,
So that I can open an older genesis infographic from the site itself.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald HERALD-CAP-67 (minted 2026-11-29); FR-16.7 ← HERALD-CAP-67; no AD moves
**Flag:** `pyforge.herald.deck_history` (the same switch as Story 69.1, read by the Pages build through the site's flag export)
**Surface:** the Pages build that publishes `herald/infographics/` (the docs-site generator and its tests), `.github/workflows/pages.yml` (full history for the build checkout), `docs/how-to/presentation-deck.md` (the section on older versions)
**Spec:** `planning-artifacts/specs/spec-69-2-each-published-infographic-has-a-history-page-on-the-site.md`
**Given** the gallery's infographics (`docs-site/src/content/site.yml` § include) and their posters' git history
**When** the Pages build runs with the flag on
**Then** it writes `herald/infographics/history/<slug>/index.html` listing every committed version of the poster, newest first, each with a rendered page and a download link, and each infographic page links to its History
**And** with the flag off no history page is built and no link appears; the how-to names the verb, the History pages and the Claude Artifact versions recorded in `published.json`
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-60` (FR-16.7). Restored on the evidence of `archive-v6/epics.md` line 3546, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-67 (minted 2026-11-29); FR-16.7 ← CAP-67; no AD moves

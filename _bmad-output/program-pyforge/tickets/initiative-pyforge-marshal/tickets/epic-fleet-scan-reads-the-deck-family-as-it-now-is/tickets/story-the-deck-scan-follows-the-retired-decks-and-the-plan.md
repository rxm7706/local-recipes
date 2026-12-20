---
title: "132.1: The deck scan follows the retired decks and the Design head's retirement"
type: bugfix
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'easy'
story: 132-1-the-deck-scan-follows-the-retired-decks-and-the-design-head-s-retirement
spec: spec-pyforge-marshal
surface:
  - scripts/fleet_scan.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-testing-charter/.memlog.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/.memlog.md
  - scripts/.spec-surface-baseline.json
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-132-1-the-deck-scan-follows-the-retired-decks-and-the-design-head-s-retirement.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py
  - .claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `scripts/fleet_scan.py`'s `scan_pitch()` scores each directory under `presentations/` on six artifacts, and its `infographic` artifact is present only when a `- Infographic.dc.html` head, an Infographic Deck and a standalone poster all exist. Herald's Epic 67 retires the Design-wrapped head and moves five decks (presenton-pixi-image, unity-data-stack, wasm-analytics-stack, six-quarter-roadmap, deckcraft) to `archive/presentations/`. Left alone, every deck would score 5/6 the day its head is deleted, and `_NOT_A_DECK` would name `six-quarter-roadmap`, a directory that no longer exists. CHAIN-STANDARD § 11 says readers follow the move: this story updates the reader before herald Story 67.2 moves a deck.

**Approach:** three edits and one test file, nothing else.

- **The infographic check.** In `scan_pitch()`, `have["infographic"]` becomes the Infographic Deck and the standalone poster (`any("Infographic Deck" in n ...) and any("Infographic standalone" in n ...)`); the `- Infographic.dc.html` clause goes. `_PITCH_CHECK`, `DECK_FAMILY` and the card shape (`n`, `of` = 6) do not move.
- **The roster.** `_NOT_A_DECK` drops `six-quarter-roadmap` and keeps `_design-systems` and `llm-knowledge-bases`; the comment above it names those two. `scan_pitch()` reads `presentations/` only, so the five retired decks leave the scan by moving, with no name in the code.
- **The project answers stay.** `_PROJECT_OVERRIDES` (`presenton-pixi-image`, `wasm-analytics-stack`, `unity-data-stack`, `pyforge-genesis`), `FLEET_LABELS`, `FLEET_UX`, `FLEET_NA` and the campaign rosters name absorbed projects, not decks; touch none of them.
- **The doctor roster test** (`test_fleet_scan_pitch_roster.py`): `_NON_PIPELINE_TWINS` becomes `{"_design-systems", "llm-knowledge-bases"}` and its docstring says why; add a synthetic-tree case (monkeypatch `REPO_ROOT`, as `.claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py` does) with a deck whose only missing file is the head (it scores 6/6) and a deck placed under `archive/presentations/` (never a card).

Ledger key: `132-1-the-deck-scan-follows-the-retired-decks-and-the-design-head-s-retirement`. Type / Effort / Deps: fix / S / none; herald Story 67.2's `git mv` of the five decks depends on this story.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-60 (amended 2026-11-28 by memlog decision and capability entries, rendered): the fleet view reads the deck family as the tree holds it; its success names the roster test's command and both exit codes.
- `spec-pyforge-marshal` MARSHL-CAP-80 to MARSHL-CAP-83 (project resolution; shipped, no text change).
- `spec-pyforge-testing-charter` and `spec-pyforge-doctor` govern `scripts/fleet_scan.py` and the roster test as surface only; no capability text of either moves.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none. No AD moves; no FR cites MARSHL-CAP-60.

## Boundaries & Constraints

**Always:**
- Keep the change order-independent: it must be green on a tree that still holds the five decks and their heads (before herald Story 67.2) and on one that holds neither (after). Nothing here asserts where a directory sits; the retired decks leaving `presentations/` is Story 67.2's acceptance.
- Append the surface reconcile to the memlog of every Spec that governs a moved file (`spec-pyforge-marshal`, `spec-pyforge-testing-charter` for `scripts/fleet_scan.py`; `spec-pyforge-doctor` for the roster test) before the scoped stamps, from a clean tree, after `git add`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never edit `_PROJECT_OVERRIDES` or `.claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py`.
- Never name a retired deck in `scan_pitch()` or its constants; never make the scan read `archive/presentations/`.
- Never move a deck, delete a head file or edit `presentations/**`: that is herald's Epic 67.
- Never add a flag, a capability or an architecture decision.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Deck with no head | `presentations/<slug>/project/` holds the prototype, Executive Summary, Infographic Deck and Infographic standalone, plus the marp and pptx files | `have["infographic"]` true; `n == of == 6` | No error expected |
| Deck still carrying a head | the same deck plus `<Name> - Infographic.dc.html` | scores the same 6/6 (the head is neither required nor penalized) | No error expected |
| Infographic Deck missing | head and standalone present, no Infographic Deck | `have["infographic"]` false | No error expected |
| Archived deck | a deck directory under `archive/presentations/<slug>/` | never a card in `scan_pitch()` | No error expected |
| Non-pipeline twins | `_design-systems/`, `llm-knowledge-bases/` under `presentations/` | never a card; `_NOT_A_DECK` holds both | No error expected |

</intent-contract>

## Code Map

- `scripts/fleet_scan.py` -- `scan_pitch()` (the `have` dict), `_PITCH_CHECK`, `_NOT_A_DECK` and the comment above them; `DECK_FAMILY` and `FLEET_SUBSCORE` (read, not edited); `_PROJECT_OVERRIDES` (read, not edited).
- `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py` -- the two existing live-tree cases and the loader (`board._load_foreign_module`).
- `.claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py` -- pins the four project overrides; read, not edited.

## Tasks & Acceptance

**Execution:**
- `scripts/fleet_scan.py` -- drop the `- Infographic.dc.html` clause from `have["infographic"]`; drop `six-quarter-roadmap` from `_NOT_A_DECK` and rewrite the comment above it for the two names left -- the retired head and the retired deck leave the scan.
- `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py` -- shrink `_NON_PIPELINE_TWINS`, update the docstring, add the synthetic-tree cases of the matrix -- proves the head is not required and archive is never read.
- the three Specs' memlogs -- append the surface reconcile naming `scripts/fleet_scan.py` (marshal, testing charter) and the roster test (doctor), then the scoped stamps for exactly those three Specs -- a stamp alone launders drift.
- before and after, record `scan_pitch()` and `scan_fleet({}, scan_pitch())` read through `board._load_foreign_module` (a throwaway script in the scratchpad): each difference must be explained by a retired deck or a deleted head, and is written in the Spec Change Log.

**Acceptance Criteria:**
- Given the five decks and their heads are still in the tree, when the story's tests run, then they pass; given they have moved and the heads are gone, when the same tests run, then they pass again.
- Given a deck whose only missing file is the head, when `scan_pitch()` scores it, then `n == 6`.
- Given a deck under `archive/presentations/`, when `scan_pitch()` runs, then it is never a card.
- Given the four project overrides, when `resolve_project()` is asked for each, then the answers are unchanged and the conda-forge-expert test passes without an edit.

## Binding

- Capabilities: `spec-pyforge-marshal` MARSHL-CAP-60 (amended 2026-11-28), as the Living CAP citations above say.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry "fleet_scan reads the deck family as it now is"; operator rulings of 2026-11-28: "retire the four never-built decks", of deckcraft "Retire it too", "Everything in one PR". Herald's entry of the same date in `docs/dreams/pyforge-herald.md` retires the decks and the head.
- Epic: Epic 132, minted with this story. Ledger key `132-1-the-deck-scan-follows-the-retired-decks-and-the-design-head-s-retirement`.
- Order: lands before herald Story 67.2.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py -q` -- expected: exit 0, the existing two cases (twin list shrunk) and the new synthetic-tree cases passing; run it on the tree before herald Story 67.2 and again after it.
- `pixi run --frozen -e pyforge-guild python -m pytest .claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py -q` -- expected: exit 0 with the file untouched (`git diff --quiet -- .claude/skills/conda-forge-expert/tests/meta/test_dashboard_resolve_project.py` exits 0).
- `pixi run -e pyforge-guild spec-surface-check` -- expected: exit 0 after the three reconciles and the three scoped stamps (`python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-marshal`, `--spec pyforge-marshal/spec-pyforge-testing-charter`, `--spec pyforge-doctor/spec-pyforge-doctor`, each after `git add`).
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check` and `ledger-regression-check` -- expected: exit 0 each.

**Manual checks (if no CLI):**
- The before and after reads of `scan_pitch()` and `scan_fleet({}, scan_pitch())` differ only in the cards and chain rows a retired deck or a deleted head explains; the differences are in the Spec Change Log.

## Spec Change Log

- 2026-11-28: minted from the station Dream's entry "fleet_scan reads the deck family as it now is" and the operator's rulings of the same date.
- 2026-11-28: implemented. `scan_pitch()`'s infographic artifact is the Infographic Deck plus the standalone poster (the `- Infographic.dc.html` clause is gone); `_NOT_A_DECK` drops `six-quarter-roadmap`; the doctor roster test shrinks its twin list and gains five synthetic-tree cases. Before and after reads of `scan_pitch()` and `scan_fleet({}, scan_pitch())` on this tree (heads and five decks still present): `scan_fleet` identical; `scan_pitch()` differs by one card, `six-quarter-roadmap` (1 of 6, the prototype only), which the scan now scores because the directory is still under `presentations/` and no longer in `_NOT_A_DECK` until herald Story 67.2 moves it; every other card identical. On a scratch copy with the five retired decks moved under `archive/presentations/` and every `- Infographic.dc.html` head deleted, `scan_pitch()` returns 11 cards, each surviving card identical to its before read; the four retired decks that were cards (deckcraft, presenton-pixi-image, unity-data-stack, wasm-analytics-stack) leave by the move. Doctor roster test 8 passed; conda-forge-expert `test_dashboard_resolve_project.py` 17 passed, file untouched.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 132.1)

As an operator reading the fleet view,
I want the deck scan to score the decks the tree holds on the artifacts they carry,
So that retiring five decks and the Design-wrapped infographic head leaves no phantom gap and no stale roster entry.

**Type:** fix • **Effort:** S • **Deps:** — (herald Story 67.2's `git mv` of the five decks depends on this story) • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-60 (amended 2026-11-28); no FR cites it; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `scripts/fleet_scan.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py`, the `.memlog.md` of `spec-pyforge-marshal`, `spec-pyforge-testing-charter` and `spec-pyforge-doctor` (the landing's surface reconcile), `scripts/.spec-surface-baseline.json` (the scoped stamps)
**Spec:** `planning-artifacts/specs/spec-132-1-the-deck-scan-follows-the-retired-decks-and-the-design-head-s-retirement.md`
**Given** `scan_pitch()` scores a deck's infographic present only when a `- Infographic.dc.html` head, an Infographic Deck and a standalone poster all exist, skips the three non-pipeline names `_NOT_A_DECK` carries (one of them `six-quarter-roadmap`), and herald's Epic 67 removes the heads and moves five decks to `archive/presentations/`
**When** the infographic check asks for the Infographic Deck and the standalone poster only, `_NOT_A_DECK` drops `six-quarter-roadmap` and keeps `_design-systems` and `llm-knowledge-bases`, and the doctor roster test holds both changes on a synthetic tree and on the live one
**Then** a deck whose only missing file is the head scores 6/6, a deck under `archive/presentations/` is never a card in `scan_pitch()`, and the `[pitch]` line's full-family count does not fall when the heads go
**And** `resolve_project()` answers for the four overridden slugs are unchanged (`test_dashboard_resolve_project.py` passes untouched) and `scan_pitch()` and `scan_fleet()` read before and after the five decks move differ only where a retired deck explains it (the `[pitch]` count and those chains' `deck` stage), each difference recorded in the story spec
**Status:** done

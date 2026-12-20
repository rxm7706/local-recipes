---
title: '75.1: Doctor warns once per drifted deck'
type: bugfix
ticket: 1
created: '2026-11-29'
status: done
story: 75-1-doctor-warns-once-per-drifted-deck
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py'
  - 'scripts/fleet_picture.py'
  - 'tests/scripts/test_fleet_picture_deck_currency.py'
  - 'docs/how-to/monitor-the-fleet.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-75-1-doctor-warns-once-per-drifted-deck.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-judges-whether-herald-s-outputs-are-curre/tickets/story-doctor-judges-whether-herald-outputs-are-current-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/retros/retro-pyforge-doctor-2026-11-28.md
  - scripts/deck_currency.py
  - docs/dreams/pyforge-doctor.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** the `deck-currency` source (DOCTOR-CAP-101, Story 74.1) relays a `drifted` report as one `deck-currency-drift`
WARN for the whole run: its message names the run's finding count and its first finding, and its evidence carries the
first 20 findings of the run. `fleet-picture` prints one ATTENTION line per WARN, cut at 110 characters, so the operator
sees one line however many decks drifted, and every deck after the first is visible only in the evidence. The doctor
Epic 74 retrospective left the granularity to the operator (`DW-doctor-74-1-1`); the operator ruled on 2026-11-29: "One
per drifted deck".

**Approach:** in `sources/deck_currency.py`, group the report's findings by their `deck` key, keeping the report's order
(the script sorts its findings by deck, surface and line), and emit one `deck-currency-drift` WARN per group. Each
message leads with the deck, then its finding count and its first finding by surface and line and rule, then the
script and root (`<deck>: <n> currency finding(s), first <surface>:<line> (<rule>) (herald's outputs no longer match the
tree; deck_currency.py --root <root>)`), so `fleet-picture`'s 110-character cut keeps the deck name and the count.
Each WARN's evidence carries `script`, `root`, `verdict`, `deck`, that deck's `finding_count` and that deck's `findings`
(the first 20). The report's reader also requires every finding to be a JSON object (it read only the first before), so
a malformed later finding is the unavailable WARN, never a half-relayed report. A finding with no readable `deck` (the
script always names one; the reader does not depend on it) is grouped under `?`, the placeholder the message already
used for a missing key. The `current` OK row and every `deck-currency-unavailable` case do not change.

The second ruling of the same day, "Keep commit dating" (`DW-doctor-74-2-1`), changes no code: `docs-currency` keeps
dating an authored page's sources by their last commit, so a page is judged against what landed.

Ledger key: `75-1-doctor-warns-once-per-drifted-deck`.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-101 (amended 2026-11-29: one `deck-currency-drift` WARN per drifted deck; its open question
  answered). FR-34's consequence is restated from it.
- AD-2 (every finding is the OK row or a WARN), AD-3, AD-5, AD-12 and AD-15 as written; no AD moves.

## Boundaries & Constraints

**Always:**
- The script decides what drift is; the source groups its findings by deck and filters, re-judges or adds none.
- Keep the deck name first in each message, inside `fleet-picture`'s 110-character cut.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change the `current` OK row, any `deck-currency-unavailable` case, the script lookup or the subprocess call.
- Never add a flag, a capability or an architecture decision, and never change `fleet-picture`'s probe or its
  one-line-per-WARN rule (only its docstring).

## I/O & Edge-Case Matrix

| Input (fixture script under tmp_path) | Expected |
|---|---|
| a `drifted` report with three findings on one deck | one `deck-currency-drift` WARN led by that deck, naming 3 findings and the first by surface and line |
| a `drifted` report with one finding on each of three decks | three WARNs, one per deck, in the report's order, each carrying only its deck's findings |
| a `drifted` report with 25 findings on one deck | one WARN, `finding_count` 25, the first 20 findings in its evidence |
| a `drifted` report whose findings interleave two decks | two WARNs, each with all of its own deck's findings |
| a `drifted` report with a finding that has no `deck` | that finding grouped under `?` beside the named decks |
| a `drifted` report whose second finding is not an object | one `deck-currency-unavailable` WARN, no drift WARN |
| a `current` report, and every could-not-run case of Story 74.1 | unchanged: one OK row, or one unevaluable WARN |

## Acceptance Criteria

**Given** a `drifted` report is one `deck-currency-drift` WARN for the run, so `fleet-picture` shows one line however
many decks drifted
**When** the source groups the report's findings by their `deck`, in the report's order
**Then** each drifted deck is one WARN whose message leads with the deck, its finding count and its first finding by
surface and line, and whose evidence carries the script, the root, the deck, its finding count and its findings (the
first 20)
**And** a `current` report is still the one OK row, every could-not-run case is still one `deck-currency-unavailable`
WARN, `fleet-picture` prints one line per drifted deck, and the station suites are green

- **AC1 — One WARN per drifted deck.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py -q
  ```

- **AC2 — fleet-picture prints one line per drifted deck, the deck first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_fleet_picture_deck_currency.py -q
  ```

- **AC3 — The station suites.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-test
  pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC4 — On this tree.** Expected: exit 0, the OK row or one `deck-currency-drift` WARN per drifted deck, never a
  traceback.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deck-currency
  ```

</intent-contract>

## Binding

- Parent Spec capability: `spec-pyforge-doctor` DOCTOR-CAP-101 (FR-34), amended 2026-11-29; marker stays `(shipped 2026-11-28)`.
- Dream: `docs/dreams/pyforge-doctor.md` § Realization log, the 2026-11-29 entry (doctor warns once per drifted deck).
- Epic: Epic 75, Story 75.1. Ledger keys `75-1-doctor-warns-once-per-drifted-deck`, `epic-75`, `epic-75-retrospective`.
- Deferred work: closes `DW-doctor-74-1-1`; `DW-doctor-74-2-1` closes as ruled ("Keep commit dating") with no code change.
- Flag: none (`spec-feature-flag-governance` Q1, a fix).

## Spec Change Log

- 2026-11-29: minted with Epic 75 from the station Dream's 2026-11-29 entry on the operator's rulings of that day ("One
  per drifted deck"; "Keep commit dating"). DOCTOR-CAP-101 amended by memlog and the anchored script render the operator
  approved for this PR; PRD FR-34's consequence restated from it.
- 2026-11-29: done. `pyforge-doctor-test` (2814 passed) and `pyforge-doctor-live-test` exit 0;
  `tests/scripts/test_fleet_picture_deck_currency.py` and the CFE `test_fleet_picture_main_attention.py` exit 0;
  `lint-types` exits 0; `python -m pyforge.doctor.sources deck-currency` exits 0 on this tree with the OK row (verdict
  `current`), and `fleet-picture` shows no deck-currency line. Not reviewed by an independent reviewer in this lane.
- 2026-11-29: an independent adversarial review of the follow-up branch read the diff against the Spec after this story was first marked done and found nothing in this story's code; status stays done.

## Criteria from v6 epics.md (Story 75.1)

As the operator who reads `fleet-picture` to see what needs attention,
I want the `deck-currency` source to raise one warning per drifted deck,
So that `fleet-picture` names every deck that drifted, not only the first finding of the run.

**Type:** fix • **Effort:** S • **Deps:** 74.1 • **FR/AD:** FR-34 ← DOCTOR-CAP-101 (spec-pyforge-doctor; amended 2026-11-29); AD-2, AD-3, AD-5, AD-12, AD-15 as written; no AD moves • Dream 2026-11-29 (doctor warns once per drifted deck) • operator rulings 2026-11-29
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py`, `scripts/fleet_picture.py` (the probe's docstring), `tests/scripts/test_fleet_picture_deck_currency.py`, `docs/how-to/monitor-the-fleet.md` (its `verified:` stamp only)
**Spec:** `planning-artifacts/specs/spec-75-1-doctor-warns-once-per-drifted-deck.md`
**Given** a `drifted` report is one `deck-currency-drift` WARN for the whole run, whose message names the run's finding count and its first finding, so `fleet-picture` shows one line however many decks drifted
**When** the source groups the report's findings by their `deck`, in the report's order
**Then** each drifted deck is one `deck-currency-drift` WARN whose message leads with the deck, its finding count and its first finding by surface and line, and whose evidence carries the script, the root, the deck, its finding count and its findings (the first 20)
**And** a `current` report is still the one OK row, every could-not-run case is still one `deck-currency-unavailable` WARN, `fleet-picture` prints one line per drifted deck, and `pyforge-doctor-test` and `pyforge-doctor-live-test` are green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-101`. Restored `DOCTOR-CAP-101` on `archive-v6/epics.md` line 4578: Story 75.1's `FR/AD` line names `CAP-101`.

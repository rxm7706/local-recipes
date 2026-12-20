---
title: '67.6: Each deck''s facts record its station''s roster, verbs and capabilities by marker'
type: feature
ticket: 6
created: '2026-11-28'
status: done
story: 67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # rows of the advisory deck-facts check that CAP-66's check reads
surface:
  - 'scripts/deck_facts.py'
  - 'tests/scripts/test_deck_facts.py'
  - 'presentations/pyforge-*/facts.yaml'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/facts-ledger.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The fact ledgers carry counts and dates but nothing structural, so a check cannot tell that a deck's verb list or a capability's state has drifted without running every station's CLI.

**Approach:** Derive the roster, each station's verbs or duties from its `--help` at the refresh, and the capability counts by marker; drop the dated Dream-log rows.

Ledger key: `67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker`. Type / Effort / Deps: feature / M / —. Flag: exempt: `detector-or-gate` (rows of the advisory `deck-facts` check that HERALD-CAP-66's check reads).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-15 (amended 2026-11-28), HERALD-CAP-66.
- FR-16.6 ← HERALD-CAP-15, HERALD-CAP-66.
- pyforge-herald:AD-24.

## Boundaries & Constraints

**Always:**
- Record verb lists from each station's own `--help`, never from a static `add_parser` scan.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never import a station package from `scripts/deck_facts.py`.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** the fact ledgers hold counts and dates, `dream_log_<date>` rows tell dated history, and no row records a station's roster, verbs or capabilities by marker
**When** `deck-facts` derives `guild_stations`, the station's verb or duty list from its `--help` at the refresh, and the station Spec's capability counts by marker, and drops the `dream_log_<date>` rows
**Then** every station deck's `facts.yaml` carries those rows, and a date row never moves a verdict
**And** re-deriving on an unchanged tree reproduces each file byte-identically

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild pytest tests/scripts/test_deck_facts.py -q` -- expected: exit 0
- `pixi run -e pyforge-guild deck-facts pyforge-steward --check` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.6. Ledger key `67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.6)

As the currency check,
I want each deck's facts to carry the structural rows it judges,
So that drift in a roster, a verb list or a capability's state is found without running any station's CLI.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald HERALD-CAP-15 (amended 2026-11-28), HERALD-CAP-66; FR-16.6 ← HERALD-CAP-15, HERALD-CAP-66; pyforge-herald:AD-24
**Flag:** exempt: `detector-or-gate` (rows of the advisory `deck-facts` check that HERALD-CAP-66's check reads)
**Surface:** `scripts/deck_facts.py`, `tests/scripts/test_deck_facts.py`, `presentations/pyforge-*/facts.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md`
**Spec:** `planning-artifacts/specs/spec-67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker.md`
**Given** the fact ledgers hold counts and dates, `dream_log_<date>` rows tell dated history, and no row records a station's roster, verbs or capabilities by marker
**When** `deck-facts` derives `guild_stations`, the station's verb or duty list from its `--help` at the refresh, and the station Spec's capability counts by marker, and drops the `dream_log_<date>` rows
**Then** every station deck's `facts.yaml` carries those rows, and a date row never moves a verdict
**And** re-deriving on an unchanged tree reproduces each file byte-identically
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-59` (FR-16.6). Restored on the evidence of `archive-v6/epics.md` line 3250, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-15 (amended 2026-11-28), CAP-66; FR-16.6 ← CAP-15, CAP-66; pyforge-herald:AD-24

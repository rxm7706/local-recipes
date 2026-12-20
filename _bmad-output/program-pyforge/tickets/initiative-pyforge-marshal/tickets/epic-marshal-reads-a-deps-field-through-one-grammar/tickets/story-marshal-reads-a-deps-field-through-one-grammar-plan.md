---
title: '138.1: marshal reads a Deps field through one grammar'
type: bugfix
ticket: 1
created: '2026-12-03'
status: done
story: 138-1-marshal-reads-a-deps-field-through-one-grammar
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_deps.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py'
  - 'docs/how-to/manage-worktrees-with-bmad.md'
  - 'docs/how-to/troubleshoot-bmad-agent-loops.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-138-1-marshal-reads-a-deps-field-through-one-grammar.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** Marshal read a story's `**Deps:**` field through two regexes. `spec_deps.DEP_RE`, behind the gate (`ready_backlog`), made the `S-` prefix optional. `dispatch_fleet._DEP_RE`, behind a serial queue's order (`parse_epics_dependencies`), required it. 207 Deps fields write bare ids (`159.1`) and no `S-` id, so a serial drain, which only orders by Deps, ordered the 190 Stories among them that name an own-station dependency by nothing. The gate, for its part, counted a `station:`-qualified id (`marshal:136.3`) as an id of its own station. Found by the independent review of the steward Epic 159 release (PR #2475), which also showed the comment claiming a parity test between the fleet regex and doctor's was stale: no such test exists.

**Approach:** Test first. A live-tree test parses every station's epics files with both parsers and fails on any Story they read differently; it was red on the unfixed tree (219 Stories, against the old modules with the two parsers' original signatures). The grammar then lives in `spec_deps` alone: `parse_deps_field(text, station=None)` returns a `ParsedDeps` (story keys and whole-epic dependencies), `parse_deps_text` and `story_deps_from_epics` read through it, and `dispatch_fleet` drops its four private regexes, aliases `ParsedStoryDeps` to `ParsedDeps` and reads through it too. The two call sites in `cli/dispatch.py` pass the station slug, so an id another station owns (`steward 102.2`, `marshal:136.3`) is not this station's edge, while a station's own name before its own id (`herald 58.1` in herald's epics; 7 such fields) is.

Ledger key: `138-1-marshal-reads-a-deps-field-through-one-grammar`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-187 (the drain's order never violates a declared Deps edge) and MARSHL-CAP-152 (fan-out reuses the shared dependency-graph helper, never a second topo-sort), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Show the live-tree agreement test red before the change, and read every verdict from its exit code.
- Keep `parse_deps_text`'s and `story_deps_from_epics`'s results for a call with no station as the gate gave them, except that a `station:`-qualified id is skipped.
- Run both suites of the station and `lint-types` before each commit; before a push, `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`, one full preflight with no other running, never `PYFORGE_PREFLIGHT_SKIP=1`.

**Never:**
- Never add a second Deps regex anywhere in marshal.
- Never touch the text of MARSHL-CAP-187 or MARSHL-CAP-152 in `SPEC.md`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `spec_deps` reads a bare id and `dispatch_fleet.parse_epics_dependencies` requires the `S-` prefix
**When** the grammar lives only in `spec_deps` and both parsers read a Deps field through `parse_deps_field`, the two call sites passing the station slug
**Then** the live-tree test `test_both_parsers_read_every_story_of_every_epics_file_alike` is green (219 disagreements before, 0 after); `parse_epics_dependencies(station="pyforge-steward")` reads Epic 159's Deps as 159.2 on 159.1, 159.3 on 159.2, 159.4 on 159.2 and 159.3, 159.5 on 159.4 and 159.6 on 159.5 (pinned by `test_steward_epic_159_reads_as_one_chain_in_the_queue_order`); the grammar reads more than 1,000 edges out of the fleet's epics files (a floor, so an empty grammar cannot pass the agreement test); a bare and a prefixed id are one dependency; `S-12.*` stays a whole-epic dependency kept apart from the story keys; a `station:`-qualified id and another known station's name in front of an id are skipped, a station's own name in front of its own id is not, and with no station given the id is read as the file's own; two unit tests fail if either call site in `cli/dispatch.py` stops passing the station
**And** `dispatch_fleet` holds no Deps regex; marshal's package half (14,040 passed, 17 skipped in the unit and meta segment) and live-tree half (530 passed) and `lint-types` exit 0
</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-187 and MARSHL-CAP-152 (realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-12-03 entry "marshal reads a story's Deps field through one grammar".
- Instruction: the operator's "Do this task here" of 2026-12-03, on the follow-up named by the review of PR #2475.
- Epic: Epic 138, minted with this story.
- Ledger key: `138-1-marshal-reads-a-deps-field-through-one-grammar`.
- Landing: its own branch off `origin/main` and its own PR; an independent review in a fresh session before merge.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:**
- `pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py src/shared/packages/pyforge-marshal/tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py` -- expected: exit 0.
- `pixi run -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0.
- `pixi run -e pyforge-marshal pyforge-marshal-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0 (`docs-currency` re-verifies the two how-to pages that list `cli/dispatch.py`; neither says anything about a Deps field).

## Spec Change Log

- 2026-12-03: minted from the station Dream's entry "marshal reads a story's Deps field through one grammar" and the operator's instruction of the same date ("Do this task here"). Found by the independent review of the steward Epic 159 release (PR #2475).
- 2026-12-03: status done. The live-tree agreement test was red before the change (219 Stories read differently by the two parsers) and green after; marshal's package half, live-tree half and `lint-types` exit 0.
- 2026-12-03: an independent review in a fresh session found no blocker. Fixed from it: the two call sites are pinned by tests that fail without the station (shown red by removing it); the live-tree test has an edge floor and pins steward Epic 159's chain; the counts in the texts say what they count (207 Deps fields with bare ids and no `S-` id, 190 Stories gaining edges); the MARSHL-CAP-152 wording follows the Spec; the module docstring no longer claims doctor's grammar; steward Epic 159's sentence that the queue's parser reads none of its Deps is updated.
- 2026-12-03: left as it was, named in Epic 138: only the id directly after another station's name is skipped (a list tail such as `steward 157.3, 157.4`, and a version-like number in prose, still read as own ids in both parsers, about 40 across the fleet against 78 before), because a comma list after a station name is as often own ids as foreign ones; steward's restated `parse_deps_text` (`sprint_ledger_query.py`, with its own parity test) is another station's module and is unchanged; more edges can make a cycle among all-`backlog` Stories (scribe 43.1 to 43.4 would), where a serial queue falls back to ledger order and its plan warns `MRS-DRAINPLAN-004`.

## Criteria from v6 epics.md (Story 138.1)

As an operator who drains a station serially,
I want the queue's order and the gate to read a Deps field the same way,
So that a bare id orders the queue as a prefixed one does.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-187 and MARSHL-CAP-152 (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_deps.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py`
**Spec:** `planning-artifacts/specs/spec-138-1-marshal-reads-a-deps-field-through-one-grammar.md`
**Given** `spec_deps` reads a bare id and `dispatch_fleet.parse_epics_dependencies` requires the `S-` prefix, so Epic 159's six Stories (bare ids) read as no dependency in the serial queue's order, and 219 Stories across the eight stations' epics files read differently in the two parsers
**When** the grammar lives only in `spec_deps` (`parse_deps_field`, the `S-` prefix optional, a `station:` qualifier or another known station's name in front of an id skipped, `S-12.*` kept as a whole-epic dependency) and `parse_epics_dependencies` and `story_deps_from_epics` both read a field through it, with the two call sites in `cli/dispatch.py` passing the station slug
**Then** a live-tree test holds that the two parsers agree on every Story of every station's epics files, Epic 159's Deps read as the chain 159.1, 159.2, 159.3, 159.4, 159.5, 159.6, and marshal's package half, live-tree half and `lint-types` exit 0
**Status:** done

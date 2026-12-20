---
title: "69.1: herald deck history lists and writes every version of a deck's outputs"
type: feature
ticket: 1
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 69-1-herald-deck-history-lists-and-writes-every-version-of-a-deck-s-outputs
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
  fallback: 'herald deck history refuses with exit 2, and the Pages build writes no History page'
  cleanup: '90 days after the flag is on in every environment, by 2027-02-27 (on_everywhere 2026-11-29 + 90 days); herald files the removal story'
---

<intent-contract>

## Intent

**Problem:** an older version of a deck's poster, deck or exports exists only in git; GitHub shows it as raw text, and Pages serves the newest build only (its deploy artifacts expire after 14 days). The operator asked to view or download an older version, for example the genesis infographic.

**Approach:** see Epic 69's Story 69.1 in `epics.md` for the Given/When/Then and the surface; spec-pyforge-herald HERALD-CAP-67 and PRD FR-16.7 for the contract. Behind `pyforge.herald.deck_history` (on in every environment from landing; cleanup by 2027-02-27).

## Boundaries & Constraints

**Always:** git is the history; read it through `pyforge.core.process` (herald) or at build time (Pages); keep the current outputs present-tense (HERALD-CAP-65).

**Never:** copy an older version into the tracked tree; add a subprocess call site outside `pyforge.core.process`.

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` and `pyforge-herald-live-test` -- expected: exit 0.
- `pixi run -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/unit/test_history.py -q` -- expected: exit 0; it runs the verb with `pyforge.herald.deck_history` on and off (two flagd trees).
- `pixi run -e pyforge-guild flag-gate-check` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "every version of a deck stays reachable" and the operator's rulings of the same date ("add to this pr itself", "Both", "Approve the render").
- 2026-11-29: implemented (lane H1). `history.py`: the six output kinds of a deck folder (`kind_of`); the listing reads `git log --follow` per output `HEAD` tracks, stopping where git's content-based rename guess leaves the output (a cross-deck guess followed genesis's Marp standalone into the herald and marshal decks' files), plus one `git log` over the deck folder that joins each earlier dated file of the same stem (the dated Marp sources and pptx are replaced by a newly dated file, not renamed) and lists outputs `HEAD` no longer tracks; `write_at` writes the outputs the deck folder held at a commit with `git cat-file blob`, byte for byte, refusing an `--out` inside `presentations/`, an unresolvable commit and a kind with no output there. Every git call goes through `pyforge.core.process` (`PosixProcess.run_bytes`). `cli.py`: `herald deck history <slug> [--kind] [--at --out] [--repo-root] [--json/--format]`, refusing with exit 2 when the flag is off. `contract.md` gains the verb row, its prose, the flag row and the `PYFORGE_DECK_HISTORY` row Story 69.2 reads. On this repository `--kind poster` lists the genesis poster's 11 commits, and `--at 4b08714bec --kind poster` wrote a file equal to `git show`. The `pyforge.herald.cli` mypy override drops `arg-type` (no longer raised). Status stays `in-progress` until the flag's rows land in the tree, the dossier's herald chips list `history`, and the compiled herald skill is rebuilt (its `main` and `dispatch` anchors moved).
- 2026-11-29: done. An independent adversarial review of the follow-up branch read the diff against the Spec and found nothing in this story's code; the guard that stops `--follow` at the deck's own output (`same_output`) is the rule the Pages history now ports (Story 69.2).
- 2026-11-29: the Verification names the test that runs `pyforge.herald.deck_history` in both states (`test_history.py`'s `flag_states` test, added at the close-out), as flag-gate-check asks of a done flagged story.

## Criteria from v6 epics.md (Story 69.1)

As the operator,
I want to list every version git holds of a deck's poster, deck, summary, Marp sources and exports, and to write one out,
So that I can view or download an older version without reading git's plumbing.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald HERALD-CAP-67 (minted 2026-11-29); FR-16.7 ← HERALD-CAP-67; no AD moves
**Flag:** `pyforge.herald.deck_history` (global; on in every environment from landing; fallback: the verb refuses with exit 2 and the History pages are not built; cleanup by 2027-02-27)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/{history.py,cli.py}`, `src/shared/packages/pyforge-herald/tests/**`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`, the flag registration (`src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, the flag inventory)
**Spec:** `planning-artifacts/specs/spec-69-1-herald-deck-history-lists-and-writes-every-version-of-a-deck-s-outputs.md`
**Given** a deck whose outputs changed over several commits, renames included
**When** `herald deck history <slug> [--json]` runs, and `herald deck history <slug> --at <commit> --out <dir>` runs
**Then** the listing names every commit that changed each tracked output with its date and subject, and the written files equal `git show <commit>:<path>` byte for byte
**And** with the flag off the verb refuses with exit 2, and an unknown slug or commit is a usage error (exit 2)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-60` (FR-16.7). Restored on the evidence of `archive-v6/epics.md` line 3530, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-67 (minted 2026-11-29); FR-16.7 ← CAP-67; no AD moves

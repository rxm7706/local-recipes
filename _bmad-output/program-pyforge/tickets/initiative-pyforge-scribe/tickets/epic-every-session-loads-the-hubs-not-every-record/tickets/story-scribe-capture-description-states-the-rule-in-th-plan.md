---
title: '37.4: `scribe capture --description` states the rule in the hub line'
type: bugfix
ticket: 4
created: '2026-11-28'
status: done
difficulty: 'small'
story: 37-4-scribe-capture-description-states-the-rule-in-the-hub-line
spec: spec-pyforge-scribe
surface:
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - src/shared/packages/pyforge-scribe/tests/unit/test_cli.py
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/contract.md
  - AGENTS.md
  - .claude/memory/README.md
  - .claude/memory/MEMORY.md
  - docs/reference/agent-memory-lifecycle.md
  - docs/how-to/station-cli-operations.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-4-scribe-capture-description-states-the-rule-in-the-hub-line.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-loads-the-hubs-not-every-record/tickets/story-scribe-capture-files-each-record-s-line-under-a-plan.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `scribe capture` derives a record's description from the first 120 characters of `--text`, cut off with
"…", and offers no way to name it, though `capture()` has taken `description=` since Story 1.3. The first capture
through `--hub` (2026-11-28) wrote a hub line cut off mid-sentence and needed a hand edit. A hub line that does not
state its rule is the defect SCRIBE-CAP-36's two-tier index was built to end.

**Approach:** `capture_cmd` gains `--description TEXT`. Its whitespace is collapsed (as `_truncate` already does);
blank, or longer than 120 characters (`capture._DESCRIPTION_MAX_LEN`), it exits 2 with a message naming the limit and
the length, before any write. Otherwise it is passed as `description=` to `capture()`, which writes it to the
frontmatter and the hub line unchanged. `--description` with `--promote` or `--transcripts` exits 2, as `--hub` does.
A capture without it keeps the derived description. `contract.md` lists the flag; the docs that teach capture name
it.

Ledger key: `37-4-scribe-capture-description-states-the-rule-in-the-hub-line`. Type / Effort / Deps: fix / S / 37.3.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-1 (amended again 2026-11-28): `--description`. AD-7 (the CLI is the public contract)
  holds as written.

## Boundaries & Constraints

**Never:** cut a description given with `--description`; change the derived description of a capture without it, or
of `--promote` and `--transcripts`.

</intent-contract>

## Acceptance Criteria

- **AC1 — The flag writes, refuses and excludes as stated.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_cli.py -q` exits 0, with cases for: the description in both the frontmatter and the hub line; whitespace collapsed; a 120-character description accepted and a 121-character one refused with exit 2 and no file written; a blank one refused; `--description` with `--promote` or `--transcripts` refused.
- **AC2 — The contract lists the flag.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta -q -k contract` exits 0.
- **AC3 — Lint and types.** `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-1 (amended again 2026-11-28); FR-1.
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-28 entry on a capture stating its rule.
- Epic: Epic 37. Ledger key `37-4-scribe-capture-description-states-the-rule-in-the-hub-line`, minted `in-progress`.
- Deps: 37.3.

## Spec Change Log

- 2026-11-28: minted from the operator's "Do this task here", in PR #2451.

## Review findings (round 1, 2026-11-28)

- **Major, SCRIBE-CAP-1's oracle.** The amended success's unit-test command ran `test_capture.py` and `test_promote.py` only, while every `--description` check and test lives in `cli.py` and `test_cli.py`, so deleting the check left the oracle green. Fixed: a memlog amendment adds `test_cli.py` to the command, and SPEC.md is re-rendered.
- **Minor, render wording.** SPEC.md read "the hub line, and one that is blank" where the memlog read "the hub line; one that is blank". Fixed by the same render; the memlog entry states the final wording.
- **Minor, synopses.** AGENTS.md, MEMORY.md, the memory README and station-cli-operations.md wrote `--description` unbracketed beside `[--hub]`, reading as required. Fixed: each says the flag is optional to the CLI and to pass it every time.
- **Minor, status ladder.** The spec read `in-progress` under review. Fixed: `in-review`, then `done` once the fixes are verified.

## Review findings (round 2, 2026-11-28)

- Pass. One gap: `MEMORY.md` said only "always name the rule" and not that the flag is optional; fixed in the same commit that promotes the story.

## Criteria from v6 epics.md (Story 37.4)

As an agent capturing a rule,
I want to name the one-line description the hub shows,
So that the hub line states the rule instead of the first 120 characters of my text cut off mid-sentence.

**Type:** fix • **Effort:** S • **Deps:** S-37.3 • **FR/AD:** SCRIBE-CAP-1 (amended again 2026-11-28); FR-1; AD-7 holds as written
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a hub line that does not state its rule defeats SCRIBE-CAP-36's index)
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`, `AGENTS.md`, `.claude/memory/README.md`, `.claude/memory/MEMORY.md` (its preamble), `docs/reference/agent-memory-lifecycle.md`, `docs/how-to/station-cli-operations.md`
**Spec:** `planning-artifacts/specs/spec-37-4-scribe-capture-description-states-the-rule-in-the-hub-line.md`
**Given** `scribe capture` derives a record's description from the first 120 characters of `--text`, cut off with "…"
**When** `--description <text>` is given
**Then** the frontmatter description and the hub line carry exactly that text, whitespace collapsed
**And** a blank description or one longer than 120 characters exits 2, says why and writes nothing; `--description` is exclusive with `--promote` and `--transcripts`; a capture without it keeps the derived description
**Status:** done

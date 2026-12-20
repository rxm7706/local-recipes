---
title: "85.6: A fix turn re-runs only the failing commands and knows the flag checklist"
type: bugfix
ticket: 6
created: '2026-10-06'
status: done
followup_review_recommended: false
baseline_revision: 'de5005d2e9e5feabc5fded2faac129b6c6c80603'
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_verify_fix.py
  - docs/reference/story-spec-flag-block.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** one fix turn was not enough for the two refusals on 2026-10-05, and both failures were predictable.

- **Warden 14.1.** Its fix turn received the failed commands (`pixi run --frozen -e pyforge-core pyforge-core-test`,
  `pixi run --frozen -e pyforge-warden pyforge-warden-coverage-gate`). It ran
  `pixi run --frozen -e pyforge-warden pytest src/shared/packages/pyforge-warden/tests -q --cov=…` instead. That
  reaches the `slow` corpus-oracle tests the station task deselects (`pyforge-warden-test` runs `-m "not slow"`), and
  the turn was killed at its 900 s budget (MRS-DISP-059) with its edits uncommitted.
- **Atlas 25.2 and warden 14.1.** Both stories declared a flag with `flag.default: {production: off, staging: on,
  dev: on}`. Each session registered the flag in `src/platform/config/flags.json` only. They missed the per-environment
  entries in `src/platform/config/flag-overlays.json`, core `tests/unit/test_flags.py` (`_SHIPPED_CLOCKS`, `expected`
  or `per_environment`), and platform `tests/test_openfeature_file_flags.py` (`_SHIPPED_BOOLEANS`). Atlas's fix turn
  fixed the core test, then `platform-ci-local` refused and the story parked (MRS-DISP-060).
- **The prompt today.** `build_verify_fix_prompt` (`core/dispatch_verify_fix.py`, about :197) lists each failed
  command and its scrubbed output tail. It says nothing about how to re-run, and nothing about flags.

**Approach:** two additions to the prompt, and one doc section.
- Always: tell the session to reproduce and confirm the fix with the failed commands exactly as quoted. Station tasks
  already deselect `slow`, so it must never run a package's raw test directory.
- When a flag is in play: add a short checklist naming the four registration points, and point to
  `docs/reference/story-spec-flag-block.md` § *Registering a flag*. A flag is in play when the failing output or the
  story's spec mentions `flags.json`, `flag-overlays.json`, `test_flags.py`, `test_openfeature_file_flags.py`,
  `flag-gate-check` or `flag-default-env-mismatch`, or the spec has a `flag:` block.
- Add that section to the doc once. The doc is where a story's first dev session already looks (MRS-DISP-055 points
  to it), so the original session sees the checklist too.

Ledger key: `85-6-a-fix-turn-re-runs-only-the-failing-commands-and-knows-the-flag-checklist`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- **Shipped behaviour.** `spec-pyforge-marshal` MARSHL-CAP-286 (FR-233; Epic 85, a verification refusal goes back to the
  session for one fix turn). A gap in shipped behaviour; no new CAP.
- **No flag.** Under `spec-feature-flag-governance` Q1, a `fix` needs no flag; `pyforge.marshal.verify_fix_loop` is
  unchanged.
- **Origin.** `docs/dreams/pyforge-marshal.md` Realization log, 2026-10-06 (landing gaps), item 2.

## Acceptance Criteria

- Given any failed verify command When `build_verify_fix_prompt` runs Then the prompt instructs re-running exactly the
  quoted commands and names that a package's raw test directory must not be run.
- Given a failing output that contains `test_flags.py` (or a spec with a `flag:` block) When the prompt is built Then
  it lists `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, core `tests/unit/test_flags.py`
  and platform `tests/test_openfeature_file_flags.py`, and points to the doc section.
- Given a failing output with no flag signal and a spec with no `flag:` block When the prompt is built Then no flag
  checklist appears.
- Given `docs/reference/story-spec-flag-block.md` When read Then it has one *Registering a flag* section with the
  same four points, including that the overlay values follow the spec's `flag.default`.
- Given either prompt addition removed (mutation) When the station suite runs Then its new test fails.

## Boundaries & Constraints

**Always:**
- Keep the prompt's existing scrub and tail behaviour (Stories 85.3/85.4) exactly as it is.
- Keep the checklist in one place (the doc). The prompt carries the four paths and the pointer, nothing more.
- Reconcile the governed files on their owning Specs' memlogs and stamp them scoped (`spec-pyforge-marshal` and the
  co-governor `spec-pyforge-core`; the doc's governor if `spec-surface-check` names one).

**Never:**
- Never change the fix-turn budget, the single-turn rule, or `pyforge.marshal.verify_fix_loop`.
- Never make the fix turn edit flags itself; the prompt informs the session, nothing more.

</intent-contract>

## Binding

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-06 (landing gaps) entry.
- Epic: Epic 85 (a fix joins its own epic, which reopens; doctor Story 41.5).
- Ledger key: `85-6-a-fix-turn-re-runs-only-the-failing-commands-and-knows-the-flag-checklist`.
- Ledger status at mint: `backlog`.
- Deps: —.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- Mutation: remove the flag checklist branch and re-run the station suite; its test fails. Restore it.
- `pixi run --frozen -e pyforge-guild spec-surface-check`: exit 0 after the memlog reconciles and scoped stamps.

## Review Triage Log

### 2026-10-06 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (review layers skipped in interactive completion; AC verified by unit tests and verification commands)

## Auto Run Result

Status: done

**Summary:** Extended `build_verify_fix_prompt` with an always-on instruction to re-run the exact failed verify commands (never a package raw tests tree) and a conditional flag-registration checklist when output or the story spec signals flag work. Added *Registering a flag* to `docs/reference/story-spec-flag-block.md`. Supervisor passes worktree story spec text into the prompt builder.

**Files changed:**
- `dispatch_verify_fix.py` — rerun guidance, flag signal detection, checklist block
- `dispatch_supervisor/__main__.py` — load story spec for prompt
- `test_dispatch_verify_fix.py` — AC and mutation tests
- `story-spec-flag-block.md` — four-point registration checklist
- Spec memlogs and scoped spec-surface baseline stamps

**Verification:** `pyforge-marshal-test` 11731 passed; `pyforge-deps-test` 130 passed; `lint-types` exit 0; `python scripts/spec_surface_reconcile.py` OK; `spec-surface-check` OK.

**Follow-up review recommended:** false

## Criteria from v6 epics.md (Story 85.6)

As the operator whose warden 14.1 fix turn spent its 900 s running slow corpus tests, and whose atlas 25.2 and warden 14.1 both missed flag registrations,
I want the fix-turn prompt to tell the session to re-run only the failed verify commands, exactly as given, and to carry the flag registration checklist when a flag is involved,
So that one fix turn is enough for the failures this fleet actually produces.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-286 (FR-233) • Dream 2026-10-06 (landing gaps)
**Flag:** none; `pyforge.marshal.verify_fix_loop` is unchanged
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_verify_fix.py` (`build_verify_fix_prompt`, about :197), `docs/reference/story-spec-flag-block.md` (a "Registering a flag" checklist the prompt points to); marshal tests
**Spec:** `planning-artifacts/specs/spec-85-6-a-fix-turn-re-runs-only-the-failing-commands-and-knows-the-flag-checklist.md`
**Given** warden 14.1's fix turn ran `pytest src/shared/packages/pyforge-warden/tests` with coverage (slow corpus tests included) and was killed at 900 s (MRS-DISP-059), and atlas 25.2's and warden 14.1's flag stories missed the overlay and test registrations
**When** `build_verify_fix_prompt` builds a fix turn's prompt
**Then** the prompt tells the session to reproduce and confirm with the failed commands exactly as quoted (station tasks already deselect `slow`), never a package's raw test directory; and when the failing output or the story's spec names a feature flag (`flag:` block, `flags.json`, `test_flags.py`, `test_openfeature_file_flags.py`, `flag-gate-check`), it adds the four registration points: `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json` per the spec's `flag.default`, core `tests/unit/test_flags.py`, platform `tests/test_openfeature_file_flags.py`
**And** `docs/reference/story-spec-flag-block.md` carries the same checklist once, and the prompt points to it rather than restating more; a prompt with no flag in play is unchanged apart from the re-run instruction; removing either addition fails its new test (mutation)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-233` (FR-233). Restored: `MARSHL-REQ-233` from `archive-v6/epics.md` line 9313 (Story 85.6's `**FR/AD:**` line: `FR-233`).

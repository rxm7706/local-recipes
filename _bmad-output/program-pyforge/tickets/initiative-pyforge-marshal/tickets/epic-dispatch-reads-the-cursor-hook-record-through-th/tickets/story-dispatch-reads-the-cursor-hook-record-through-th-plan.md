---
title: '137.1: dispatch reads the Cursor hook record through the repo overlay'
type: bugfix
ticket: 1
created: '2026-11-30'
status: done
story: 137-1-dispatch-reads-the-cursor-hook-record-through-the-repo-overlay
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '_bmad-output/harness-profiles/cursor.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-137-1-dispatch-reads-the-cursor-hook-record-through-the-repo-overlay.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-an-unattended-dispatch-waits-for-a-live-verified/tickets/story-an-unattended-dispatch-runs-only-on-a-harness-wh-plan.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Operator ruling D60 of 2026-11-30. Story 135.1 made the harness walk skip a dispatch profile with no `hook_live_verified` record (`MRS-DISP-068`), and steward Story 156.5 wrote the Cursor record into the packaged profile, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml`. Dispatch reads `load_profiles(repo_root)`, which replaces a packaged profile with a repo overlay of the same name as a whole (`core/harness_profile.py`, `load_profiles`). The tracked overlay `_bmad-output/harness-profiles/cursor.toml` (the `--force` overlay of 2026-09-02) carries no record. So `load_profiles(Path('.'))[0]['cursor'].hook_live_verified` is `None` while the packaged profile's is 2026-11-30, and every unattended Cursor dispatch from this repository, whose stations all set `harness_preference = ["cursor"]`, has been refused with `MRS-DISP-068` and then `MRS-DISP-003` since 135.1 merged (verified on `main` at `61a9c63eeb`, 2026-11-30).

**Approach:** Test first. A live-tree test in `tests/meta/test_harness_profiles_live_verified.py` loads `load_profiles(repo_root)`, the read dispatch makes, and asserts there is no overlay error and that each live-verified profile (Claude and Cursor) carries its packaged record exactly; it is shown red against the current overlay. Then the packaged 2026-11-30 Cursor record (`hook_live_verified` and `hook_live_verified_evidence`) is copied into the overlay verbatim, with a comment naming this story. `_overlay_hook_record_error` already accepts an overlay record identical to the packaged one and refuses any other (Story 135.1 wrote it so; `test_hook_live_verified_overlay_that_keeps_the_packaged_record_loads` and the two refusal tests in `tests/unit/test_harness_hook_live_verified.py` hold it), so the check is confirmed, not changed. A deferred-work row in marshal's ledger records the live refusal and its fix.

Ledger key: `137-1-dispatch-reads-the-cursor-hook-record-through-the-repo-overlay`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-306, realized with no text change (an overlay that repeats the packaged record sets nothing the live-verification step did not write); no AD moves.

## Boundaries & Constraints

**Always:**
- Copy the packaged record byte for byte; read the overlay back through `load_profiles(repo_root)`.
- Keep the overlay's `argv`, `fix_only_argv` and every other field as they are.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`, one full preflight with no other preflight running; never `PYFORGE_PREFLIGHT_SKIP=1`.

**Never:**
- Never write a new hook record or change the packaged profile: the live-verification step writes the record (spec-pyforge-steward:STEWRD-CAP-165), and steward Story 158.7 (Phase 3) later updates the overlay and the packaged profile together.
- Never let an overlay set or change a record: a record that differs from the packaged one stays a recorded load error (AD-27).
- Never touch MARSHL-CAP-306's text in `SPEC.md`: the Phase 3 branch re-renders it.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the tracked overlay `_bmad-output/harness-profiles/cursor.toml` carries no hook record and `load_profiles` replaces the packaged Cursor profile with it whole, so `load_profiles(repo_root)` gives Cursor no `hook_live_verified` and every unattended Cursor dispatch from this repository is refused with `MRS-DISP-068`
**When** the packaged 2026-11-30 Cursor record (`hook_live_verified` and `hook_live_verified_evidence`) is copied into the overlay verbatim, and `_overlay_hook_record_error` accepts an overlay record identical to the packaged one and refuses any other
**Then** a live-tree test, shown red before the copy, holds that `load_profiles(repo_root)` reports no overlay error and gives each live-verified profile its packaged record, and the unit tests that refuse an overlay which sets or changes a record still pass
**And** a deferred-work row records the live refusal and its fix, and marshal's package and live-tree suites pass

- **AC1 — Dispatch's read gives Cursor its packaged record.** Red before the overlay copy, green after. Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -m live_tree
  ```

- **AC2 — An overlay may repeat the packaged record, never set or change one.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_harness_hook_live_verified.py -q -k overlay
  ```

- **AC3 — The deferred-work ledger stays valid.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

- **AC4 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC5 — Marshal's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-306 (realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry "the repo overlay carries the Cursor hook record it replaces".
- Ruling: operator ruling D60 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`; the Fable review of `harness-parity-phase3` at `5719903647`, finding G1.
- Epic: Epic 137, minted with this story (Epic 136 is the unmerged Phase 3 branch's).
- Ledger key: `137-1-dispatch-reads-the-cursor-hook-record-through-the-repo-overlay`.
- Deferred-work row: `DW-marshal-137-1` in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`.
- Landing: its own branch off `origin/main` and its own PR, ahead of the Phase 3 PR; an independent review in a fresh session before merge.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted from the station Dream's entry of that date on operator ruling D60, which names the fix exactly; status `ready-for-dev`. The ledger key is `backlog`.
- 2026-11-30: implemented on the story's own branch off `origin/main` (`61a9c63eeb`). Red first: AC1 exit 1 at commit `835eccfb17` (`test_harness_profiles_live_verified_dispatch_reads_the_packaged_record_through_the_repo_overlay[cursor]` failed, `None != datetime.date(2026, 11, 30)`; 1 failed, 5 passed). Green after the overlay copy: AC1 exit 0 (6 passed), AC2 exit 0 (4 passed), AC3 exit 0, AC4 `pyforge-marshal-test` exit 0 (13920 passed, 17 skipped; integration 27 passed, 4 skipped), AC5 `pyforge-marshal-live-test` exit 0 (522 passed).
  - **The overlay check needed no code change.** `_overlay_hook_record_error` (`core/harness_profile.py`) already accepts an overlay whose record equals the packaged one and refuses one that sets or changes a record, as Story 135.1's Spec Change Log says; `test_hook_live_verified_overlay_that_keeps_the_packaged_record_loads` and the two refusal tests hold it (AC2). So the fix is the overlay alone: the two record lines copied byte for byte from the packaged profile, under a comment naming this story, with `argv`, `fix_only_argv` and every other field unchanged (`--force` stays the live posture).
  - **The walk, end to end.** `BmadBuildHarness().binary_present(("cursor",), repo_root=...)`, the real walk with the installed `cursor-agent` and its authcheck: with this worktree's overlay it resolves Cursor with no skip; with the overlay as it was at `61a9c63eeb` it resolves nothing and skips Cursor with `MRS-DISP-068`.
  - **The Tier-3 feed.** This worktree has no backlink, and the shared primary feed already carries the unmerged Phase 3 keys, so the feed here is a worktree-local copy seeded from the tracked twin plus this story's keys; `sprint-ledger-sync -- --project marshal` then wrote exactly the three new keys. The shared feed is not touched, so no unmerged key reaches `main` through another landing.
- 2026-11-30: status `done`, the last change before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, and the epics.md Status line reads done. The independent review, in a fresh session, still judges it before merge; a failed review sends it back to `in-progress` with its failures recorded here.
- 2026-11-30: the full preflight reds two lanes. (1) `pyforge-steward-live-test`: steward's trigger-map meta-test (`test_root_handoffs_are_declared_exactly` and its two mutation tests) requires a live test that hands the repository root to the code under test to be declared in `ROOT_HANDOFF_INPUTS`, so CI runs marshal's live job when what it reads changes. The new test reads `_bmad-output/harness-profiles/**` through `load_profiles(repo_root)`; its `marshal_live` entry is added in `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` (that file joins this story's surface, with a memlog line and a scoped stamp on `spec-pyforge-steward`). The workflow's paths already match the glob: the module's 64 tests pass. (2) `detectors-ci`'s `docs-currency` reds `docs/reference/skills-catalog.md` as stale because this worktree holds the gitignored, tool-deployed `.claude/skills/caveman/` (the session's caveman install) and the generator counts it; CI's checkout has no such directory, and this diff moves no skill. The preflight is re-run with that directory set aside for the run and restored after; the generator reading a gitignored directory is left as a follow-up, outside this story.
- 2026-11-30: the second full preflight reds `pyforge-scribe-live-test` (`test_live_tree_no_spec_is_behind_its_memlog`): a `(decision)` memlog entry on `spec-pyforge-marshal` after its last SPEC.md render marks the Spec behind, and this story must not re-render MARSHL-CAP-306 (the Phase 3 branch does). The branch's own decision line is removed before it ever reached `main`, as the no-text-change Epic 134 records only surface-reconcile events; the ruling stays in the Dream entry, the story spec and the reconcile line, which names D60 and MARSHL-CAP-306 realized with no text change. The scribe test then exits 0.
- 2026-11-30: independent review (a fresh session) approved the PR at `488f2c1466` with no blocking finding. Its two findings on this story's own diff are fixed: L1, the `marshal_live` entry in steward's trigger map reuses `_H["HARNESS_PROFILES"]` (`_bmad-output/harness-profiles/*.toml`, the glob `load_profiles` reads and the workflow path) instead of an inline, wider `**`; N1, the extra blank line before `## Epic 137` in epics.md is removed. The trigger-map module exits 0 (64 passed). Its findings L2 to L4 (MARSHL-CAP-306's overlay wording, Story 158.7's surface, the overlay in no Spec's surface) are Phase 3's, recorded in the shared hand-over notes.

## Criteria from v6 epics.md (Story 137.1)

As an operator who dispatches stories unattended to Cursor,
I want the repository's Cursor overlay to carry the packaged live-verified hook record,
So that the harness walk stops refusing every Cursor dispatch from this repository.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-306 (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/harness-profiles/cursor.toml`, `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`
**Spec:** `planning-artifacts/specs/spec-137-1-dispatch-reads-the-cursor-hook-record-through-the-repo-overlay.md`
**Given** the tracked overlay `_bmad-output/harness-profiles/cursor.toml` carries no hook record and `load_profiles` replaces the packaged Cursor profile with it whole, so `load_profiles(repo_root)` gives Cursor no `hook_live_verified` and every unattended Cursor dispatch from this repository is refused with `MRS-DISP-068`
**When** the packaged 2026-11-30 Cursor record (`hook_live_verified` and `hook_live_verified_evidence`) is copied into the overlay verbatim, and `_overlay_hook_record_error` accepts an overlay record identical to the packaged one and refuses any other
**Then** a live-tree test, shown red before the copy, holds that `load_profiles(repo_root)` reports no overlay error and gives each live-verified profile its packaged record, and the unit tests that refuse an overlay which sets or changes a record still pass
**And** a deferred-work row records the live refusal and its fix, and marshal's package and live-tree suites pass
**Status:** done

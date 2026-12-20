---
title: "83.14: A manual merge mid-dispatch never strands the session's fixes"
type: bugfix
ticket: 14
created: '2026-10-03'
status: done
baseline_revision: '3ec837c431a989d926417ed04fe7edda3c659a24'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_completion.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** On 2026-10-03 the operator merged PRs #1773 (83.10) and #1764 (83.4) by hand while their re-dispatches were running. Each supervisor then read `story_merged_on_main` as true, declared the run `completed` and exited: one session kept running unsupervised, and the fix commits it made were never verified or pushed; the operator landed them through new PRs. The same read treats a story whose earlier branch head merged as finished even though the live branch has new commits.

**Approach:** A run's completion keys on its own branch: a story counts as merged for this run only when the run's current branch head (not an earlier head of the same branch) is on `main`. When an earlier head merged but the session is still live or the branch has commits past the merged head, the supervisor keeps supervising, then verifies and opens a new PR for the remaining commits instead of declaring completion.

Ledger key: `83-14-a-manual-merge-mid-dispatch-never-strands-the-session-s-fixes`.
Type / Effort / Deps: fix / M / —.

### Living CAP citations

- the dispatch completion read (`story_merged_on_main`, Story 22.10's real-divergence rule). A defect of shipped behaviour, so no new CAP; `spec-feature-flag-governance` Q1: a `fix` needs no flag.

## Acceptance Criteria

- Given a dispatch whose branch's earlier head was merged by hand while the session is still live When the supervisor ticks Then it keeps supervising the session, and does not declare the run completed
- Given the session then finishes with commits past the merged head When the supervisor finalizes Then it verifies those commits and opens a new PR for them (landing subject `Merge <slug>/<key> into main`), never leaving them unpushed
- Given the run's own current head is on `main` When the supervisor ticks Then it completes as today
- Given the rule removed When its new test runs Then it fails (mutation)

## Boundaries & Constraints

**Always:** Decide from git facts about the run's own head. Journal the decision.

**Never:** Never leave a live session unsupervised. Never exit with unpushed commits on the story branch.

</intent-contract>

## Binding

Parent: Story 51.2 / Story 22.10 (completion and merge detection).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-03 (night, later) entry.
Ledger key: `83-14-a-manual-merge-mid-dispatch-never-strands-the-session-s-fixes`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-03 at the operator's request.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

## Review Triage Log

### 2026-10-04 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none — self-review against AC; mutation test guards the head gate)

## Auto Run Result

Summary: `gather_dispatch_git_facts` now clears `story_merged_on_main` when corroborated merge subjects name the story but the run's current worktree head is not yet on `origin/main` (`run_head_reached_ref` / `merge_base`).

Files changed:
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_completion.py` — `run_head_reached_ref` helper
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py` — apply head gate after subject corroboration
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_completion.py` — unit tests for helper
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_main_loop.py` — gather + mutation tests
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py` — `FakeVcs.merge_base` for gather tests

Review: no patch/defer entries. `followup_review_recommended: false`.

Verification:
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — 11555 passed, 6 skipped
- `pixi run --frozen -e pyforge-guild lint-types` — pass after import-order fix
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — pre-existing fail `pyforge-atlas` hard-import scan (unchanged by this diff)
- `python scripts/spec_surface_reconcile.py` — pass after `spec-pyforge-marshal` memlog reconcile

Residual risk: `run_head_reached_ref` fails closed on any `merge_base` exception (matches dispatch-land follow-up pattern).

## Criteria from v6 epics.md (Story 83.14)

As the operator who merged a PR while its re-dispatch was running,
I want the supervisor to keep supervising and land the session's later commits,
So that no session runs unsupervised and no fix is left unpushed.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** Story 51.2, Story 22.10 •
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_completion.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`; their unit tests
**Given** a dispatch whose branch's earlier head was merged by hand while the session is live
**When** the supervisor ticks and the session finishes with later commits
**Then** it keeps supervising, verifies the later commits, and opens a new PR for them
**And** a run whose own head is on `main` completes as today; removing the rule fails its new test (mutation); `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green

---
title: "85.5: Workspace clean parks unlanded commits as a preserve tag before removing the worktree"
type: feature
ticket: 5
created: '2026-10-04'
status: done
baseline_revision: '8046e1b83d3ef966fc9beff8819ae064a5d0f342'
review_loop_iteration: 0
followup_review_recommended: false
flag:
  key: pyforge.steward.workspace_preserve_tag
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "workspace clean keeps today's behaviour: a .landed.txt note or a tarball, and an unmerged recorded branch is kept and reported"
  cleanup: 90 days after ON in every environment (Q4)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-preserved-work-has-one-grammar-and-one-verb-plan.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py
  - src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py
  - src/shared/packages/pyforge-core/src/pyforge/core/flags.py
  - src/platform/config/flags.json
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `steward workspace clean` removes an unlanded scratch worktree after it archives the files into a host-local tarball (`workspace.py:866-945`). Since STEWRD-CAP-157, the recorded branch is kept when it is not on its source, so its commits survive only on that local branch. The tarball holds files, never history, and marshal:AD-81 asks for a `preserve/` tag. Low urgency: on 2026-10-04 `.steward/workspace-archive/` held 26 `.landed.txt` notes and no tarballs (review minor 8).

**Blocked:** this story needs `pyforge.core.preserve_refs`, which marshal Story 87.3 ships. Marshal's `Deps:` parser is station-local, so the gate is this ledger row, minted `blocked`. The operator flips it once marshal 87.3 is `done`.

**Unblocked 2026-10-10.** The operator ruled "lets look at each one of these and see if we can get them moving and complete them" (spec memlog). On `main` (`6d5e84cb6b`) marshal Story 87.3 is `done` (`pyforge.core.preserve_refs`, `marshal preserve tag|list`), and so is Story 87.15, the content gate the push goes through. `src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py` exposes `snapshot_worktree_commit` (:337), `tag_preserve` (:445), `run_content_gate` (:578), `push_preserve_ref` (:655) and `observe_preserve_debt` (:1011). The ledger key moved `blocked` → `backlog`. The flag `pyforge.steward.workspace_preserve_tag` is not yet in `src/platform/config/flags.json`; adding it is this story's work (Surface).

**Approach:**
- **Tag first.** Behind `pyforge.steward.workspace_preserve_tag`, before removing a worktree whose commits are not on its source, `clean` writes an annotated `preserve/<slug>/<N.M>/workspace-<sha8>` tag through `pyforge.core.preserve_refs` (or `preserve/unbound/workspace-<sha8>` when the record names no story). It snapshots uncommitted and untracked files with no branch moved.
- **Then remove.** The local tag is enough to remove the worktree (marshal:AD-81 predicate (a)).
- **Push.** The tag is pushed through the core module's content gate, or reported as debt when it cannot be.
- **Failure.** A tag that cannot be written keeps the worktree, and the record is reported `branch_kept` with the reason.
- **Tarball.** The tarball keeps only git-ignored bytes and is reported as host-local; untracked files go into the snapshot.
- **Unchanged.** A worktree already on its source keeps its `.landed.txt` note.
- **Boundary.** Steward never imports `pyforge.marshal`.

Ledger key: `85-5-workspace-clean-parks-unlanded-commits-as-a-preserve-tag-before-removing-the-worktree`.
Type / Effort / Deps: feature / S / — (cross-project gate on marshal Story 87.3; minted `blocked`).

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-165 (FR-38) and STEWRD-CAP-157 as amended 2026-10-04 (review minor 8: STEWRD-CAP-157 owns branch deletion in clean); STEWRD-CAP-155. Flag `pyforge.steward.workspace_preserve_tag`, owner steward.

## Acceptance Criteria

- Given a recorded scratch worktree with commits not on its source, an uncommitted edit and an untracked file When `steward workspace clean` removes it with the flag on Then a local `preserve/<slug>/<N.M>/workspace-<sha8>` tag exists first, its tree holds the edit and the untracked file, the result names it, and no branch moved.
- Given no network, or a push the content gate refuses When `clean` runs Then the worktree is still removed on the local tag, and the result reports the tag as preserve debt.
- Given a tag that cannot be written (for example a read-only object store) When `clean` runs Then the worktree is kept and the record is reported `branch_kept` with the reason.
- Given a worktree whose commits are all on its source When `clean` runs Then the `.landed.txt` note path is unchanged and no tag is written.
- Given git-ignored files When the tarball is written Then it holds only those, and the result reports it as host-local.
- Given the flag off When `clean` runs Then today's behaviour holds; one test file runs both states.
- Given the station's source When the meta-tests run Then no module imports `pyforge.marshal`, and `test_no_station_assumes_local_recipes.py` stays green; removing the tag-before-remove rule fails a test (mutation).

## Boundaries & Constraints

**Always:** Tag before remove. Use the one grammar module. Real git and a bare remote in tests.

**Never:** Never import `pyforge.marshal`. Never delete an unmerged branch. Never keep a worktree only because a push failed.

</intent-contract>

## Binding

Parent: `spec-pyforge-steward` STEWRD-CAP-165 (FR-38), STEWRD-CAP-157 (amended 2026-10-04), STEWRD-CAP-155.
Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-04 (later) entry.
Research: drafts' Story 85.3, corrected by review B2 (a local tag suffices; push failure is debt) and minor 8.
Ledger key: `85-5-workspace-clean-parks-unlanded-commits-as-a-preserve-tag-before-removing-the-worktree`.
Ledger status at mint: `blocked` (cross-project gate: marshal Story 87.3 ships `pyforge.core.preserve_refs`; the operator flips it). Flipped `blocked` → `backlog` 2026-10-10 by the operator's ruling, through the Tier-3 feed and `sprint-ledger-sync --project steward --allow-regression`.
Deps: — (cross-project, see above).
Minted 2026-10-04 under the operator's ruling of the same day.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- The two-state flag test: `src/shared/packages/pyforge-steward/tests/unit/test_workspace_preserve_tag.py` — runs `pyforge.steward.workspace_preserve_tag` on and off.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.

## Spec Change Log

- 2026-10-10: unblocked (marshal 87.3 and 87.15 `done`); status `blocked` → `ready-for-dev`. No acceptance criterion changed.

## Review Triage Log

### 2026-10-10 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (implementer self-review after verification green; full multi-layer review deferred to PR)

## Auto Run Result

Status: done

Summary: With `pyforge.steward.workspace_preserve_tag` on, `steward workspace clean` snapshots and tags unlanded worktrees via `pyforge.core.preserve_refs` before removal, pushes through the content gate or reports `preserve_debt`, keeps the worktree when tagging fails, leaves landed `.landed.txt` behaviour unchanged, and archives only git-ignored bytes as host-local tarballs when the flag is on.

Files changed:
- `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py` — preserve park helpers and `_archive_worktree` integration
- `src/shared/packages/pyforge-steward/tests/unit/test_workspace_preserve_tag.py` — two-state flag tests and mutation guard
- `src/platform/config/flags.json` and `flag-overlays.json` — register `pyforge.steward.workspace_preserve_tag`
- `src/platform/tests/test_openfeature_file_flags.py` and `src/shared/packages/pyforge-core/tests/unit/test_flags.py` — flag contract tests

Review: no patch/defer/intent_gap entries this pass.

Verification: `pixi run --frozen -e pyforge-steward pyforge-steward-test` passed (2289 tests); `pixi run --frozen -e pyforge-guild lint-types` exit 0; `python scripts/spec_surface_reconcile.py` exit 0 after memlog reconcile on `spec-pyforge-steward`, `spec-pyforge-unifying-strategy`, and `spec-pyforge-core`.

Residual risk: push debt reporting depends on origin reachability; repo-set cleans on secondary roots without a full platform flag tree still skip preserve (flag read deferred until a non-landed archive path).

## Criteria from v6 epics.md (Story 85.5)

As the operator whose unlanded workspace commits survive only on a local branch after `clean`,
I want `workspace clean` to tag them under `preserve/` before it removes the worktree,
So that a cleaned workspace's work lives in git, offline included.

**Type:** feature • **Effort:** S • **Deps:** — (cross-project gate: marshal's story that ships `pyforge.core.preserve_refs`; minted `blocked`, the operator flips it) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (FR-38), STEWRD-CAP-157 (as amended), STEWRD-CAP-155 •
**Flag:** `pyforge.steward.workspace_preserve_tag` (OFF: today's note-or-tarball behaviour; the unmerged branch is kept)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py`, steward unit tests; `src/platform/config/flags.json`, `flag-overlays.json`
**Spec:** `planning-artifacts/specs/spec-85-5-workspace-clean-parks-unlanded-commits-as-a-preserve-tag-before-removing-the-worktree.md`
**Given** a recorded scratch worktree whose commits are not on its source
**When** `steward workspace clean` removes it
**Then** a local `preserve/<slug>/<N.M>/workspace-<sha8>` (or `preserve/unbound/workspace-<sha8>`) tag exists first and the result names it; its push goes through the content gate or is reported as debt
**And** a tag that cannot be written keeps the worktree, reported `branch_kept` with the reason; a landed worktree keeps its `.landed.txt` note; the tarball keeps only git-ignored bytes; no station module imports `pyforge.marshal`
**Unblocked 2026-10-10** (operator ruling, spec memlog): marshal Story 87.3 (`pyforge.core.preserve_refs`, `marshal preserve tag|list`) and Story 87.15 (the content gate) are `done`; the ledger key moved `blocked` → `backlog`.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 5884, the archived Story 85.5's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (FR-38), CAP-157 (as amended), CAP-155 •

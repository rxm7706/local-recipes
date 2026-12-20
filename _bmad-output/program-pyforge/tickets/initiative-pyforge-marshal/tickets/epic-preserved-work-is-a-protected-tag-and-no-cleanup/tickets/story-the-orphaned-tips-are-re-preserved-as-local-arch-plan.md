---
title: "87.16: The orphaned tips are re-preserved as local archive tags"
type: chore
ticket: 16
created: '2026-10-04'
status: done
baseline_revision: 'f4ab1f05a8fa7368378e9b9f7bc3cf4fdc53dd9a'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-the-sweeper-reaches-remote-branches-and-never-de-plan.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-10-04 cleanup left tips reachable from no `origin` ref, no tag and no local branch:
- 98 of the 454 deleted tips;
- 8 of the 30 `attempt-preserve/*` tips the operator retired the same day, listed in Story 87.1's spec.

Their objects are still in the primary clone and gc-eligible there. GitHub keeps them only at its own discretion; the retention period is undocumented. The clone held 7,718 loose objects, above `gc.auto`'s default of 6,700, so a routine command can start `git gc --auto`. The operator ruled on 2026-10-04 (review Q4): approve local annotated archive tags now, with no outward write, and push them only after the content review.

**Approach:**
- **Script.** A one-off, dry-run-default script under `scripts/` reads the day's branch-deletion activity (the `before` sha per branch) through an injectable reader. At runtime the reader is an authenticated `gh api`; it checks `gh api rate_limit` first and fails closed. The script adds Story 87.1's retirement table.
- **Manifest.** For every tip that no ref reaches, it writes a tracked manifest under `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/`. Each row names the branch, the `before` sha, its reachability evidence, and the annotated `refs/tags/archive/heads/<branch>` tag it would write, with `Archive-From`, `Archive-Reason` and `Archive-Evidence` trailers.
- **Execute.** `--execute`, run by the operator, writes those tags **locally only**, and only for tips that are still unreachable.
- **Push.** Pushing is a separate step. The operator marks each row reviewed, and Story 87.15's content gate passes it.
- The script has no code dependency, so it can land first. It renders the archive shape AD-81 names; once Story 87.3 lands, a test pins that every name it writes parses with `pyforge.core.preserve_refs`.

Ledger key: `87-16-the-orphaned-tips-are-re-preserved-as-local-archive-tags`.
Type / Effort / Deps: chore / S / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81). A one-off recovery, so it is a `chore` with no flag.

## Acceptance Criteria

- Given a fixture of deletion events (branch, `before` sha) over a repository with a bare `origin`, where some tips are ancestors of `origin/main`, some reachable from another ref and some from nothing When the script runs without flags Then the tracked manifest lists exactly the unreachable ones with the tag each would get, and no ref changes.
- Given `--execute` When it runs Then each listed tip has a local annotated `refs/tags/archive/heads/<branch>` tag with its three trailers; a tip that became reachable since the dry run is skipped; nothing is pushed or deleted; running it again is a no-op.
- Given `gh api rate_limit` showing no authenticated quota, or a failed API call When the runtime reader runs Then the script exits 2 and writes no manifest; tests use the injected reader, never GitHub.
- **Operator-gated (not a dispatch step):** running `--execute` on the primary clone, and pushing any row, each wait for the operator's explicit confirmation. A row is pushed only after the operator marks it reviewed in the manifest and Story 87.15's gate passes it. Pausing local auto-gc (`git config gc.auto 0`) until the tags exist is the operator's choice.

## Boundaries & Constraints

**Always:** Dry run by default. Commit the manifest before any push. Fail closed on GitHub reads.

**Ask First:** `--execute` on the primary clone; every push.

**Never:** Never push from the script. Never delete a ref. Never create a branch to hold a tip.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-04 (preserved-work refs) entry.
Research: research § 2.8 and § 7.5; drafts' Story 87.12, split by the review (minor 5: this is its 87.12a); review Q4.
Ledger key: `87-16-the-orphaned-tips-are-re-preserved-as-local-archive-tags`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-04 under the operator's ruling of the same day.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- The script's test under `tests/scripts/` — expected: pass; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` — expected: pass.
- Operator, after landing: run the script dry, review the manifest, then `--execute`; push reviewed rows only after Story 87.15 lands.

## Spec Change Log

- 2026-10-09: Shipped `scripts/orphan_tip_archive.py` and fixture tests; preserve-manifests README for operator workflow. Story 87.3 parse test deferred until CAP lands.

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings:
  - (implementer self-check) AC covered by `tests/scripts/test_orphan_tip_archive.py`; `spec_surface_reconcile.py` green after memlog on `spec-pyforge-marshal`, co-governor `spec-pyforge-core` (Story 87.7 gap), and allowlist entry.

## Auto Run Result

- **Summary:** Added stdlib-only `scripts/orphan_tip_archive.py` to recover 2026-10-04 orphaned branch tips: merges GitHub `branch_deletion` activity (authenticated `gh api`, rate-limit fail-closed) with Story 87.1's attempt-preserve retirement table, writes `preserve-manifests/orphan-tip-archive-<date>.json` for unreachable tips only, and optionally creates local annotated `refs/tags/archive/heads/<branch>` tags with `Archive-From`, `Archive-Reason`, and `Archive-Evidence` trailers.
- **Files changed:**
  - `scripts/orphan_tip_archive.py` — recovery script (dry-run default, `--execute` local tags only)
  - `tests/scripts/test_orphan_tip_archive.py` — bare-remote fixtures, injected readers, AC tests
  - `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/README.md` — operator notes
  - `scripts/spec_surface_allowlist.txt` — govern the new script (same class as `worktree_sweep.py`)
  - `../../../.memlog.md` — surface reconcile + allowlist (Story 87.16)
  - `../../../.memlog.md` — co-governor reconcile for Story 87.7 paths already on main
- **Review:** No patch/defer findings from automated layers this pass.
- **Follow-up review recommendation:** false
- **Verification:** `pytest tests/scripts/test_orphan_tip_archive.py` (6 passed); `pyforge-doctor-scripts-test` (1435 passed); `pyforge-marshal-test` (12174 passed); `pyforge-deps-test` (130 passed); `lint-types` (exit 0); `python scripts/spec_surface_reconcile.py` (exit 0).
- **Residual risks:** Operator must run dry-run against the primary clone and `--execute` locally; push remains gated on Story 87.15 and per-row review. Optional follow-up: pin archive tag names against `pyforge.core.preserve_refs` when Story 87.3 test is added.

## Criteria from v6 epics.md (Story 87.16)

As the operator whose 2026-10-04 cleanup left 98 deleted tips, and 8 retired ones, reachable from nothing in the only clone that holds them,
I want a tracked manifest of every orphaned tip and a local annotated archive tag for each, pushed only after review,
So that `git gc` cannot collect them while the review runs.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234); AD-81 • **Operator-gated:** `--execute` and every push
**Surface:** a one-off, dry-run-default script under `scripts/` and its test; a tracked manifest under `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/`
**Spec:** `planning-artifacts/specs/spec-87-16-the-orphaned-tips-are-re-preserved-as-local-archive-tags.md`
**Given** the 2026-10-04 branch-deletion activity (`before` shas, read through an injectable reader) and Story 87.1's retirement table
**When** the script runs dry
**Then** the tracked manifest lists every tip reachable from no ref, with the `refs/tags/archive/heads/<branch>` tag it would write, and nothing changes
**And** `--execute`, run by the operator, writes local annotated tags only; no row is pushed until the operator marks it reviewed and Story 87.15's gate passes it; a tip already reachable is skipped

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9641 (Story 87.16's `**FR/AD:**` line: `FR-234`).

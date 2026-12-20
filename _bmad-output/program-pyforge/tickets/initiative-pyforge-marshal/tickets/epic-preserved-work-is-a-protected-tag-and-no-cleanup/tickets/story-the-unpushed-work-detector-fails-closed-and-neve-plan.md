---
title: "87.2: The unpushed-work detector fails closed and never prints a tag-minting remedy"
type: bugfix
ticket: 2
created: '2026-10-04'
status: done
followup_review_recommended: false
baseline_revision: 'fe98582a06cfb1e3b69edde46eaab05efe292c79'
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - scripts/unpushed_work_check.py
  - tests/scripts/test_unpushed_work_check_full_ref.py
  - tests/scripts/test_unpushed_work_check.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `scripts/unpushed_work_check.py` answers "is any work only on this disk?", and it has three defects.
- It fails open: its git helper returns `""` whenever git exits non-zero (`:65-71`). On 2026-10-04, while `git fsck` exited 1 on two empty loose objects, the detector reported 0 dangling commits while 20,135 existed.
- It reads only `refs/heads/*` for unpushed content. A local-only tag or a custom ref (`refs/attempt-preserve-dirty/*`, `refs/backup/*`) holding the only copy of a commit is never reported.
- Its remedy prints `git tag rescue/dangling-… && git push origin …` (`:153-170`). Sessions ran that by hand and minted 682 public lightweight tags. 23 of them re-preserved the history the 2026-07-24 purge removed; they were deleted from `origin` on 2026-10-04.

`fsck` is healthy again, so the risk has turned around. Marshal's merged check writes about 700–2,500 synthetic "marshal teardown merged-check (not a real commit)" objects a day. About 16,000 of them now pass the `--min-files` filter, so a full run would print 16,000 minting remedies.

**Approach:** Make the detector fail closed and report only. Any git call it depends on that exits non-zero makes the run exit 2 (could-not-observe), naming the command. A commit whose subject ends "(not a real commit)" is never a dangling finding. Local-only tags and custom refs whose commits are on no `origin` ref become `unpushed-ref` findings, named by full refname. "On `origin`" means reachable from a `refs/remotes/origin/*` ref, or from a tag `git ls-remote --tags origin` lists. No remedy mints anything: every remedy reads "report; do not tag", and names the operator's review and, once Story 87.3 ships it, `marshal preserve tag`. `rescued()` keeps counting the frozen legacy `rescue/dangling-*` tags, plus any `preserve/` or `archive/` tag, as holding a commit.

Ledger key: `87-2-the-unpushed-work-detector-fails-closed-and-never-prints-a-tag-minting-remedy`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- `spec-pyforge-marshal` FR-62 / AD-48 (durability is a status dimension, read from this detector) and MARSHL-CAP-287 / AD-81 (the preserve standard). A defect of shipped tooling, so it is a `fix` and carries no flag (`spec-feature-flag-governance` Q1). The operator ruled on 2026-10-04 that this hotfix ships unflagged and first: architecture review M2 and Q3.

## Acceptance Criteria

- Given a repository where `git fsck --no-reflogs`, or any other git call the detector depends on, exits non-zero When the detector runs without `--branches-only` Then it exits 2 and names the failing command; it never reports 0 dangling commits.
- Given a dangling commit whose subject ends "(not a real commit)" When the detector runs Then it is not a finding, and a real dangling commit beside it still is.
- Given a local-only annotated tag, a lightweight tag and a `refs/<custom>/*` ref, each holding a commit on no `origin` ref, against a bare `origin` When the detector runs Then each is a finding of kind `unpushed-ref` with its full refname; the same refs on a commit that `origin/main` or a tag on `origin` reaches are not.
- Given any finding When its remedy prints Then it contains neither `git tag` nor `git push`; it says "report; do not tag" and names the operator's review.
- Given a commit held only by a legacy `rescue/dangling-*` tag, or by a `preserve/` or `archive/` tag When the dangling scan runs Then it is not reported as unpreserved.
- Given `--branches-only` (the mode `marshal status` runs) When the detector runs Then its existing `unpushed-branch` output is unchanged for passing input, and a failed git call still exits 2.
- Given each rule removed When the tests run Then they fail (mutation). Tests use real git repositories and a bare remote, never the network.

## Boundaries & Constraints

**Always:** Fail closed. Match full refnames (Story 61.1). Keep the JSON shape additive, because `marshal status` reads it.

**Never:** Never mint, push or delete a ref, and never print a command that would. Never treat a name as proof that work is durable. Never call GitHub in tests.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81); FR-62 / AD-48 (amended 2026-10-04).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-04 (preserved-work refs) entry.
Research: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md` § 4 item 1, and the review's M2 and Q3.
Ledger key: `87-2-the-unpushed-work-detector-fails-closed-and-never-prints-a-tag-minting-remedy`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-04 under the operator's ruling of the same day (the review's recommended defaults).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_unpushed_work_check.py tests/scripts/test_unpushed_work_check_full_ref.py -q` — expected: pass.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` — expected: pass (the CI `scripts-suite` twin).
- On the primary checkout, read-only: `python scripts/unpushed_work_check.py --json` — expected: no remedy contains `git tag`, and the synthetic merged-check commits are not listed.

## Spec Change Log

- 2026-10-09: Shipped fail-closed observation, unpushed-ref findings, report-only remedies, and Story 87.2 test suite (bmad-build-auto).

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 2 findings — high 0, medium 0, low 0, false 2, maybe-false 0
- findings:
  - `[false]` `[reject]` Annotated tags on origin via ls-remote may not peel to commits without a local object — remote lightweight tags and branch tips cover the common case; full peel is Story 87.9 scope.
  - `[false]` `[reject]` Scanning all non-head refs may include rare git internal refs — none observed in tests; acceptable report-only noise.

## Auto Run Result

Status: done

Summary: `scripts/unpushed_work_check.py` now fails closed when git cannot be observed (exit 2, command named), parses fsck stdout even when fsck exits non-zero, skips synthetic merged-check subjects, reports local-only tags and custom refs as `unpushed-ref`, treats preserve/archive/rescue tags as rescued, and prints report-only remedies with no `git tag` or `git push`.

Files changed:
- `scripts/unpushed_work_check.py` — detector behavior per MARSHL-CAP-287 / Story 87.2 ACs
- `tests/scripts/test_unpushed_work_check.py` — new integration tests (real git, mutation checks)
- `tests/scripts/test_local_branch_full_ref_scripts.py` — remedy contract update

Review: no patches applied; two edge-case notes rejected as out of scope or already acceptable.

Follow-up review recommended: false

Verification:
- `pytest tests/scripts/test_unpushed_work_check*.py tests/scripts/test_local_branch_full_ref_scripts.py` — pass
- `pixi run -e pyforge-marshal pyforge-marshal-test` — pass
- `pixi run -e pyforge-ci pyforge-deps-test` — pass
- `pixi run -e pyforge-guild lint-types` — pass
- `python scripts/spec_surface_reconcile.py` — pass (memlog names governed paths on spec-pyforge-marshal)

## Criteria from v6 epics.md (Story 87.2)

As the operator whose detector turned a failed `git fsck` into "0 dangling commits" and whose printed remedy minted 682 public tags,
I want the unpushed-work detector to fail closed, see tags and custom refs, ignore marshal's synthetic commits and print no minting remedy,
So that "is any work only on this disk?" gets a true answer and no session mints an unreviewed tag.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** FR-62, FR-234; AD-48 (as amended), AD-81 • **Flag:** none (operator ruling 2026-10-04: the urgent hotfix ships unflagged)
**Surface:** `scripts/unpushed_work_check.py`, `tests/scripts/test_unpushed_work_check_full_ref.py`, `tests/scripts/test_unpushed_work_check.py` (new)
**Spec:** `planning-artifacts/specs/spec-87-2-the-unpushed-work-detector-fails-closed-and-never-prints-a-tag-minting-remedy.md`
**Given** a repository where a git call the detector depends on exits non-zero
**When** the detector runs
**Then** it exits 2 (could-not-observe) naming the failing command, never reporting 0 dangling commits
**And** a local-only tag or `refs/<custom>/*` ref holding a commit on no `origin` ref is an `unpushed-ref` finding; a commit whose subject ends "(not a real commit)" is never a finding; no remedy contains `git tag` or `git push`; removing each rule fails a test (mutation)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234) and `MARSHL-REQ-68` (FR-62). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9437 (Story 87.2's `**FR/AD:**` line: `FR-234`); `MARSHL-REQ-68` from `archive-v6/epics.md` line 9437 (Story 87.2's `**FR/AD:**` line: `FR-62`).

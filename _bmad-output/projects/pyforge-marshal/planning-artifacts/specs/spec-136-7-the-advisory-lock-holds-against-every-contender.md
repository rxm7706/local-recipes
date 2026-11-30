---
title: '136.7: the advisory lock holds against every contender'
type: 'fix'
created: '2026-11-30'
status: 'draft'
story: 136-7-the-advisory-lock-holds-against-every-contender
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/fs_local.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/fs.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py'
  - 'scripts/spec_surface_check.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-7-the-advisory-lock-holds-against-every-contender.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-4-9-derived-surfaces-regenerate-on-main-the-shared-store-takes-a-lock.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-2-an-antigravity-dispatch-profile-launches-agy-once-its-hook-is-live-verified.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Story 4.9's advisory lock (AD-42) can be held by two callers at once. Facts read on 2026-11-30:

- **The primitive.** `LocalFs.acquire_advisory_lock` (`adapters/fs_local.py:472-506`) opens, creating it if absent, a
  sidecar `<path>.lock`. It polls `fcntl.flock(fd, LOCK_EX | LOCK_NB)` every 0.05 s (`:108`) until the lock is taken
  or `timeout_s` passes. `release_advisory_lock` (`:508-541`) unlocks, closes the descriptor, and only then unlinks
  the sidecar. The unlink came from the code review of 2026-08-06, so that no `specs.lock` is left in the tracked
  `planning-artifacts/specs/`.
- **The race needs three contenders.**
  1. A holds the lock on the sidecar's inode I1.
  2. B has opened I1 and is polling.
  3. A unlocks and closes, and B's next poll takes the lock on I1.
  4. A unlinks the sidecar.
  5. C opens the path, which creates a new inode I2, and C's first poll takes the lock on I2.

  B and C now both hold the lock. Release's docstring (`:516-520`) calls the unlink safe for a waiter already blocked
  on the old inode. That holds for B, but not for C, which opens the path after the unlink. The existing lock tests
  (`tests/unit/test_fs_local.py:737-844`) use two contenders at most, so none of them can see it.
- **Every caller rides this one primitive** (read 2026-11-30; no second implementation exists):
  - `cli/deploy.py:1001`: `run_promote`'s lock on the tracked `specs/` directory (Story 4.9);
  - `cli/deploy.py:3847`: the ledger rewrite during promotion;
  - `cli/land.py:1313`: land's deferred-work intake;
  - `cli/land.py:1659`: land's sprint-ledger write (FR-139). `scripts/promote_sprint_status.py:711`, the write of
    `sprint-ledger-sync`, takes the same lock on purpose, to serialize with it;
  - `cli/adapters.py:1425` and `:1787`: the machine-scoped probe and smoke records (AD-37);
  - `cli/dispatch.py:6703`: the fleet-wide `factory drain` cycle lock, which exists to stop a duplicate dispatch;
  - `dispatch_land_finalize/__main__.py:336`: finalize's deferred-work write;
  - `seed/verbs/kit.py:405`: the seed kit's apply lock;
  - and Story 136.2's planned workspace-trust write (`adapters/workspace_trust.py`, not built yet).

  A double hold loses a ledger row, a promotion or a probe record, or dispatches the same story twice.
- **The row.** `DW-marshal-phase3-review-2026-11-30-1` records the race. Until this Story it named no carrier, and
  the fix it proposed raced too. An inode check after `flock` still admits a second holder while release unlocks
  before it unlinks: B locks I1 before A's unlink and finds I1 still at the path.
- **Ruling D50** (operator, 2026-11-30, the third look at `61b3b08a40`, finding T3): a marshal Story fixes the
  primitive in the Phase 3 PR. Release unlinks while it still holds the lock, then unlocks and closes. Acquire
  re-checks the inode after `flock` and retries on a mismatch. Story 136.2 depends on it, and this Story carries the
  row.

**Approach:**

- **Release.** Unlink the sidecar path while the lock is still held, then `flock(LOCK_UN)`, then close. Each step
  stays best-effort and never raises, as today. A clean release still leaves no sidecar behind.
- **Acquire.** Open the sidecar, creating it if absent, and poll `flock` as today. Once a poll succeeds, compare
  `os.fstat(fd)` with `os.stat(lock_path)` on `st_dev` and `st_ino`.
  - Equal: return the lock.
  - The path is gone (`FileNotFoundError`), or it names another inode: close the descriptor and start again from the
    open, within the same `time.monotonic()` deadline. The timeout raises `FsError` naming the path and `timeout_s`,
    as today.
  - Any other `OSError` from the stat: close the descriptor and raise `FsError`.
- **Why one holder at a time.** The path's inode changes only when the holder of that inode releases it, and that
  holder unlinks before it unlocks. A caller that holds an inode and finds that inode still at the path is therefore
  the only holder. A waiter that locked an inode already unlinked sees the mismatch and starts again. A crashed holder
  leaves its sidecar linked and unlocked (the kernel drops the `flock` when the process exits), so the next caller
  takes it at once, as today.
- **No caller changes.** The port's signatures, the `AdvisoryLock` handle, the `FsError` refusals and each caller's
  timeout stay as they are. The docstrings of `ports/fs.py:304-335` and `adapters/fs_local.py:472-541` state the new
  order and why it holds.
- **One stale comment elsewhere.** `scripts/spec_surface_check.py:397-417` (`_baseline_lock`) keeps its own inline
  lock, which never unlinks its sidecar, and calls that "the herald/marshal precedent (pyforge.herald.locking,
  fs_local.acquire_advisory_lock)". Herald's lock does keep its file. Marshal's does not: it unlinks its sidecar on
  release, and after this Story it does so while it still holds the lock. The comment is corrected to say both. It
  names herald's lock as the precedent for never unlinking, and says that marshal's primitive unlinks its sidecar
  while it still holds the lock, then unlocks and closes, and that its acquire re-checks the inode and retries
  (Story 136.7). The script stays stdlib-only and keeps its never-unlink lock; only the comment changes. Keep the
  clause "unlinks its sidecar while it still holds the lock" on one comment line, so AC8's grep finds it.
- **Tests first, shown red against today's primitive** (all in `tests/unit/test_fs_local.py`):
  - `test_three_contenders_never_hold_the_lock_at_once`: deterministic, in one process with three descriptors
    (`flock` conflicts between open file descriptions, even in one process). A holds the lock. B's acquire runs in a
    thread with a 1 s timeout. The test wraps `fcntl.flock` (the wrapper calls the real one) and waits for B's first
    failed `LOCK_NB` poll on the old sidecar. Then A releases, and C acquires from the main thread with a 0.5 s
    timeout. Oracle: exactly one of B and C returns a lock, and the other's acquire raises `FsError` on its timeout
    while that lock is held. Red today: both return a lock.
  - `test_three_processes_never_overlap_inside_the_lock`: three processes, each running 200 rounds on one path. A
    round acquires the lock, creates a marker file with `O_CREAT | O_EXCL`, sleeps 1 ms, removes the marker and
    releases. Oracle: no round meets `FileExistsError`, and all 600 rounds complete. Its red is recorded only when the
    race lands in a run; the deterministic test above is the red-first proof.
  - `test_release_unlinks_the_sidecar_before_it_unlocks`: wrappers record the order unlink, then `LOCK_UN`, then
    close, and the sidecar is gone after the release.
  - `test_acquire_retries_when_the_locked_sidecar_was_unlinked`: a wrapper on `fcntl.flock` unlinks and recreates
    the sidecar the first time a `LOCK_EX | LOCK_NB` succeeds, as a release landing between the open and the lock
    would. Acquire returns a lock whose descriptor's inode equals the path's, and the wrapper saw two descriptors.
  - `test_acquire_times_out_across_retries`: a wrapper that replaces the sidecar after every successful lock makes
    acquire raise `FsError` once `timeout_s` passes, so the retries never run past the deadline.
  - The existing lock tests (`:737-844`) pass unchanged.

Ledger key: `136-7-the-advisory-lock-holds-against-every-contender`. Type / Effort / Deps: fix / S / none. Story
136.2 depends on this Story, since its trust write holds this lock and its "cannot lose" sentence needs one holder at
a time. Story 136.4 edits `adapters/fs_local.py`, `ports/fs.py` and `tests/unit/test_fs_local.py` too (for
`list_dir`), one writer at a time. Hand order in the Phase 3 PR: 136.1, 136.7, 136.2, then steward 158.2. Flag: none
(`type: fix`, `spec-feature-flag-governance` Q1: it restores the mutual exclusion the primitive promises, and a flag
would keep the double hold reachable).

### Living CAP citations

- spec-pyforge-marshal CAP-4 (landing with a durable paper trail), realized with no text change: Story 4.9 built the
  primitive under it, through FR-33. The Spec's Constraint "Shared Tier-2 writes serialize at the integration
  boundary" is realized as written: its advisory file lock now admits one holder at a time. AD-42 is amended
  2026-11-30 (ruling D50): its rule states the release and acquire order. AD-11's target (e) now names this Story as
  the condition of its no-loss sentence. CAP-306 gains no clause, so ruling D46 tags none here. No new CAP and no new
  FR.

## Boundaries & Constraints

**Always:**
- Keep the port's signatures, the `AdvisoryLock` handle and the `FsError` refusals.
- In release, unlink before unlocking, and unlock before closing.
- In acquire, check device and inode after every successful `flock`, and retry within the one deadline.
- Keep release best-effort and never raising. It is still called at most once per successful acquire.
- Show each new test red against today's primitive before the fix, recording the failing assertion's text. The
  three-process test's red is recorded only when it reproduces.
- At landing, close `DW-marshal-phase3-review-2026-11-30-1`: `status: resolved`, a `verified:` line that cites this
  Story's merge and the new tests' node ids, and a `resolution:` line.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never leave the sidecar behind after a release (the 2026-08-06 review's tracked `specs.lock`).
- Never add a second lock implementation, a lock registry or staleness detection.
- Never change a caller or a caller's timeout.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `release_advisory_lock` unlocks and closes before it unlinks the sidecar, so a waiter on the old inode and
a caller that opens a fresh file can both hold the lock when three contend, and every marshal lock rides this one
primitive
**When** release unlinks the sidecar while it still holds the lock, then unlocks and closes, and acquire compares the
held descriptor's device and inode with the path's after each successful `flock`, closing and retrying within the
same deadline on a mismatch or a missing path
**Then** three contenders never hold the lock at once, in one process with three descriptors and across three
processes; release unlinks before it unlocks; acquire retries past an unlinked sidecar and times out across retries;
and the existing lock tests and every caller's tests pass unchanged
**And** `scripts/spec_surface_check.py`'s lock comment states marshal's release order instead of calling marshal's
lock a never-unlink precedent, `DW-marshal-phase3-review-2026-11-30-1` is closed citing this Story, and marshal's
suites and `lint-types` exit 0

- **AC1 — The new primitive tests.** Expected: exit 0, 5 passed. Red first against today's primitive (exit 1,
  recorded with the failing assertion's text).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_three_contenders_never_hold_the_lock_at_once" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_three_processes_never_overlap_inside_the_lock" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_release_unlinks_the_sidecar_before_it_unlocks" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_acquire_retries_when_the_locked_sidecar_was_unlinked" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_acquire_times_out_across_retries"
  ```

- **AC2 — The module's existing tests pass unchanged.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py -q
  ```

- **AC3 — Every caller's tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_land.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_finalize.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_seed_kit.py \
    src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py
  ```

- **AC4 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC5 — Marshal's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

- **AC7 — The row is closed, citing this Story.** Run on the landing commit. The block is found by its exact heading
  id, so `…-11-30-10` is never taken for `…-11-30-1`. Expected: exit 0 from each command.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if x.split(':',1)[0].strip()=='DW-marshal-phase3-review-2026-11-30-1']; sys.exit(0 if len(b)==1 and '  status: resolved' in b[0] and 'Story 136.7' in b[0] else 1)"
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

- **AC8 — `spec_surface_check.py`'s comment states marshal's release order.** Red first: the first command exits 1
  on today's comment, which holds "herald/marshal precedent". Expected: exit 0 from each command.

  ```bash
  ! grep -q 'herald/marshal precedent' scripts/spec_surface_check.py
  grep -q 'unlinks its sidecar while it still holds the lock' scripts/spec_surface_check.py
  grep -q 'Story 136.7' scripts/spec_surface_check.py
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-4 (realized, no text change; Story 4.9 built the primitive under it,
  through FR-33) and FR-33 (realized); the Spec's Constraint "Shared Tier-2 writes serialize at the integration
  boundary" (realized as written); AD-42 amended 2026-11-30 (ruling D50: release unlinks while it holds the lock,
  and acquire checks the inode and retries); AD-11's target (e) amended 2026-11-30 to name this Story as the condition
  of its no-loss sentence. No new CAP and no new FR.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D50, and D30 as amended by D37, recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`;
  the third look at `61b3b08a40`, finding T3.
- Deferred work: this Story carries `DW-marshal-phase3-review-2026-11-30-1` and closes it at landing.
- Epic: Epic 136.
- Ledger key: `136-7-the-advisory-lock-holds-against-every-contender`. Steward's ledger has its own
  `136-7-each-sharded-suite-splits-by-recorded-durations`, a different project's key.
- Within marshal: Story 136.2 depends on this Story. Story 136.4 shares three files with it, one writer at a time.
- Landing: branch `harness-parity-phase3`, the Phase 3 PR (ruling D50; D30 as amended by D37); hand order 136.1,
  136.7, 136.2, then steward 158.2.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**` (AGENTS.md pre-PR
  checklist item 5).
- Co-governor, at implementation time: `spec-pyforge-doctor` owns `scripts/spec_surface_check.py`'s stamp lock
  (its CAP-59, the read-modify-write race closed). The baseline names no Spec for that file at `61b3b08a40`. If
  `spec-surface-check` names `spec-pyforge-doctor` for it when the comment changes, append its memlog line
  ("Surface reconcile <date>: scripts/spec_surface_check.py, the `_baseline_lock` comment states marshal's release
  order (marshal Story 136.7); no behaviour changes") and stamp it scoped with `--spec pyforge-doctor/spec-pyforge-doctor`.
  CAP-59's text does not move.
- Surface gate: `scripts/spec_surface_check.py` and `planning-artifacts/deferred-work-ledger.md` lie outside marshal's
  default dispatch surface, and Epic 136 declares no `[epic_surfaces]` entry, so a dispatched run would meet
  `MRS-GATE-007` on them. This Story hand-lands in the Phase 3 PR.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted `draft` after the third look at `61b3b08a40` (finding T3: Story 136.2 built on a lock that two
  callers can hold when three contend, said the race was closed, and no Story fixed the lock) and the operator's
  ruling D50 of that day. The Story fixes the primitive in the Phase 3 PR, Story 136.2 depends on it, and it carries
  `DW-marshal-phase3-review-2026-11-30-1`, whose fix line, caller list and severity were corrected the same day. AD-42
  is amended, and AD-11's target (e) names this Story. CAP-4 is realized with no text change, so no SPEC.md text
  moves. Nothing is implemented.
- 2026-11-30, the same day, at the coordinator's request: `scripts/spec_surface_check.py:397-417` cites marshal's
  lock as a never-unlink precedent, which stays wrong after this Story (release still unlinks, only while it holds
  the lock). The script joins the surface. A step corrects the comment to state this Story's release order, and AC8
  checks it by grep. A conditional `spec-pyforge-doctor` co-governor line covers the stamp, since doctor's CAP-59 owns
  that script's lock. Nothing is implemented.

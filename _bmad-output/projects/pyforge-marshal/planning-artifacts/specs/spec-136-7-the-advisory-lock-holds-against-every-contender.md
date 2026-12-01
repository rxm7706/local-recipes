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
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py'
  - 'scripts/spec_surface_check.py'
  - 'scripts/promote_sprint_status.py'
  - '.gitignore'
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
  - `cli/deploy.py:3847`: `run_reconcile_completions`' ledger rewrite (`deploy reconcile-completions`), which locks
    the ledger's directory, not the ledger (see "Two locks for one ledger" below);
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
- **Two locks for one ledger** (the fourth look at `af667ccc03`, the Medium "136.7: residual races"; it predates
  Phase 3). `run_reconcile_completions` (`cli/deploy.py:3847`) locks `ledger_path.parent`, so its sidecar is
  `_bmad-output/projects/<slug>/planning-artifacts.lock`. Land's `_promote_sprint_ledger` (`cli/land.py:1659`) and
  `sprint-ledger-sync` (`scripts/promote_sprint_status.py:711`) lock the ledger file, whose sidecar is
  `planning-artifacts/sprint-status-ledger.yaml.lock`. All three rewrite the same `sprint-status-ledger.yaml`, but the
  reconcile never excludes the other two, so either side can overwrite the other's rewrite. The reconcile's contention
  test (`tests/unit/test_deploy.py:4225`) holds the directory's lock, so it never saw this. Recorded as
  `DW-marshal-phase3-review-2026-11-30-2`.
- **A process on old code keeps the race.** This Story fixes new code only. A process started before it lands, such
  as a long-running `factory drain`, a dispatch supervisor or a session in a worktree on an older branch, still
  unlocks and closes before it unlinks by path. So it can remove the sidecar a new-code holder holds, and a third
  caller then creates a fresh one. The shared stores make this reachable across worktrees: the fleet drain's cycle
  lock sits in the shared `implementation-artifacts/` store (`core/dispatch_fleet.py:442`), and the probe and smoke
  records sit in the machine state directory.
- **Small faults in the primitive.**
  - A negative `timeout_s` is refused only after the `mkdir` and the open (`adapters/fs_local.py:484-492`, Story
    134.2's fix for `DW-FU-4-9-2`), so the refusal leaks the descriptor.
  - Once a retry exists, acquire needs a place for its deadline check on the retry path.
  - The module imports `fcntl` at module level (`:59`), so `fs_local` cannot be imported on win-64.
    `pyforge-foundry-full` installs marshal there (`pixi.toml:1257`, a win-64 environment in `pixi.lock`). This is
    `DW-FU-4-9`, open since Story 4.9.
  - Two docstrings are stale. `ports/fs.py:65-75` names `run_promote` as the sole caller and the tracked `specs/` as
    the one store. `adapters/fs_local.py:39-44` says the lock file is "opened once".
  - The comment on the reconcile's timeout constant (`cli/deploy.py:373-380`) says the lock is on "the tracked
    ledger's own parent directory" and is "Acquired on the ledger's parent" (the fifth look at `5719903647`, a Low).
- **`sprint-ledger-sync` on win-64** (the fifth look at `5719903647`, a Medium). `_write_ledger_locked`
  (`scripts/promote_sprint_status.py:693-716`) imports `fs_local` and falls back to a direct write on `ImportError`.
  On win-64 that import fails today, so the script writes the ledger directly. Once `fs_local` imports there and its
  acquire refuses, the script turns the refusal into `SystemExit` and stops on every write. `sprint-ledger-sync` runs
  from `guild-tasks` (`pixi.toml:1849-1851`), which `pyforge-foundry-full` composes for win-64 (`pixi.toml:1257`).
- **Land holds the ledger lock across a network push** (the fifth look, a Low). Land takes the ledger file's lock at
  `cli/land.py:1659` and releases it at `:1878`. Between the two it publishes the ledger commit
  (`vcs.commit_paths_onto_remote_tip`, `:1817`), a push bounded only by git's own timeout. `sprint-ledger-sync` already
  waits on that lock today. Once the reconcile takes the same lock, it waits too.
- **Four sidecars are not ignored.** A holder that crashes leaves its sidecar behind: the kernel drops the `flock`,
  not the file. `.gitignore:829` ignores only `planning-artifacts/specs.lock`. These four are not ignored, so a
  `git add -A` would stage any of them:
  - `_bmad-output/projects/<slug>/planning-artifacts.lock` (the reconcile, before this Story);
  - `planning-artifacts/sprint-status-ledger.yaml.lock` (land and `sprint-ledger-sync`);
  - `planning-artifacts/deferred-work-ledger.md.lock` (land's intake and finalize);
  - the seed kit's `.marshal-kit.lock` at the repository root (`seed/verbs/kit.py:405`).
- **Ruling D50** (operator, 2026-11-30, the third look at `61b3b08a40`, finding T3): a marshal Story fixes the
  primitive in the Phase 3 PR. Release unlinks while it still holds the lock, then unlocks and closes. Acquire
  re-checks the inode after `flock` and retries on a mismatch. Story 136.2 depends on it, and this Story carries the
  row. The fourth look at `af667ccc03` (its Medium "136.7: residual races" and its 136.x Lows) adds the faults above
  to this Story, and the fifth look at `5719903647` (its Medium "136.7's win32 guard breaks `sprint-ledger-sync` on
  win-64" and its 136/43 Lows) adds the rest. Fix-now is the default, and each sits in this Story's files or one line
  beside them.

**Approach:**

- **Release.** Compare `os.fstat(fd)` with `os.stat(lock.path)` on `st_dev` and `st_ino`.
  - Equal (the path still names the file this lock holds): unlink the path while the lock is still held, then
    `flock(LOCK_UN)`, then close.
  - The path is gone, or names another file: leave the path alone, then unlock and close. Only an old-code releaser
    can bring this about, by unlinking by path; the file now at the path belongs to whoever opened it next. A
    new-code release never removes a file it does not hold.

  Each step stays best-effort and never raises, as today. A clean release still leaves no sidecar behind.
- **Acquire.**
  - First, refuse a negative `timeout_s` with `FsError`, before the `mkdir` and the open, so the refusal opens
    nothing.
  - Then open the sidecar, creating it if absent, and poll `flock` as today. Once a poll succeeds, compare
    `os.fstat(fd)` with `os.stat(lock_path)` on `st_dev` and `st_ino`:
    - Equal: return the lock.
    - The path is gone (`FileNotFoundError`), or it names another inode: close the descriptor. Then check the
      deadline. If `time.monotonic()` has reached it, raise the timeout `FsError`, naming the path and `timeout_s` as
      today. Otherwise reopen at once, with no sleep: the file at the path changed after this descriptor was opened,
      so the next open reaches the current one.
    - Any other `OSError` from the stat: close the descriptor and raise `FsError`.
- **Why one holder at a time.** The path's inode changes only when the holder of that inode releases it, and that
  holder unlinks before it unlocks. A caller that holds an inode and finds that inode still at the path is therefore
  the only holder. A waiter that locked an inode already unlinked sees the mismatch and starts again. A crashed holder
  leaves its sidecar linked and unlocked (the kernel drops the `flock` when the process exits), so the next caller
  takes it at once, as today. This holds among processes that run this Story's code.
- **Residual risk, accepted: the mixed-version window.** A process started before this Story lands still runs the
  old release, so it unlocks before it unlinks by path. It can therefore remove a new holder's sidecar, and a third
  caller then holds a fresh file. The release check above keeps a new-code releaser from spreading such a loss, but
  it cannot stop the old one. The window closes once every process that takes a marshal lock has restarted on the
  landed code: running drains, dispatch supervisors, and sessions in worktrees on older branches. Landing restarts
  none of them. AD-42 names this window.
- **`fcntl` only where it exists** (`DW-FU-4-9`). `adapters/fs_local.py` imports `fcntl` under
  `if sys.platform != "win32":`. Both lock methods check `sys.platform` first. On `win32`, acquire raises `FsError`
  ("advisory locks need fcntl, which win32 lacks") before the `mkdir` and the open. Release returns at once there,
  and is never reached, since acquire never succeeds. mypy reads the platform check. No second lock implementation
  is added, so marshal's locks refuse on win-64 instead of the whole module failing to import.
- **`sprint-ledger-sync` keeps its direct write on win32** (the fifth look's Medium; fix-now, no ruling).
  `_write_ledger_locked` (`scripts/promote_sprint_status.py:693-716`) checks `sys.platform == "win32"` first, before
  the import, and there writes `dest` directly, as it does today when the import fails. On win32 every marshal lock
  refuses, so land's ledger write (`MRS-LAND-011`) and the reconcile (`MRS-DEPLOY-024`) refuse with their WARNs and
  never write the ledger. `sprint-ledger-sync` is the ledger's one writer there, and two of its runs at once can still
  overwrite each other, as today. The function's docstring says so. Off win32 the function is unchanged, and no
  other line of the script changes. A refusal on win-64 instead would need an operator ruling, since
  `pyforge-foundry-full` is the default laptop install (fnd:CAP-12).
- **One lock for one ledger** (`DW-marshal-phase3-review-2026-11-30-2`). `run_reconcile_completions`
  (`cli/deploy.py:3847`) locks `ledger_path`, the ledger file, as land and `sprint-ledger-sync` do, so all three
  writers of a ledger serialize on one sidecar. `MRS-DEPLOY-024`'s lock message names the ledger file
  (`:3855`). The comment above it (`:3835-3845`) says the lock is the one land and `sprint-ledger-sync` take. The
  constant's comment (`:373-380`) names the ledger file in place of "the tracked ledger's own parent directory" and
  "the ledger's parent", and keeps its "never `specs_dir`" clause (AC11). Its timeout (`_LEDGER_LOCK_TIMEOUT_S`, 5 s,
  `:381`) and every other caller stay as they are.
  - **A land push now makes the reconcile wait.** Land holds the ledger file's lock across its publish push
    (`cli/land.py:1659` to `:1878`, the push at `:1817`). A reconcile that runs during that push waits its 5 s, then
    refuses with `MRS-DEPLOY-024`. That WARN leaves the ledger untouched, the spec promotion still proceeds, and the
    next run converges (AD-6). This is the exclusion this Story adds, not a regression, and the timeout stays 5 s.
    `sprint-ledger-sync` meets the same wait against land today.
- **The four sidecars are ignored.** Beside `.gitignore:829`'s `specs.lock` line, one comment line names Story 136.7
  and AD-42 and says only a crashed holder leaves these files. Four patterns follow:
  - `_bmad-output/projects/*/planning-artifacts.lock` (left only by a holder that crashed before this Story);
  - `_bmad-output/projects/*/planning-artifacts/sprint-status-ledger.yaml.lock`;
  - `_bmad-output/projects/*/planning-artifacts/deferred-work-ledger.md.lock`;
  - `/.marshal-kit.lock`.
- **No other caller changes**, but `sprint-ledger-sync`'s win32 branch above. The port's signatures, the
  `AdvisoryLock` handle, the `FsError` refusals and each caller's timeout stay as they are.
- **Docstrings.**
  - The method docstrings (`ports/fs.py:304-335`, `adapters/fs_local.py:472-541`) state the new order, the release
    check, the platform refusal and why one holder at a time holds.
  - The module docstrings (`ports/fs.py:65-75`, `adapters/fs_local.py:39-44`) say that every marshal lock rides the
    pair, not `run_promote` alone, and that acquire reopens the sidecar on a retry.
  - The two `test_deploy.py` docstrings that name the reconcile's lock as `ledger_path.parent` (`:4168`, `:4200`)
    name the ledger file.
- **One stale comment elsewhere.** `scripts/spec_surface_check.py:397-417` (`_baseline_lock`) keeps its own inline
  lock, which never unlinks its sidecar. It calls that "the herald/marshal precedent (pyforge.herald.locking,
  fs_local.acquire_advisory_lock)". That is wrong twice:
  - herald deleted `pyforge.herald.locking` in `500ec4c562`;
  - marshal's primitive unlinks its sidecar on release, and after this Story it does so while it still holds the
    lock.

  The comment is rewritten to name no herald module. It says that this script's lock never unlinks its sidecar, and
  that marshal's primitive instead unlinks its sidecar while it still holds the lock, then unlocks and closes, and
  that its acquire re-checks the inode and retries (Story 136.7). The script stays stdlib-only and keeps its
  never-unlink lock; only the comment changes. Keep the clause "unlinks its sidecar while it still holds the lock" on
  one comment line, so AC8's grep finds it.
- **Tests first, shown red against today's code** (all in `tests/unit/test_fs_local.py` but the last two):
  - `test_three_contenders_never_hold_the_lock_at_once`: deterministic, in one process with three descriptors
    (`flock` conflicts between open file descriptions, even in one process). A holds the lock. B's acquire runs in a
    thread with a 1 s timeout. The test wraps `fcntl.flock` (the wrapper calls the real one) and waits for B's first
    failed `LOCK_NB` poll on the old sidecar. Then A releases, and C acquires from the main thread with a 0.5 s
    timeout. Oracle: exactly one of B and C returns a lock, and the other's acquire raises `FsError` on its timeout
    while that lock is held. Red today: both return a lock.
  - `test_three_processes_never_overlap_inside_the_lock`: three worker processes on one path.
    - How they start: each is `subprocess.Popen([sys.executable, "-c", _WORKER, <path>, "100"])`, not
      `multiprocessing`. So Python 3.14's `forkserver` start method, pickling and this test's monkeypatches never
      reach them. `_WORKER` is a module constant that imports only `pyforge.marshal.adapters.fs_local`.
    - One round: acquire with `timeout_s=30.0`, create a marker file with `O_CREAT | O_EXCL`, sleep 1 ms, remove the
      marker, release. Then sleep 2 ms outside the lock, so a releaser does not starve the others' 0.05 s poll.
    - A worker exits 0 after its 100 rounds. It exits 3 on `FileExistsError`, and 4 when an acquire times out.
    - The parent waits on one 120 s deadline that the three workers share: each `communicate` gets the time left
      (`max(0.0, deadline - time.monotonic())`), so the wall bound is 120 s, not 3 × 120 s (the fifth look, a Low).
      On expiry it kills all three and fails, naming the wall time.
    - Oracle: all three exit 0, so all 300 rounds complete with no overlap.
    - It runs inside the package suite's `-n auto --cov`. The children are not measured for coverage, and nothing
      asserts on timing.
    - Its red is recorded only when the race lands in a run; the deterministic test above is the red-first proof.
  - `test_release_unlinks_the_sidecar_before_it_unlocks`: wrappers record the order unlink, then `LOCK_UN`, then
    close, and the sidecar is gone after the release.
  - `test_release_leaves_a_sidecar_that_names_another_file`: after acquire, the test unlinks the sidecar and creates
    a new file at its path, as an old-code releaser's unlink and a fresh caller's open would. Release leaves that file
    in place, with its inode unchanged, and still unlocks and closes its own descriptor. Red today: release removes
    it.
  - `test_acquire_retries_when_the_locked_sidecar_was_unlinked`: a wrapper on `fcntl.flock` unlinks and recreates
    the sidecar the first time a `LOCK_EX | LOCK_NB` succeeds, as a release landing between the open and the lock
    would. Acquire returns a lock whose descriptor's inode equals the path's, and the wrapper saw two descriptors.
  - `test_acquire_times_out_across_retries`: a wrapper that replaces the sidecar after every successful lock makes
    acquire raise `FsError` once `timeout_s` passes, so the retries never run past the deadline.
  - `test_a_negative_timeout_opens_nothing`: `timeout_s=-1` on a path whose parent directory does not exist raises
    `FsError`, and afterwards neither the parent directory nor the sidecar exists. Red today: the refusal comes after
    the `mkdir` and the open.
  - `test_fs_local_imports_and_refuses_without_fcntl`: a worker process
    (`subprocess.run([sys.executable, "-c", _NO_FCNTL_WORKER, <path>], timeout=60)`) sets `sys.modules["fcntl"] =
    None`, so any `import fcntl` raises `ImportError`, and `sys.platform = "win32"`. Then it imports
    `pyforge.marshal.adapters.fs_local` and calls `LocalFs().acquire_advisory_lock(<path>, timeout_s=1.0)`.
    - It exits 0 when the import succeeds, acquire raises `FsError` naming the platform, and no sidecar exists. It exits
      2 on `ImportError`, and 3 on any other outcome.
    - It imports nothing from `pyforge` before both patches. If a stdlib module on the import chain branches on
      `sys.platform` when it is imported, the worker imports that module first, but never `fs_local` or a module that
      imports `fcntl`.
    - Oracle: exit 0. Red today: exit 2, from the module-level import.
    - It replaces the AST read the fourth look specified, which showed where the import sits, not that the module
      imports where `fcntl` is missing (the fifth look, a Low).
  - `test_acquire_refuses_on_win32_before_any_open`: with `sys.platform` monkeypatched to `"win32"`, acquire raises
    `FsError` naming the platform, and no sidecar exists afterwards. Red today: acquire locks and returns.
  - In `tests/unit/test_promote_sprint_status_regressions.py`, `test_sprint_ledger_sync_writes_directly_on_win32`:
    with `sys.platform` monkeypatched to `"win32"` and `LocalFs.acquire_advisory_lock` replaced by a spy that records
    the call and raises `FsError`, `_write_ledger_locked(dest, text)` writes `text` to `dest`, raises no
    `SystemExit`, never calls the spy, and leaves no `dest.lock`.
    - Red today: the import succeeds on Linux, so the spy records one call and the write raises `SystemExit`.
    - The module docstring's count of the tests it keeps goes from 19 to 20.
    - The module is marked `live_tree`, so `pyforge-marshal-live-test` runs it.
  - In `tests/unit/test_deploy.py`, `test_reconcile_completions_ledger_lock_contention_reports_warn_and_skips_the_write`
    (`:4225`) has its holder take the lock on `ledger_path`, the lock land and `sprint-ledger-sync` take, instead of
    `ledger_path.parent` (`:4252`). Its docstring says so. The rest of its oracle is unchanged: `MRS-DEPLOY-024`, the
    ledger untouched, `harness.ledger_calls == []`, and the spec still promoted. Red today: the reconcile locks the
    directory, so a holder on the ledger file does not block it, and the reconcile rewrites the ledger.
  - The existing lock tests (`test_fs_local.py:737-844`) pass unchanged. So does every other caller test, apart from
    the one `test_deploy.py` test above, the two docstrings named under Docstrings, and the count in
    `test_promote_sprint_status_regressions.py`'s module docstring.

Ledger key: `136-7-the-advisory-lock-holds-against-every-contender`. Type / Effort / Deps: fix / M / none (S until
the fourth look added the reconcile's lock, the release check, the platform guard and the ignore lines). Story
136.2 depends on this Story, since its trust write holds this lock and its "cannot lose" sentence needs one holder at
a time. Story 136.4 edits `adapters/fs_local.py`, `ports/fs.py` and `tests/unit/test_fs_local.py` too (for
`list_dir`), one writer at a time. Hand order in the Phase 3 PR: 136.1, 136.7, 136.2, then steward 158.2. Flag: none
(`type: fix`, `spec-feature-flag-governance` Q1: it restores the mutual exclusion the primitive promises, and a flag
would keep the double hold reachable).

### Living CAP citations

- spec-pyforge-marshal CAP-4 (landing with a durable paper trail), realized with no text change: Story 4.9 built the
  primitive under it, through FR-33. The Spec's Constraint "Shared Tier-2 writes serialize at the integration
  boundary" is realized as written: its advisory file lock now admits one holder at a time, and one ledger's writers
  take one lock. AD-42 is amended 2026-11-30 (ruling D50): its rule states the release and acquire order. It is
  amended again the same day after the fourth look at `af667ccc03`: release removes only the file it holds, one
  ledger's three writers take one lock, and the mixed-version window is residual risk. AD-11's target (e) now names
  this Story as the condition of its no-loss sentence. CAP-306 gains no clause, so ruling D46 tags none here. No new
  CAP and no new FR.

## Boundaries & Constraints

**Always:**
- Keep the port's signatures, the `AdvisoryLock` handle and the `FsError` refusals.
- In release, unlink only when the path still names the held file, unlink before unlocking, and unlock before
  closing.
- In acquire, refuse a negative timeout before any `mkdir` or open; check device and inode after every successful
  `flock`; and on a mismatch close, check the deadline, then retry within the one deadline.
- Keep release best-effort and never raising. It is still called at most once per successful acquire.
- Show each new test, and the changed `test_deploy.py` test, red against today's code before the fix, recording the
  failing assertion's text. The three-process test's red is recorded only when it reproduces.
- At landing, close `DW-marshal-phase3-review-2026-11-30-1`, `DW-marshal-phase3-review-2026-11-30-2` and
  `DW-FU-4-9`. Each gets `status: resolved`, a `verified:` line that cites this Story's merge and the node ids of the
  tests that prove it, and a `resolution:` line naming Story 136.7.
- The `resolution:` line of `DW-marshal-phase3-review-2026-11-30-1` names the mixed-version window as residual risk,
  in those words. Never claim the race is closed for a process started before the merge.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never leave the sidecar behind after a release that held the file at the path (the 2026-08-06 review's tracked
  `specs.lock`).
- Never remove a file at the sidecar path that the releasing descriptor does not hold.
- Never add a second lock implementation (no `msvcrt` path for win32), a lock registry or staleness detection.
- Never change a caller or a caller's timeout, except `run_reconcile_completions`' lock path, which moves to the
  ledger file, and `sprint-ledger-sync`'s win32 branch, which keeps its direct write.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `release_advisory_lock` unlocks and closes before it unlinks the sidecar, so a waiter on the old inode and
a caller that opens a fresh file can both hold the lock when three contend; every marshal lock rides this one
primitive; `deploy reconcile-completions` locks the ledger's directory while land and `sprint-ledger-sync` lock the
ledger file; a negative timeout leaks a descriptor; `fs_local` cannot be imported on win-64, and once it can,
`sprint-ledger-sync` would exit on every write there; and four sidecars are not ignored
**When** release unlinks the sidecar while it still holds the lock and only when the path still names the held file,
then unlocks and closes; acquire refuses a negative timeout before it opens anything, and compares the held
descriptor's device and inode with the path's after each successful `flock`, closing, checking the deadline and
retrying on a mismatch or a missing path; `fcntl` is imported only off win32, where acquire refuses; `sprint-ledger-sync`
writes directly on win32, before it imports the lock; the reconcile locks the ledger file, and its comments say so; and
the four sidecars are ignored
**Then** three contenders never hold the lock at once, in one process with three descriptors and across three
processes; release unlinks before it unlocks and leaves a file it does not hold; acquire retries past an unlinked
sidecar and times out across retries; `fs_local` imports where `fcntl` is missing and its acquire refuses there;
`sprint-ledger-sync` writes the ledger on win32 without the lock; a holder of land's ledger lock blocks the
reconcile; and the existing lock tests and every other caller test pass unchanged
**And** `scripts/spec_surface_check.py`'s lock comment states marshal's release order and names no herald module; no
comment in `cli/deploy.py` names the ledger's directory as the reconcile's lock; the three rows
(`DW-marshal-phase3-review-2026-11-30-1` and `-2`, `DW-FU-4-9`) are closed, each citing this Story; CFE's pull-request
lane, which that script's change triggers, passes; the mixed-version window is named as residual risk; and marshal's
suites and `lint-types` exit 0

AC1 to AC1e each carry one proof, so each reads its own red and its own count (the fifth look, a Low: AC1 bundled
four).

- **AC1 — One holder at a time.** Expected: exit 0, 2 passed. Red first: the deterministic three-contender test exits
  1 against today's code, recorded with the failing assertion's text. The three-process test's red is recorded only
  when the race reproduces.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_three_contenders_never_hold_the_lock_at_once" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_three_processes_never_overlap_inside_the_lock"
  ```

- **AC1b — A holder of land's ledger lock blocks the reconcile.** Expected: exit 0, 1 passed. Red first against
  today's `cli/deploy.py:3847` (exit 1: no `MRS-DEPLOY-024`, and the ledger rewritten).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py::test_reconcile_completions_ledger_lock_contention_reports_warn_and_skips_the_write"
  ```

- **AC1c — Release unlinks before it unlocks, and only the file it holds.** Expected: exit 0, 2 passed. Red first:
  exit 1, 2 failed, since today's release unlocks and closes before it unlinks and removes whatever file the path
  names.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_release_unlinks_the_sidecar_before_it_unlocks" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_release_leaves_a_sidecar_that_names_another_file"
  ```

- **AC1d — Acquire retries within one deadline and opens nothing for a negative timeout.** Expected: exit 0, 3
  passed. Red first: exit 1, 3 failed, since today's acquire returns at its first successful `flock` and refuses a
  negative timeout only after the `mkdir` and the open.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_acquire_retries_when_the_locked_sidecar_was_unlinked" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_acquire_times_out_across_retries" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_a_negative_timeout_opens_nothing"
  ```

- **AC1e — win32: the module imports where `fcntl` is missing, acquire refuses before any open, and
  `sprint-ledger-sync` still writes.** Expected: exit 0, 3 passed. Red first: exit 1, 3 failed (the worker exits 2;
  acquire locks and returns; the spy records a call and the write raises `SystemExit`).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_fs_local_imports_and_refuses_without_fcntl" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_acquire_refuses_on_win32_before_any_open" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py::test_sprint_ledger_sync_writes_directly_on_win32"
  ```

- **AC2 — The module's existing tests pass unchanged.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py -q
  ```

- **AC3 — Every caller's tests pass**, unchanged apart from AC1b's test, the two `test_deploy.py` docstrings, and
  AC1e's new test with its module docstring's count. `test_promote_sprint_status_regressions.py` is the
  `sprint-ledger-sync` caller's. Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py \
    src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py \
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

- **AC7 — The three rows are closed, each citing this Story.** Run on the landing commit. Each block is found by its
  exact heading id, so `…-11-30-10` is never taken for `…-11-30-1`, nor `DW-FU-4-9-2` for `DW-FU-4-9`. The check reads
  only each row's own `resolution:` and `verified:` lines. Each row's `story:` line already names Story 136.7, so a
  match anywhere in the block would pass before the closure. The first row's `resolution:` line must also name the
  mixed-version window. Red first: exit 1 today, since no row has a `resolution:` line naming Story 136.7. Expected:
  exit 0 from each command.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md').read(); ids=('DW-marshal-phase3-review-2026-11-30-1','DW-marshal-phase3-review-2026-11-30-2','DW-FU-4-9'); bs={i:[x for x in t.split('\n### ') if x.split(':',1)[0].strip()==i] for i in ids}; ls=lambda b,k:[l for l in b.splitlines() if l.startswith('  '+k+':')]; ok=all(len(bs[i])==1 and '  status: resolved' in bs[i][0] and any('Story 136.7' in l for l in ls(bs[i][0],'resolution')) and any('Story 136.7' in l for l in ls(bs[i][0],'verified')) for i in ids) and any('mixed-version' in l for l in ls(bs[ids[0]][0],'resolution')); sys.exit(0 if ok else 1)"
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

- **AC8 — `spec_surface_check.py`'s comment states marshal's release order and names no herald module.** Red first:
  the first two commands exit 1 on today's comment, which holds "herald/marshal precedent" and
  `pyforge.herald.locking`. Expected: exit 0 from each command.

  ```bash
  ! grep -q 'herald/marshal precedent' scripts/spec_surface_check.py
  ! grep -q 'pyforge.herald.locking' scripts/spec_surface_check.py
  grep -q 'unlinks its sidecar while it still holds the lock' scripts/spec_surface_check.py
  grep -q 'Story 136.7' scripts/spec_surface_check.py
  ```

- **AC9 — CFE's pull-request lane passes.** A change to `scripts/spec_surface_check.py` triggers
  `.github/workflows/cfe-regression-net.yml`, whose pull-request job (`cfe-meta`) runs this task. Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild test-ci-meta
  ```

- **AC10 — The four sidecars are ignored.** Red first: each command exits 1 today. Expected: exit 0 from each
  command.

  ```bash
  git check-ignore -q _bmad-output/projects/pyforge-marshal/planning-artifacts.lock
  git check-ignore -q _bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml.lock
  git check-ignore -q _bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md.lock
  git check-ignore -q .marshal-kit.lock
  ```

- **AC11 — No comment or call in `cli/deploy.py` names the ledger's directory as the reconcile's lock.** Red first:
  exit 1 today, matching `:376`, `:377` and `:3847`. Expected: exit 0.

  ```bash
  ! grep -nE "own parent directory|on the ledger's parent|acquire_advisory_lock\(ledger_path\.parent" src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-4 (realized, no text change; Story 4.9 built the primitive under it,
  through FR-33) and FR-33 (realized); the Spec's Constraint "Shared Tier-2 writes serialize at the integration
  boundary" (realized as written); AD-42 amended 2026-11-30 (ruling D50: release unlinks while it holds the lock,
  and acquire checks the inode and retries; amended again the same day after the fourth look at `af667ccc03`: release
  removes only the file it holds, one ledger's writers take one lock, and the mixed-version window is residual risk);
  AD-11's target (e) amended 2026-11-30 to name this Story as the condition of its no-loss sentence. No new CAP and
  no new FR.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings: D50, and D30 as amended by D37, recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`;
  the third look at `61b3b08a40`, finding T3; the fourth look at `af667ccc03`, its Medium "136.7: residual races" and
  its 136.x Lows; the fifth look at `5719903647`, its Medium "136.7's win32 guard breaks `sprint-ledger-sync` on
  win-64" and its 136/43 Lows (no ruling for either look: fix-now, the default for a pre-existing finding).
- Deferred work: this Story carries three rows and closes each at landing:
  - `DW-marshal-phase3-review-2026-11-30-1` (the race);
  - `DW-marshal-phase3-review-2026-11-30-2` (the reconcile's lock, minted 2026-11-30 from the fourth look);
  - `DW-FU-4-9` (`fcntl` at module level, open since Story 4.9).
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
- Co-governors at implementation time, from the baseline at `af667ccc03`:
  - `spec-pyforge-herald` governs the root `.gitignore`. Append its memlog line ("Surface reconcile <date>:
    .gitignore, four advisory-lock sidecar patterns beside specs.lock (marshal Story 136.7); no herald behaviour
    changes") and stamp it scoped with `--spec pyforge-herald/spec-pyforge-herald`. No herald CAP text moves.
  - `spec-pyforge-marshal` and `spec-pyforge-core` govern `cli/deploy.py`, as they govern the rest of
    `pyforge-marshal/src/**`.
  - `spec-pyforge-marshal` alone governs `scripts/promote_sprint_status.py` and
    `tests/unit/test_promote_sprint_status_regressions.py` in the baseline at `5719903647`.
- Surface gate: `scripts/spec_surface_check.py`, `scripts/promote_sprint_status.py`, `.gitignore` and
  `planning-artifacts/deferred-work-ledger.md` lie outside marshal's default dispatch surface, and Epic 136 declares no
  `[epic_surfaces]` entry, so a dispatched run would meet `MRS-GATE-007` on them. This Story hand-lands in the Phase 3
  PR.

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
- 2026-11-30, after the fourth look at `af667ccc03` (its Medium "136.7: residual races" and its 136.x Lows; no
  ruling, fix-now as the default). Effort goes from S to M. Nothing is implemented.
  - Release now unlinks only when the path still names the file it holds. The mixed-version window (an old-code
    releaser, against the shared `implementation-artifacts/` store and the machine state directory) is named as
    residual risk, here and in AD-42, with a test.
  - `deploy reconcile-completions` locked the ledger's directory while land and `sprint-ledger-sync` lock the ledger
    file (`cli/deploy.py:3847` against `cli/land.py:1659` and `scripts/promote_sprint_status.py:711`). The Story now
    moves the reconcile's lock onto the ledger file, carries the new row `DW-marshal-phase3-review-2026-11-30-2`, and
    changes one existing `test_deploy.py` test's holder (AC1b). The caller list no longer calls that rewrite the
    promotion's. AD-42 is reworded.
  - The three-process test is specified:
    - subprocess workers, not `multiprocessing`, so Python 3.14's `forkserver`, pickling and monkeypatches never
      reach them;
    - a 30 s per-acquire timeout, and a 2 ms sleep outside the lock;
    - 100 rounds each, and a 120 s wall bound under `-n auto --cov`.
  - A negative timeout is refused before the `mkdir` and the open, and the retry's deadline check sits after the
    close and before the reopen.
  - `fcntl` is imported only off win32, where acquire refuses (`DW-FU-4-9`, carried; `pyforge-foundry-full` installs
    marshal on win-64).
  - The four unignored sidecars get `.gitignore` lines (AC10), with `spec-pyforge-herald`'s co-governor line.
  - The stale module docstrings (`ports/fs.py:65-75`, `adapters/fs_local.py:39-44`) are restated.
  - The `spec_surface_check.py` comment no longer cites herald's `pyforge.herald.locking`, which `500ec4c562`
    deleted.
  - AC7 reads only each row's `resolution:` and `verified:` lines, since the `story:` line already named this Story,
    and it covers all three rows.
  - AC9 runs `test-ci-meta`, the local twin of the `cfe-regression-net.yml` pull-request job that the script's
    change triggers.
- 2026-11-30, after the fifth look at `5719903647` (its Medium "136.7's win32 guard breaks `sprint-ledger-sync` on
  win-64" and its 136/43 Lows; no ruling, fix-now as the default). Nothing is implemented.
  - `scripts/promote_sprint_status.py` falls back to a direct write when `fs_local` cannot be imported, which is
    win-64 today. Once this Story makes the module import there, its acquire refuses and the script would exit on
    every write. The script and its regression test file join the surface. `_write_ledger_locked` keeps the direct
    write on win32, before the import, and AC1e's third test proves it. The Never line and the "No other caller
    changes" bullet name this branch.
  - The three-process test's parent waits on one shared 120 s deadline, not 120 s per worker.
  - The AST check on the `fcntl` import becomes `test_fs_local_imports_and_refuses_without_fcntl`, a worker process
    with `sys.modules["fcntl"] = None` and `sys.platform` set to `"win32"`.
  - AC1 is split into AC1 (one holder), AC1c (release), AC1d (acquire) and AC1e (win32), each with its own red and
    its own count. AC1b keeps its name. AC3 adds the regression test file.
  - The reconcile's timeout constant comment (`cli/deploy.py:373-380`) names the ledger file, and AC11 greps for the
    stale wording.
  - Land holds the ledger lock across its publish push, so a reconcile during that push now refuses with
    `MRS-DEPLOY-024` after its 5 s wait. This is stated as intended, and the timeout does not change.
  - No CAP text and no AD moves. AD-42 says acquire refuses where `fcntl` does not exist, which stays true. On win32
    land and the reconcile refuse, and `sprint-ledger-sync` keeps the unlocked write it makes there today, so no
    ledger writer takes a lock there. No memlog entry is written.

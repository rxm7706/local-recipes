---
title: '117.50: Every pytest preflight lane is measured for test-level reuse'
type: 'spike'
created: '2026-12-04'
status: 'done'
baseline_revision: 'f7f6f9a55b9b60c4b400270c448f56f9605802d5'
story: 117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface: ["_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** every follow-up commit on a pull request runs the full preflight again over every lane CI's rules select
for its diff from `origin/main`. Story 117.49 tried to skip whole lanes and stopped at its measurement (2026-12-05, PR
#2505): its replay reused 2.6% of the budgeted lane work. A full run has 53 lanes. 117.49's dispatched run (commit
`b551dbaf3b`, not landed) would always run 34 of them: 33 whose tests read `origin/main`, the branch's diff or the home
directory, and `preflight-prove-rows`, which has no CI counterpart. Counted by the rows of
`docs/governance/preflight-budgets.toml`, the 32 of those 34 that have a row hold 4,620 of the 4,993 budgeted across the
51 lanes with a row (92.5%); `platform-ci-local-test` and `preflight-prove-rows` have no row. Any larger cut has to come
from inside those lanes, test by test. Test-level reuse costs a recorder and a way for a reused verdict to go stale. The
operator's bar (2026-12-04, "50%"): build it only if it would save at least half of the follow-up lane work.

This spec was first scoped to seven lanes: `pyforge-herald-live-test`, `pyforge-steward-live-test`, `scripts-lib-test`,
`pyforge-doctor-scripts-test`, `pyforge-marshal-live-test`, `pyforge-doctor-live-test` and `detectors-ci`. The scope
rested on the 2026-12-04 estimate that they held 81% of what lane reuse would leave. 117.49's measurement superseded
that estimate. By the same budget rows, the seven hold 1,994 of the 4,993 (40%), and the heaviest lane, `test-ci@cfe`
(986), and the third, `pyforge-marshal-test` (566), are not among them. The operator's ruling of 2026-12-05 ("Amend,
then dispatch"; the station Dream's entry of that date) widens the scope. The entry of 2026-12-04 named its twenty pairs
by worktree, and their journals are gone, so this spec names a new set. The ledger key keeps the slug it was minted
with.

**Approach:** measure before building. Write the record's commit as `R`, the full SHA of `origin/main` when the
spike starts; the report names it.

- **The lanes.** Every lane `pyforge.steward.preflight.list_preflight_lanes` lists at `R`. A lane whose command runs
  pytest is *measured*, and so is `detectors-ci`, judged per detector. Every other lane (ruff, mypy, the docs-site
  lanes and the like) is *unmeasured* and counts as rerun in full. The report lists every lane and its class.
- **The weights.** Run every lane once at `R` without the recorder:
  - in the order `list_preflight_lanes` gives;
  - with `pixi run --frozen --skip-deps -e <environment> <task>`, as the preflight runs its lanes;
  - each lane in its own unit, `systemd-run --user --wait -p CPUAccounting=yes`, which prints the CPU time the unit
    consumed when it exits.

  A lane's weight `w` is that CPU time. Lanes may run side by side, since a unit counts only its own processes. The
  budgets file is not used for weights: it mixes wall and CPU seconds, and some of its rows are stale. A lane that
  fails at `R` is named; its weight is the CPU its failed run used, and it counts as unmeasured.
- **The record.** Run every measured lane once more at `R`, the same way, with a recorder loaded from the run's
  scratch (for example through `PYTEST_ADDOPTS` and `PYTHONPATH`). Under xdist, each worker writes its own record file
  keyed by test node id, and the files are merged after the run. For `detectors-ci`, each detector runs alone, as its
  own process under the recorder. `scripts/detectors.py --list --json` lists two kinds:
  - each `detectors` entry runs as `python <path>`, with the argv `run_one` in `scripts/detectors.py` builds (it adds
    `--json` for `index_freshness_check`);
  - each `doctor_sources` entry runs as `python -m pyforge.doctor.sources <name>`.

  For each test (or detector) the recorder notes:
  - the files it opened, from `open` audit events, and the directories it listed (`os.listdir`, `os.scandir`);
  - the paths it checked without opening them: the recorder wraps `os.stat` and `os.lstat`, which `os.path.exists`
    and `pathlib.Path.exists` call, and notes each path they are given;
  - its `socket.connect` events;
  - whether it started a process (`subprocess.Popen`, `os.system`, `os.posix_spawn`, `os.fork`, `os.exec` audit
    events);
  - its duration (setup, call and teardown).

  Reads made outside any test's own window count as read by every test of that lane: at collection (every module
  imported then), in session- or module-scoped fixtures, and in plugin hooks. For each lane the record also notes
  `O`, its time outside its tests: the number of workers times the lane's wall, less the sum of its tests' durations.
  For `detectors-ci`, `O` is 0. Durations are wall time; scaling a CPU weight by them is an approximation, and the
  report says so.
- **The pairs.** Walk `git log --first-parent --merges R` on `main`. For each merge `M`, the branch's commits are
  `git rev-list --no-merges M^1..M^2`. Skip a merge whose branch has fewer than two. Take the first twenty. For each:
  - `L` is the newest branch commit, `E` the one before it;
  - `F` is `git merge-base M^1 L`, the fork point a full run at `L` would see.

  The report lists each pair's `M`, `F`, `E` and `L` in full.
- **The replay.** For each pair:
  - The follow-up lane work is the sum of `w` over the lanes `preflight_ci.select_lanes` selects at `L`.
    `select_lanes` reads `refs/remotes/origin/main` and the checked-out tree. Run it in a clean scratch clone with
    `HEAD` at `L` and `refs/remotes/origin/main` at `F`, never in the real repository.
  - A test reruns when any of these holds:
    - a file it opened, or a path it checked, changed, appeared or disappeared in `E..L`;
    - a directory it listed gained or lost a file in `E..L`;
    - it started a process;
    - it read past the tree: it made any network connection, or opened or checked a path under `.git` or under the
      home directory outside the checkout;
    - its test file is new or changed in `E..L`;
    - `E..L` changes `pixi.lock` or `pixi.toml` (every test of the pair reruns).
  - The reads a lane made outside its tests' windows count as reads of every test of that lane, under the same
    rules.
  - A selected measured lane `ℓ` leaves `w(ℓ) × (T_rerun(ℓ) + O(ℓ)) / (T_all(ℓ) + O(ℓ))`, where `T` sums the
    recorded durations of its rerun tests and of all its tests. A selected unmeasured lane leaves `w(ℓ)`.
  - The pair's saving is one minus what its lanes leave over its follow-up lane work.
- **The verdict.** The total saving is one minus the sum over the twenty pairs of what their lanes leave, over the sum
  of their follow-up lane work.
- **Known limits, reported, not hidden.**
  - The reads are recorded once, at `R`, and stand for each pair's reads at `E`. A test whose imports changed
    between `E` and `R` may have read files the record does not show. Per pair, the report counts the files changed
    between `E` and `R` that a measured test read at `R`, and the tests that read them.
  - A path checked by a call that bypasses `os.stat` and `os.lstat` (C code, `os.access`) is not seen. Per pair, the
    report counts the files added or deleted in `E..L` that no recorded open, check or listing covers.
- The recorder and the replay script live in the run's scratch. No tracked file changes except this story spec.

Ledger key: `117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (measured, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Report the numbers per lane, per pair and in total, with the method and `R`, here.
- Count as rerun every time: a test that started a process or read past the tree, a lane's time outside its tests,
  and every unmeasured lane. Count reads outside a test's window as reads of every test of the lane, which rerun when
  those reads change.
- Run `select_lanes` and every git command that moves a ref in a scratch clone, never in the real repository.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py`, a replay script, a task or a budget change.
- Never judge the verdict against any bar but the operator's 50%, or against a baseline that assumes lane reuse.

## Acceptance Criteria

**Given** the lanes and the twenty pairs named above
**When** one unrecorded and one recorded run at `R` measure the lanes, and the pairs are replayed
**Then** this spec reports the share of the follow-up lane work a test-level reuse would save
**And** its verdict reads go at 50% or more and stop below it

- **AC1: the record.** At `R`, every lane `list_preflight_lanes` lists has a weight from its own cgroup. Every measured
  lane, and each detector of `detectors-ci`, has a record. Each test's record holds its opened files, checked paths,
  listed directories, connections, process flag and duration, from every xdist worker. Each lane's record holds the
  reads made outside its tests and its time outside its tests. A lane the run could not record is named with the reason
  and counts as unmeasured.
- **AC2: the replay.** Each of the twenty pairs is named by `M`, `F`, `E` and `L`. Each reports its follow-up lane
  work and what test-level reuse would leave, per lane and in total, with the two known-limit counts.
- **AC3: the cost.** The report states:
  - the recorded run's CPU and wall overhead over the unrecorded run of the same lanes;
  - the share of the measured lanes' test time in tests that started a process or read past the tree;
  - the share of the follow-up lane work in unmeasured lanes and in time outside tests.
- **AC4: the verdict.** Go when the total saving over the twenty pairs is at least 50%; stop below it. Go leaves
  Story 117.51 blocked until the operator unblocks it. Stop says why.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD | grep -v -e '^_bmad-output/' -e '^\.claude/memory/')"` (marshal's
  own bookkeeping writes under those two; the spike itself changes only this spec)

</intent-contract>

## Auto Run Result

**Status:** done. **Verdict: stop.** Over the twenty pairs, test-level reuse would save 0.2% of the follow-up lane
work under this spec's rules, against the operator's 50% bar. Even an optimistic ceiling saves 25.4%. Story 117.51
stays blocked.

### How the measurement was run

The dispatched run (`pyforge-steward-20261205T192935505Z-10a70197`) halted `blocked` without a usable measurement:
- Its weight parser read only `ms` and `s` CPU times, so the 19 lanes that used more than a minute read as zero.
- Its recorder never loaded, because each lane task sets its own `PYTHONPATH`.

At the operator's word ("Take it over here"), the measurement was redone interactively the same day. It used new
scripts in the run's scratch, `implementation-artifacts/117-50-spike/takeover/`; none of them is committed. The
dispatched run's pairs file was kept after it matched an independent walk.

- **`R`:** `f7f6f9a55b9b60c4b400270c448f56f9605802d5`. Every lane ran in the dispatch worktree: `R` plus marshal's
  finalize commit, which touches only `.claude/memory/`, this spec and one steward memlog line.
  - That memlog line fails one test of `pyforge-scribe-live-test` (`test_spec_not_behind_memlog`). The lane's
    weight and record are kept.
- **Machine:** 8 cores and 16 threads; `TMPDIR` on disk.
- **How lanes ran:** two at a time, each as `pixi run --frozen --skip-deps -e <env> <task>` in its own
  `systemd-run --user --wait -p CPUAccounting=yes` unit, with `PYTEST_XDIST_AUTO_NUM_WORKERS=4`.
  - The docs-site lanes and `platform-ci-local-test` ran one at a time.
  - A lane waited for its `depends_on` lanes.
  - For about a minute of the recorded run, another session's full preflight ran beside it.
- **Weights:** each lane's CPU time from its unit's own summary, in the unrecorded run. All 53 lanes ran; the total
  is 3,737.2 CPU-seconds.
- **Lane classes:**
  - **Measured (40):** every lane whose command runs pytest.
  - **Unmeasured (13), counted in full:**
    - ruff, ruff format, the two mypy lanes, `target-version-check` and `precommit-config-check`;
    - `docs-site-install` and the five other docs-site lanes;
    - `preflight-prove-rows`, which proves the branch's rows at two revisions and has no CI counterpart.
- **Coverage gates:** the eight are classed as pytest lanes, but at `R` none runs pytest. Each sees an empty diff from
  `origin/main` and exits in 0.4 CPU-seconds.
  - Run again with `--base c661299f29a7279548d25873b9fbcc89921b73b5` (2026-11-18), every station counts as
    touched. Each gate then reads the coverage JSON its station's lanes wrote, starts no pytest, and uses 15.7 to
    25.3 CPU-seconds.
  - So a gate counts in full: at its touched weight in a pair whose `F..L` changes a `.py` file under its station's
    `src/`, and at its idle weight otherwise.
- **The recorder:** a pytest plugin (`-p spike_rec`), loaded through a `.pth` file in each worktree environment.
  The `.pth` files are removed after the run. It recorded every xdist worker and started no new test runs. Per test
  node id, it noted:
  - files opened: `open` audit events, which `io.open_code` raises for imports; a `.pyc` path maps to its source;
  - paths checked through `os.stat` or `os.lstat`, which it wraps;
  - directories listed;
  - source files whose code ran: `sys.monitoring` PY_START, re-armed per test, except while coverage holds its
    tool;
  - process starts: the `subprocess.Popen`, `os.system`, `os.posix_spawn`, `os.exec`, `os.fork` and `os.spawn`
    audit events;
  - `AF_INET` and `AF_INET6` connections;
  - reads past the tree: a path under a `.git` directory, or under the home directory outside the checkout and
    outside `TMPDIR`;
  - setup, call and teardown seconds.

  Reads made at collection, in plugin hooks, or in fixtures wider than one function count for every test of the lane.
- **Detectors:** each of the 69 repo-scope detectors of `detectors-ci` ran alone under the recorder. There were 22
  script detectors, each run as `python <path>` with `run_one`'s argv, and 47 doctor sources, each run as
  `python -m pyforge.doctor.sources <source>`. A detector's time is its wall time alone, and the lane's `O` is 0.
- **Excluded as harness, and listed here so they can be checked:** processes started outside every test window to
  start xdist workers (`python -u -c import sys…`), and `uname -p`, which `platform.processor()` runs at collection.
  All other process starts outside a test window count.
- **The pairs:** `git log --first-parent --merges R`, skipping merges whose branch has fewer than two non-merge
  commits; seven were skipped. The walk gave the same twenty pairs as the dispatched run's file.
- **Selection:** `preflight_ci.select_lanes`, run in a scratch clone with `HEAD` at `L` and
  `refs/remotes/origin/main` at `F`. On pairs 1 and 2 it selects 17 and 33 lanes. Those are the counts the real
  full preflights of PRs #2506 and #2505 ran.
- **Replay:** the formula and the rerun rules are this spec's. A lane that changes `pixi.lock` or `pixi.toml` in
  `E..L` reruns in full; no pair did.

### Results per pair

The strict saving uses this spec's rules and gives the verdict.

The relaxed variant is never the verdict. It shows how far the rules move the number:
- a collected test module counts only for its own tests;
- a wider fixture's reads count only for the tests that request it;
- a path outside the tree that was only checked with `stat` is not a read past the tree.

| # | Merge `M` | Fork `F` | Earlier `E` | Later `L` | Files E..L | Lanes | Follow-up work | Left (strict) | Saving (strict) | Saving (relaxed) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `f7f6f9a55b9b60c4b400270c448f56f9605802d5` | `bd879d4d6374376518407c5024e0a85ffec4deb5` | `055b6e387a622cd10456d98e74b25de58e81f6e9` | `c1e64970969131b1b9155bb957748ad6978c90ba` | 1 | 17 | 1,722.5 | 1,715.2 | 0.4% | 6.3% |
| 2 | `727fabc34aea1939d7727b579731e1d6eb55b766` | `bd31a871c81578919f7b313610191968ced739dc` | `06190f861107d9ea91cbbd447d1850f2a49f1fc0` | `138091cf9a03e6336dfa97b2162c51c9a5fb95d0` | 1 | 33 | 2,535.0 | 2,531.8 | 0.1% | 3.3% |
| 3 | `c973d952d74c36b6958b467797575b2b665d553b` | `b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0` | `6344a1b470414ad29d2e919f3869a30d8cc1c37b` | `6aee9c0922ceb38c2bcee3aeb4a0f9b50dbd02f8` | 3 | 29 | 2,305.2 | 2,301.6 | 0.2% | 3.6% |
| 4 | `b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0` | `3cc9e99816c9f578e3ba9592cf3c0d9e3c0dbf31` | `edd5e59d7a4f7147c015960e619670a34ed4e836` | `a903790ca3abe72325f6ec7acce813721a90b238` | 1 | 24 | 1,967.1 | 1,965.1 | 0.1% | 4.1% |
| 5 | `6f4f4ef53fac718d31c4f24472e4fdb5a321e156` | `a61e6148b699f55630b9571b14e704d13025f55c` | `f169fba5e68e2673c097837c028d48582d147ccc` | `9602403620380a74c1f1af5268bf07e2ab634803` | 2 | 24 | 1,967.1 | 1,965.1 | 0.1% | 4.1% |
| 6 | `23801298446dd47689a5cf803cef232222888434` | `3784db5881b6ade36915f5d6c319c157c4539f0a` | `dc3c579b76b00da2b91c920cb8f182260a765206` | `f5825d6fe20c3a2df7fefb890c0c8be9006f2be9` | 4 | 32 | 2,101.9 | 2,098.7 | 0.1% | 4.0% |
| 7 | `5908e2fb73da2d6b12574bd65ffcc676cf712537` | `52e5953e031d0d1d4e942267552b37172b189eee` | `9db41fb57984455af8c71545eefcc417b33b9f66` | `7145c13bc29ae610b7af223d872022a69800a17f` | 5 | 24 | 1,967.1 | 1,965.8 | 0.1% | 3.9% |
| 8 | `52e5953e031d0d1d4e942267552b37172b189eee` | `4c15d12e1b74bced7e41c8aa352ced8f68ba53df` | `351f77336b45d3948c307e501f849e7ef9879bb4` | `f0463adacfee32c77ceb90cc65e2edae0fc8fdff` | 1 | 24 | 1,967.1 | 1,959.7 | 0.4% | 5.9% |
| 9 | `0790b0350968db60ff2d4185ccf243d30799f2e9` | `78197a4361ae749c65a4f828921a135dd0af794c` | `edbfaff3f11197bf6636900aedc3189bc9705076` | `ed043018ca974c803658208369444bd12af17868` | 2 | 33 | 2,550.3 | 2,547.1 | 0.1% | 3.3% |
| 10 | `78197a4361ae749c65a4f828921a135dd0af794c` | `3d41de18684367853580d320b225780f78e6edfe` | `4211449def08e0c9607eb109c3ed8d378e47db48` | `5afae474f1809b8a2e1bbfb4dea792224071128e` | 1 | 53 | 3,737.2 | 3,727.4 | 0.3% | 4.9% |
| 11 | `3d41de18684367853580d320b225780f78e6edfe` | `e0655336f4be71311289d1dacc97ae6bff286bba` | `87c1ff143f77a3f377143b258cc01899117050aa` | `7e1410d826c37147acad8ed9431cf796bb23af4b` | 1 | 33 | 2,550.3 | 2,541.0 | 0.4% | 4.8% |
| 12 | `08b50f8f783f344ce270142801dfc917b19bf4b1` | `893ded44f3dda7aa5237a546fc2ee6ffb1638397` | `604cc53ab737de0bb2c19a6a2b351ce2d5f1946c` | `12ca834c918ff5938169651e1407fa306ee4301a` | 1 | 53 | 3,753.9 | 3,744.2 | 0.3% | 4.9% |
| 13 | `893ded44f3dda7aa5237a546fc2ee6ffb1638397` | `5be4e4ba240f3ee8b967f4b0288b922b0af9dcd1` | `b85060a10706063e3b69da8d2f7a5336c8991870` | `d8106157d890e3e87b04964ed771a80e587ad66e` | 2 | 12 | 568.0 | 559.9 | 1.4% | 1.5% |
| 14 | `5be4e4ba240f3ee8b967f4b0288b922b0af9dcd1` | `f455f6ebbe5b87cc63e9cd538f09a801b22d77f6` | `0537e7c852ceb54b06ac4dbbfbd2d08f86534600` | `ba12b5b1bea12076858b55ba253cf7fe546e3f6c` | 4 | 53 | 3,752.5 | 3,749.0 | 0.1% | 3.8% |
| 15 | `f455f6ebbe5b87cc63e9cd538f09a801b22d77f6` | `e82256c05f89340c35788489c467e2256584a30d` | `ed1c6ff726ec22ba3925a485248182f4f5b98e6f` | `4b512f7a06992a01734bfdd1e4977b521c6df8b1` | 7 | 52 | 3,593.3 | 3,590.2 | 0.1% | 3.9% |
| 16 | `e82256c05f89340c35788489c467e2256584a30d` | `3629a80706e28a592de16696864d944c379e3680` | `2ee5c413f14983d8be799af72b1a2e529a361b11` | `becd7d03b086a924533c58dbbebfa5abe452278d` | 1 | 12 | 568.0 | 559.9 | 1.4% | 1.5% |
| 17 | `3629a80706e28a592de16696864d944c379e3680` | `f2e0eef1949e6e8840e13c4c952a8055f41042fd` | `5dabb40356cc85b5d37863505e6a790ab8d808ab` | `c034e8afa8ded01b25212309fc3b291b18de68e7` | 4 | 51 | 3,521.8 | 3,518.2 | 0.1% | 3.2% |
| 18 | `be76ea9419d696c42303f5648e0b34932a42eac5` | `0f8c4503cf528861d2f87641baef09c947d8b72a` | `c1888db6ae8d42569333a4aab6f76447cc880bdb` | `7531491fd5c3e7a14e5f136fba8d6a1cff514ca3` | 9 | 24 | 1,967.1 | 1,965.8 | 0.1% | 3.8% |
| 19 | `37a15e7722ded76ba709dc136d94f44ce53900bd` | `736955942ffe5f3f3d017915e81e3330cdc5d768` | `2d756d4bcfb94b79c50c59f585d71b20ce9d9b51` | `0da4a4fcf7a25f03f0d1cddf73cb13771daa9207` | 9 | 24 | 1,967.1 | 1,965.8 | 0.1% | 3.8% |
| 20 | `736955942ffe5f3f3d017915e81e3330cdc5d768` | `158716da721c38ea6f5c032cd1e2e5e93ad6e0d9` | `b2d031112bf017902cc86c2ba5198bae3b63ce81` | `a575c0680d9d7841262b6ab2ea34f36e148f6280` | 7 | 14 | 1,196.9 | 1,194.7 | 0.2% | 6.5% |
| | | | | | | **Total** | **46,259.2** | **46,166.0** | **0.2%** | **4.2%** |

### Results per lane

Summed over the pairs in which each lane was selected. The must-rerun share is the ceiling's input: the share of a
measured lane's recorded time in tests that started a process, connected, or opened a path past the tree, plus its
time outside tests.

| Lane | Weight at `R` (CPU-s) | Selected in | Follow-up work | Left (strict) | Saving (strict) | Saving (relaxed) | Must-rerun share (ceiling) |
|---|---|---|---|---|---|---|---|
| `pyforge-herald-live-test@pyforge-herald` | 492.8 | 17 | 8,378.2 | 8,378.1 | 0.0% | 0.0% | 68% |
| `pyforge-steward-live-test@pyforge-steward` | 438.9 | 18 | 7,900.2 | 7,900.2 | 0.0% | 0.0% | 81% |
| `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 20 | 3,613.1 | 3,613.0 | 0.0% | 0.0% | 94% |
| `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 18 | 3,421.0 | 3,420.9 | 0.0% | 42.7% | 43% |
| `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 16 | 3,248.4 | 3,248.3 | 0.0% | 0.0% | 74% |
| `scripts-lib-test@pyforge-guild` | 148.3 | 20 | 2,966.1 | 2,966.2 | 0.0% | 0.0% | 70% |
| `detectors-ci@pyforge-guild` | 127.5 | 20 | 2,550.6 | 2,472.4 | 3.1% | 3.1% | 94% |
| `platform-ci-local-test@pyforge-guild` | 244.2 | 9 | 2,198.2 | 2,198.2 | 0.0% | 0.0% | 70% |
| `pyforge-marshal-test@pyforge-marshal` | 368.3 | 5 | 1,841.7 | 1,841.7 | 0.0% | 0.0% | 78% |
| `pyforge-steward-test@pyforge-steward` | 224.1 | 8 | 1,793.0 | 1,793.0 | 0.0% | 0.0% | 93% |
| `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 20 | 1,707.0 | 1,707.0 | 0.0% | 0.0% | 55% |
| `pyforge-atlas-test@pyforge-atlas` | 231.1 | 5 | 1,155.6 | 1,155.6 | 0.0% | 0.0% | 76% |
| `pyforge-warden-test@pyforge-warden` | 183.5 | 5 | 917.7 | 917.6 | 0.0% | 0.0% | 87% |
| `pyforge-doctor-test@pyforge-doctor` | 125.1 | 5 | 625.7 | 625.7 | 0.0% | 19.4% | 81% |
| `mypy@pyforge-foundry-full` | 58.5 | 10 | 585.4 | 585.4 | 0.0% | 0.0% | 100% (unmeasured) |
| `test-ci@cfe` | 143.8 | 3 | 431.5 | 431.5 | 0.0% | 0.0% | 57% |
| `pyforge-core-live-test@pyforge-core` | 24.6 | 17 | 417.6 | 417.5 | 0.0% | 0.0% | 10% |
| `pyforge-warden-live-test@pyforge-warden` | 25.0 | 16 | 399.7 | 399.7 | 0.0% | 24.5% | 76% |
| `mypy@pyforge-guild` | 30.8 | 10 | 307.5 | 307.5 | 0.0% | 0.0% | 100% (unmeasured) |
| `test-ci-meta@pyforge-guild` | 71.5 | 4 | 286.0 | 286.0 | 0.0% | 42.6% | 57% |
| `pyforge-herald-test@pyforge-herald` | 35.2 | 6 | 211.3 | 211.3 | 0.0% | 0.0% | 68% |
| `pages-build@site` | 13.1 | 15 | 197.0 | 197.0 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-deps-test@pyforge-ci` | 8.8 | 20 | 176.0 | 176.0 | 0.0% | 0.0% | 31% |
| `docs-site-install@site` | 8.2 | 17 | 140.1 | 140.1 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 20 | 138.6 | 138.6 | 0.0% | 0.0% | 79% |
| `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 20 | 118.7 | 118.6 | 0.1% | 0.1% | 81% |
| `pyforge-mason-test@pyforge-mason` | 15.0 | 5 | 74.8 | 74.8 | 0.0% | 24.0% | 76% |
| `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 (touched 15.7) | 8 | 48.9 | 48.9 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-core-package-test@pyforge-core` | 8.7 | 5 | 43.4 | 43.4 | 0.0% | 0.0% | 94% |
| `docs-gen-test@pyforge-guild` | 1.9 | 20 | 38.8 | 38.8 | 0.0% | 5.6% | 94% |
| `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6 | 37.6 | 37.6 | 0.0% | 0.0% | 57% |
| `pages-check@site` | 2.4 | 15 | 35.7 | 35.7 | 0.0% | 0.0% | 100% (unmeasured) |
| `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 10 | 32.7 | 19.8 | 39.4% | 39.4% | 61% |
| `ruff-format@pyforge-guild` | 3.0 | 10 | 30.3 | 30.3 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5 | 28.7 | 28.7 | 0.0% | 35.4% | 65% |
| `ruff@pyforge-guild` | 2.8 | 10 | 27.9 | 27.9 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 6 | 22.6 | 22.6 | 0.0% | 0.0% | 98% |
| `pyforge-atlas-coverage-gate@pyforge-atlas` | 0.5 (touched 17.2) | 5 | 19.0 | 19.0 | 0.0% | 0.0% | 100% (unmeasured) |
| `docs-map-render-test@pyforge-guild` | 0.9 | 20 | 17.3 | 17.2 | 0.3% | 2.4% | 97% |
| `preflight-prove-rows@pyforge-guild` | 0.7 | 20 | 13.4 | 13.4 | 0.0% | 0.0% | 100% (unmeasured) |
| `target-version-check@pyforge-guild` | 0.6 | 20 | 11.0 | 11.0 | 0.0% | 0.0% | 100% (unmeasured) |
| `steward-share-tree-test@pyforge-guild` | 0.9 | 10 | 8.5 | 8.5 | 0.4% | 0.4% | 100% |
| `precommit-config-check@pyforge-guild` | 0.4 | 20 | 8.5 | 8.5 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 6 | 6.7 | 4.6 | 31.9% | 31.9% | 67% |
| `docs-site-validate-sidebar@site` | 0.4 | 15 | 5.7 | 5.7 | 0.0% | 0.0% | 100% (unmeasured) |
| `docs-site-validate-sidebar-order@site` | 0.3 | 15 | 4.6 | 4.6 | 0.0% | 0.0% | 100% (unmeasured) |
| `docs-site-validate-links@site` | 0.3 | 15 | 4.5 | 4.5 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 (touched 25.2) | 6 | 2.4 | 2.4 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 (touched 17.3) | 5 | 2.2 | 2.2 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 (touched 17.5) | 5 | 2.1 | 2.1 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 (touched 17.8) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 (touched 25.3) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% (unmeasured) |
| `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 (touched 15.8) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% (unmeasured) |

### Why the saving is small

- **Process starts:** 68.8% of the measured lanes' recorded test time (3,626 seconds over 61,172 tests) is in tests
  that started a process or read past the tree. The recorder cannot see what a child process reads.
  - Examples: git fixture repositories, `pixi run`, CLI subprocesses, and `docker image inspect`.
- **Time outside tests:** 19.2% of the follow-up lane work is outside any test, in collection, worker start and
  environment activation. No test-level reuse can skip it.
- **Lane-wide probes past the tree:** almost every measured lane reads something past the tree outside a test's
  window, so under this spec's rules every one of its tests reruns. The probes include:
  - the worktree's `.git` file, read to find the repository;
  - `pyvenv.cfg` in parent directories and the user site directory under `~/.local`;
  - `~/.pytest-sugar.conf`, the loop homes under `~/.bmad-loops`, and conda's `~/.condarc` search;
  - `unshare -n true` and `file -b` run at collection.
- **The ceiling:** forgive every lane-wide probe and assume no recorded read ever changes. Then only the
  process-starting, connecting and past-the-tree-opening tests, plus time outside tests, must rerun, and the saving is
  still 25.4%.

### AC3: the cost

- **Recording overhead:** 39 recorded lane runs used 4,107 CPU-seconds, against 3,488 unrecorded (+17.8%). Their
  summed wall time was 1,273 seconds, against 1,093 (+16.5%). The 69 detectors run alone used 323 CPU-seconds,
  against 128 for the whole lane run unrecorded in parallel.
- **Test time that cannot be reused:** 68.8% of the measured lanes' recorded test time is in tests that started a
  process or read past the tree.
- **Follow-up work that cannot be reused:** of the 46,259.2 CPU-seconds of follow-up lane work over the twenty pairs,
  1,452.4 (3.1%) are in unmeasured lanes and 8,876 (19.2%) are outside tests in measured lanes.

### Known limits

- **Reads at `R` stand for reads at `E`.** The files changed between `E` and `R` that a measured test read at `R`
  grow from 1 (pair 1) to 173 (pair 20); 49 to 21,072 tests read them. The older the pair, the weaker this
  assumption. It does not move the verdict: the ceiling ignores every read.
- **Added or deleted files the record does not cover:** files added or deleted in `E..L` that no recorded open,
  check or listing covers: none in any pair.
- **Coverage and reuse:** a reused station test would also have to supply its coverage data to that station's gate.
  Nothing here measured that.

### Acceptance criteria

- AC1: met. Weights for all 53 lanes at `R` came from their own cgroups. Records for the 31 pytest lanes that ran
  pytest at `R` and for the 69 detectors were taken from every worker. The eight coverage gates start no pytest, so
  they are named above and counted as unmeasured.
- AC2: met. Each pair is named by `M`, `F`, `E` and `L` in full, with its work and what reuse would leave, in total
  above and per lane in the scratch `replay.json`. Per-lane figures summed over the pairs are in the table above.
- AC3: met (above).
- AC4: met. The verdict is stop: 0.2% under this spec's rules, 4.2% relaxed, 25.4% at the optimistic ceiling, all
  below 50%. Story 117.51 stays blocked; this record is why.

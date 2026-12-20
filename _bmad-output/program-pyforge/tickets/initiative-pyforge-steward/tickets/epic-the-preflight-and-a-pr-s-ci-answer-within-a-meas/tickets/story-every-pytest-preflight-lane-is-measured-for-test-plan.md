---
title: '117.50: Every pytest preflight lane is measured for test-level reuse'
type: chore
ticket: 50
created: '2026-12-04'
status: done
baseline_revision: 'f7f6f9a55b9b60c4b400270c448f56f9605802d5'
story: 117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface: ["_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-a-full-preflight-reuses-a-lane-s-green-verdict-f-plan.md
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

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (measured, no text change).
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

**Status:** done. **Verdict: stop.** Over the twenty pairs, test-level reuse would save 1.0% of the follow-up lane
work under this spec's rules, against the operator's 50% bar. An optimistic ceiling saves 23.3%. Story 117.51 stays
blocked.

### How the measurement was run

The dispatched run (`pyforge-steward-20261205T192935505Z-10a70197`) halted `blocked` without a usable measurement:
- Its weight parser read only `ms` and `s` CPU times, so the 19 lanes that used more than a minute read as zero.
- Its recorder never loaded, because each lane task sets its own `PYTHONPATH`.

At the operator's word ("Take it over here"), the measurement was redone interactively the same day, with new
scripts in the run's scratch, `implementation-artifacts/117-50-spike/takeover/`. None of them is committed. The
dispatched run's pairs file was kept after it matched an independent walk. An independent review of the scripts and
of this record re-implemented the replay from the raw records; it reproduced every pair-lane row and found the
errors corrected below.

- **`R`:** `f7f6f9a55b9b60c4b400270c448f56f9605802d5`. Every lane ran in the dispatch worktree: `R` plus marshal's
  finalize commit, which touches only `.claude/memory/`, this spec and one steward memlog line.
- **Machine:** 8 cores and 16 threads; `TMPDIR` on disk.
- **How lanes ran:** two at a time, each as `pixi run --frozen --skip-deps -e <env> <task>` in its own
  `systemd-run --user --wait -p CPUAccounting=yes` unit, with `PYTEST_XDIST_AUTO_NUM_WORKERS=4`.
  - The docs-site lanes and `platform-ci-local-test` ran one at a time.
  - A lane waited for its `depends_on` lanes.
  - For about a minute of the recorded run, another session's full preflight ran beside it.
- **Weights:** each lane's CPU time from its unit's own summary, in the unrecorded run. All 53 lanes ran; the total
  is 3,737.2 CPU-seconds.
- **Lane classes:** 31 measured lanes: the 30 lanes whose command ran pytest at `R` and passed, plus `detectors-ci`
  judged per detector. The other 22 lanes are unmeasured and count in full:
  - ruff, ruff format, the two mypy lanes, `target-version-check` and `precommit-config-check`;
  - `docs-site-install` and the five other docs-site lanes;
  - `preflight-prove-rows`, which proves the branch's rows at two revisions and has no CI counterpart;
  - `pyforge-scribe-live-test`, which failed at `R`. The finalize commit's memlog line fails its
    `test_spec_not_behind_memlog`. The spec counts a lane that fails at `R` as unmeasured at the CPU its failed
    run used.
  - The eight coverage gates.
- **Coverage gates:** none of the eight runs pytest.
  - At `R` each sees an empty diff from `origin/main` and exits in 0.4 CPU-seconds.
  - Run again with `--base c661299f29a7279548d25873b9fbcc89921b73b5` (2026-11-18), every station counts as touched.
    Each gate then reads the coverage JSON its station's lanes wrote, and uses 15.7 to 25.3 CPU-seconds.
  - A gate counts at its touched weight in a pair whose `F..L` changes a `.py` file under its station's `src/`, and
    at its idle weight otherwise.
- **The recorder:** a pytest plugin (`-p spike_rec`), loaded through a `.pth` file in each worktree environment.
  The `.pth` files have since been removed. It recorded every xdist worker and started no new test runs. Per test
  node id, it noted:
  - files opened: `open` audit events, which `io.open_code` raises for imports; a `.pyc` path maps to its source;
  - paths checked through `os.stat` or `os.lstat`, which it wraps;
  - directories listed;
  - source files whose code ran: `sys.monitoring` PY_START, re-armed per test;
  - process starts: the `subprocess.Popen`, `os.system`, `os.posix_spawn`, `os.exec`, `os.fork` and `os.spawn`
    audit events;
  - `AF_INET` and `AF_INET6` connections;
  - reads past the tree: a path under a `.git` directory, or under the home directory outside the checkout and
    outside `TMPDIR`;
  - setup, call and teardown seconds.

  Reads made at collection, in plugin hooks, or in fixtures wider than one function count for every test of the lane.
- **Detectors:** each of the 69 repo-scope detectors of `detectors-ci` ran alone under the recorder:
  - 22 script detectors, each run as `python <path>` with the argv `run_one` builds;
  - 47 doctor sources, each run as `python -m pyforge.doctor.sources <source>`.

  A detector's time is its wall time alone, and the lane's `O` is 0.
- **`O`:** as the spec defines it. A lane's xdist workers (4, or 1 without xdist) times its wall, less the sum of its
  tests' durations; the most workers any one pytest session of the lane had.
- **Excluded as harness, and listed so they can be checked:** processes started outside every test window to start
  xdist workers (`python -u -c import sys…`), and `uname -p`, which `platform.processor()` runs at collection. All
  other process starts outside a test window count.
- **Corrections from the review:**
  - The worktree's own `.git` file is not under a `.git` directory, so a read of it no longer counts as past the
    tree.
  - **A deviation from this spec:** a path under `TMPDIR` (`~/.cache/pyforge-preflight-tmp` here) is not counted as
    past the tree, although it lies under the home directory. It holds each run's own temporary files, such as
    pytest's `tmp_path`. Counting it, as the spec's words would, leaves the strict saving at 1.0% and moves the
    ceiling from 23.3% to 23.2%.
  - The recorder keeps at most eight sample paths per flag; a flag whose samples are full stays set.
  - A wide fixture set up in several workers unions its reads.
- **The pairs:** `git log --first-parent --merges R`, skipping merges whose branch has fewer than two non-merge
  commits; seven were skipped. The walk gave the same twenty pairs as the dispatched run's file.
- **Selection:** `preflight_ci.select_lanes`, run in a scratch clone with `HEAD` at `L` and
  `refs/remotes/origin/main` at `F`. On pairs 1 and 2 it selects 17 and 33 lanes. The full preflights run the same
  day on `c1e6497096` and `138091cf9a`, those pairs' `L`, logged "running 17 of 53 lanes" and "running 33 of 53
  lanes".
- **Replay:** the formula and the rerun rules are this spec's. A pair that changes `pixi.lock` or `pixi.toml` in
  `E..L` reruns every lane in full; no pair did.

### Results per pair

The strict saving uses this spec's rules and gives the verdict.

The relaxed variant is never the verdict. It shows how far the rules move the number:
- a collected test module counts only for its own tests;
- a wider fixture's reads count only for the tests that request it;
- a path outside the tree that was only checked with `stat` is not a read past the tree.

The variant applies only to lanes whose code-run sets are complete. Under coverage the recorder does not re-arm
PY_START per test, so 15 lanes keep the strict rules in the variant too.

| # | Merge `M` | Fork `F` | Earlier `E` | Later `L` | Files E..L | Lanes | Follow-up work | Left (strict) | Saving (strict) | Saving (relaxed) | E..R files read | Tests reading them | Unseen added or deleted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `f7f6f9a55b9b60c4b400270c448f56f9605802d5` | `bd879d4d6374376518407c5024e0a85ffec4deb5` | `055b6e387a622cd10456d98e74b25de58e81f6e9` | `c1e64970969131b1b9155bb957748ad6978c90ba` | 1 | 17 | 1,722.5 | 1,693.1 | 1.7% | 1.8% | 1 | 49 | 0 |
| 2 | `727fabc34aea1939d7727b579731e1d6eb55b766` | `bd31a871c81578919f7b313610191968ced739dc` | `06190f861107d9ea91cbbd447d1850f2a49f1fc0` | `138091cf9a03e6336dfa97b2162c51c9a5fb95d0` | 1 | 33 | 2,535.0 | 2,509.7 | 1.0% | 1.0% | 7 | 168 | 0 |
| 3 | `c973d952d74c36b6958b467797575b2b665d553b` | `b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0` | `6344a1b470414ad29d2e919f3869a30d8cc1c37b` | `6aee9c0922ceb38c2bcee3aeb4a0f9b50dbd02f8` | 3 | 29 | 2,305.2 | 2,279.5 | 1.1% | 1.1% | 15 | 231 | 0 |
| 4 | `b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0` | `3cc9e99816c9f578e3ba9592cf3c0d9e3c0dbf31` | `edd5e59d7a4f7147c015960e619670a34ed4e836` | `a903790ca3abe72325f6ec7acce813721a90b238` | 1 | 24 | 1,967.1 | 1,943.1 | 1.2% | 1.2% | 18 | 495 | 0 |
| 5 | `6f4f4ef53fac718d31c4f24472e4fdb5a321e156` | `a61e6148b699f55630b9571b14e704d13025f55c` | `f169fba5e68e2673c097837c028d48582d147ccc` | `9602403620380a74c1f1af5268bf07e2ab634803` | 2 | 24 | 1,967.1 | 1,943.1 | 1.2% | 1.2% | 31 | 522 | 0 |
| 6 | `23801298446dd47689a5cf803cef232222888434` | `3784db5881b6ade36915f5d6c319c157c4539f0a` | `dc3c579b76b00da2b91c920cb8f182260a765206` | `f5825d6fe20c3a2df7fefb890c0c8be9006f2be9` | 4 | 32 | 2,101.9 | 2,076.6 | 1.2% | 1.3% | 33 | 523 | 0 |
| 7 | `5908e2fb73da2d6b12574bd65ffcc676cf712537` | `52e5953e031d0d1d4e942267552b37172b189eee` | `9db41fb57984455af8c71545eefcc417b33b9f66` | `7145c13bc29ae610b7af223d872022a69800a17f` | 5 | 24 | 1,967.1 | 1,943.8 | 1.2% | 1.2% | 44 | 629 | 0 |
| 8 | `52e5953e031d0d1d4e942267552b37172b189eee` | `4c15d12e1b74bced7e41c8aa352ced8f68ba53df` | `351f77336b45d3948c307e501f849e7ef9879bb4` | `f0463adacfee32c77ceb90cc65e2edae0fc8fdff` | 1 | 24 | 1,967.1 | 1,937.6 | 1.5% | 1.5% | 44 | 629 | 0 |
| 9 | `0790b0350968db60ff2d4185ccf243d30799f2e9` | `78197a4361ae749c65a4f828921a135dd0af794c` | `edbfaff3f11197bf6636900aedc3189bc9705076` | `ed043018ca974c803658208369444bd12af17868` | 2 | 33 | 2,550.3 | 2,525.0 | 1.0% | 1.0% | 56 | 653 | 0 |
| 10 | `78197a4361ae749c65a4f828921a135dd0af794c` | `3d41de18684367853580d320b225780f78e6edfe` | `4211449def08e0c9607eb109c3ed8d378e47db48` | `5afae474f1809b8a2e1bbfb4dea792224071128e` | 1 | 53 | 3,737.2 | 3,704.8 | 0.9% | 1.7% | 61 | 717 | 0 |
| 11 | `3d41de18684367853580d320b225780f78e6edfe` | `e0655336f4be71311289d1dacc97ae6bff286bba` | `87c1ff143f77a3f377143b258cc01899117050aa` | `7e1410d826c37147acad8ed9431cf796bb23af4b` | 1 | 33 | 2,550.3 | 2,518.9 | 1.2% | 1.3% | 71 | 1,594 | 0 |
| 12 | `08b50f8f783f344ce270142801dfc917b19bf4b1` | `893ded44f3dda7aa5237a546fc2ee6ffb1638397` | `604cc53ab737de0bb2c19a6a2b351ce2d5f1946c` | `12ca834c918ff5938169651e1407fa306ee4301a` | 1 | 53 | 3,753.9 | 3,721.5 | 0.9% | 1.7% | 77 | 1,611 | 0 |
| 13 | `893ded44f3dda7aa5237a546fc2ee6ffb1638397` | `5be4e4ba240f3ee8b967f4b0288b922b0af9dcd1` | `b85060a10706063e3b69da8d2f7a5336c8991870` | `d8106157d890e3e87b04964ed771a80e587ad66e` | 2 | 12 | 568.0 | 559.9 | 1.4% | 1.6% | 94 | 1,778 | 0 |
| 14 | `5be4e4ba240f3ee8b967f4b0288b922b0af9dcd1` | `f455f6ebbe5b87cc63e9cd538f09a801b22d77f6` | `0537e7c852ceb54b06ac4dbbfbd2d08f86534600` | `ba12b5b1bea12076858b55ba253cf7fe546e3f6c` | 4 | 53 | 3,752.5 | 3,726.4 | 0.7% | 1.5% | 98 | 1,782 | 0 |
| 15 | `f455f6ebbe5b87cc63e9cd538f09a801b22d77f6` | `e82256c05f89340c35788489c467e2256584a30d` | `ed1c6ff726ec22ba3925a485248182f4f5b98e6f` | `4b512f7a06992a01734bfdd1e4977b521c6df8b1` | 7 | 52 | 3,593.3 | 3,567.6 | 0.7% | 1.6% | 117 | 2,205 | 0 |
| 16 | `e82256c05f89340c35788489c467e2256584a30d` | `3629a80706e28a592de16696864d944c379e3680` | `2ee5c413f14983d8be799af72b1a2e529a361b11` | `becd7d03b086a924533c58dbbebfa5abe452278d` | 1 | 12 | 568.0 | 559.9 | 1.4% | 1.6% | 142 | 19,701 | 0 |
| 17 | `3629a80706e28a592de16696864d944c379e3680` | `f2e0eef1949e6e8840e13c4c952a8055f41042fd` | `5dabb40356cc85b5d37863505e6a790ab8d808ab` | `c034e8afa8ded01b25212309fc3b291b18de68e7` | 4 | 51 | 3,521.8 | 3,495.6 | 0.8% | 0.8% | 143 | 19,701 | 0 |
| 18 | `be76ea9419d696c42303f5648e0b34932a42eac5` | `0f8c4503cf528861d2f87641baef09c947d8b72a` | `c1888db6ae8d42569333a4aab6f76447cc880bdb` | `7531491fd5c3e7a14e5f136fba8d6a1cff514ca3` | 9 | 24 | 1,967.1 | 1,943.7 | 1.2% | 1.2% | 167 | 21,003 | 0 |
| 19 | `37a15e7722ded76ba709dc136d94f44ce53900bd` | `736955942ffe5f3f3d017915e81e3330cdc5d768` | `2d756d4bcfb94b79c50c59f585d71b20ce9d9b51` | `0da4a4fcf7a25f03f0d1cddf73cb13771daa9207` | 9 | 24 | 1,967.1 | 1,943.7 | 1.2% | 1.2% | 169 | 21,003 | 0 |
| 20 | `736955942ffe5f3f3d017915e81e3330cdc5d768` | `158716da721c38ea6f5c032cd1e2e5e93ad6e0d9` | `b2d031112bf017902cc86c2ba5198bae3b63ce81` | `a575c0680d9d7841262b6ab2ea34f36e148f6280` | 7 | 14 | 1,196.9 | 1,194.7 | 0.2% | 0.3% | 173 | 21,003 | 0 |
| | | | | | | **Total** | **46,259.2** | **45,788.2** | **1.0%** | **1.3%** | | | |

### Results per lane

Summed over the pairs in which each lane was selected. The must-rerun share is the ceiling's input: the share of a
measured lane's time in tests that started a process, connected, or opened a path past the tree, plus its time outside
tests.

| Lane | Class | Weight at `R` (CPU-s) | Selected in | Follow-up work | Left (strict) | Saving (strict) | Saving (relaxed) | Must-rerun share |
|---|---|---|---|---|---|---|---|---|
| `pyforge-herald-live-test@pyforge-herald` | measured | 492.8 | 17 | 8,378.2 | 8,378.3 | 0.0% | 0.0% | 69% |
| `pyforge-steward-live-test@pyforge-steward` | measured | 438.9 | 18 | 7,900.2 | 7,900.2 | 0.0% | 0.0% | 82% |
| `pyforge-doctor-scripts-test@pyforge-ci` | measured | 180.7 | 20 | 3,613.1 | 3,613.0 | 0.0% | 0.0% | 94% |
| `pyforge-doctor-live-test@pyforge-doctor` | measured | 190.1 | 18 | 3,421.0 | 3,420.9 | 0.0% | 0.0% | 58% |
| `pyforge-atlas-live-test@pyforge-atlas` | measured | 203.0 | 16 | 3,248.4 | 3,248.3 | 0.0% | 0.0% | 76% |
| `scripts-lib-test@pyforge-guild` | measured | 148.3 | 20 | 2,966.1 | 2,966.2 | 0.0% | 0.0% | 70% |
| `detectors-ci@pyforge-guild` | measured | 127.5 | 20 | 2,550.6 | 2,472.4 | 3.1% | 3.1% | 94% |
| `platform-ci-local-test@pyforge-guild` | measured | 244.2 | 9 | 2,198.2 | 2,198.2 | 0.0% | 0.0% | 77% |
| `pyforge-marshal-test@pyforge-marshal` | measured | 368.3 | 5 | 1,841.7 | 1,841.7 | 0.0% | 0.0% | 78% |
| `pyforge-steward-test@pyforge-steward` | measured | 224.1 | 8 | 1,793.0 | 1,793.0 | 0.0% | 0.0% | 94% |
| `pyforge-marshal-live-test@pyforge-marshal` | measured | 85.3 | 20 | 1,707.0 | 1,707.0 | 0.0% | 0.0% | 57% |
| `pyforge-atlas-test@pyforge-atlas` | measured | 231.1 | 5 | 1,155.6 | 1,155.6 | 0.0% | 0.0% | 78% |
| `pyforge-warden-test@pyforge-warden` | measured | 183.5 | 5 | 917.7 | 917.6 | 0.0% | 0.0% | 87% |
| `pyforge-doctor-test@pyforge-doctor` | measured | 125.1 | 5 | 625.7 | 625.7 | 0.0% | 0.0% | 81% |
| `mypy@pyforge-foundry-full` | unmeasured | 58.5 | 10 | 585.4 | 585.4 | 0.0% | 0.0% | 100% |
| `test-ci@cfe` | measured | 143.8 | 3 | 431.5 | 431.5 | 0.0% | 0.0% | 58% |
| `pyforge-core-live-test@pyforge-core` | measured | 24.6 | 17 | 417.6 | 42.9 | 89.7% | 89.7% | 10% |
| `pyforge-warden-live-test@pyforge-warden` | measured | 25.0 | 16 | 399.7 | 399.7 | 0.0% | 0.0% | 77% |
| `mypy@pyforge-guild` | unmeasured | 30.8 | 10 | 307.5 | 307.5 | 0.0% | 0.0% | 100% |
| `test-ci-meta@pyforge-guild` | measured | 71.5 | 4 | 286.0 | 286.0 | 0.0% | 41.4% | 58% |
| `pyforge-herald-test@pyforge-herald` | measured | 35.2 | 6 | 211.3 | 211.3 | 0.0% | 0.0% | 70% |
| `pages-build@site` | unmeasured | 13.1 | 15 | 197.0 | 197.0 | 0.0% | 0.0% | 100% |
| `pyforge-deps-test@pyforge-ci` | measured | 8.8 | 20 | 176.0 | 176.0 | 0.0% | 0.0% | 31% |
| `docs-site-install@site` | unmeasured | 8.2 | 17 | 140.1 | 140.1 | 0.0% | 0.0% | 100% |
| `pyforge-scribe-live-test@pyforge-scribe` | unmeasured | 6.9 | 20 | 138.6 | 138.6 | 0.0% | 0.0% | 100% |
| `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | measured | 5.9 | 20 | 118.7 | 118.6 | 0.1% | 12.0% | 81% |
| `pyforge-mason-test@pyforge-mason` | measured | 15.0 | 5 | 74.8 | 74.8 | 0.0% | 0.0% | 76% |
| `pyforge-steward-coverage-gate@pyforge-steward` | unmeasured | 0.4 (touched 15.7) | 8 | 48.9 | 48.9 | 0.0% | 0.0% | 100% |
| `pyforge-core-package-test@pyforge-core` | measured | 8.7 | 5 | 43.4 | 40.7 | 6.4% | 6.5% | 94% |
| `docs-gen-test@pyforge-guild` | measured | 1.9 | 20 | 38.8 | 38.8 | 0.0% | 5.6% | 94% |
| `pyforge-mason-live-test@pyforge-mason` | measured | 6.3 | 6 | 37.6 | 37.6 | 0.0% | 0.0% | 58% |
| `pages-check@site` | unmeasured | 2.4 | 15 | 35.7 | 35.7 | 0.0% | 0.0% | 100% |
| `scribe-plane-and-portal-test@pyforge-foundry-full` | measured | 3.3 | 10 | 32.7 | 19.8 | 39.4% | 39.4% | 61% |
| `ruff-format@pyforge-guild` | unmeasured | 3.0 | 10 | 30.3 | 30.3 | 0.0% | 0.0% | 100% |
| `pyforge-scribe-test@pyforge-scribe` | measured | 5.7 | 5 | 28.7 | 28.7 | 0.0% | 0.0% | 65% |
| `ruff@pyforge-guild` | unmeasured | 2.8 | 10 | 27.9 | 27.9 | 0.0% | 0.0% | 100% |
| `pyforge-testing-kit-package-test@pyforge-testing-kit` | measured | 3.8 | 6 | 22.6 | 22.3 | 1.4% | 1.4% | 99% |
| `pyforge-atlas-coverage-gate@pyforge-atlas` | unmeasured | 0.5 (touched 17.2) | 5 | 19.0 | 19.0 | 0.0% | 0.0% | 100% |
| `docs-map-render-test@pyforge-guild` | measured | 0.9 | 20 | 17.3 | 17.2 | 0.3% | 2.4% | 97% |
| `preflight-prove-rows@pyforge-guild` | unmeasured | 0.7 | 20 | 13.4 | 13.4 | 0.0% | 0.0% | 100% |
| `target-version-check@pyforge-guild` | unmeasured | 0.6 | 20 | 11.0 | 11.0 | 0.0% | 0.0% | 100% |
| `steward-share-tree-test@pyforge-guild` | measured | 0.9 | 10 | 8.5 | 8.5 | 0.4% | 0.4% | 100% |
| `precommit-config-check@pyforge-guild` | unmeasured | 0.4 | 20 | 8.5 | 8.5 | 0.0% | 0.0% | 100% |
| `pyforge-testing-kit-live-test@pyforge-testing-kit` | measured | 1.1 | 6 | 6.7 | 4.6 | 31.9% | 31.9% | 67% |
| `docs-site-validate-sidebar@site` | unmeasured | 0.4 | 15 | 5.7 | 5.7 | 0.0% | 0.0% | 100% |
| `docs-site-validate-sidebar-order@site` | unmeasured | 0.3 | 15 | 4.6 | 4.6 | 0.0% | 0.0% | 100% |
| `docs-site-validate-links@site` | unmeasured | 0.3 | 15 | 4.5 | 4.5 | 0.0% | 0.0% | 100% |
| `pyforge-herald-coverage-gate@pyforge-herald` | unmeasured | 0.4 (touched 25.2) | 6 | 2.4 | 2.4 | 0.0% | 0.0% | 100% |
| `pyforge-doctor-coverage-gate@pyforge-doctor` | unmeasured | 0.4 (touched 17.3) | 5 | 2.2 | 2.2 | 0.0% | 0.0% | 100% |
| `pyforge-scribe-coverage-gate@pyforge-scribe` | unmeasured | 0.4 (touched 17.5) | 5 | 2.1 | 2.1 | 0.0% | 0.0% | 100% |
| `pyforge-mason-coverage-gate@pyforge-mason` | unmeasured | 0.4 (touched 17.8) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% |
| `pyforge-marshal-coverage-gate@pyforge-marshal` | unmeasured | 0.4 (touched 25.3) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% |
| `pyforge-warden-coverage-gate@pyforge-warden` | unmeasured | 0.4 (touched 15.8) | 5 | 2.0 | 2.0 | 0.0% | 0.0% | 100% |

### Results per pair and lane

What each selected lane leaves in each pair. The weight is the lane's CPU-seconds at `R`; a coverage gate in a pair
that touches its station carries its touched weight.

| Pair | Lane | Weight | Left (strict) | Left (relaxed) |
|---|---|---|---|---|
| 1 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 1 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 1 | `detectors-ci@pyforge-guild` | 127.5 | 120.1 | 120.1 |
| 1 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 1 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 1 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 1 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 1 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 1 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 1 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 1 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 1 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 1 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 1 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 1 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 1 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 1 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 2 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 2 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 2 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 2 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 2 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 2 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 2 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 2 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 2 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 2 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 2 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 2 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 2 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 2 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 2 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 2 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 2 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 2 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 2 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 2 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 2 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 2 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 2 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 2 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 2 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 2 | `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 | 0.4 | 0.4 |
| 2 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 2 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 2 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 2 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 2 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 2 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 2 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 3 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 3 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 3 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 3 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 3 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 3 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 3 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 3 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 3 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 3 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 3 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 3 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 3 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 3 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 3 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 3 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 3 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 3 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 3 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.7 | 0.7 |
| 3 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 3 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 3 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 3 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 3 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 3 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 3 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 3 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 3 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 3 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 4 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 4 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 4 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 4 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 4 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 4 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 4 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 4 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 4 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 4 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 4 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 4 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 4 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 4 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 4 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 4 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 4 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 4 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 4 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 4 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 4 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 4 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 4 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 4 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 5 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 5 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 5 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 5 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 5 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 5 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 5 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 5 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 5 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 5 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 5 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 5 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 5 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 5 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 5 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 5 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 5 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 5 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 5 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 5 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 5 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 5 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 5 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 5 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 6 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 6 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 6 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 6 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 6 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 6 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 6 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 6 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 6 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 6 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 6 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 6 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 6 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 6 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 6 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 6 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 6 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 6 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 6 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 6 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 6 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 6 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 6 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 6 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 6 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 6 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 6 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 6 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 6 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 6 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 6 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 6 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 7 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 7 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 7 | `detectors-ci@pyforge-guild` | 127.5 | 126.3 | 126.3 |
| 7 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 7 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 7 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 7 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 7 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 7 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 7 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 7 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 7 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 7 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 7 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 7 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 7 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 7 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 7 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 7 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 7 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 7 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 7 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 7 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 7 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 8 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 8 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 8 | `detectors-ci@pyforge-guild` | 127.5 | 120.1 | 120.1 |
| 8 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 8 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 8 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 8 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 8 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 8 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 8 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 8 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 8 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 8 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 8 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 8 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 8 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 8 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 8 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 8 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 8 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 8 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 8 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 8 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 8 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 9 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 9 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 9 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 9 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 9 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 9 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 9 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 9 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 9 | `detectors-ci@pyforge-guild` | 127.5 | 125.5 | 125.5 |
| 9 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 9 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 9 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 9 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 9 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 9 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 9 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 9 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 9 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 9 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 9 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 9 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 9 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 9 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 9 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 9 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 9 | `pyforge-steward-coverage-gate@pyforge-steward` | 15.7 | 15.7 | 15.7 |
| 9 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 9 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 9 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 9 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 9 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 9 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 9 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 10 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 10 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 10 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 10 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 10 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 10 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 10 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 10 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 10 | `detectors-ci@pyforge-guild` | 127.5 | 119.5 | 119.5 |
| 10 | `test-ci-meta@pyforge-guild` | 71.5 | 71.5 | 41.8 |
| 10 | `test-ci@cfe` | 143.8 | 143.8 | 143.8 |
| 10 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 10 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 10 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 10 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 10 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 10 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 10 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 10 | `pyforge-core-package-test@pyforge-core` | 8.7 | 8.1 | 8.1 |
| 10 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 10 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 10 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.7 | 0.7 |
| 10 | `pyforge-atlas-test@pyforge-atlas` | 231.1 | 231.1 | 231.1 |
| 10 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 10 | `pyforge-doctor-test@pyforge-doctor` | 125.1 | 125.1 | 125.1 |
| 10 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 10 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 10 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 10 | `pyforge-marshal-test@pyforge-marshal` | 368.3 | 368.3 | 368.3 |
| 10 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 10 | `pyforge-mason-test@pyforge-mason` | 15.0 | 15.0 | 15.0 |
| 10 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 10 | `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5.7 | 5.7 |
| 10 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 10 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 10 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 10 | `pyforge-warden-test@pyforge-warden` | 183.5 | 183.5 | 183.5 |
| 10 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 10 | `pyforge-atlas-coverage-gate@pyforge-atlas` | 0.5 | 0.5 | 0.5 |
| 10 | `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 | 0.4 | 0.4 |
| 10 | `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 | 0.4 | 0.4 |
| 10 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 10 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 10 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 10 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 10 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 10 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 10 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 11 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 11 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 11 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 11 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 11 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 11 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 11 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 11 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 11 | `detectors-ci@pyforge-guild` | 127.5 | 119.5 | 119.5 |
| 11 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 11 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 11 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 11 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 11 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 11 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 11 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 11 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 11 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 11 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 11 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 11 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 11 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 11 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 11 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 11 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 11 | `pyforge-steward-coverage-gate@pyforge-steward` | 15.7 | 15.7 | 15.7 |
| 11 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 11 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 11 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 11 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 11 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 11 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 11 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 12 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 12 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 12 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 12 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 12 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 12 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 12 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 12 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 12 | `detectors-ci@pyforge-guild` | 127.5 | 119.5 | 119.5 |
| 12 | `test-ci-meta@pyforge-guild` | 71.5 | 71.5 | 41.8 |
| 12 | `test-ci@cfe` | 143.8 | 143.8 | 143.8 |
| 12 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 12 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 12 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 12 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 12 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 12 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 12 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 12 | `pyforge-core-package-test@pyforge-core` | 8.7 | 8.1 | 8.1 |
| 12 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 12 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 12 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.7 | 0.7 |
| 12 | `pyforge-atlas-test@pyforge-atlas` | 231.1 | 231.1 | 231.1 |
| 12 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 12 | `pyforge-doctor-test@pyforge-doctor` | 125.1 | 125.1 | 125.1 |
| 12 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 12 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 12 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 12 | `pyforge-marshal-test@pyforge-marshal` | 368.3 | 368.3 | 368.3 |
| 12 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 12 | `pyforge-mason-test@pyforge-mason` | 15.0 | 15.0 | 15.0 |
| 12 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 12 | `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5.7 | 5.7 |
| 12 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 12 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 12 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 12 | `pyforge-warden-test@pyforge-warden` | 183.5 | 183.5 | 183.5 |
| 12 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 12 | `pyforge-atlas-coverage-gate@pyforge-atlas` | 17.2 | 17.2 | 17.2 |
| 12 | `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 | 0.4 | 0.4 |
| 12 | `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 | 0.4 | 0.4 |
| 12 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 12 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 12 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 12 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 12 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 12 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 12 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 13 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 13 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 13 | `detectors-ci@pyforge-guild` | 127.5 | 119.5 | 119.5 |
| 13 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 13 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 13 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 13 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 13 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 13 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 13 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 13 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 13 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 14 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 14 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 14 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 14 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 14 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 14 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 14 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 14 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 14 | `detectors-ci@pyforge-guild` | 127.5 | 125.8 | 125.8 |
| 14 | `test-ci-meta@pyforge-guild` | 71.5 | 71.5 | 42.1 |
| 14 | `test-ci@cfe` | 143.8 | 143.8 | 143.8 |
| 14 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 14 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 14 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 14 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 14 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 14 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 14 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 14 | `pyforge-core-package-test@pyforge-core` | 8.7 | 8.1 | 8.1 |
| 14 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 14 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 14 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.7 | 0.7 |
| 14 | `pyforge-atlas-test@pyforge-atlas` | 231.1 | 231.1 | 231.1 |
| 14 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 14 | `pyforge-doctor-test@pyforge-doctor` | 125.1 | 125.1 | 125.1 |
| 14 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 14 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 14 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 14 | `pyforge-marshal-test@pyforge-marshal` | 368.3 | 368.3 | 368.3 |
| 14 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 14 | `pyforge-mason-test@pyforge-mason` | 15.0 | 15.0 | 15.0 |
| 14 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 14 | `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5.7 | 5.7 |
| 14 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 14 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 14 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 14 | `pyforge-warden-test@pyforge-warden` | 183.5 | 183.5 | 183.5 |
| 14 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 14 | `pyforge-atlas-coverage-gate@pyforge-atlas` | 0.5 | 0.5 | 0.5 |
| 14 | `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 | 0.4 | 0.4 |
| 14 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 14 | `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 | 0.4 | 0.4 |
| 14 | `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 | 0.4 | 0.4 |
| 14 | `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 | 0.4 | 0.4 |
| 14 | `pyforge-steward-coverage-gate@pyforge-steward` | 15.7 | 15.7 | 15.7 |
| 14 | `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 | 0.4 | 0.4 |
| 14 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 14 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 14 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 14 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 14 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 14 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 14 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 15 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 15 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 15 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 15 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 15 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 15 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 15 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 15 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 15 | `detectors-ci@pyforge-guild` | 127.5 | 125.9 | 125.9 |
| 15 | `test-ci-meta@pyforge-guild` | 71.5 | 71.5 | 42.1 |
| 15 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 15 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.5 |
| 15 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 15 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 15 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 15 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 15 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 15 | `pyforge-core-package-test@pyforge-core` | 8.7 | 8.1 | 8.1 |
| 15 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.6 | 2.6 |
| 15 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 15 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.9 | 0.9 |
| 15 | `pyforge-atlas-test@pyforge-atlas` | 231.1 | 231.1 | 231.1 |
| 15 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 15 | `pyforge-doctor-test@pyforge-doctor` | 125.1 | 125.1 | 125.1 |
| 15 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 15 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 15 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 15 | `pyforge-marshal-test@pyforge-marshal` | 368.3 | 368.3 | 368.3 |
| 15 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 15 | `pyforge-mason-test@pyforge-mason` | 15.0 | 15.0 | 15.0 |
| 15 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 15 | `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5.7 | 5.7 |
| 15 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 15 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 15 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 15 | `pyforge-warden-test@pyforge-warden` | 183.5 | 183.5 | 183.5 |
| 15 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 15 | `pyforge-atlas-coverage-gate@pyforge-atlas` | 0.5 | 0.5 | 0.5 |
| 15 | `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 | 0.4 | 0.4 |
| 15 | `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 | 0.4 | 0.4 |
| 15 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 15 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 15 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 15 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 15 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 15 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 15 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 16 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 16 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 16 | `detectors-ci@pyforge-guild` | 127.5 | 119.5 | 119.5 |
| 16 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 16 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 16 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 16 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 16 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 16 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 16 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 16 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 16 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 17 | `ruff@pyforge-guild` | 2.8 | 2.8 | 2.8 |
| 17 | `ruff-format@pyforge-guild` | 3.0 | 3.0 | 3.0 |
| 17 | `mypy@pyforge-guild` | 30.8 | 30.8 | 30.8 |
| 17 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 17 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 17 | `mypy@pyforge-foundry-full` | 58.5 | 58.5 | 58.5 |
| 17 | `steward-share-tree-test@pyforge-guild` | 0.9 | 0.8 | 0.8 |
| 17 | `scribe-plane-and-portal-test@pyforge-foundry-full` | 3.3 | 2.0 | 2.0 |
| 17 | `detectors-ci@pyforge-guild` | 127.5 | 125.6 | 125.6 |
| 17 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 17 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 17 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 17 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 17 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 17 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 17 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 17 | `pyforge-core-package-test@pyforge-core` | 8.7 | 8.1 | 8.1 |
| 17 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 17 | `pyforge-testing-kit-package-test@pyforge-testing-kit` | 3.8 | 3.7 | 3.7 |
| 17 | `pyforge-testing-kit-live-test@pyforge-testing-kit` | 1.1 | 0.7 | 0.7 |
| 17 | `pyforge-atlas-test@pyforge-atlas` | 231.1 | 231.1 | 231.1 |
| 17 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 17 | `pyforge-doctor-test@pyforge-doctor` | 125.1 | 125.1 | 125.1 |
| 17 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 17 | `pyforge-herald-test@pyforge-herald` | 35.2 | 35.2 | 35.2 |
| 17 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 17 | `pyforge-marshal-test@pyforge-marshal` | 368.3 | 368.3 | 368.3 |
| 17 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 17 | `pyforge-mason-test@pyforge-mason` | 15.0 | 15.0 | 15.0 |
| 17 | `pyforge-mason-live-test@pyforge-mason` | 6.3 | 6.3 | 6.3 |
| 17 | `pyforge-scribe-test@pyforge-scribe` | 5.7 | 5.7 | 5.7 |
| 17 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 17 | `pyforge-steward-test@pyforge-steward` | 224.1 | 224.1 | 224.1 |
| 17 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 17 | `pyforge-warden-test@pyforge-warden` | 183.5 | 183.5 | 183.5 |
| 17 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 17 | `pyforge-atlas-coverage-gate@pyforge-atlas` | 0.5 | 0.5 | 0.5 |
| 17 | `pyforge-doctor-coverage-gate@pyforge-doctor` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-herald-coverage-gate@pyforge-herald` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-marshal-coverage-gate@pyforge-marshal` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-mason-coverage-gate@pyforge-mason` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-scribe-coverage-gate@pyforge-scribe` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-steward-coverage-gate@pyforge-steward` | 0.4 | 0.4 | 0.4 |
| 17 | `pyforge-warden-coverage-gate@pyforge-warden` | 0.4 | 0.4 | 0.4 |
| 17 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 17 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 17 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 17 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 17 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 17 | `platform-ci-local-test@pyforge-guild` | 244.2 | 244.2 | 244.2 |
| 17 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 18 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 18 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 18 | `detectors-ci@pyforge-guild` | 127.5 | 126.2 | 126.2 |
| 18 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 18 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.9 |
| 18 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.9 |
| 18 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.9 |
| 18 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 18 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 18 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 18 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 18 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 18 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 18 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 18 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 18 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 18 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 18 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 18 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 18 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 18 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 18 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 18 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 18 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 19 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 19 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 19 | `detectors-ci@pyforge-guild` | 127.5 | 126.2 | 126.2 |
| 19 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 19 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 5.9 |
| 19 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.9 |
| 19 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.9 |
| 19 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 19 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 19 | `docs-site-install@site` | 8.2 | 8.2 | 8.2 |
| 19 | `pyforge-core-live-test@pyforge-core` | 24.6 | 2.5 | 2.5 |
| 19 | `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 203.0 | 203.0 |
| 19 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 19 | `pyforge-herald-live-test@pyforge-herald` | 492.8 | 492.8 | 492.8 |
| 19 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 19 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 19 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 19 | `pyforge-warden-live-test@pyforge-warden` | 25.0 | 25.0 | 25.0 |
| 19 | `pages-build@site` | 13.1 | 13.1 | 13.1 |
| 19 | `pages-check@site` | 2.4 | 2.4 | 2.4 |
| 19 | `docs-site-validate-links@site` | 0.3 | 0.3 | 0.3 |
| 19 | `docs-site-validate-sidebar-order@site` | 0.3 | 0.3 | 0.3 |
| 19 | `docs-site-validate-sidebar@site` | 0.4 | 0.4 | 0.4 |
| 19 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |
| 20 | `target-version-check@pyforge-guild` | 0.6 | 0.6 | 0.6 |
| 20 | `precommit-config-check@pyforge-guild` | 0.4 | 0.4 | 0.4 |
| 20 | `detectors-ci@pyforge-guild` | 127.5 | 125.3 | 125.3 |
| 20 | `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 180.7 | 180.7 |
| 20 | `pyforge-doctor-aggregate-scripts-test@pyforge-doctor` | 5.9 | 5.9 | 4.8 |
| 20 | `docs-map-render-test@pyforge-guild` | 0.9 | 0.9 | 0.8 |
| 20 | `docs-gen-test@pyforge-guild` | 1.9 | 1.9 | 1.8 |
| 20 | `scripts-lib-test@pyforge-guild` | 148.3 | 148.3 | 148.3 |
| 20 | `pyforge-deps-test@pyforge-ci` | 8.8 | 8.8 | 8.8 |
| 20 | `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 190.1 | 190.1 |
| 20 | `pyforge-marshal-live-test@pyforge-marshal` | 85.3 | 85.3 | 85.3 |
| 20 | `pyforge-scribe-live-test@pyforge-scribe` | 6.9 | 6.9 | 6.9 |
| 20 | `pyforge-steward-live-test@pyforge-steward` | 438.9 | 438.9 | 438.9 |
| 20 | `preflight-prove-rows@pyforge-guild` | 0.7 | 0.7 | 0.7 |

### Why the saving is small

- **Process starts:** 68.9% of the measured lanes' recorded test time (2,494.7 of 3,621.2 seconds, over 60,878 tests)
  is in tests that started a process, connected anywhere, or read past the tree. The recorder cannot see what a
  child process reads.
  - Examples: git fixture repositories, `pixi run`, CLI subprocesses, and `docker image inspect`.
- **Time outside tests:** 23.6% of the follow-up lane work is outside any test, in collection, worker start and
  environment activation. No test-level reuse can skip it.
- **Lane-wide probes past the tree:** 24 of the 31 measured lanes read something past the tree, or start a process,
  outside a test's window, so under this spec's rules every one of their tests reruns. The probes include:
  - `pyvenv.cfg` in each parent directory, and the user site directory under `~/.local`;
  - `PATH` lookups such as `~/.local/bin/docker`;
  - `git rev-parse --short HEAD`, `git status --short`, `unshare -n true` and `file -b`, run at collection.
- **The ceiling:** forgive every lane-wide probe and assume no recorded read ever changes. Then only the
  process-starting, connecting and past-the-tree-opening tests, plus time outside tests, must rerun, and the saving is
  still 23.3%.

### AC3: the cost

- **Recording overhead:** the 39 recorded lane runs used 4,107 CPU-seconds, against 3,488 unrecorded (+17.8%).
  - Their summed wall time was 1,273 seconds, against 1,093 (+16.5%).
  - The 69 detectors run alone used 323 CPU-seconds, against 128 for the whole lane run unrecorded in parallel.
- **Test time that cannot be reused:** 68.9% of the measured lanes' recorded test time is in tests that started a
  process, connected, or read past the tree.
- **Follow-up work that cannot be reused:** over the twenty pairs the follow-up lane work is 46,259.2 CPU-seconds.
  - 1,590.9 (3.4%) are in unmeasured lanes.
  - 10,937.1 (23.6%) are outside tests in measured lanes.

### Known limits

- **Wall time stands in for CPU.** Test durations are wall time, and a lane's CPU weight is scaled by them. This is
  an approximation, since a test's wall share and its CPU share differ where it waits.
- **Reads at `R` stand for reads at `E`.** The files changed between `E` and `R` that a measured test read at `R`
  grow from 1 (pair 1) to 173 (pair 20), and the tests that read them from 49 to 21,003. The older the pair, the
  weaker this assumption. It does not move the verdict: the ceiling ignores every read.
- **Added or deleted files the record does not cover:** files added or deleted in `E..L` that no recorded open,
  check or listing covers: none in any pair.
- **Coverage and reuse:** a reused station test would also have to supply its coverage data to that station's gate.
  Nothing here measured that.

### Acceptance criteria

- AC1: met.
  - All 53 lanes at `R` have weights from their own cgroups.
  - Every worker of the 30 pytest lanes that passed at `R`, and all 69 detectors, have records.
  - The eight coverage gates start no pytest, and `pyforge-scribe-live-test` failed at `R`. All nine are named above
    and counted as unmeasured.
- AC2: met. Each pair is named by `M`, `F`, `E` and `L` in full. The tables above give its follow-up lane work and what
  reuse would leave, per lane and in total, with the known-limit counts per pair.
- AC3: met (above).
- AC4: met. The verdict is stop: 1.0% under this spec's rules, 1.3% relaxed, 23.3% at the optimistic ceiling, all
  below 50%. Story 117.51 stays blocked; this record is why.

## Criteria from v6 epics.md (Story 117.50)

As the operator deciding whether to build test-level reuse,
I want each test of every pytest preflight lane to record what it reads in one run, and twenty past pairs of commits replayed against those records,
So that test-level reuse is built only if it would save at least half of the follow-up lane work.

**Type:** spike • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (measured, no text change); no AD moves
**Flag:** none (`type: spike`; no product code ships)
**Surface:** the story spec's own report; the recorder and the replay script live in the run's scratch, never in a tracked file
**Spec:** `planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md` (the ledger key keeps the slug of the title it was minted with)
**Given** lane reuse (Story 117.49) stopped at its measurement: the 32 of the 34 lanes it would always run that have a budget row hold 92.5% of the budgeted work of the 51 lanes with a row, and by the same rows the seven lanes this story first named hold 40% of it, without the heaviest lane (`test-ci@cfe`) or the third (`pyforge-marshal-test`) (the station Dream's entry of 2026-12-05; operator ruling "Amend, then dispatch")
**When** every lane `list_preflight_lanes` lists runs once at a named `origin/main` commit `R` without a recorder, each in its own cgroup, for its CPU weight; every pytest lane, and each detector of `detectors-ci` alone, runs again at `R` with a recorder from the run's scratch that notes, per test and from every xdist worker, its opened files, checked paths, listed directories, `socket.connect` events, process starts and duration, and each lane's reads and time outside its tests; and twenty pairs from main's first-parent merge history are replayed by commit: a test reruns when a file it read or a directory it listed changed, when it started a process, when it read past the tree (any network connection among it), when its file is new or changed, or when the pair changes `pixi.lock` or `pixi.toml`, and reads outside a test's window count for every test of its lane
**Then** the story spec reports, per lane, per pair and in total, the follow-up lane work and what test-level reuse would leave (each measured lane leaving its weight times its rerun and outside-test time over its total time, each unmeasured lane its whole weight), the recording overhead, and the counts the recorder cannot see
**And** the verdict reads go at a total saving of 50% or more over the twenty pairs, and stop below it (operator ruling of 2026-12-04, "50%"); a go leaves Story 117.51 blocked until the operator unblocks it; no tracked file outside the story spec changes
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8636, the archived Story 117.50's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (measured, no text change); no AD moves

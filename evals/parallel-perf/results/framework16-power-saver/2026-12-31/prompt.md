# Prompt, version 1, as run on 2026-12-31

The run went beyond it in four ways: pairs of preflights, a repeat of four at once with fixes patched in, before-and-after trials of three fixes, and the kit itself.

```text
Find the changes that most shorten the time from starting a Story to having it merged, with up to 4 Stories in parallel, without weakening what our checks catch. Cover the whole path: build, review, tests, detectors, scripts, local preflight, CI, landing and the bookkeeping after it. I want agents to finish Stories without waiting, rerunning or asking me.

Don't change the repo, and don't write tickets or Dream entries. Report and stop.

CONTEXT
Work from origin/main at 2683cc62a or later. Read PR #99 and the 2026-12-31 entries in docs/dreams/pyforge-steward.md first. Waves 1 to 3 have landed. The parallel workstream is paused and waits for this report to decide:
A. Story 248.1 (preflight reuses each lane by its inputs): keep, amend or drop.
B. The order and scope of Waves 4 and 5, mainly steward Epics 245, 242 and 247, marshal Epics 145 and 146, and doctor Epic 94.
C. The default local check before a push: off, touched or full, and at which --jobs.
D. How many Stories can safely run at once on this machine and in CI.

STARTING NUMBERS
These are claims to recheck, not facts. The raw data is in ~/.cache/pyforge-preflight-profile-2026-12-31/. Some of the original run journals were lost when worktrees were cleaned up. scheduler/runs.json there holds all 116 runs.
- 17 code PRs since 2026-12-30: median 117 minutes from first to last commit, idle time included. Nobody has split that time up.
- Full local preflight: median 870 s at --jobs 2 (14 runs) and 595 s at --jobs 4 (2 runs). The operating card says --jobs 4 saves nothing and gives 406 to 410 s. Settle this.
- Before Story 241.4 made touched the default, a branch spent a median of 30 minutes in preflight. 51 of 116 runs were red, and red runs took 545 of 1,187 run-minutes.
- A touched run for a code Story is estimated at about 5 minutes. The pre-push hook passes no --jobs, so it uses 16, although our rule for full runs is --jobs 2.
- CI: about 5 minutes per push, about 60 jobs and 73 to 86 job-minutes for a code PR, 40 jobs at once. The repo seems to be capped near 40 jobs. Setup steps are about 28% of job time. Pushes to main use 53% of all job-minutes.
- Three landings on 2026-12-31 left Detectors red on main.
- Replay of Story 248.1 on 57 real run pairs where the code changed: 0.4% of CPU saved as written, at most 17.3% if every lane declared its inputs and green lanes of red runs were reused. Rerunning only the lanes that were not green, on an unchanged commit after a red run, saved about 64% in 10 pairs.
- Known shared resources: the ticket-store lock (one per checkout, 30 s wait), scribe's Postgres on port 5433, the platform-ci-local machine lock, and each run sizing itself to all 16 threads.

PART 1: WHERE A STORY'S TIME GOES
For the code PRs since 2026-12-30, split the time from start to merge into: building, local tests, preflight, review and fixes, waiting for a lock, a turn or a person, CI, landing, and repair after landing. Use commits, PRs, CI job times, run journals and saved logs. You may read the Claude and Cursor session transcripts on this machine for this repo only. Don't copy their contents into the report. Mark idle time as idle. When this part is done, tell me in five lines where the time goes, then carry on without waiting for me.

PART 2: ANALYSIS WITHOUT TIMED RUNS
Ask of every expensive step, in this order: can we drop it because the same check runs elsewhere, narrow it so a small change doesn't trigger it, make it fail sooner, make it cheaper, or run it alongside other work? Cover:
1. Duplicate work: the same test, detector or build running in two lanes, or locally, on the PR and again on main.
2. Coupling: which tests and detectors read the whole tree, so that a small change in one station runs another station's suites. Name the design change that would stop it.
3. Tests and fixtures: the slowest modules, repeated setup, and tests that start many git, node or pixi processes.
4. Detectors and scripts: time per detector, and what several of them parse or compute again.
5. CI workflows: the job graph, setup cost, shard balance, caches, cancel rules, runs on main, and the runner cap. Simulate four code PRs at once from measured job times. Don't open PRs or push branches to test this.
6. Landing: one-at-a-time merges, done-mark PRs, red main and merge conflicts.
7. The agent loop: review rounds, reruns, waiting, and setting up a worktree.
8. Red runs: classify each as a real defect, contention, a timing test, shared state or bookkeeping, and measure how long each took to show its first failure.

PART 3: TIMED RUNS ON THIS MACHINE
I authorize overlapping runs for this measurement, but only while no other session has a preflight, test suite or install running. Check before each run. Only one experiment runs at a time, and no subagent does heavy work during one.
- Use separate clones under ~/.cache, not worktrees, because worktrees share origin/main and were cleaned up last time. In each clone, set origin/main to the commit the PR was based on. Prove the method on the smallest PR first.
- Run each preflight as its own systemd-run --user unit, with a memory cap, TMPDIR on disk and PYFORGE_PREFLIGHT_REUSE=0. Keep an uncommitted comment in pixi.toml for full runs: it selects nearly every lane and stops a receipt being posted to GitHub.
- Touched runs: the heads of PRs 94 (steward), 84 (doctor), 90 (herald) and 89 (marshal), each alone with the hook's default --jobs. Then PR 94 at --jobs 2 and --jobs 4. Then all four at once, twice.
- Full runs: one at --jobs 2, one at --jobs 4, then four at once at --jobs 2. Use the first run's peak memory to decide whether four fit. If not, run as many as fit and say so.
- Profile the heaviest lanes one at a time. Separate CPU work from waiting on locks, subprocesses, I/O and idle slots. perf is blocked here, so use py-spy through pixi exec, or cProfile and pytest --durations. Don't change system settings.

RULES FOR PROPOSALS
- Check tickets on origin/main, open and recent PRs, branches and other sessions first. Leave out anything landed or in progress.
- For work already in a planned epic, name the epic and say what your numbers change about its scope or order.
- Steward Stories 117.49, 117.50, 117.52 and 117.55 measured lane reuse, test reuse, prove-row history and subprocess cost. Don't propose those again without new evidence.
- You may propose removing a duplicate test or run only if you name the check that stays and show that it catches the same failure. Plant that failure in a scratch clone to prove it.
- Don't propose losing unique coverage, hiding flakes with retries, raising a timeout without removing its cause, or buying hardware or paid runners.

SUBAGENTS
Set each subagent's model: Haiku for journals, logs, CI data and the search for existing work; Sonnet for reading tests, lanes, detectors and workflows; Opus for the one that tries to disprove the results. Run at most five at once. Don't use Fable, except as follows. Before you report, a separate Opus subagent tries to disprove every row from the raw data. If top rows still look shaky or subagents disagree, run one Fable pass over the finished table and raw data and correct the table. Tell me whether you used it, why, and what it changed.

REPORT
1. Where a Story's time goes now, one alone and four in parallel.
2. One table of at most 15 rows, sorted by minutes saved per merged Story with 4 in parallel. List fewer if the evidence supports fewer. Columns:
# | Change | Area | Evidence (file:line and number) | Minutes saved per Story, one alone | Minutes saved per Story, 4 in parallel | False reds or reruns avoided | What we might miss | Effort | Status (new, or which epic)
Mark each saving as measured or estimated.
3. The combined saving of the top 3 and top 5, since savings overlap, and the shortest Story time our current checks allow.
4. A recommendation for each of decisions A to D, with the number that supports it.
5. The revised Wave 4 and 5 order, as text I can paste to the parallel workstream.
6. What you couldn't measure.

Remove only the clones and scratch files you created, after the report is saved.
```

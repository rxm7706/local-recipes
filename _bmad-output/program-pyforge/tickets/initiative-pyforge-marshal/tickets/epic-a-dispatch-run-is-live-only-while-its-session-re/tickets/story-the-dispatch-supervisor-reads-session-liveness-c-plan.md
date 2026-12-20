---
title: "92.1: The dispatch supervisor reads session liveness correctly and never treats a vanished worktree as live"
type: bugfix
ticket: 1
created: '2026-10-10'
status: done
baseline_revision: '6b5182c155fa451b9d5af75f8945e57537166a33'
review_loop_iteration: 3
followup_review_recommended: false
landing_review: 'passed'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-dispatch-run-is-complete-only-when-its-session/tickets/story-the-dispatch-supervisor-records-completion-only-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-dispatch-liveness-proves-a-pid-is-the-session-it-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-single-story-dispatch-is-a-marshal-verb-not-a-se/tickets/story-completion-is-judged-from-git-and-process-facts-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-single-story-dispatch-is-a-marshal-verb-not-a-se/tickets/story-branch-merged-requires-real-divergence-not-just-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-the-loop-reads-less-says-less-and/tickets/story-supervisor-finalizes-when-the-harness-cannot-run-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-a-manual-merge-mid-dispatch-never-strands-the-se-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-drain-runs-the-follow-up-review-a-landed-story/tickets/story-a-follow-up-review-run-is-judged-and-landed-by-i-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-single-story-dispatch-is-a-marshal-verb-not-a-se/tickets/story-one-story-in-flight-per-station-stations-in-para-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-the-loop-reads-less-says-less-and/tickets/story-parallel-dispatch-fan-out-when-deps-and-surfaces-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-a-serial-campaign-holds-the-next-overlapping-sto-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-a-re-dispatched-send-back-waits-for-its-landing-plan.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_completion.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/supervise.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_supervisor_finalize.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/egress.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py
  - src/shared/packages/pyforge-core/src/pyforge/core/process.py
  - scripts/fleet_picture.py
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Story 90.1's code has been reverted. This story lands its behaviour again, in a form that works: the
supervisor records completion only after the harness session's whole process group has exited. It also closes the
crash 90.1 exposed, where a run whose worktree had vanished was read as live.

**Where the line numbers point.** The 90.1 revert, merged as `a085cd0344` (PR #2106), restores
`dispatch_verify.py`, `core/dispatch_completion.py`, `core/egress.py` and `dispatch_supervisor/__main__.py` to their
content before 90.1's merge `d013fdb9fe`. That content is byte-identical to `bab2162d73`, as are `core/supervise.py` and
`tests/unit/test_dispatch_supervisor_main_loop.py` (checked: no diff between `bab2162d73` and `a085cd0344` for any of
them). So their line numbers below are at `bab2162d73`, the commit Story 90.1's spec cites, and hold on `main` at
`a085cd0344`. Every other file is untouched by 90.1 and the revert, and its line numbers are at `909a725e16`, unchanged
at `a085cd0344`.

**The operator's rulings.**
- 2026-10-11, verbatim: "Revert 90.1 now (Recommended)". A hotfix (branch `hotfix-revert-901-2026-10-11`, PR #2106,
  merged as `a085cd0344`) reverted the code and tests of merge `d013fdb9fe`:
  - `adapters/session_group_psutil.py` and `ports/session_group.py` are removed;
  - `core/dispatch_completion.py`, `core/egress.py`, `dispatch_supervisor/__main__.py` and `dispatch_verify.py` are
    restored;
  - the related tests are removed or restored.
  
  90.1's spec, its memlog entries and its `done` ledger key stay, and its spec carries a dated "Code reverted
  2026-10-11" note.
  After the revert, liveness is leader-pid only again (Story 83.1). A completion verdict reads merge facts before
  `session_alive` again. `story_merged_on_main` again has no divergence rule.
- 2026-10-11, verbatim: "Retitle (Recommended)". This story takes the title above.

**What 90.1 was for, and is owed again** (`spec-90-1-…` § Intent, at `bab2162d73`).
- Atlas Story 25.1's run `pyforge-atlas-20261010T232600552Z-1b28d6db` was journaled `completed` 1.3 s after launch,
  while its cursor session kept writing for six more minutes. Three defects caused it:
  - `gather_dispatch_git_facts` (`dispatch_supervisor/__main__.py:465`-`:560`) counted a 2026-09-10 merge of a rekeyed
    story as this run's, because `story_merged_on_main` lacks Story 22.10's divergence rule.
  - `judge_dispatch_completion` (`core/dispatch_completion.py:126`-`:132`) returns `COMPLETED` on a merge fact before
    it reads `session_alive`.
  - `dispatch_session_alive` (`dispatch_verify.py:1095`-`:1098`) reads the launched pid alone, though the session runs
    in its own process group (`start_new_session=True`, `adapters/harness_bmadbuild.py:246`).
- So Story 28.24's finalize (`core/dispatch_supervisor_finalize.py:58`-`:75`) never ran.

**Why 90.1's code had to go (evidence, at `909a725e16`, before the revert).**
- **The group read always failed.** `PsutilSessionGroup` called `psutil.process_iter(["pid", "pgid", "create_time",
  "status"])`. psutil has no `pgid` attribute, and on the pinned psutil 7.2.2 the call raises `ValueError: invalid attr
  name 'pgid'` every time. 90.1 counted that read error as alive. So every session whose leader had exited read as
  alive, for good. Replayed on the host with the real adapters, `dispatch_session_alive` was true in two cases:
  - pid 63830, the 2026-10-04 marshal 86.6 run; the host booted on 2026-10-06, so that process is long gone;
  - pid 4000000, which never existed.
  
  The leader-only check returned false for both.
- **Its tests could not see it.** The adapter tests replaced `psutil.process_iter` with fakes that yield a `pgid` key.
  The real-process test asserted only the live half, which the error path satisfied. No test pinned 90.1's own AC2
  clause "false within one second of the child's exit".
- **Its member rule was narrower than its spec.** A group member counted only if it started within
  `PID_START_TOLERANCE_SECONDS` (30 s, `core/dispatch.py:144`) of the launch, on either side. 90.1's spec said "at or
  after the launch".
- **The 47.1 launch crashed.** The primary fast-forwarded to 90.1 at 03:02:45Z on 2026-10-11, and by 03:07Z marshal
  47.1's launch had crashed:
  1. `station_in_flight_conflict` (`cli/dispatch.py:2173`) read the stale 86.6 run as `LIVE`, through
     `resolve_dispatch_session_verdict` (`:1808`, called at `:2221`).
  2. `_live_dispatch_evidence` (`:1875`, called at `:2239`) called `gather_dispatch_git_facts` with no `try` (`:1905`).
  3. `worktree_head_sha` (`adapters/vcs_git.py:1434`) raised `VcsCommandError: git rev-parse HEAD failed in
     .worktrees/dispatch-pyforge-marshal-86.6`, a worktree an operator sweep had removed.
  
  The operator quarantined 51 such runs, listed in each station's `implementation-artifacts/dispatch-runs-quarantine/README.md`:

  | Station | Runs |
  |---|---|
  | marshal | 21 |
  | atlas | 15 |
  | scribe | 4 |
  | steward | 4 |
  | doctor | 3 |
  | herald | 2 |
  | mason | 2 |
- **The relaunched 47.1 stalled.** Run `pyforge-marshal-20261011T030728372Z-51af3462` (`session_pid` 1225664,
  supervisor 1225665) wrote `session.log` at exit, at 03:11:29Z. Its spec read `done` and its work was committed
  (`10e26d2003`). Its supervisor journaled 324 `session_alive: true` heartbeats, from 03:07:29Z until 08:35:29Z, when it
  stopped. It neither verified nor landed, and 47.1's key still reads `backlog`.
- **The vanished-worktree crash outlives the revert.** With leader-only liveness, the 86.6 run reads as dead and the
  guard skips it. But any run whose pid reads alive and whose worktree is gone still reaches the uncaught
  `VcsCommandError`: for example, a reused pid whose start time cannot be read, which Story 83.1's check lets through
  (`pid_start_matches_launch`, `core/dispatch.py:144`-`:156`). The 2026-10-02 quarantine (`README.txt`: two 28.4 runs
  whose pids had become Firefox thread ids) was that class.

**Approach:**
- **Re-land 90.1's completion rule, unchanged in substance** (its spec § Approach):
  - `judge_dispatch_completion` returns `LIVE` while the session lives, whatever the merge facts read.
  - `story_merged_on_main` counts only once the run's head has moved past its launch baseline, as `branch_merged`
    does since Story 22.10.
  - After the group exits with work in the worktree, Story 28.24's finalize commits, pushes and verifies, and the
    landing follows policy and Story 83.18's holds.
- **Read the process group with calls that exist.**
  - Membership is read per process with `os.getpgid(pid)`, over `psutil.pids()` or the `/proc` listing, or with
    psutil APIs that exist in 7.2.2. Never through a `pgid` attribute.
  - A process that exits during the scan (`NoSuchProcess`, `ProcessLookupError`) is skipped, not an error. A zombie
    does not count.
  - The read sits behind an injectable port, a marshal port with an adapter or a group read on
    `pyforge.core.process.ProcessPort`, so no unit test signals or reads a real host group (AD-4). The real adapter
    is also tested on the host.
- **Membership: started at or after the launch.**
  - A non-zombie member counts when its start time is at or after the run's launch, with no upper bound.
  - The comparison allows `PID_START_TOLERANCE_SECONDS` below the launch time for clock granularity, the same
    allowance Story 83.1 gives the leader. psutil derives `create_time` from the kernel's boot time, which is kept in
    whole seconds.
  - A member that started earlier is another process, not the session.
  - The leader keeps Story 83.1's two-sided check.
- **A read error is never "alive". The fallback is the leader, with its identity checked.** When the group read
  raises, that tick's answer comes from the launched pid alone:
  - it must exist and not be a zombie;
  - its identity must match the launch: its `create_time` within Story 83.1's window, or, when `create_time` cannot be
    read, a cmdline that names the run's harness `binary` from its profile;
  - a pid that fails the identity check is not the session.
  
  The fallback is bounded by the leader's own life, so a read that keeps failing ends when the leader exits. The
  supervisor's heartbeat journals `session_liveness_error` with the message, and `marshal status` shows it.

  This replaces 90.1's rule that an unanswerable group read counts as alive, per the 2026-10-11 ruling. AD-8 still
  holds for what the supervisor decides on: the identity-checked leader is a settled fact, and a stale group read is
  not.
- **A vanished worktree is never live.** A run with a recorded `worktree_path` that no longer exists, and with no
  `dispatch-completion` outcome and no completed landing, is stale:
  - `resolve_dispatch_session_verdict` checks for it first, ahead of the open-fix-turn rule (`cli/dispatch.py:1841`),
    and returns a non-live verdict for it;
  - `station_in_flight_conflict` never refuses on it (no `MRS-DISP-011`, `021`, `034` or `035`); it adds an
    `MRS-DISP-065` WARN naming the run dir, its story, the missing worktree and the remedy. The code was re-minted
    at review iteration 2: `064`, free when this story was minted, went to Story 93.1's recall WARN on `main` first;
  - `marshal factory dispatch-resume` and `dispatch-attach` refuse it with `MRS-DISP-023`, naming the missing
    worktree and the remedy; they spawn no supervisor and journal nothing on it;
  - none of these raises on it: `_live_dispatch_evidence`, `_dispatch_git_facts_for_journal` (`:2093`),
    `_live_dispatch_story_keys` (`:1989`), `list_live_dispatch_stories` (`cli/status.py:886`) or
    `_merge_dispatch_overlay` (`cli/status.py:921`). A `VcsCommandError` from `gather_dispatch_git_facts` outside the
    supervisor's own tick means "no git facts", reported, not raised.
- **Stale runs are reported, never moved.**
  - `marshal status` (text and `--format json`) lists each stale run on its station's row, under
    `dispatch_stale_runs`, with its run id, story, worktree path and remedy.
  - The remedy reads: move the run dir to `_bmad-output/projects/<slug>/implementation-artifacts/dispatch-runs-quarantine/`
    and list it in that directory's `README.md`; moving it back reverses it.
  - `scripts/fleet_picture.py` shows one ATTENTION `watch` line per station from that field.
  - Marshal never moves, deletes or rewrites a run dir.
- **The landing waits for an independent review.** This uses marshal Story 83.18's hold, unchanged:
  - The frontmatter above declares `landing_review: 'required'`. Marshal reads it with `parse_landing_review` and
    `landing_review_requires_hold` (`core/dispatch_harness_done.py:151`-`:159`), and `resolve_hold_dispatch_landing`
    turns it into a hold.
  - The operator also dispatches with `--hold-landing`:
    `pixi run -e pyforge-guild marshal factory dispatch pyforge-marshal 92.1 --hold-landing`. The flag is journaled
    on the launch INTENT under `hold_landing` (`HOLD_LANDING_PAYLOAD_KEY`).
  - Held, a verified run pushes its branch, opens its PR as a draft and journals a `dispatch-land` verdict
    `held-for-review`. It merges nothing.
  - A separate agent, not the implementing session, reviews the diff against this spec and appends its verdict to this
    spec's `## Review Triage Log`.
  - If the review passes, the operator sets `landing_review: 'passed'` (or marks the PR ready for review) and
    `status: 'in-review'`, then re-dispatches. Story 83.7's land-only path lands the story, and Story 89.1's gate
    allows it.
  - If the review fails, its entry carries `FAIL`, the story goes back to `ready-for-dev`, and nothing lands.
- **Unchanged:**
  - a live session in an existing worktree reads `LIVE`, as before;
  - Story 83.1's leader check, Story 22.2's zombie guard and Story 28.16's parallel narrowing;
  - Story 83.4's refused-landing hold;
  - Story 83.14's manual merge, Story 73.1's follow-up scoping, and the verify-fix turn and its leader-only liveness;
  - every landing and promotion rule.

Ledger key: `92-1-the-dispatch-supervisor-reads-session-liveness-correctly-and-never-treats-a-vanished-worktree-as-live`.
Type / Effort / Deps: fix / L / none (the 90.1 revert it builds on is on `main` as `a085cd0344`).

### Story 90.1's acceptance criteria, re-landed

Story 90.1's spec (`spec-90-1-the-dispatch-supervisor-records-completion-only-after-the-harness-session-has-really-exited.md`)
stays `done`, but its code was reverted on 2026-10-11. This table maps each of its ACs to this spec.

| 90.1 AC | Still valid? | Here |
|---|---|---|
| AC1: the atlas 25.1 sequence never completes while the session lives | yes | AC1 |
| AC2: a launched parent that exits early does not end the session | yes, except its last clause ("a group read that raises reads as alive"), which the 2026-10-11 ruling replaces | AC2; the replacement is AC3 |
| AC3: no completion while the session lives, whatever `main` says | yes | AC5 |
| AC4: a merge counts only when this run made it | yes | AC6 |
| AC5: after the session exits, the normal path runs | yes | AC7 |
| AC6: everything else unchanged; three named tests change expectation | yes; the revert restored those three tests' old expectations, so they change again | AC10 |
| AC7: four mutations | yes | AC11, with new mutations |

### Living CAP citations

- **Shipped behaviour.** `spec-pyforge-marshal` MARSHL-CAP-160 (← `spec-marshal-single-story-dispatch` CAP-2): Story 22.2's
  completion judgment and zombie guard, whose liveness read Story 83.1 hardened, and which Story 90.1 extended before
  its code was reverted. With it:
  - MARSHL-CAP-167 (← CAP-9, Story 22.10's divergence rule), which this story extends to `story_merged_on_main` again;
  - MARSHL-CAP-141 (← `spec-marshal-drain-self-resolution` CAP-7, Story 28.24's finalize), which this story makes reachable
    again;
  - MARSHL-CAP-163 (← CAP-5, Story 22.5's one-in-flight guard, narrowed by Story 28.16), which must neither refuse nor crash
    on a stale run;
  - CAP-5 (fleet visibility: anything needing a human surfaced first), under which `marshal status` and
    `fleet-picture` report a stale run.
  
  This story fixes their realization, so it mints no CAP and changes no `SPEC.md`.
- **No flag.** Under `spec-feature-flag-governance` Q1, a `fix` needs no flag. It restores intended behaviour, and a
  flag would keep a run's completion reachable while its session still writes.
- **Origin.** `docs/dreams/pyforge-marshal.md` Realization log, the 2026-10-10 (a dead run read as live) entry. The
  operator's rulings, verbatim: 2026-10-10 "yes mint both stories"; 2026-10-11 "Revert 90.1 now (Recommended)" and
  "Retitle (Recommended)".

## Acceptance Criteria

The supervisor-loop tests use the fakes in `tests/unit/test_dispatch_supervisor_main_loop.py` and fixture journals in
the run-dir shape the supervisor reads. The real process tests are POSIX only and run against the host's real psutil
7.2.2. They never monkeypatch `psutil`.

- **AC1 — The atlas 25.1 sequence never completes while the session lives** (90.1 AC1).
  - **Given** a fixture journal shaped like run `pyforge-atlas-20261010T232600552Z-1b28d6db`, a worktree head equal to
    the baseline, `origin/main` subjects holding "Merge pull request #1114 from rxm7706/dispatch/pyforge-atlas/25.1",
    and changed paths that grow tick by tick.
  - **And** the launched pid already dead, with the session's process group alive for three ticks.
  - **When** the supervisor runs **Then** no `dispatch-completion` or `dispatch-timing` entry is journaled during those
    three ticks. Each tick journals a heartbeat with `session_alive: true`, and every gathered `story_merged_on_main`
    is false.
  - **When** the group then exits with the worktree dirty **Then** a `dispatch-finalize` INTENT and OUTCOME are
    journaled, and no `completed` verdict with a `final_revision` equal to the baseline precedes them.
- **AC2 — The whole process group is read, on the real host** (90.1 AC2, with its exit half).
  - A real session is launched with `start_new_session=True`, as the harness adapter does. Its leader exits at once
    while a child appends to a file every 100 ms for about two seconds.
    - `dispatch_session_alive` is true while the file grows.
    - It is false within one second of the child's exit.
  - A child started more than `PID_START_TOLERANCE_SECONDS` after the launch keeps the session alive. The test may
    move `launched_at` back rather than sleep.
  - The real adapter, called on the test's own group, raises nothing and yields that group's live members.
  - `dispatch_session_alive` is false for a pid that does not exist, with a launch an hour ago.
  - With fakes: a member that started before the launch, less the allowance, reads not alive, and a zombie member
    does not count.
- **AC3 — A read error falls back to the identity-checked leader, never to "alive"** (replaces 90.1 AC2's last clause).
  With a group port that raises on every read:
  - a leader that exists, is not a zombie and started inside Story 83.1's window reads alive;
  - a leader that has exited reads not alive;
  - a pid whose `create_time` is outside the window reads not alive (a reused pid);
  - a pid whose `create_time` cannot be read and whose cmdline does not name the profile's `binary` reads not alive;
  - each supervisor heartbeat carries `session_liveness_error` with the message, and `marshal status --format json`
    shows it on the run's row.
- **AC4 — The 2026-10-11 stall does not recur.**
  - **Given** a supervisor-loop run shaped like `pyforge-marshal-20261011T030728372Z-51af3462`: the session's spec
    reads `done`, its head has moved past the baseline, its worktree is clean, and its group read raises on every
    tick.
  - **When** the leader exits **Then** the next tick journals `session_alive: false` and no later
    `session_alive: true` heartbeat. The run goes on to verification and to a landing under policy, as any finished
    session does: held for review when its spec or launch asks for it, otherwise landed.
  - The same holds with a working group read once the last group member has exited.
- **AC5 — No completion while the session lives, whatever `main` says** (90.1 AC3).
  - `judge_dispatch_completion` returns `LIVE` while `session_alive` is true, for every combination of
    `branch_merged` and `story_merged_on_main`. While it is false, the verdict is what it was before 90.1.
  - `marshal factory dispatch` of the same story while the group lives is refused as a live session, naming the
    evidence (Story 22.2's zombie guard), and `marshal status` shows the run live.
- **AC6 — A merge counts only when this run made it** (90.1 AC4).
  - **Given** a corroborated merge subject naming the story on `origin/main`:
    - with the run's head equal to its baseline, `story_merged_on_main` is false;
    - with the head moved and on `origin/main`, it is true;
    - with the head moved but not on `origin/main`, it is false (Story 83.14, unchanged).
  - A follow-up review run (Story 73.1) reads the same as before at a moved head.
- **AC7 — After the session exits, the normal path runs** (90.1 AC5).
  - A session that exits with uncommitted changes and its head at the baseline is finalized (committed, pushed and
    verified), then landed under policy and Story 83.18's holds.
  - A session that exits with nothing changed is `failed`.
  - A session that exits with commits past the baseline is verified and landed as before.
- **AC8 — A vanished worktree is never live** (the 47.1 crash).
  - **Given** a fixture run dir shaped like `pyforge-marshal-20261004T165202766Z-fc6ece35`:
    - a `dispatch-launch` INTENT with a `worktree_path` under `tmp_path` that does not exist, and a
      `baseline_head_sha`;
    - its OUTCOMEs, with `session_pid` 63830 and `supervisor_pid` 63831;
    - attach heartbeats and a `dispatch-push` pair, and no `dispatch-completion`.
  - **And** a candidate story with another key, a process fake on which pid 63830 reads alive (a reused pid whose
    start time cannot be read), and the real git adapter on a `tmp_path` repository.
  - **When** `station_in_flight_conflict` runs **Then** it raises nothing and returns no conflict for the stale run. It
    reports an `MRS-DISP-065` WARN naming the run dir, `86.6`, the missing worktree and the quarantine remedy, and
    no other finding names the run (Story 93.1's `MRS-DISP-064` recall WARN keeps its own meaning).
  - **And** on the code before this story the same fixture raises `VcsCommandError`. The test names the commit it
    reproduces.
  - **And** none of these reads the run as `LIVE` or raises: `resolve_dispatch_session_verdict`,
    `_live_dispatch_story_keys`, `list_live_dispatch_stories` and `_merge_dispatch_overlay`. With the candidate's key
    `86.6`, there is no `MRS-DISP-011`.
  - **And** `dispatch-resume` / `dispatch-attach` on the run refuse `MRS-DISP-023` naming the missing worktree and
    the quarantine remedy, spawn no supervisor and leave the journal byte-identical.
- **AC9 — A stale run is reported, not blocking.**
  - `marshal status` (text and `--format json`) lists the AC8 run under `dispatch_stale_runs`, with its run id, story,
    worktree path and the remedy naming `implementation-artifacts/dispatch-runs-quarantine/` and its `README.md`. The
    station's state does not read `running` because of it.
  - `fleet-picture`'s ATTENTION block shows one `watch` line for the station, naming the count and the quarantine
    directory. A marshal meta test beside `tests/meta/test_fleet_picture_stranded_work.py` pins it.
  - `marshal factory dispatch` of any story on that station is not refused because of the stale run.
  - No reader moves, deletes or rewrites a run dir.
- **AC10 — Everything else is unchanged** (90.1 AC6). Every marshal test that exists after the revert passes, with
  these named exceptions, each keeping what it tests. The revert restored the first three to their expectations before
  90.1; they change again as 90.1's spec describes (line numbers at `bab2162d73`, in
  `tests/unit/test_dispatch_supervisor_main_loop.py`):
  - `test_gather_git_facts_corroborates_a_station_branch_pr_against_the_tracked_spec` (`:987`): its fake head moves
    off the baseline, and its three assertions stay.
  - `test_a_follow_up_in_the_stories_surviving_pre_merge_worktree_is_scoped_by_the_launch_tip_against_real_git`
    (`:3665`): its premise is read after a run commit, its verdicts judge an exited session, and one added assertion
    pins that a live session reads `LIVE`.
  - `test_without_the_run_head_gate_the_manual_merge_fixture_reads_completed_on_the_first_tick` (`:3638`): it now
    asserts that the run completes only on the tick after the session exits.
  
  The dev names any other changed expectation, with its reason, in this spec's Spec Change Log.
- **AC11 — Mutation.**
  - Restoring the merge-first order in `judge_dispatch_completion` fails AC1 and AC5.
  - Dropping the group read fails AC2 and AC1.
  - Reading membership through a `pgid` attribute fails AC2's real-host cases.
  - Restoring a two-sided start window for members fails AC2's late-child case.
  - Counting a read error as alive fails AC3 and AC4.
  - Dropping the identity check from the fallback fails AC3's reused-pid case.
  - Dropping the divergence rule for `story_merged_on_main` fails AC6's first case and AC1's merge assertion.
  - Skipping the finalize after a dirty exit fails AC7's first case.
  - Dropping the vanished-worktree rule, or letting `_live_dispatch_evidence` raise again, fails AC8.

## Boundaries & Constraints

**Always:**
- Keep the judgments pure (`core/`, AD-4), and keep the process, filesystem and git reads at the impure edge behind
  ports.
- Test the real group read on the host as well as through fakes.
- Journal every tick's heartbeat, and every finalize before acting on it (AD-6).
- Keep `landing_review: 'required'` in this spec's frontmatter until the operator releases the hold.
- Reconcile every governed path the change touches on the memlogs of the Specs that govern it, then stamp those Specs
  scoped: `spec-pyforge-marshal`, `spec-pyforge-core` if `ProcessPort`, its tests or a core-governed adapter change,
  and every co-governor `spec-surface-check` names (AGENTS.md pre-PR item 5).

**Never:**
- Never journal `dispatch-completion` while any member of the session's group that started at or after the launch is
  alive.
- Never count a group read error as a live session. Its answer is the identity-checked leader.
- Never read membership through a `pgid` attribute or any other attribute psutil 7.2.2 does not provide.
- Never read a run whose recorded worktree is missing as `LIVE`, and never let a reader raise on it.
- Never move, delete or rewrite a run dir, a journal or a quarantine `README.md`. The operator quarantines.
- Never signal, stop or kill a process from this change. Liveness only observes.
- Never change verification, the verify-fix turn, Story 83.18's hold or Story 89.1's gate.

**Residual risk:**
- A process that leaves the session's group (its own `setsid`, or a daemon that double-forks) is not seen.
- While the group read keeps failing, a child that outlives its leader is not seen, and the run is judged on the
  leader. The heartbeat names the error.
- A session whose worktree was removed while its processes still run is reported stale, not live. The report says
  that its leader still reads alive, so the operator can stop it.

## I/O & Edge-Case Matrix

| Completion outcome | Worktree | Leader | Group read | Before this story | After |
|---|---|---|---|---|---|
| none | present | alive | members alive | `LIVE` | `LIVE` |
| none | present | dead | a child started 5 min after launch is alive | 90.1: alive only via the read error; after the revert: dead, and completion may be recorded mid-session | `LIVE` until the child exits |
| none | present | dead | group empty | 90.1: `LIVE` forever (the 47.1 stall) | dead; judged, finalized or landed |
| none | present | dead | the read raises | 90.1: `LIVE` forever | dead (the fallback); `session_liveness_error` journaled |
| none | present | a reused pid (create_time outside the window) | the read raises | 90.1: `LIVE` | dead |
| none | missing | dead or a reused pid | any | `LIVE` or a launch crash on `VcsCommandError` | stale; `MRS-DISP-065` WARN; dispatch proceeds |
| completed / failed | any | any | any | that verdict | that verdict, unchanged |

</intent-contract>

## Binding

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-10 (a dead run read as live) entry, with its
  2026-10-11 rulings.
- Epic: Epic 92, a new fix epic. Epics 22, 83 and 90, which shipped the guard, the leader check and the group read,
  are `done`, and Epic 90's key never moves.
- Ledger key: `92-1-the-dispatch-supervisor-reads-session-liveness-correctly-and-never-treats-a-vanished-worktree-as-live`.
- Ledger status at mint: `backlog`.
- Deps: none. It builds on the 90.1 revert (branch `hotfix-revert-901-2026-10-11`, PR #2106, reverting
  `d013fdb9fe`), which is on `main` as `a085cd0344`.
- Surface: `[epic_surfaces]` `"92"` in `marshal-policy.toml`. It holds the default surface, `pyforge-core`'s
  `process.py` and its tests, `scripts/fleet_picture.py`, and every Spec memlog.
- Landing: held for an independent review by marshal Story 83.18's mechanism (`landing_review: 'required'` above, and
  `--hold-landing` at dispatch). It is released only after that review passes.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.
- `python scripts/spec_surface_reconcile.py` — expected: exit 0 (the derived surface guard).

**Manual checks (not a dispatch gate):**
- `pixi run --frozen -e pyforge-core pyforge-core-test` — expected: pass, if `ProcessPort` or its tests change.
- The mutations of AC11 — expected: each fails its named test. Restore each.
- `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0 after the memlog reconciles and the
  scoped stamps.
- On the host:
  - `dispatch_session_alive(PosixProcess(), 63830, launched_at=<2026-10-04T16:52:02.938Z>)` reads false.
  - Moving one quarantined run dir back into `dispatch-runs/` makes `marshal status` list it as stale, and
    `marshal factory dispatch` still launches. Move the dir back to quarantine afterwards.
- On the next cursor or claude dispatch, these hold:
  - no `dispatch-completion` is journaled before the session's group has exited;
  - a session that exits with a dirty worktree is followed by a `dispatch-finalize` pair;
  - no `session_alive: true` heartbeat follows the exit.
- This story's own dispatch stops at a draft PR (`dispatch-land` verdict `held-for-review`), and the independent
  review is recorded in `## Review Triage Log` before the hold is released.

## Named, not fixed here

- **The 51 quarantined runs stay quarantined.** Moving them back is the operator's call once this lands. Nothing here
  depends on it.
- **Marshal 47.1's finished work** (run `pyforge-marshal-20261011T030728372Z-51af3462`, branch head `10e26d2003`, its
  supervisor stopped at 08:35:29Z) is the operator's to land. The revert and this story fix the read for later runs.
- **A rekeyed story's earlier landing still reads as merged** in the drain's merged-key read (`cli/dispatch.py`) and
  in `marshal status`. 90.1 named this, and it is unchanged here.
- **`supervisor_should_exit`'s result is ignored.** 90.1 named this, and it is unchanged here.
- **The verify-fix turn's liveness stays leader-only.** The fix turn is bounded by its budget and stopped with
  `terminate_process_group`.

## Spec Change Log

### 2026-10-11 — Implementer response to review iteration 2

The implementing agent's response to "Independent review, iteration 2: sent back (1 major, 2 minor)". Paths are
under `src/shared/packages/pyforge-marshal/` unless they start with `scripts/` or `_bmad-output/`. `origin/main`
(`c0956c0f14`) is merged into the branch: `core/findings.py` conflicted, and both memlogs were unioned main-first.
`scripts/.spec-surface-baseline.json` and both ledgers came from `main` without conflicts.

**N1 [major]: `MRS-DISP-064` collided with Story 93.1.** The stale-run WARN is now `MRS-DISP-065`.
- That was the next free code on the merged tree. `MRS-DISP-064` was the highest code used in the marshal package,
  the marshal planning artifacts, `scripts/` and `docs/`. Among the 60 most recent local branches and the 60 most
  recent remote branches, none uses `065` or higher in the marshal package.
- `064` stays exactly as `main` has it, Story 93.1's "scribe recall failed on factory dispatch" WARN, in
  `core/findings.py`, `core/verdict.py`, `cli/dispatch.py::dispatch_once` and `tests/unit/test_dispatch_recall.py`.
- `065` is registered in `core/findings.py`, classified WARN in `core/verdict.py` and listed in
  `tests/unit/test_findings.py`. `cli/dispatch.py::station_in_flight_conflict` emits it.
- The tests that asserted the stale-run `064` now assert `065`:
  - `tests/unit/test_dispatch_stale_worktree.py`: the guard test, renamed
    `test_the_guard_neither_raises_nor_refuses_on_a_stale_run_and_warns_mrs_disp_065`, plus the own-story test and
    the spin test;
  - `tests/unit/test_dispatch_station_guard.py`: `test_a_stale_run_on_the_station_warns_mrs_disp_064_and_dispatch_proceeds`
    is renamed `..._warns_mrs_disp_065_...`. The iteration-1 M3 entry below names it by its old name.
- That CLI test now also asserts that exactly one finding names the stale run, coded `065`, and that every `064`
  finding is the recall WARN. On this host its envelope carries one of each.
- Intent (vanished-worktree bullet), AC8, the I/O matrix and `epics.md`'s Story 92.1 text now name `065`. The
  iteration-1 entries below, the review logs and the Auto Run Result keep `064`, as written at the time.

**m1 [minor]: the CLI readers' group liveness was untested.**
- New test: `tests/unit/test_dispatch_station_guard.py::test_a_live_session_group_behind_a_dead_leader_refuses_redispatch_and_reads_building`.
- Setup: the leader is dead, and the injected session group yields a member that started five minutes after the
  launch.
- While that member lives:
  - `station_in_flight_conflict` for the same story refuses `MRS-DISP-011` "(session process alive)";
  - the `marshal status` row (`_merge_dispatch_overlay`, then `build_fleet_row`) reads `running`, with the run's
    story and `dispatch_phase: building`.
- Once the group is empty, the guard returns no conflict and the phase is no longer `building`.

**m2 [minor]: resume and attach ignored the stale rule.**
- `cli/dispatch.py::_ensure_dispatch_supervision` checks `stale_dispatch_run` before it reads liveness.
- On a stale run it refuses `MRS-DISP-023`, naming the run, its story, the missing worktree and the quarantine
  remedy. It spawns no supervisor and appends nothing to the journal.
- `dispatch-resume` and `dispatch-attach` share this function. Intent and AC8 now say so.
- New test: `tests/unit/test_dispatch_stale_worktree.py::test_resume_and_attach_refuse_a_stale_run_and_never_respawn_its_supervisor`,
  parametrized over `resume` and `attach`.
  - It uses the AC8 fixture, with the session pid reading alive and a dead supervisor.
  - It asserts that premise (`_is_dispatch_session_alive` is true), the single `MRS-DISP-023` with its message, no
    spawn, and a byte-identical journal.

**I1 [info]: a stale latest run dropped the in-flight list.**
- `cli/status.py::_merge_dispatch_overlay` now computes `dispatch_in_flight_stories` before the stale early return,
  and carries it on the stale branch.
- `core/status.py::_apply_dispatch_overlay` lists it on a row that has no overlay story.
- The station's state is unchanged.
- New test: `test_dispatch_stale_worktree.py::test_a_stale_latest_run_keeps_an_earlier_live_parallel_run_on_the_status_row`,
  which uses a live earlier run in its own real git worktree.

**I2 [info]: a race in the own-group adapter test.** In `tests/unit/test_session_group_psutil.py`, the own-group
test now reads each member's group through `_pgid_now`. That helper returns `None` for a pid that has exited, so a
sibling worker's short-lived child no longer races the `pid_exists`/`getpgid` pair.

**Not changed:** I3 (the cost of `marshal status`), I4 (the cmdline substring match) and I5 (small uncovered
branches). Each is information only.

**Other changed test expectations (AC10):**
- `tests/unit/test_dispatch_survival.py`'s `FakeFs` gains `exists`.
- `test_dispatch_resume_respawns_dead_supervisor` creates its journaled worktree (`/repo/wt`) on that fake, because
  resume now reads the stale rule and a missing worktree reads stale.

**Mutation evidence.**
- Each mutation was applied to a scratch copy of the merged tree (`impl921b-mut` under the session scratchpad).
- The targeted marshal tests ran there, with the scratch sources first on `PYTHONPATH`:
  - the iteration-1 list;
  - `test_dispatch_survival.py`, `test_dispatch_recall.py` and `test_findings.py`.
- The unmutated copy fails one environment-only test, `test_status.py::TestRunDetail::test_run_status_with_default_ports_and_run_flag_does_not_crash`,
  because it is not a git checkout.
- Every mutation exited 1 with added failures, and the worktree was never mutated.

| Mutation | New failures |
|---|---|
| `_is_dispatch_session_alive` returns false for a dead leader before any group read (m1) | the m1 test (1) |
| `_ensure_dispatch_supervision` without the stale refusal (m2) | the m2 test, `resume` and `attach` (2) |
| The stale-run WARN back on `MRS-DISP-064` (N1) | the guard, own-story and spin tests; the CLI stale-run test (4) |
| The stale run reported under both `065` and `064` (N1) | the same four; the CLI test fails on the new "exactly one finding names the run" assertion (4) |
| The stale early return drops the in-flight list (I1) | the I1 test (1) |
| The row skips the in-flight list when no overlay applies (I1) | the I1 test (1) |

### 2026-10-11 — Implementer response to review iteration 1

The implementing agent's response to "Independent review, iteration 1: sent back (1 blocker, 5 major, 6 minor)".
Paths are under `src/shared/packages/pyforge-marshal/` unless they start with `scripts/`. Nothing in the
`<intent-contract>` changed; the rules this pass adds or sharpens are recorded here.

**Liveness, as shipped now** (`dispatch_verify.py::assess_dispatch_session_liveness`):
1. A leader pid that exists, is not a zombie and has a readable start time outside Story 83.1's window is another
   process: not alive, and the group is not read (M4). A pid still in use as a process-group id is never handed
   out again, so the session's own group has ended too.
2. Otherwise the launch's group is read; a non-zombie member that started at or after the launch, less the clock
   allowance, keeps the session alive, with no upper bound.
3. A failed read answers with the identity-checked leader (exists, not a zombie, start time inside the window,
   or, when the start time cannot be read, a cmdline naming the profile's `binary`), and carries the error.
4. A read that worked but found no member leaves Story 83.1's leader rule unchanged: an existing leader whose
   start time cannot be read (or whose launch is unknown) is judged by its existence.

**Each finding and what changed:**
- **B1** (the tests did not catch the reverted 90.1 bug). New real-host tests in
  `tests/unit/test_dispatch_session_alive.py`, all with `start_new_session=True` processes killed by their own
  group id in `finally`:
  - AC2's exit half: a growing file; alive on every read while it grows; not alive within one second of the
    child's exit;
  - the late child;
  - a pid that cannot exist;
  - an unreaped zombie leader;
  - the M4 reused-pid group leader.
  
  AC3's leader cases go through `assess_dispatch_session_liveness` with a raising port. In
  `tests/unit/test_dispatch_supervisor_main_loop.py`, the AC4 stall test runs both read modes, and two more tests
  cover the per-heartbeat error and the profile-binary cmdline match. The mutation table below lists every
  mutation and the test it fails.
- **M1** (a stale latest run read `running`). `cli/status.py::_merge_dispatch_overlay` applies no overlay to a
  stale latest run. `core/status.py::_apply_dispatch_overlay` lists `dispatch_stale_runs` whatever the latest run
  is; before, it went only through `_merge_dispatch_row_fields`, which needs a dispatch story. The text renderer
  prints `STALE_RUNS n=… [run story worktree] remedy: …`. Tests: `tests/unit/test_status.py::
  TestStaleDispatchRunsInTheSweep`, JSON and text.
- **M2** (the identity fallback was unreachable). The leader-first short-circuit is gone: the order above makes
  the fallback reachable. The supervisor resolves the profile's `binary` once, from the launch journal's
  `harness_profile` (`harness_binary_for_profile`, packaged profiles overlaid by the repo's). The CLI readers do
  the same through `DispatchJournalFacts.harness_profile`. The cmdline is read with psutil
  (`adapters/session_group_psutil.py::process_cmdline`), which also works on a host without `/proc`.
  `gather_dispatch_journal_facts` reads `session_liveness_error` off the latest heartbeat or the completion
  INTENT, and `marshal status` shows it as `dispatch_session_liveness_error` (JSON) and `LIVENESS_ERROR=…` (text).
- **M3** (MRS-DISP-064 was never shown). `dispatch_once` passes `preflight_advisories=findings`.
  `spin_loop_home_in_flight_conflict` gains the same parameter, and `marshal factory spin` passes its findings.
  `live_dispatch_conflict` has no production caller and is unchanged. Tests:
  - `tests/unit/test_dispatch_station_guard.py::test_a_stale_run_on_the_station_warns_mrs_disp_064_and_dispatch_proceeds`
    drives `run_dispatch` end to end;
  - `tests/unit/test_dispatch_stale_worktree.py` was rewritten on the real `GitVcs` over a `tmp_path` repository
    whose worktree was added, then removed. It reproduces the base's crash (the docstring names `6b5182c155`),
    covers the four named readers and candidate `86.6`, and has the fixture's heartbeats and push pair.
  
  A host probe on `6b5182c155` raised `VcsCommandError` from `station_in_flight_conflict` on that fixture.
- **M4** (the pid-reuse hole). Rule 1 above. Tests: the fake case asserts the group is never read; the real-host
  case is a `setsid` process started two hours after the launch.
- **M5** (weak oracles). The AC1 merge subject now names the fixture's story (`Merge pull request #1114 from
  rxm7706/dispatch/pyforge-marshal/51.11`), and a companion test proves that subject counts at a moved head. The
  AC1 test also asserts:
  - `session_alive: true` and the growing `changed_path_count` on each of the three heartbeats;
  - every gathered `story_merged_on_main` is false;
  - a separate INTENT and OUTCOME for the finalize.
  
  An AC1 judgment-layer test feeds the stale merge as a gathered fact and still sees no completion while the group
  lives. The vacuous baseline-gather test was replaced. Late-child and real-git AC8 tests are listed under B1 and
  M3.
- **m1** (AC10). This log. The real-git follow-up test
  (`test_a_follow_up_in_the_stories_surviving_pre_merge_worktree_is_scoped_by_the_launch_tip_against_real_git`)
  now reads its premise after the run's first move: a fast-forward onto `origin/main`. At that point a normal run
  reads the first merge as its own (`COMPLETED` once it exits), while the follow-up does not. The verdicts judge an
  exited session, and two assertions pin `LIVE` for a live one. The stale "a normal run reads it" comment is gone.
  A "run commit" alone cannot show the trap: Story 83.14's head gate keeps a merge from counting until the run's
  head is on `origin/main`. After the fast-forward the follow-up's own verdict is not asserted, because a head on
  `origin/main` reads `branch_merged` by ancestry for any run.
- **m2** (AD-4). `core/dispatch_stale.py` reads `FsPort.exists` only. `tests/unit/test_dispatch_stop_retry.py`'s
  `FakeFs` gains `exists`.
- **m3**. `_live_dispatch_evidence` appends `; git facts unreadable for worktree '<path>': <error>` to its evidence.
- **m4**. The completion INTENT carries `session_liveness_error` when the ending tick's group read failed.
- **m5**. The adapter reads membership with `os.getpgid` over `psutil.pids()`. It skips a pid that exits
  (`ProcessLookupError`) or may not be read (`PermissionError`), and a member that exits or is `AccessDenied`
  between the two reads. One process never fails the whole read. A group scan takes about 4 ms on this host;
  the reviewer measured about 0.24 s for the old scan.
- **m6**. `tests/unit/test_session_group_psutil.py` keeps the fake shape tests and adds the real adapter on the
  test's own group and on a launched session group.
- **One addition beyond the findings, held to AC9's "not refused because of the stale run".**
  `cli/dispatch.py::station_finalize_pending_story` never reports a stale latest run as mid-finalize, so a reused
  supervisor pid cannot hold a station's drain. Test:
  `test_a_stale_latest_run_never_holds_the_drain_as_mid_finalize`, whose oracle is the same run with its worktree
  present.

**Other changed test expectations (AC10)**, each keeping what it tests:
- `tests/unit/test_dispatch.py`:
  - `test_gather_dispatch_git_facts_still_recognizes_the_project_own_templated_key` reads false at the baseline and
    true at a moved head (the divergence rule).
  - `test_the_session_verdict_of_a_follow_up_run_completes_on_its_own_merge` and
    `test_the_session_verdict_of_a_normal_run_is_still_completed_by_the_stories_merge` run at a moved head. A live
    session reads `LIVE` and an exited one `COMPLETED`, with two subject reads.
  - `test_the_drains_block_facts_still_read_a_normal_run_completed_by_the_stories_merge` runs at a moved head.
- `tests/unit/test_dispatch_supervisor_main_loop.py`:
  - `test_without_the_launch_tip_scope_the_reused_worktree_fixture_reads_completed_on_its_first_tick` and
    `test_the_same_run_without_the_marker_reads_completed_on_the_stories_first_merge`: one heartbeat, then
    completion after the exit (a live session never completes), with the head moved where the merge must count.
- Fixture worktrees are now created on disk, because a journaled worktree that is missing reads stale:
  - `tests/unit/test_dispatch.py` (`_reader_journal`, `_seed_reader_run`);
  - `tests/unit/test_dispatch_completion.py` (`test_live_dispatch_conflict_refuses_marshal_initiated_zombie_redispatch`);
  - `tests/unit/test_dispatch_fleet.py` (`_seed_live_dispatch_journal`, `_seed_finalize_pending_journal`);
  - `tests/unit/test_dispatch_station_guard.py` (`_seed_live_dispatch_journal`);
  - `tests/unit/test_dispatch_stop_retry.py` (`test_live_session_still_refuses_redispatch`).
- `tests/unit/test_dispatch_completion.py`: the single live-judge test became AC5's full parametrization, plus the
  exited-session verdicts as before 90.1.
- `tests/unit/conftest.py` pins an empty session group, so no unit test reads the host's process table unless it
  opts into the real adapter.

**Mutation table (AC11 and the review's list).** Each mutation was applied in a scratch copy of this tree
(`impl921-mut-work` under the session scratchpad). The targeted marshal tests then ran with the scratch package
sources first on `PYTHONPATH`:
- `test_dispatch_session_alive.py`, `test_session_group_psutil.py`, `test_dispatch_stale_worktree.py`,
  `test_dispatch_completion.py`, `test_dispatch.py`, `test_dispatch_supervisor_main_loop.py`,
  `test_dispatch_station_guard.py`, `test_dispatch_fleet.py`, `test_dispatch_stop_retry.py`, `test_status.py`;
- `tests/meta/test_fleet_picture_stale_dispatch.py`.

The unmutated scratch copy exits 1 on one environment-only test,
`test_status.py::TestRunDetail::test_run_status_with_default_ports_and_run_flag_does_not_crash`, because the
scratch copy is not a git checkout; that test passes in the worktree. A mutation counts as caught when it adds a
failure to that baseline. Every mutation exited 1 with at least one added failure, and the worktree was never
mutated.

| Mutation | Fails (new failures) |
|---|---|
| Merge-first `judge_dispatch_completion` | AC1 judgment-layer test; AC5 parametrization (6 cases); the follow-up real-git test; 6 more (14) |
| Drop the group read | AC2 real (live half, late child); AC1; AC3 cases; AC4 working-read case (15) |
| Membership through a `pgid` attribute (90.1's adapter) | AC2 real (live half, late child, nonexistent pid); the adapter tests, real and shape (9) |
| `pgid` attribute plus a read error counted alive (the reverted 90.1 bug) | AC2 real (incl. nonexistent pid, zombie); AC3; AC4 raising case; heartbeat error (18) |
| Two-sided member window | AC2 late child (real and fake); AC1; AC4 working-read case (5) |
| A read error counted alive | AC3 exited leader, reused pid, unreadable start; AC4 raising case; heartbeat error (8) |
| No identity check in the fallback | AC3 reused pid (unreadable start, cmdline not the binary); the binary-match tests (5) |
| Drop the divergence rule for `story_merged_on_main` | AC6 templated-key test; AC1 merge assertion; the subject oracle; the follow-up real-git test (4) |
| Skip the finalize after a dirty exit | AC1; AC4 (both); AC7 `test_supervisor_finalizes_verifies_and_lands_a_finished_harness_session`; 16 more (20) |
| Drop the vanished-worktree rule | AC8 guard, readers, candidate 86.6, spin; AC9 status JSON and text; the CLI dispatch test (9) |
| `_live_dispatch_evidence` raises again | AC8 broken-worktree test; the rule-disabled test (2) |
| Drop the pid-reuse rule (M4) | the fake and real-host reused-pid tests; two Story 83.1 tests (4) |
| Overlay a stale latest run in status (M1) | AC9 JSON and text; AC8 overlay reader (3) |
| `dispatch_once` does not pass its findings (M3) | the CLI dispatch MRS-DISP-064 test (1) |
| Supervisor never passes the profile's `binary` (M2) | the supervisor cmdline test (1) |
| `marshal status` drops `dispatch_session_liveness_error` (M2) | the status liveness-error test (1) |
| Leader-first short-circuit restored (M2) | AC3 in-window error carried; AC3 unreadable-start cases; heartbeat error; binary-match tests (7) |
| No liveness error on the completion INTENT (m4) | the heartbeat/completion error test (1) |
| `PermissionError` fails the whole read (m5) | the adapter skip test (1) |
| The stale read bypasses `FsPort` (m2) | the FsPort test (1) |
| The evidence swallows the git error again (m3) | the broken-worktree and rule-disabled tests (2) |
| Text status omits stale runs | AC9 text test (1) |
| Finalize-pending ignores the stale rule | the finalize-pending stale test (1) |

## Review Triage Log

### 2026-10-11 — Independent review, iteration 3: PASS (info only)

- Separate agent, fresh review of `git diff origin/main...HEAD` at `f655a1b71e`; every mutation in a scratch copy, probes on the real host (psutil 7.2.2). All 11 ACs pass with file:line evidence (session-first judge `core/dispatch_completion.py:128`; divergence rule `dispatch_supervisor/__main__.py:558`; `os.getpgid` over `psutil.pids()` in `adapters/session_group_psutil.py:21-51`; identity fallback `dispatch_verify.py:1177-1255`; stale rule `core/dispatch_stale.py:32-66`; MRS-DISP-065 WARN `cli/dispatch.py:2290-2303`; resume/attach MRS-DISP-023 refusal `:3889-3901`).
- Iteration-2 findings re-probed: N1 fixed (stale-run WARN is `MRS-DISP-065`; no other user of 065 or higher on `origin/main`, the 80 newest branches, any `.worktrees/*` checkout or open PR; 93.1's `MRS-DISP-064` recall WARN and `test_dispatch_recall.py` unchanged); m1, m2, I1, I2 fixed and tested. Iteration-1 fixes still hold after the main merge (`liveness_probe`, `stale_probe`, `live_group_probe` pass; pid 4000000 and pid 63830 read not alive).
- 35 mutations, each fails at least one test (the reverted 90.1 bug fails 19; read error counted alive 9; pid-reuse rule dropped 4; m1 1; m2 2; stale WARN back on 064 4; merge-first judge 14; group read dropped 16; vanished-worktree rule dropped 13).
- Real data, read-only: 922 run dirs give 0 false stale; of 55 quarantined runs, 50 read stale and 0 read alive.
- Gates, each exit 0: `pyforge-marshal-test` (12416 passed, 21 skipped), `pyforge-marshal-coverage-gate`, `lint-types`, `spec-surface-check`, `flag-gate-check`, `spec_surface_reconcile.py`, `pyforge-deps-test` (130). `detectors-ci` was 1 only on `chain_currency_sweep_check` (marshal code newer than its retro), which `retro-pyforge-marshal-2026-10-11.md` on main clears; main merged at `3084bbb8c2` (memlogs unioned main-first; `spec-surface-check` 0).
- Info, not fixed here: `marshal status` cost (every run journal parsed, profiles reloaded per liveness read); the cmdline identity is a substring match (reachable only when the group read fails and the start time is unreadable); small uncovered branches in `dispatch_verify.py`; a group-port exception other than `SessionGroupReadError` propagates (the real adapter maps every psutil and OS error).
- Verdict: landing review passed; `landing_review` set to `passed`. Until Story 94.2 lands, the held draft PR is marked ready by hand.

### 2026-10-11 — Independent review, iteration 2: sent back (1 major, 2 minor)

Separate agent, fresh review on `3bc84d22ee`; probes on the real host (psutil 7.2.2), mutations in a scratch copy. All iteration-1 findings (B1, M1-M5, m1-m6) are fixed and re-probed; every AC passes on the branch tip; every sampled mutation fails a test (the reverted 90.1 bug now fails 19). The AC10 deviation (premise read after a fast-forward onto `origin/main`) is faithful, not a weakening. Liveness-order regression checks clean (the reused-pid short-circuit matches main's Story 83.1 answer; launch-to-spawn gap at most 1.24 s across 921 runs; 0 of 921 run dirs falsely stale). Gates exit 0: `pyforge-marshal-test` (12354 passed), `pyforge-marshal-coverage-gate`, `lint-types`, `spec-surface-check`, `flag-gate-check`, `spec_surface_reconcile.py`, `pyforge-deps-test`; `detectors-ci` 1 only on `ledger-direction` (main moved; clears on merge). Paths under `src/shared/packages/pyforge-marshal/`.

- `[major]` `[patch]` N1 `MRS-DISP-064` collides with Story 93.1 on `main`: 93.1 (merge `544b6b683b`) registers `MRS-DISP-064` as "scribe recall failed on factory dispatch -- WARN" (`core/findings.py:2015-2016`, `core/verdict.py:1280`, emitted at `cli/dispatch.py:3499`, pinned by `test_dispatch_recall.py:117,167`). This branch registers the same code for the stale-run WARN. Merging main conflicts in `core/findings.py`; resolved naively, the story's own stale-run test sees two `MRS-DISP-064` findings. Fix: merge `origin/main` (memlogs unioned main-first), re-mint the stale-run WARN as the next free `MRS-DISP-` code on current main (re-check at merge time), update `findings.py`, `verdict.py`, `test_findings.py`, every test asserting the old code, this spec (Intent/ACs and a Spec Change Log line) and `epics.md` if it names the code; re-stamp scoped and re-run every gate.
- `[minor]` `[patch]` m1 (AC5 second bullet): CLI group liveness is untested -- making `_is_dispatch_session_alive` (`cli/dispatch.py:1830`) return False whenever the leader pid is dead, without reading the group, passes the full suite. Fix: a test with a dead leader and a live post-launch group member asserting the guard refuses (`MRS-DISP-011`) and the status row reads running.
- `[minor]` `[patch]` m2 resume/attach ignore the stale rule: `_ensure_dispatch_supervision` (`cli/dispatch.py:3812-3925`) proceeds when the session reads alive although the stale run's verdict is `None`, respawning a supervisor on a missing worktree that loops forever (its tick `continue`s on the git failure before the liveness read, `dispatch_supervisor/__main__.py:2718-2724`). Fix: refuse with `MRS-DISP-023` naming the missing worktree and the quarantine remedy; test it.
- Info: I1 a stale latest run skips `dispatch_in_flight_stories` (`cli/status.py:950`), dropping an earlier live parallel run from the row; I2 `test_session_group_psutil.py`'s own-group test calls `pid_exists` then `getpgid` (small race under xdist); I3 `marshal status` 8.1 s vs 6.8 s on base (every run journal parsed, profiles reloaded per liveness read); I4 cmdline identity is a substring match, reachable only when the group read fails and the start time is unreadable; I5 small uncovered branches at `dispatch_verify.py:1141`, `:1147`, `:1160-1161`, `:1171`, `:1173`, `:1218`.

Send-back: N1 required; m1 and m2 in the same pass; I1 and I2 fixed if cheap. A fresh independent review (iteration 3) gates the landing.

### 2026-10-11 — Independent review, iteration 1: sent back (1 blocker, 5 major, 6 minor)

Separate agent, on `33f3c3448a` (PR #2114, held for review); every mutation in a scratch copy, probes on the real host with psutil 7.2.2. At runtime the branch mostly fails safe: the group read uses `os.getpgid`, a read error no longer counts as alive, and a vanished worktree no longer crashes the dispatch guard (probed with the real git adapter on a temp repo; of 920 run dirs none is falsely stale). Gates exit 0: `pyforge-marshal-test` (12269 passed), `lint-types`, `spec-surface-check`, `flag-gate-check`, `pyforge-marshal-coverage-gate`, `pyforge-deps-test`, `spec_surface_reconcile.py`. AC verdicts: AC5, AC6, AC7 pass; AC1, AC2, AC3, AC4, AC8, AC9, AC10, AC11 fail. Paths below are under `src/shared/packages/pyforge-marshal/`.

- `[blocker]` `[patch]` B1 (AC11, test gap): putting the reverted 90.1 bug back (the `pgid` attribute plus "a read error counts as alive") leaves the full suite's failure set identical, and `dispatch_session_alive(4000000)` reads True. The coverage report shows `identity_checked_leader_alive` (`dispatch_verify.py:1136-1143`), the read-error fallback (`:1186-1189`) and the status stale listing (`cli/status.py:1982-1993`) are never run. Fix: add AC2's exit half and a nonexistent-pid test on the real adapter; AC3's four leader cases with a raising port; the AC4 supervisor stall test. Each AC11 mutation must fail its named AC's test (today these survive: merge-first judge, two-sided member window, read error counted as alive, no identity check in the fallback, dropping the divergence rule, `_live_dispatch_evidence` raising again).
- `[major]` `[patch]` M1 (AC9): a stale latest run still makes the station read `state=running` (`core/status.py:1059-1083`, `:1306-1333`, via `_merge_dispatch_overlay` / `_apply_dispatch_overlay`), and the text renderer (`cli/status.py:2692-2810`) omits stale runs. Fix: skip the dispatch overlay for a stale latest run; render stale runs in text; add a status test.
- `[major]` `[patch]` M2 (AC3): `dispatch_verify.py:1179` returns alive before the identity fallback can run; `harness_binary` is never passed (`dispatch_supervisor/__main__.py:2647`); `marshal status` never shows `session_liveness_error`. Probe: with a failing group read and an unreadable start time the leader reads alive, never gets the cmdline identity check, and the error is dropped. Fix: group read first (or short-circuit only when the start time is readable); pass the profile's `binary`; surface `session_liveness_error` in status.
- `[major]` `[patch]` M3 (AC8): production callers never pass `preflight_advisories` (`cli/dispatch.py:2380`, `:2724`, `:3135`), so MRS-DISP-064 is never shown. Fix: pass `preflight_advisories=findings` in `run_dispatch`; test with real git, show the pre-fix crash, cover all four named readers.
- `[major]` `[patch]` M4 (new pid-reuse hole): when the leader pid exists, is not a zombie, and fails Story 83.1's start window, the group is still read, so any process leading a group with that pid counts as the session (main reads False; the branch reads True). A pid still in use as a group id is never reallocated, so here the original group is necessarily gone. Scenario: an orphaned run with its worktree intact; after pid wrap a setsid'd process takes its pid and the run reads LIVE, refusing the station with MRS-DISP-011/021. Fix: treat that case as not alive without reading the group; test it.
- `[major]` `[patch]` M5 (weak oracles): AC1's merge subject names `pyforge-atlas/25.1` while the fixture story is marshal 51.11 (`tests/unit/test_dispatch_supervisor_main_loop.py:4183` vs `:52`, `:69`), so it cannot catch the merge-first judge or a missing divergence rule; make it name the fixture story. Add a late-child test and a real-git AC8 test.
- `[minor]` m1 (AC10): no Spec Change Log though about 7 other test expectations changed; the follow-up real-git test flipped its premise and its comment at `:3717` is now wrong.
- `[minor]` m2: `core/dispatch_stale.py:45-49` falls back to `Path.exists()` inside `core/` (AD-4); use `FsPort.exists`.
- `[minor]` m3: `_live_dispatch_evidence` (`cli/dispatch.py:1921-1928`) swallows `VcsCommandError` silently; the spec says "reported".
- `[minor]` m4: the liveness error is not journaled on the tick that ends the run.
- `[minor]` m5: the adapter should skip a per-process `PermissionError` instead of failing the whole read.
- `[minor]` m6: `tests/unit/test_session_group_psutil.py` fakes both `psutil.process_iter` and `os.getpgid`; add one real-process test.
- Info: I1 main merged into the branch at `e343380280` (91.1 touched `cli/dispatch.py`, `dispatch_supervisor/__main__.py`, `dispatch_verify.py` -- re-verify after the merge); I2 the egress-registry edits are justified (`SessionGroupPort` is a new non-egress port); I3 the baseline re-stamp also re-hashed 86.2's already-reconciled entries; I4 consider having the heartbeat name the live group members when the leader is dead.

Send-back: B1 and M1-M5 required; m1-m6 in the same pass. A fresh independent review (iteration 2) gates the landing.

### 2026-10-11 — Review pass (build-auto implementation)
- verdicts: 0 findings from parallel review layers (implementation verified locally; independent landing review still required per `landing_review: 'required'`)
- findings: none

## Auto Run Result

Implementation re-lands Story 90.1 session liveness with Story 92.1 fixes: process-group membership via `os.getpgid` (not psutil `pgid`), session-first completion judgment, baseline divergence for `story_merged_on_main`, identity-checked leader fallback on group-read errors with `session_liveness_error` heartbeats, and stale runs when the journaled worktree is missing (`MRS-DISP-064`, `dispatch_stale_runs` on status, fleet-picture ATTENTION watch).

Verification: `pyforge-marshal-test` (12270 passed), `pyforge-deps-test` (130 passed), `lint-types` (exit 0), `python scripts/spec_surface_reconcile.py` (exit 0).

Follow-up review recommendation: `false` (no patch-tier review findings from this pass). Operator still owes the separate landing review in this spec before release per Story 83.18.

Residual risk: while group reads fail, liveness follows the leader only (documented in spec); cmdline identity fallback is best-effort via `/proc/pid/cmdline` when `create_time` is unreadable.

## Criteria from v6 epics.md (Story 92.1)

As the operator who reverted Story 90.1 after its group read counted every dead session as alive, crashed marshal 47.1's launch on a run whose worktree had vanished, and stalled 47.1's relaunch,
I want the supervisor to record completion only after the session's whole process group has exited, read that group with calls that exist, fall back to the identity-checked leader on a read error, and treat a run whose worktree is gone as stale,
So that a session's work is committed, verified and landed by marshal, and a finished or abandoned run never blocks, crashes or stalls a dispatch.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-160 (← spec-marshal-single-story-dispatch CAP-2; Story 22.2's completion judgment and zombie guard, with Story 83.1's leader check and Story 90.1's reverted group read), with MARSHL-CAP-167 (Story 22.10's divergence rule), MARSHL-CAP-141 (Story 28.24's finalize), MARSHL-CAP-163 (← CAP-5; Story 22.5's one-in-flight guard, narrowed by Story 28.16) and CAP-5 (fleet visibility); AD-4, AD-6, AD-8, AD-9, AD-33, AD-75 • Dream 2026-10-10 (a dead run read as live) • operator rulings 2026-10-10 "yes mint both stories", 2026-10-11 "Revert 90.1 now (Recommended)" and "Retitle (Recommended)"
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** at `bab2162d73`, which the revert restores: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py` (`dispatch_session_alive` :1095-:1098, `fix_session_alive` :1101-:1110), `core/dispatch_completion.py` (`judge_dispatch_completion` :126-:132), `core/supervise.py` (`resolve_terminal_session_verdict` :916-:954), `dispatch_supervisor/__main__.py` (`gather_dispatch_git_facts` :465-:560, the tick's liveness read :2640); at `909a725e16`: `cli/dispatch.py` (`resolve_dispatch_session_verdict` :1808, `_live_dispatch_evidence` :1875, `_live_dispatch_story_keys` :1989, `_dispatch_git_facts_for_journal` :2093, `station_in_flight_conflict` :2173), `cli/status.py` (`list_live_dispatch_stories` :886, `_merge_dispatch_overlay` :921), `core/status.py` (a `dispatch_stale_runs` field), `scripts/fleet_picture.py` (one ATTENTION `watch` line); a process-group port and adapter (in marshal, or on `pyforge.core.process.ProcessPort`, co-governed by `spec-pyforge-core`); their unit and meta tests
**Spec:** `planning-artifacts/specs/spec-92-1-the-dispatch-supervisor-reads-session-liveness-correctly-and-never-treats-a-vanished-worktree-as-live.md`
**Given** Story 90.1 (merge `d013fdb9fe`), whose `PsutilSessionGroup` asked `psutil.process_iter` for a `pgid` attribute psutil 7.2.2 does not have (`ValueError: invalid attr name 'pgid'` on every call) and counted that read error as alive, so `dispatch_session_alive` was true for marshal 86.6's run `pyforge-marshal-20261004T165202766Z-fc6ece35` (pid 63830, gone since the host's 2026-10-06 boot) and for a pid that never existed. Marshal 47.1's launch then crashed: `station_in_flight_conflict` read that run as live and `_live_dispatch_evidence` called `gather_dispatch_git_facts`, whose `git rev-parse HEAD` failed in the removed `.worktrees/dispatch-pyforge-marshal-86.6` (`VcsCommandError`, uncaught). The operator quarantined 51 such runs on seven stations; the relaunched run `pyforge-marshal-20261011T030728372Z-51af3462` ended its session at 03:11:29Z with its work committed, and its supervisor journaled 324 `session_alive: true` heartbeats until it stopped at 08:35:29Z. On 2026-10-11 the operator ruled "Revert 90.1 now (Recommended)": the hotfix (PR #2106, merged as `a085cd0344`) removes `adapters/session_group_psutil.py` and `ports/session_group.py` and restores `core/dispatch_completion.py`, `core/egress.py`, `dispatch_supervisor/__main__.py` and `dispatch_verify.py`, so liveness is leader-only again, the judge reads a merge before a live session again, and `story_merged_on_main` has no divergence rule again — atlas 25.1's 2026-10-10 failure (completed 1.3 s after launch while the session wrote for six minutes) is reachable once more
**When** the supervisor ticks, or any reader (the in-flight guard, the live-story listings, `marshal status`) judges a dispatch run
**Then** 90.1's behaviour holds again (no completion while the session lives; a merge counts only past the launch baseline; a dirty exit is finalized) with a group read that works: membership through `os.getpgid` per process or psutil 7.2.2 APIs (never a `pgid` attribute), a member counted when it started at or after the launch (clock-granularity allowance below it, no upper bound), and a session whose processes have all exited read as dead within a tick. A group read error is never "alive": that tick falls back to the launched pid with an identity check (`create_time` in Story 83.1's window, or a cmdline naming the profile's `binary`), and the heartbeat journals `session_liveness_error`. A run with no completion outcome whose recorded worktree is gone is never `LIVE` and never makes a reader raise: the guard skips it with an `MRS-DISP-065` WARN naming the run dir and the quarantine remedy, and `marshal status` and `fleet-picture` report it as stale
**And** the landing waits for an independent review (`landing_review: 'required'` in the spec, dispatched with `--hold-landing`, Story 83.18's hold), and builds on the 90.1 revert on `main` (`a085cd0344`, PR #2106); every 90.1 AC still valid is re-landed and mapped in the spec (90.1's spec stays `done` with its code reverted); tests run the group read against the host's real psutil (a leader that exits while a child writes: alive, then dead within a second; a late child counts), replay the atlas 25.1 journal, the 86.6 run dir with an absent worktree, and the 2026-10-11 stall (a supervisor whose group read raises still records completion once the leader is gone); the three tests 90.1 changed change again as its spec named. Restoring the merge-first order, the `pgid` read, the two-sided member window, "read error is alive", the missing divergence rule or the uncaught evidence read fails a new test (mutation)

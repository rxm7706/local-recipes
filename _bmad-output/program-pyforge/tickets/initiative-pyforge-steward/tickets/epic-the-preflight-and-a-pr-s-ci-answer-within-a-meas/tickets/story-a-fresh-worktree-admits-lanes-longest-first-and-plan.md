---
title: '117.15: A fresh worktree admits lanes longest-first and an xdist lane''s workers follow its expected work'
type: bugfix
ticket: 15
created: '2026-11-26'
status: done
story: 117-15-a-fresh-worktree-admits-lanes-longest-first-and-an-xdist-lane-s-workers-follow-its-expected-work
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_xdist.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_budget.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py'
  - 'docs/governance/preflight-budgets.toml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Story 117.3's admission is inert on the run that matters most. `lane_medians` counts green runs of the worktree's own journal, so a fresh worktree weighs every lane 30 s and admits in declared order; `xdist_share_at_admission` splits the free cores evenly among the xdist lanes still to start, 2 workers each while sixteen are pending. In two full runs `pyforge-marshal-test` took 370 and 417 s where it takes 95 s alone, the steward halves started 132 to 254 s in, and the last 290 s used 22 to 52% of the machine.

**Approach:** A lane with no journal median takes its expected seconds from the tracked `docs/governance/preflight-budgets.toml` (the journal still wins where it has a green run). An xdist lane's share at admission is its part of the free cores in proportion to its expected seconds among the xdist lanes still to start, floored at `MIN_XDIST_WORKERS` and capped by the free cores. Journal each lane's workers. The kill switch `pyforge.steward.preflight_critical_path` turns both off.

Ledger key: `117-15-a-fresh-worktree-admits-lanes-longest-first-and-an-xdist-lane-s-workers-follow-its-expected-work`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (the wall is the longest lane and never a queue; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Measure before and after with the harness that measured the baseline (same tree shape, same machine).
- Keep the workers of the lanes in flight at or under the logical cores.

**Never:**
- Never change a lane's command, its exit code or the red-lane stop.
- Never start an xdist lane on fewer than `MIN_XDIST_WORKERS`.

## Acceptance Criteria

**Given** a worktree whose journal holds no green run
**When** a full preflight starts
**Then** the longest lanes by the tracked budgets are admitted first and take the larger shares
**And** with the kill switch off the order and shares are the declared ones

- **AC1 — The admission tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_xdist.py -q
  ```

- **AC2 — A full preflight on a fresh journal is faster than the baseline.** Expected: exit 0 and `total_seconds` under the 606 s baseline, read from `.steward/preflight-runs.jsonl`.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run --frozen -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Evidence (2026-11-26)

Run 1 (fresh worktree, 50 lanes): 590.5 s of lanes, `pyforge-steward-live-test` admitted at 206.1 s, `pyforge-marshal-test` at 97.8 s. Run 2: 641.0 s, admitted at 253.6 s and 82.3 s. CPU by `vmstat`: 96% busy to 300 s, then 52%, 32%, 23%, 24%, 21% per minute.

## Review round (2026-11-26)

The first measured run after the story (574 s against the 606 s baseline) and the independent review sent it back. What they found, and what changed:

- **Work was seconds times workers.** That number grows with every worker a lane cannot use: herald's built-site tests build in one worker, so a second and a fourth worker each raised its "work" and its next share. A lane's work is now the CPU seconds its processes used, read from this process's children total as the lane is reaped (`cpu_seconds` in the journal); seconds times workers stands in only where no CPU was measured. The tracked budgets gain a `[work]` table.
- **Every lane of a full run started on two workers.** With a dozen xdist lanes pending the proportional split leaves each about the minimum, so each ran for the length of the run and the lanes behind them started late. When more xdist lanes are pending than the free cores hold at the minimum, a lane now takes at least the workers that end its work in half the run's ideal length. Lanes that all fit side by side keep the proportional split.
- **The docs-site chain ended the run.** Its lanes run one at a time, and each competed by its own seconds: herald's built-site tests started 185 s in. They now compete by the seconds the whole chain still needs, the slot holds the cores its widest lane needs, and its turn is not given to a shorter lane. One run with the turn held but one core in the slot left herald's suite waiting 78 s for a second core.
- **The selection split every step's command once per lane.** `preflight_ci` tokenized some 220,000 command lines in one selection of fifty lanes. Each text is now split once. The herald test that runs `run_preflight` four times went from 33 s to 7 s; steward's package half from 44 s to 33 s.
- **Review findings held:** an xdist lane on a one-core machine waited for ever (now it starts on the minimum when nothing is in flight); a non-finite row in the budgets file raised (now it seeds nothing); the budgets were stale for the lanes this change moved (re-measured).
- **Tried and removed:** a lower CPU priority for the lanes outside the docs-site slot. Two runs, 568 s without and 560 s with; herald's built-site tests took 467 s and 468 s. The slowdown beside fifteen busy threads is the machine's, not the scheduler's.

## Criteria from v6 epics.md (Story 117.15)

As the operator whose every effort starts in a new worktree,
I want the preflight to rank lanes from the tracked budgets when its journal has no green run, and to size an xdist lane's workers by the work it is expected to do,
So that the first run of an effort is not the slowest one and the last minutes of a run do not leave cores idle.

**Type:** fix • **Effort:** M • **Deps:** 117.3, 117.5 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (the wall is the longest lane and never a queue; realized, no text change); no AD moves
**Flag:** none of its own (a fix); it runs under Story 117.3's kill switch `pyforge.steward.preflight_critical_path`, and with the switch off the declared order and the static share return unchanged
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_xdist.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_budget.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py`, `docs/governance/preflight-budgets.toml`
**Spec:** `planning-artifacts/specs/spec-117-15-a-fresh-worktree-admits-lanes-longest-first-and-an-xdist-lane-s-workers-follow-its-expected-work.md`
**Given** `lane_medians` counts green runs of the worktree's own journal only, so a fresh worktree weighs every lane 30 s and admits in declared order, and `xdist_share_at_admission` splits the free cores evenly among the xdist lanes still to start, which is 2 workers for each while sixteen are pending: `pyforge-marshal-test` takes 95 s alone and 370 to 417 s in a full run, the steward halves start 132 to 254 s in, and the last 290 s of a 641 s run use 22 to 52% of the machine
**When** a lane with no journal median takes its expected seconds from `docs/governance/preflight-budgets.toml`, and an xdist lane's share at admission is its part of the free cores in proportion to its expected seconds among the xdist lanes still to start
**Then** on a fresh worktree the three longest lanes start in the first admission round, no xdist lane starts on fewer than `MIN_XDIST_WORKERS`, the workers of the lanes in flight never sum above the logical cores, and a full run journals each lane's workers
**And** with the kill switch off the order and the shares are those of Story 71.6, and the red-lane stop, `--keep-going`, the mutexes and the exit codes are unchanged, each held by the tests that hold them today
**And** (review round, measured on four full runs) a lane's work is the CPU seconds its processes used, read as the lane is reaped and journaled as `cpu_seconds`, with seconds times workers only where no CPU was measured: seconds times workers grows with every worker a lane cannot use and would hand herald's built-site tests more workers on each run; the tracked budgets gain a `[work]` table beside `[lanes]`, both re-measured; when more xdist lanes are pending than the free cores hold at the minimum, a lane takes at least the workers that end its work in half the run's ideal length; the docs-site lanes compete by the seconds their whole chain still needs, their slot holds the cores its widest lane needs, and its turn is never given away, because the first measured run left herald's suite waiting 78 s for a second core on the chain that ended the run; an xdist lane starts on the minimum when nothing is in flight to free a core; and the selection splits each workflow step's command once per run, not once per lane (some 220,000 splits a run before, 33 s to 7 s on the herald test that runs it four times)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8074, the archived Story 117.15's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (the wall is the longest lane and never a queue; realized, no text change); no AD moves

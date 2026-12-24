---
sources:
  - scripts/fleet_picture.py
  - scripts/fleet-poll-hourly.sh
  - scripts/fleet_poll_sync.sh
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py
  - .agents/memory/reference/fleet-landing-pass-liveness.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py
  - .agents/skills/bmad-sprint-ledger-query/SKILL.md
verified: 2026-12-24
---

# How to Monitor the Fleet

The PyForge ecosystem consists of 8 autonomous stations (e.g. `pyforge-steward`, `pyforge-marshal`, `pyforge-mason`). Operating the platform requires constant visibility into the state of each station, its tickets in the planning store, and any pending or blocked tasks.

This guide explains how to use the fleet monitoring tools to gain situational awareness.

Three neighbouring reads have their own pages: package health in [How to diagnose with doctor](diagnose-with-doctor.md), dependency compliance in [How to scan for compliance with warden](scan-for-compliance-with-warden.md), and steward's cost and track registers in [How to read steward's registers](read-steward-registers.md).

## Generate a Fleet Picture

The most comprehensive way to monitor the fleet is by generating the Fleet Picture. It reads each station's initiative in the **tracked** ticket tree of the BMAD v7 program store (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`, through `pyforge.core.ticket_tree` — never the gitignored Tier-3 feed, and never an ad-hoc regex over commit subjects) and aggregates every station into one report: done / built / completeness / projection / blocked counts per station and per epic, a live state column, plus an `ATTENTION` block naming anything that needs a human (for example an escalation, a dead or stale run, idle-with-backlog, an open PR, a Pages deploy more than a day behind its inputs, herald's decks and docs pages drifting from the tree, judged by doctor's `deck-currency` source, or gaps in the ticket trace, one line from doctor's `ticket-trace` source that stays advisory). Running stations are detected live from `marshal status --format json`.

```bash
pixi run -e pyforge-guild fleet-picture
```

`fleet-picture` is read-only and never gates — it always exits 0. Paste its stdout verbatim when reporting; do not reformat it. Throttle it to roughly hourly; it is a report, not a poll.

## Runtime state of the running loops

For what is actually running right now — one row per loop home with its runtime state (idle / running / paused-on-escalation / stopped / UNSUPERVISED), the current story, elapsed time and budget — use Marshal:

```bash
pixi run -e pyforge-guild marshal status                      # whole fleet
pixi run -e pyforge-guild marshal status --project <slug>     # one station
pixi run -e pyforge-guild marshal watch --fleet               # ground-truth + delta + next-check delay
```

`marshal status` derives everything from run journals and state, never from a hand-maintained file. `UNSUPERVISED` means no Marshal supervisor sidecar, not that the engine is dead — before re-spinning, confirm liveness with `bmad-loop status <run_id> --json` and `bmad-loop list --json` in the loop home (`.agents/memory/reference/fleet-landing-pass-liveness.md`).

## Done / Running / Next in one call

`fleet-picture` gives totals, `marshal watch --fleet` gives what is live, and the ticket tree gives every story's status — answering "what's done, what's running, and what's queued next" used to mean joining all three by hand. The `sprint-ledger-query` CLI (`.agents/skills/bmad-sprint-ledger-query/SKILL.md`, engine at `sprint_ledger_query.py`) does it in one call: every story carries a `next` field — `done`, `running` (a live dispatch or loop run confirmed on that story's station), `ready` (backlog with every declared dep `done` — `get_runnable_backlog()`'s own predicate, the same one Marshal's dispatch selection uses), `waits on 1.2[, …]` (bare canonical dep keys, never an `S-` prefix, naming the unmet deps), `blocked`, or `?` (the running fact was unavailable).

```bash
pixi run -e pyforge-guild sprint-ledger-query -- --unimplemented --format table   # the next column
pixi run -e pyforge-guild sprint-ledger-query -- --ready --format table          # queued next
pixi run -e pyforge-guild sprint-ledger-query -- --running --format table       # live right now
```

The `running` fact comes from ONE `marshal watch --fleet --format json` call per query (never a `pyforge.marshal` import, never a read of marshal's journal) and is **this checkout's own** — marshal's Tier-3 run state is per clone, so a `next: running` in one worktree can read `?` or a plain ledger status in another. An unreachable `marshal` fails open: every `next` that would read `running` instead reads `?`, with one warning; nothing else changes, including the exit code — this is reporting, never a gate.

## Automated Hourly Polling

For continuous background monitoring on an operator's workstation, `scripts/fleet-poll-hourly.sh` runs a poll at :30 past each hour:

```bash
./scripts/fleet-poll-hourly.sh
```

Each tick fetches `origin` in the primary checkout and in every loop home under `~/.bmad-loops/pyforge-*/`. A checkout on a `loop/*` branch is fast-forwarded to `origin/main` (never rebased; a diverged branch is reported, not merged) and that branch is pushed; any other branch, `main` included, is only fetched, and `main` is never pushed. The tick then writes an `AGENT_LOOP_TICK_fleet-poll` line to `.cursor/fleet-poll.log` whose prompt asks the attached Cursor agent to run the full `fleet-picture`, `pyforge marshal status --format json`, and summarise the delta since the last poll. It is a workstation loop that wakes an agent — not a cron job for a deployment server, and it does not itself detect stalled runs; the `loop-stall-check` and `baseline-drift-check` watchdogs (`pixi run -e pyforge-guild detectors -- --scope runtime`) do that.

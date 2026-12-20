---
sources:
  - scripts/scribe_install_nightly_trigger.py
  - scripts/scribe_nightly_trigger.py
  - scripts/scribe_graph_freshness_check.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/transcripts.py
  - src/shared/packages/pyforge-scribe/ops/systemd
verified: 2026-11-18
---

# How to schedule the Scribe nightly compile

Use the `scribe-install-nightly-trigger` pixi task to schedule `scribe graph compile --nightly`,
the nightly rebuild of the compiled knowledge graph, on your own machine. This page also covers
what bounds an unattended run and the failure modes that exist in the code today (scribe Story 3.3
for the compile, Story 8.1 for its trigger).

## When to use this

- You want the compiled graph behind `scribe recall` rebuilt every night without remembering to.
- You moved the checkout, or changed `PYFORGE_GRAPHSTORE_OWNER`, and must re-install the trigger.
- A nightly run printed a warning and you need to know whether it is a failure.
- `scribe-graph-freshness-check` reports a missing or stale graph store.

:::note
**Prerequisites.** `scribe` is not on `PATH` in a bare shell: run it through the pixi env
(`pixi run -e pyforge-scribe scribe ...`) from the **repo root**. The CLI resolves
`.agents/memory/` and `.claude/data/` relative to the current working directory.
:::

Everything `scribe graph compile` reads and writes is **operator-local**: the checked-in
`.agents/memory/` tree of *your* checkout, *your* per-user session transcripts
(`~/.claude/projects/<encoded-repo-path>/*.jsonl`), and the gitignored derived graph store
(`.claude/data/pyforge-scribe/graph.json`). That is why the trigger is checked in and installed by
one repeatable command, and **never a GitHub Actions workflow** (see the scope note below). The
installer is pluggable across four backends (`crontab` by default, `systemd`, `apscheduler`,
`supercronic`). Scribe's compile does **not** couple into `herald scheduler run` regardless of
backend: two stations, two schedules, two databases.

## Run the nightly compile

`scribe graph compile --nightly` rebuilds the compiled knowledge graph
from scratch on every run — every named surface in (`.agents/memory/`,
`.memlog.md` files, git history, retros, CHANGELOGs, raw session
transcripts, and the later additions the `compile.py` module docstring lists:
Herald deck fact ledgers, the planning store read as the BMAD v7 ticket tree
(open initiative tickets and their capability sections, in-flight plans,
epic retrospectives and planning pointers) and named docs extras), one atomic
store write out. It never prompts (FR-11),
performs zero network calls (AD-6), and `--nightly` itself changes no
behavior — it exists for scheduling clarity in the trigger and its logs.

```
$ cd /path/to/local-recipes
$ pixi run -e pyforge-scribe scribe graph compile --nightly
compiled 812 node(s), 1 invalidated, 3 stale -> /path/to/local-recipes/.claude/data/pyforge-scribe/graph.json
```

A degraded surface (no `git` on PATH, a malformed memory entry, a missing
transcript root) prints a `warning:` line to stderr and is skipped — the
compile still exits 0. Only a missing `.agents/memory/` tree (running
from the wrong directory) exits 2.

## What keeps an unattended run bounded (Story 3.3)

The transcript surface is per-user and unbounded in principle (the live
measurement that motivated this: 27 files / 631MB, growing). Three bounds
apply on every compile, as a precondition of scheduling it:

- **File-count cap and byte budget** — at most 256 files, at most 1 GiB
  total, allocated newest-first (recent sessions are where not-yet-curated
  decisions live). Both defaults comfortably cover the live surface; when
  the surface outgrows them, one `warning: transcript scan capped: ...`
  line names how many files were skipped.
- **Per-file timeout** — 30s per file (matching the `git log` surface's
  own timeout); a pathological file keeps its partial results with a
  warning instead of hanging the night's run.
- **mtime-incremental scan cache** —
  `.claude/data/pyforge-scribe/transcript-scan-cache.json` (beside the
  graph store, gitignored, disposable). Unchanged transcript files are
  not re-read on the next run, so the nightly re-run is cheap; a changed
  or new file is re-scanned automatically. Deleting the cache file is
  always safe — the next compile rebuilds it.

## Overlap protection

Two layers, both skip-not-queue (two concurrent compiles of the same
derived store are pure waste):

1. **In the CLI**: `scribe graph compile` takes a non-blocking lock keyed
   to the graph store's path (a lock file under the OS temp dir — never
   inside the repo tree). If another compile already holds it, the second
   run prints `skipped: another `` `scribe graph compile` `` already holds
   the lock ...` to stderr and **exits 0** — an overlapping firing is
   never a corrupted double-write and never a red scheduled run.
2. **In the systemd unit**: a `Type=oneshot` service systemd already
   considers active refuses a second `start` outright (systemd's own
   "already running" skip — logged, not an error) if a previous night's
   run is somehow still going by the time the timer fires again.

## Install the nightly trigger

Story 8.1 replaced the former hand-typed `crontab -e` line with a
**checked-in, reviewable trigger definition**, installed by one documented,
repeatable pixi task rather than an operator hand-editing their own
crontab. The installer is **pluggable across four backends**, chosen via
`--backend NAME` or `PYFORGE_SCRIBE_TRIGGER_BACKEND` (default: `crontab`):

| Backend | What it needs | Persists across logout/reboot on its own? |
|---|---|---|
| `crontab` (**default**) | the system `crontab` CLI (from your distro's cron package — virtually always already installed) | **Yes** — standard cron ignores login/linger state entirely |
| `systemd` | `systemctl`/`loginctl` (Linux systemd-user) | Yes, but only after `loginctl enable-linger $USER` |
| `apscheduler` | nothing beyond the pixi env | **No** — in-process library, not a service manager; you must launch and keep the runner alive yourself |
| `supercronic` | the `supercronic` binary — **manual, out-of-pixi install** (no conda-forge or PyPI package; github.com/aptible/supercronic releases) | **No** — same as apscheduler, nothing supervises the process |

Only `crontab` and `systemd` are genuinely install-and-forget, because both
delegate to a host-managed service that starts and restarts the job on its
own. `crontab` is the default specifically because it gets that same
"survives full logout" guarantee `systemd` needs an extra `loginctl` step
for, with no `systemctl`/`loginctl` call at all.

```
$ cd /path/to/local-recipes
$ pixi run -e pyforge-scribe scribe-install-nightly-trigger
scribe-install-nightly-trigger: installed crontab entry (30 2 * * *)
  view: crontab -l
  log:  ~/.cache/scribe-nightly-compile.log
  standard cron fires regardless of login/linger state -- no loginctl step needed for this backend
```

The crontab entry it writes runs the same
`pyforge-scribe-nightly-compile` pixi task every backend schedules
(`scripts/scribe_nightly_trigger.py`, which sets `SCRIBE_GRAPHIFY_EXTRA=1`
when unset so the full rebuild keeps `code:` nodes, then invokes
`scribe graph compile --nightly` and propagates its exit code unchanged),
at 02:30 daily,
appending both streams to `~/.cache/scribe-nightly-compile.log` — `tail`
that file to see what recent runs did. Re-running the installer is
idempotent: it finds and replaces its own prior entry (matched by a fixed
crontab comment) rather than accumulating duplicates.

To validate a fresh install without waiting for the next 02:30 firing, run
the same task by hand:

```
$ pixi run -e pyforge-scribe pyforge-scribe-nightly-compile
```

then check `tail ~/.cache/scribe-nightly-compile.log` or run `pixi run -e
pyforge-guild scribe-graph-freshness-check` to confirm the graph store's
mtime just advanced.

To disable/uninstall the `crontab` backend's entry, edit it out by hand:
`crontab -e` and delete the line commented `pyforge-scribe-nightly-compile`.

This installation act is still **opt-in** — nothing forces an operator to
run it, and a checkout without it simply has a staler compiled graph
(every `scribe recall` answer still cites whatever the last compile saw)
— but it is no longer a hand-typed, undocumented line living only in one
operator's own crontab: the trigger's definition is checked into git,
reviewable in a PR, and installed by running one named command. PRD SM-4
("completes unattended across at least 4 consecutive scheduled runs") is
validated against the log above, or against `graph.json`'s own mtime
series (`pixi run -e pyforge-guild scribe-graph-freshness-check`), on the
operator machine that installs it.

If the configured `GraphStore` driver is PostgreSQL
(`PYFORGE_GRAPHSTORE_OWNER=steward`), the trigger first
ensures the local cluster is up (`pixi run -e pyforge-scribe-pg
scribe-pg-up`, the same idempotent command an operator runs by hand — see
`scripts/scribe_pg.py`) before compiling; if that fails for any reason
(the cluster's binaries are not installed on this machine, `pixi` cannot
be found, ...) it refuses cleanly — a message to stderr and exit 0 —
rather than ever reporting a red scheduled run for a driver this machine
cannot confirm live. The default `FlatFileGraphStore` path needs none of
this and is unaffected.

None of the four backends' scheduled runs inherit an operator's own
interactive shell environment, so `PYFORGE_GRAPHSTORE_OWNER` must be baked
into whatever the installer writes (the crontab command line, the rendered
`.service` unit, the apscheduler runner script, or the supercronic job
file) at install time — **re-run the installer any time you set or change
`PYFORGE_GRAPHSTORE_OWNER`**, or the nightly run keeps silently compiling
against the default `FlatFileGraphStore` regardless of what you configured
for interactive use.

## The `systemd` backend

`PYFORGE_SCRIBE_TRIGGER_BACKEND=systemd pixi run -e pyforge-scribe
scribe-install-nightly-trigger` renders
`pyforge-scribe-nightly-compile.service.tmpl` and its `.timer` from
`src/shared/packages/pyforge-scribe/ops/systemd/` (this checkout's absolute path and the
resolved `pixi` binary substituted) into `~/.config/systemd/user/`, then
runs `systemctl --user daemon-reload` and `enable --now` — idempotent,
safe to re-run any time (after moving the checkout, for example).

```
$ PYFORGE_SCRIBE_TRIGGER_BACKEND=systemd pixi run -e pyforge-scribe scribe-install-nightly-trigger
scribe-install-nightly-trigger: installed and enabled pyforge-scribe-nightly-compile.timer
  status:     systemctl --user status pyforge-scribe-nightly-compile.timer
  next run:   systemctl --user list-timers pyforge-scribe-nightly-compile.timer
  unit files: /home/you/.config/systemd/user
```

Validate with `systemctl --user start pyforge-scribe-nightly-compile.service`;
uninstall with `systemctl --user disable --now pyforge-scribe-nightly-compile.timer`.

**Linger requirement.** A systemd-user timer only fires on its own while
the invoking user has an active login session; `Persistent=true` catches
up a firing missed while the machine was briefly off, but it does **not**
fire while the user is fully logged out for an extended period. If this
machine is not kept continuously logged in, run `loginctl enable-linger
$USER` once so the timer keeps firing regardless — the installer checks
this (best-effort) and prints an advisory to stderr when linger is off.
The `crontab` backend needs none of this.

## The `apscheduler` and `supercronic` backends

Both write a job definition (an apscheduler runner script under
`~/.config/pyforge-scribe/nightly_scheduler.py`, or a crontab-format job
file at `~/.config/pyforge-scribe/supercronic.crontab`) but **do not
supervise the process themselves** — the installer prints this caveat to
stderr on every run. Pick one of these only if you already have your own
process supervisor (tmux, nohup, a systemd-user service pointed at the
runner file, ...) you'd rather point at scribe's job than adopt `crontab`
or `systemd` directly. `supercronic` additionally needs its own binary
installed by hand first (github.com/aptible/supercronic releases) — it has
no conda-forge or PyPI package, so `pixi install` cannot provide it.

## Scope note: why not a GitHub Actions workflow

Everything the nightly compile reads lives on the **operator's own
machine**: the checked-in `.agents/memory/` tree of *that* checkout,
*that* operator's per-user session transcripts
(`~/.claude/projects/<encoded-repo-path>/*.jsonl`), and the gitignored
derived graph store (`.claude/data/pyforge-scribe/graph.json`). A
GitHub-hosted Actions runner has **none** of these three surfaces — it
checks out a fresh, transcript-free clone and throws it away when the job
ends — so a scheduled `.github/workflows/` job would faithfully "compile"
an empty machine every night and prove nothing about whether the real
knowledge graph is current (the same reasoning Herald records for its
gitignored `.herald/herald.db`). This
is a **HARD boundary for Epic 8** — a future pass finding the trigger
unreliable should diagnose systemd-timer/PATH issues on the operator
machine, not re-litigate GitHub Actions as an alternative host for it.

## Troubleshooting

### `skipped: another scribe graph compile already holds the lock ...`

Not an error (exit 0). Another compile against the same graph store was
still running — usually last night's run overrunning into a manual one.
If it persists, look for a wedged `scribe` process; killing it releases
the lock automatically (advisory locks die with their process — there is
no stale-lock file to clean up).

### `warning: transcript scan capped: skipped N of M file(s) ...`

The transcript surface outgrew the file-count or byte budget; the newest
files were scanned, the oldest skipped. Old sessions' decisions that were
never curated are the content at risk — run `scribe capture --transcripts`
interactively to review what the older files hold, or prune ancient
`*.jsonl` files you no longer care about from
`~/.claude/projects/<encoded-repo-path>/`.

### `warning: transcript scan timed out after 30s in <file> ...`

One pathological file exceeded the per-file processing budget; its
partial results were kept and it was left uncached (the next run retries
it). Recurring timeouts on the same file usually mean an enormous
single-session transcript — prune it or accept the partial scan.

### `warning: transcript surface unavailable (... does not exist) ...`

Expected on any machine that has never run a Claude Code session against
this repo — the transcript surface simply contributes zero nodes. The
other surfaces still compile.

### `.agents/memory does not exist -- run `scribe graph compile` from the repo root`

Exit 2. The installed trigger (the crontab line's `cd`, or the rendered
unit's `WorkingDirectory=`) points at the wrong directory, or the checkout
was moved. Re-run `pixi run -e pyforge-scribe
scribe-install-nightly-trigger` from the checkout's new location to
re-render it.

### `scribe-graph-freshness-check` reports a missing or stale graph store

Advisory only (never a PR gate) — run `pixi run -e pyforge-guild
scribe-graph-freshness-check` for the age report. A missing store means
the trigger has never fired on this machine (run
`scribe-install-nightly-trigger`, then confirm with `crontab -l`, or with
`systemctl --user status pyforge-scribe-nightly-compile.timer` on the
`systemd` backend); a stale one (older than 24h) usually means the trigger
stopped firing — read `~/.cache/scribe-nightly-compile.log`, or `journalctl
--user -u pyforge-scribe-nightly-compile.service` on the `systemd` backend,
for the last run's output.

### Stale or corrupt derived state

Both files under `.claude/data/pyforge-scribe/` (`graph.json`,
`transcript-scan-cache.json`) are derived and disposable (AD-1). Delete
either or both and re-run the compile — nothing durable lives there;
durable content is the checked-in `.agents/memory/` tree and your
transcripts, which the compile only reads.

## Escalation path

1. Check this page for the specific warning/error text you're seeing —
   most of what looks like a failure above is a documented, bounded
   degradation.
2. Read the module docstring of
   `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` (the
   scheduling/bounding rationale lives there) before concluding the
   scheduler machinery is missing — the absence of a GitHub Actions
   workflow is the documented, intentional scope.
3. Otherwise, file an issue against `rxm7706/local-recipes` with the
   exact command and log lines from `~/.cache/scribe-nightly-compile.log`.
   There is no separate Scribe issue tracker — this repo's GitHub issues
   are it.

---
sources:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md
  - scripts/deck_currency.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/db.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/progress.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/webhook.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/webhook_host.py
  - src/shared/packages/pyforge-herald/web/package.json
  - src/shared/packages/pyforge-steward/src/pyforge/steward/deploy.py
  - docs/governance/guild-roster.json
verified: 2026-11-28
---

# Herald's Four Moments

This page explains what Herald's Progress, Success and Operations records are, where they are stored, and why nothing reaches the store or the web dashboard unless an operator runs something. Herald keeps these records locally: one SQLite file, explicit writes, no public endpoint.

## What Herald is

Herald is the CLI (`herald`) for this repository's decks and for the "Four Moments", the operator-facing story of a PyForge Guild station's work over time:

| Moment | Name | What it is |
|---|---|---|
| 1 | **Pitch** | The deck itself. The web dashboard's Pitch tab links out to this repository; there is no in-app panel for it. |
| 2 | **Progress** | Dated snapshots of what a station shipped, and at what cost (compute hours, token spend, wall-clock hours). |
| 3 | **Success** | A published claim: a thesis about an outcome, backed by evidence links (test results, metrics, adoption signals). |
| 4 | **Operations** | Operational notices: deprecations, fixes, end-of-life announcements, with a lifecycle (draft → published → closed) and an archive. |

Decks are authored in the repository under `presentations/`. People view, comment on and edit a deck as a published Claude Artifact; an edit made there reaches the repository by a hand merge at the start of a refresh run. `herald deck sync-all` then re-derives each deck's facts and derived files from its tracked sources, and `pixi run -e pyforge-guild deck-currency` is the advisory check that a deck or a herald docs page still matches the tree. Publishing to claude.ai is the operator's act. The deck workflow is covered in [presentation deck](../how-to/presentation-deck.md). The rest of this page is about Moments 2 to 4.

## How a record gets created

Every record in Moments 2-4 is created one of two ways:

- **An operator runs an explicit `herald` command.** This is the everyday path: see [How to record progress, claims and notices with Herald](../how-to/record-progress-claims-and-notices-with-herald.md).
- **The HMAC-verified webhook handlers**, served by `daphne` on your own machine, loopback only: the platform host forwards the two webhook routes to steward's mcp-host sidecar, where herald's webhook writes to your primary checkout's `.herald/herald.db`. See [Run Herald's live backend locally](../how-to/run-herald-live-backend-locally.md) and the [webhook endpoint reference](../reference/herald-webhook-endpoint.md).

The webhook path is additive, not a replacement: an operator can still create every record by hand.

`herald scheduler run` keeps evidence validation and the progress snapshot current, and an operator can point an optional local `cron` entry at it.

## Where the data lives

There is no REST API. There is a local database: `.herald/herald.db` under the directory you run `herald` from, so the repo root when you run it through `pixi run` from there (`success` and `scheduler run` also accept `--repo-root`; `progress` and `notice` always use the current directory). It is a single SQLite file: no server, no network. Operations notices also write a markdown file per notice under `notices/` in that directory: the durable, git-diffable copy of each notice, which is not gitignored.

The database runs in WAL mode, so a backup or restore of `.herald/herald.db` must include any `.herald/herald.db-wal`/`.herald/herald.db-shm` sidecar files present alongside it, taken while no `herald` process is running.

## Two surfaces, and why the dashboard can be stale

- **The CLI** (`herald`) is the everyday way an operator's own checkout gets a new record written into it.
- **The web dashboard** (`src/shared/packages/pyforge-herald/web/`, run with `npm run dev` from that directory) is a read-only, static view over pre-generated JSON snapshots of what the CLI has written. See the [web dashboard reference](../reference/herald-web-dashboard.md).

The CLI write and the web snapshot are two separate steps by design. The dashboard reads separately exported static JSON copies, not the database itself, so after a write it keeps showing the previous state until the matching exporter runs. Nothing breaks and nothing warns.

## Why a merge does not record itself in your checkout

The webhook runs only when you run it: nothing delivers merges to your checkout on its own. To record a real landing, start the local host and sidecar and run `herald-ship-local`, or run `herald progress <station> --update` (or `herald success create`) by hand.

Two properties of the webhook are worth knowing regardless:

- An `on-ship` delivery *replaces* the whole day's record for that station, so a same-day CLI entry and a same-day webhook delivery overwrite each other rather than merge.
- Holding the webhook secret grants progress-write access that the CLI grants only to a verified operator.

There is no publicly reachable URL, by the operator's ruling. Steward's `deploy perimeter` renders a daphne unit for any ASGI callable it is given (`--asgi-application`), which is how the local host is started.

## Why the scheduler is a local cron entry, not a workflow

`.herald/` is gitignored, per-operator state. A GitHub-hosted runner has no access to it and would run `herald scheduler run` against an empty database every time. The documented trigger is therefore an operator-installed local `crontab` entry, and a missed run (the machine was off, the entry was never installed) is a real, if narrow, failure mode.

## Which stations Progress knows

The Guild roster in `docs/governance/guild-roster.json`: `herald`, `marshal`, `atlas`, `warden`, `mason`, `doctor`, `scribe`, `steward`. The CLI refuses any other name, on a read (`herald progress <station>`) and on a write (`herald progress <station> --update`), and names the roster in its error. The webhook's `on-ship` route does not check the roster: it records whatever station name the payload carries.

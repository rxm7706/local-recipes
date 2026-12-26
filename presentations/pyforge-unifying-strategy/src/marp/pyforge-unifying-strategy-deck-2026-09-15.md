---
marp: true
paginate: true
size: 16:9
title: Foundry Platform — every station, one host
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.03em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.02em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.part { background:#201e1d; color:#f3f2f2; }
  section.part h1, section.part h2, section.part strong { color:#f3f2f2; }
  hr { border:none; border-top:3px solid #201e1d; margin:.35em 0; }
  table { font-size:.68em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
  ul { font-size:.9em; }
---

<!-- _class: lead -->

PYFORGE · STEWARD'S CHAIN · `spec-pyforge-unifying-strategy`

# Foundry Platform

**Every station. One host. One estate.** How PyForge's stations, each an excellent command-line tool, share one governed web host at `src/platform/`: one interface, one session, one grammar, one event backbone, one query plane — with schema change auditable, identity revocable and failure contained.

<!-- Foundry Platform mounts every station on one host and carries the governance an offline, regulated estate needs. -->

---

## The story, in six acts

- **ACT I — Many terminals, one platform.** Excellent stations alone, and the governance mandate an offline estate brings.
- **ACT II — The cast.** Every station, every form: command line, portal, service face, skill, persona.
- **ACT III — How the mounting works.** Topology, lanes, identity, service faces, start tools, grammar.
- **ACT IV — The product.** Governed schema change, contained failure, revocable access, one query plane.
- **ACT V — Who it serves, where it runs.** What an auditor can check; one image, run three ways.
- **ACT VI — The road ahead.** Now, next and later — and where you start.

---

<!-- _class: part -->

## ACT I

# Many terminals, one platform

Every station is a genuinely good command-line tool. Alone, that still leaves an operator relating them by hand.

---

## A station alone, and on the platform

**Alone:** each station has its own verbs, its own output shape and its own way of being asked. Nothing shares a sign-in, and no station can tell another that something happened — the human is the message bus.

**On the platform:** one host gives every station a portal and a service face, one session across the front door, the portals and the boards, and an event backbone between stations. Each station's own command keeps working.

---

## The mandate riding on it

| Promise | What it means |
| --- | --- |
| **Auditable** | schema change through one authority, enforced by database privilege |
| **Controlled** | roles from the identity provider, revoked on the next request; secrets by reference |
| **Contained** | a failing dependency degrades its caller; a poisoned event quarantines |
| **Honest** | a check that cannot run says so; every capability names its live and test-only clauses |
| **Recoverable** | state in the database, the durable queue and declared volumes; any pod is disposable |

The egress-blocked build and deploy is a failing check, not a warning.

---

<!-- _class: part -->

## ACT II

# The cast

Each station an accountable post with one craft — and the hand that builds is never the gate that judges.

---

## The stations on the platform

| Station | Craft | Its command |
| --- | --- | --- |
| **Herald** | decks, posters and notices; the fact ledgers behind them | `herald deck sync-all` |
| **Marshal** | gated story loops; published run state | `marshal factory dispatch` |
| **Atlas** | dependency maps, pipelines, the query-plane engine | `pyforge atlas run` |
| **Warden** | four axes into the one merge verdict | `warden scan` |
| **Mason** | recipes, environments, releases | `mason recipe build` |
| **Doctor** | diagnostics — advisory findings; another station remedies | `doctor diagnose` |
| **Scribe** | team memory, answered with citations | `scribe recall` |
| **Steward** | platform, deployment, operations — **owns this chain** | `steward provision` |

---

## Every station, every form

A promoted station exists in five forms — **command line · portal · service face · domain skill · persona** — and a missing cell fails the build. Every station has every cell today; Mason's skill cell needs its station skill and conda-forge-expert. One-off and repeating work owe fewer forms and never mint a station.

---

<!-- _class: part -->

## ACT III

# How the mounting works

One host, one URL scheme, one identity path, one service-face design, one grammar — and a closed table for what a start tool may run.

---

## The hub-and-spoke shape

- **Foundry Platform at the center:** one web process — the shared interface, sign-in, front door, a portal and a service face per station, command dispatch, the event backbone.
- **The stations around it**, from this workspace's own packages under `src/shared/packages/`; the host reaches station code through `pyforge.core.station_port` and never imports `pyforge.*` but for one dated carve-out, allow-listed file by file: `src/platform/ingest/github_projects/` imports `pyforge.steward.keys` and `pyforge.steward.sync`.
- **Below it:** PostgreSQL, Redis and Kubernetes, with object storage consumed only. Heavy work goes to Celery workers — never a farm of services.

---

## Three lanes for people, two doors for agents

- **Lane 1 — the front door:** Wagtail pages, published without a deployment; the admin sits behind the identity provider.
- **Lane 2 — a portal per station** under `/stations/<name>/`, server-rendered with HTMX, on the same session.
- **Lane 3 — boards** over the query plane: two roles open the same board and see different rows.
- **Agents:** a service face per station, and the shared `pyforge <station> <noun> <verb>` grammar.

---

## One interface, a portal per station · CAP-1 + CAP-3

- **`django-pyforge`** supplies the switcher, the sign-in-aware layout and the theme; a test fails if a portal ships its own copy.
- The switcher derives its entries from each portal's **registration** — owner, backup, work class, promotion date.
- Every portal is a reusable Django app in its station's own distribution; adding or removing one changes no other host code.

---

## One client, carrying identity · CAP-6

**Portal → trusted client → station → background job.** The client verifies the sign-in token against the identity provider, then issues a signed statement naming the user, the roles and one station, expiring within five minutes. The station verifies it on its own; a background job carries the identity with it.

Roles are prefixed — `pyforge:station:*`, `pyforge:tenant:*`, `pyforge:admin` — so a group merely named after a station grants nothing.

---

## A service face per station · CAP-4

- **Every client's dialect:** accept every handshake revision from March 2025 through July 2026; echo the client's; decide by the declared revision only.
- **Disconnect survival:** `start` returns a handle at once; `get` collects the result later from any replica, over a durable store.
- **Bounded:** per-subject rate limits on every face and on `start`; a queue ceiling per station.

---

## A start tool does the work it names · CAP-20

| Start tool | The one command it runs |
| --- | --- |
| `start_scan` | `doctor diagnose --target` |
| `start_notice` | `herald notice get` |
| `start_build` | `mason recipe build` |
| `start_recall` | `scribe recall` |
| `start_duty` | `steward ci status` · `estate plan` · `estate status` |
| `start_audit` | `warden scan --format json` |
| `start_loop` | `marshal factory dispatch` — admin only, behind a flag that ships off |

A caller passes a validated target, never a verb or a flag; a test pins the table.

---

## One grammar — and the agents learn it · CAP-5 + 15 + 16

- **The grammar:** `pyforge <station> <noun> <verb>` dispatches to each station's own command; a parity matrix fails the build on divergence.
- **The skills:** each station teaches an agent its craft, from its own package, contract and help.
- **The personas:** act only through the grammar and the service face — no ad-hoc file reads, no raw HTTP.

---

<!-- _class: part -->

## ACT IV

# The product

Enforced by database privilege and by tests that fail when the invariant is absent — never by convention.

---

## Schema change, governed by construction · CAP-9

**Author** in Django → **extract** reviewable SQL as a Liquibase changeset → a **build gate** fails a stale export → one **deploy job** applies it on a separate account → Django **reconciles** → the app account **runs on rows only**.

The application account cannot `CREATE`, `ALTER` or `DROP`; station DDL lives in the changelog, and at runtime a station only asserts its tables exist.

---

## Failure is contained; stations talk · CAP-8 + 10 + 11

- A breaker on the trusted client: a failing station degrades its caller, never cascades.
- The broker is durable and bounded and never evicts; the cache may. Builds run on their own long pool.
- A restart reconciles against the database, never duplicates.
- **Events:** CloudEvents on the durable queue — consumer groups, counted retries with backoff, a dead-letter queue, a depth ceiling.

---

## Access, secrets, flags, broker links · CAP-12 + 13 + 21

- **Identity:** roles read from the identity provider on each request in production; a revoked role is gone on the next request.
- **Secrets:** references only in pod specifications; in-repo secrets encrypted at rest.
- **Flags:** OpenFeature from a local file — one change across web, service and command line, offline.
- **Broker links:** over `rediss://` the certificate is verified; a deployed component asking for less is refused at start-up.

---

## One query plane — stations are clients · CAP-19

One DuckDB engine: the production database **attached read-only**, a Parquet **cache** written by a named Kedro pipeline, and **vector** search. Boards, stations, agents and Scribe are clients. One writer; every other connection read-only. Tests fail if a second writable analytical store appears, or an agent is handed the production database.

---

<!-- _class: part -->

## ACT V

# Who it serves, where it runs

An auditor's index of promises and checks — and one image that runs on a laptop, a local stack or enterprise OpenShift.

---

## What an auditor can check

| Promise | The check |
| --- | --- |
| Auditable | as the app account, attempt `CREATE TABLE`: refused |
| Controlled | revoke a test role at the identity provider; the next request is refused |
| Contained | take a station down; its portal shows a degraded badge |
| Honest | break a scanner's input; the verdict is indeterminate, never clean |
| Recoverable | kill a pod; nothing is lost |
| Approved | compare the running image digest with its recorded Warden verdict |

---

## One image, three ways to run it

- **All-in-one** — one container for a laptop, a demo or throwaway CI.
- **Local stack** — the compose stack in `src/platform/compose/`: database, cache, identity provider and host as separate containers.
- **Enterprise** — one Helm chart with an OpenShift overlay; one tenant namespace on the enterprise's managed database, cache and object store.

**Consumed, never operated:** an enterprise-run database names its own backup owner.

---

<!-- _class: part -->

## ACT VI

# The road ahead

What holds now, the named clauses still to exercise, and where the estate goes after them.

---

## Now, next, later

- **Now:** every station mounted in every form · a role-isolated board, fully exercised · run state published as a service and proven on a deployed, egress-blocked cluster · start tools running their real station commands on a laptop checkout.
- **Next:** a full OIDC session across the portals on a deployed cluster · the cache-eviction proof · a cluster flag flip · agents following skills end to end · the worker image, and the first real `start_loop` dispatch — the operator's.
- **Later:** `python-foundry` regenerates each station from its foundry seed — the Dream, the initiative ticket and its memlog; this repository stays the control plane and is never archived; the operator flips `pyforge.cutover_root` by hand.

---

## Which door, when — and where to start

| You are | Your door |
| --- | --- |
| browsing the estate | the front door at `/` |
| working one station | its portal at `/stations/<name>/` |
| asking an analytical question | a board — only your role's rows |
| scripting or in CI | `pyforge <station> <noun> <verb>` |
| driving it as an agent | `POST /stations/<name>/mcp` + skill + persona |
| changing the schema | the governed changeset path |

**Sign in once · speak one grammar · point your agent at a face.**

---

<!-- _class: lead -->

## THE CREED

# Sign in once. Speak one grammar. Survive the disconnect. Run with the internet off. Never alter your own schema.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2349/2824</span>

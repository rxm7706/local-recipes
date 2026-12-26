---
marp: true
paginate: true
size: 16:9
title: Foundry Platform — Infographic
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:24px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.part { background:#201e1d; color:#f3f2f2; }
  section.part h1, section.part h2, section.part strong { color:#f3f2f2; }
  hr { border:none; border-top:3px solid #201e1d; margin:.3em 0; }
  table { font-size:.62em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:5px 9px; }
  ul { font-size:.86em; }
---

<!-- _class: lead -->

PYFORGE · STEWARD'S CHAIN · FOUNDRY PLATFORM · Spec <span data-fact="spec_status">in-progress</span> · as of <span data-fact="tree_commit_date">2026-12-26</span>

# Foundry Platform

`pyforge-unifying-strategy` — the host at `src/platform/` mounts every PyForge station: one sign-in, one grammar, one event backbone, one query plane — auditable, controlled, contained, honest and recoverable.

<span data-fact="guild_stations">8</span> stations on one host · <span data-fact="spec_capabilities">21</span> capabilities plus the host contract · Dream <span data-fact="dream_status">specified</span> · steward stories <span data-fact="steward_stories_done_total">666/1046</span> done · fleet stories <span data-fact="fleet_stories_done_total">2349/2824</span> done

---

<!-- _class: part -->

## ACT I

# Many terminals, one platform

The problem and the model

---

## 01 · The problem · 02 · Four users, one entry point

A station alone has its own verbs, its own output and its own sign-in; nothing tells one station what another did. Foundry Platform gives every station a portal and a service face on one host and one session.

| User | What they get |
| --- | --- |
| Platform engineer | `pyforge <station> <noun> <verb>` beside each station's own command |
| Compliance auditor | Warden's portal, and an index of promises with the check for each |
| Platform operator | one image deployed by Helm; an app database account that cannot change the schema |
| Autonomous agent | a service face per station; long work survives a disconnect |

---

## 03 · The hub-and-spoke shape · 04 · Words it leans on

- **One web process** carries the shared interface, sign-in, the front door, a portal and a service face per station, command dispatch and the event backbone; heavy work goes to Celery workers.
- **Stations arrive from this workspace's own packages** under `src/shared/packages/` (the platform environment installs `pyforge-steward` and `pyforge-warden` as pixi path dependencies); the host reaches station code through `pyforge.core.station_port` and never imports `pyforge.*` but for one dated carve-out, allow-listed file by file: `src/platform/ingest/github_projects/` imports `pyforge.steward.keys` and `pyforge.steward.sync`.
- **Infrastructure** is PostgreSQL, Redis and Kubernetes; in production the enterprise runs the database, the cache and an S3-compatible store — consumed, never operated.
- **Words:** station · Foundry Platform · Lane 1, 2 and 3 as front door, portal, board · service face · shared interface · query plane · hook and plugin · verified line · A and B.

---

<!-- _class: part -->

## ACT II

# The cast

Every station, every form

---

## 05 · The stations on the platform

| Station | Craft | Stories done | Epics done |
| --- | --- | --- | --- |
| Herald | decks, posters, notices; the fact ledgers behind them | <span data-fact="herald_stories_done_total">209/214</span> | <span data-fact="herald_epics_done_total">71/72</span> |
| Marshal | gated story loops; published run state | <span data-fact="marshal_stories_done_total">618/628</span> | <span data-fact="marshal_epics_done_total">129/136</span> |
| Atlas | dependency maps, pipelines, the query-plane engine | <span data-fact="atlas_stories_done_total">190/196</span> | <span data-fact="atlas_epics_done_total">52/57</span> |
| Warden | hygiene, security, licence, currency — one merge verdict | <span data-fact="warden_stories_done_total">102/102</span> | <span data-fact="warden_epics_done_total">36/36</span> |
| Mason | recipes, environments, releases | <span data-fact="mason_stories_done_total">149/154</span> | <span data-fact="mason_epics_done_total">47/51</span> |
| Doctor | diagnostics; findings are advisory, another station remedies | <span data-fact="doctor_stories_done_total">265/267</span> | <span data-fact="doctor_epics_done_total">85/87</span> |
| Scribe | team memory, answered with citations | <span data-fact="scribe_stories_done_total">114/181</span> | <span data-fact="scribe_epics_done_total">46/68</span> |
| Steward | platform, deployment, operations — owns this chain | <span data-fact="steward_stories_done_total">666/1046</span> | <span data-fact="steward_epics_done_total">163/207</span> |

---

## 06 · Every station, every form · 07 · Skills, personas, the leash

- Command line · portal · service face · domain skill · persona — **every cell present**, and a missing cell fails the build. Mason's skill cell needs its station skill and conda-forge-expert.
- A **domain skill** is the know-how an agent loads; a **persona** acts only through the grammar and the service face.
- **The autonomy gradient:** the production ceiling is the conditional rung — unattended loops inside machine-readable gates, escalating what an agent cannot safely decide.

---

<!-- _class: part -->

## ACT III

# How the mounting works

Running the line

---

## 08 · Three lanes, two doors · 09 · One identity path

- **Lane 1** the published front door · **Lane 2** a portal per station under `/stations/<name>/` · **Lane 3** role-isolated boards over the query plane.
- **Agents** use the service faces and the shared grammar, under the same identity rules.
- **Identity:** portal → trusted client → station → background job. The client verifies the sign-in token, then signs a statement naming the user, the roles and one station, expiring within five minutes; the station verifies it on its own.

---

## 10 · Service faces · 11 · Start tools · 12 · Events

- **Faces:** MCP at `POST /stations/<name>/mcp`; every handshake revision from March 2025 through July 2026; `start`/`get` over a durable store survives a disconnect.
- **Start tools:** each runs one station command from a closed table — `doctor diagnose`, `herald notice get`, `mason recipe build`, `scribe recall`, `steward ci status`, `warden scan`, and `marshal factory dispatch` for an admin only, behind a flag that ships off.
- **Events:** CloudEvents on the durable queue; consumer groups, counted retries, a dead-letter queue, a depth ceiling.

---

<!-- _class: part -->

## ACT IV

# The product

The contract and the governance it carries

---

## 13 · The contract at a glance

| | | |
| --- | --- | --- |
| CAP-1 shared interface | CAP-8 event backbone | CAP-15 domain skills |
| CAP-2 one front door | CAP-9 governed schema change | CAP-16 station personas |
| CAP-3 every portal, one session | CAP-10 failure contained | CAP-17 run state as a service |
| CAP-4 a service face per station | CAP-11 queue and cache apart | CAP-18 one plugin shape |
| CAP-5 one command grammar | CAP-12 revocable access | CAP-19 one query plane |
| CAP-6 one client, carrying identity | CAP-13 flags without a redeploy | CAP-20 a start tool does its work |
| CAP-7 analytics behind the door | CAP-14 team memory outlives a file | CAP-21 authenticated broker links |

Plus the host contract `pap:CAP-1` to `pap:CAP-6` and the accelerator shape `daf:CAP-1`.

---

## 14 · Governed schema · 15 · Contained failure · 16 · Access

- **Schema:** author in Django → reviewable SQL as a Liquibase changeset → a stale export fails the build → one deploy job applies it → the application account runs on rows only.
- **Containment:** a breaker on the trusted client; a durable broker apart from the cache; restarts reconcile; one analytical writer; errors inline on the field.
- **Access:** roles from the identity provider on each request; secrets by reference; OpenFeature flags from a local file; a `rediss://` broker's certificate verified, never skipped in a deployed component.

---

## 17 · One query plane · 18 · The stack

- **The plane:** one DuckDB engine — production attached read-only, a Parquet cache from a named Kedro pipeline, vector search; boards, stations, agents and Scribe are clients; tests fail on a second writable store or an agent with the production database.
- **The stack:** Wagtail · django-allauth · HTMX · the official `mcp` SDK · Celery · Redis Streams · Liquibase · OpenFeature · PyBreaker · Kedro · DuckDB · Vizro over the Boring Semantic Layer · go-sops and age · pixi on conda-forge · Helm with an OpenShift overlay. Pins live in `pixi.toml`.

---

<!-- _class: part -->

## ACT V

# Who it serves, where it runs

Auditors · operators · enterprises

---

## 19 · What an auditor can check · 20 · One image, three ways · 21 · Plug in, do not fork

- **Checks:** `CREATE TABLE` as the app account is refused · a revoked role is refused on the next request · a degraded badge, not a cascade · an indeterminate verdict, never a false clean · a killed pod loses nothing · the running digest matches its Warden verdict.
- **Runs:** one container · the compose stack in `src/platform/compose/` · OpenShift through one Helm chart — one tenant, consumed services.
- **Extends:** hooks and plugins through one registration shape; enterprise scanners as Warden plugins; any OIDC provider per profile; no ninth station, no farm of services, no second verdict.

---

<!-- _class: part -->

## ACT VI

# The road ahead

Now · next · later

---

## 22 · Now, next, later · 23 · Which door, when

- **Now:** every station mounted in every form · a role-isolated board · run state as a service, proven on a deployed cluster · start tools running real station commands.
- **Next:** a full OIDC session on a deployed cluster · the eviction proof · a cluster flag flip · agents end to end · the worker image and the first real `start_loop` dispatch.
- **Later:** `python-foundry` regenerates each station from its foundry seed — the Dream, the initiative ticket and its memlog; this repository stays the control plane, never archived.
- **Doors:** front door to browse · a portal to work · a board to ask · the grammar to script · a face, skill and persona to automate · the governed changeset to change schema.

---

<!-- _class: lead -->

# Sign in once. Speak one grammar. Survive the disconnect. Run with the internet off. Never alter your own schema.

PyForge · Foundry Platform · `src/platform/`

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2349/2824</span>

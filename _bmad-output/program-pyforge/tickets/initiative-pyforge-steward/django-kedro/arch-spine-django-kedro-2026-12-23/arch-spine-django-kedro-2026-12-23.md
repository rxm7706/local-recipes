---
title: "[NAME]: the spine under E01 to E32"
template: arch-spine
label: "Architecture Spine"
version: 1.0.0
category: delivery
status: draft
created: "2026-12-23"
updated: "2026-12-24"
sources:
  - docs/dreams/django-kedro.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/EXPERIENCE.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md
  - docs/reference/library-llms-full.md
  - "src/platform/ and src/shared/packages/django-pyforge/ (prior art, read only)"
  - "src/shared/packages/pyforge-atlas/ (the reference project, read only)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md
  - docs/dreams/pyforge-unifying-strategy.md
  - "the operator's storage specification, kedro-pg-jsonb version 2.1, 2026-12-10 (not in this tree)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t9-storage-backends.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t11-vizro-integration.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t13-data-product-features.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t12-estate-prior-art.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/reviews/review-prd-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/reviews/review-architecture-2026-12-24.md
---

# [NAME]: the spine under E01 to E32

`[NAME]` stands for a product name that nobody has chosen. In a path it is `<name>`. "The first release" means the
PRD's four releases Run, Watch, Repeat and Prove.

**What binds a builder of the first release:** [Design paradigm](#design-paradigm-and-boundaries), the first part of
[Invariants and decisions](#invariants-and-decisions), the [conventions](#consistency-conventions) and the [contract
index](#contract-index). Each decision names the epics it binds and the release from which it holds, and the
[capability map](#capability-map) lists the decisions of each epic. The rest is for whoever plans, tests or reviews.

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants): rulings, where this document differs from the
  PRD and the design, what the storage specification becomes
- [Coupling radar](#coupling-radar): signals that cross epics
- [Design paradigm and boundaries](#design-paradigm-and-boundaries): parts and accounts, extension points, a run end
  to end, run states, repair, threat model
- [AI and probabilistic boundaries](#ai-and-probabilistic-boundaries): what the agent door inherits
- [Invariants and decisions](#invariants-and-decisions): the first release, then later releases, then what changed
- [Consistency conventions](#consistency-conventions): names, formats, rules that hold everywhere
- [Stack](#stack): versions, and what the estate's catalog lacks
- [Structural seed and operations](#structural-seed-and-operations): install, folders, entities, OKR bounds, the
  reference project, what must be proved first
- [Contract index](#contract-index): shared contracts and their owners
- [Capability map](#capability-map): each epic, its modules, its decisions
- [Explicitly deferred decisions](#explicitly-deferred-decisions): what waits, for whom, until when
- [Open questions](#open-questions)
- [Assumptions](#assumptions)

## Context and inherited invariants

This spine serves the team that builds the first release and the owner who slices it into stories. It implements the
[PRD](../prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md) under the
[Dream](../../../../../../docs/dreams/django-kedro.md), beside the
[design](../ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md). Since 2026-12-24 the product is the Spec unit
`django-kedro` of steward's initiative ticket; no parent `arch-enterprise` exists. The PRD's invariants (`INV-1` to `INV-31`), OKRs, shared nouns and epic lines hold as
written, except in the rows below.

**Settled by the operator,** with the number of the Dream's ruling:

- **Runs:** project code is untrusted, one container for each run (10). A run uses only branches that the project
  lists, and registering a project is a granted right (23).
- **First release:** the PRD's `E01` to `E08` as first drafted, the reporting hook (11), a timer (18), kept files
  (19).
- **Store:** JSONB first and DuckLake second, under one ledger (6, 20). A run outside the product loads and does not
  save (12). A pipeline may keep no data, and its output may wait 72 hours (17, 21).
- **Parts:** seams in the first release, packages by others later (15, 24). Exports, lineage and metadata belong to
  the product (16).
- **Install and home:** root once, or a trial that is labelled weaker (22). Apache-2.0 (13). Steward carries the plan
  (9), and the estate's own Kedro work is the first customer (14).

| Constraint of the Dream | Lands in |
|---|---|
| "The web process never imports Kedro and never executes project code"; the [unifying strategy](../../../../../../docs/dreams/pyforge-unifying-strategy.md) says it too | django-kedro:AD-6, django-kedro:AD-52 |
| "A run cannot start until its commit, its environment lock and its parameters are fixed" | django-kedro:AD-15 |
| "Every feature is in the open-source edition"; "No file, credential or commit of the concept repository" | django-kedro:AD-56 |
| "The product's name holds no other party's mark" | [Conventions](#consistency-conventions) |
| "It follows the estate's rules" | django-kedro:AD-5, django-kedro:AD-56, django-kedro:AD-58 |

### Where this document differs from its neighbours

| Line | This document | Why |
|---|---|---|
| PRD, INV-2 | Versions of *carried* datasets are fixed when the run is claimed, still before it starts (django-kedro:AD-15) | Fixed at request, two waiting runs would both build on the same old version, and one addition would be lost |
| PRD, `E03` line 6 | A form value may change nothing in the catalog but a local path in the workspace, unless an owner named the field (django-kedro:AD-16) | A list of three forbidden fields lets a value rewrite `sql`, `url` or `save_args` |
| PRD, `E17` | Four of the six extension points have a protocol. The other two are operations (django-kedro:AD-7) | What starts a run, or speaks for an agent, calls an operation that already exists |
| PRD, `E22` line 1 | Root makes six accounts, not one (django-kedro:AD-59) | One account for every service process separates nothing |
| PRD, `E31` text, which cited django-kedro:AD-40 until it was corrected on 2026-12-24 | A session works in a private lake behind the same door (django-kedro:AD-67) | One way to save, and no DuckDB demanded of a project's lock |
| Design, preparing an environment | It belongs to `requested`, where a person can cancel it. A failed build ends in `refused`, with the build's output | The PRD agrees |
| Design, a timer's missed time | One late start, within 1 hour (django-kedro:AD-25) | The PRD agrees |
| Design, a kept file is only Equal or Different | Parquet, CSV and JSON lines get a count of rows and columns (django-kedro:AD-63) | `E07` line 4, and the reference project writes Parquet |
| Design, five slots | They map to the six points ([table](#extension-points)) | The export button is not a slot in the design |
| Design, a session of 1 hour with extensions | 15 idle minutes, 2 hours at most (django-kedro:AD-39) | The PRD has these; `E31` settles it |

### What the storage specification becomes

| Part of the specification | Verdict | In this design |
|---|---|---|
| Fixed tables, no schema change for a new dataset (requirement 1) | Kept | django-kedro:AD-31 |
| Chunked `COPY` in one transaction (2) | Kept, moved | The gateway runs it, once for each save (django-kedro:AD-30) |
| Run, commit, count and tags with each save (3) | Kept, widened | The commit comes from the fixed request. A version has an id of its own |
| Latest, all, by tags, one exact version (4) | Kept, redefined | "Latest" has one meaning (django-kedro:AD-32) |
| Keep the last N with the same tags (5) | Kept, changed | The rows go and the ledger row stays (django-kedro:AD-34) |
| Typed views and blue-green materialized views (6) | Held for `E13` | The swap method stays (django-kedro:AD-36) |
| Shared, fork-safe connection pool (7) | Changed | A run has no database connection. The pool idea moves to the client's connection to its door |
| `init-db`, `list-runs`, `prune` (8) | Changed | The installer migrates. Listing and pruning go through the API, so grants and audit apply |
| Database credentials and `project_name` in the catalog | Dropped | The door or the token says who the project is |
| One JSON object for each row, keyed by column name; `to_json`; a GIN index | Changed | One JSON array for each row, with the names and types in the ledger (django-kedro:AD-33), and no index until `E04` measures a need |

## Coupling radar

Swept from the "Saved for this epic" lines of `E01` to `E32`.

| Signal | Where it shows | Settled by |
|---|---|---|
| Project content must run somewhere that is not the service | E01.3, E02.6, E07.4, E12.3, E27.4 | One job table, one sealed shape (django-kedro:AD-6, django-kedro:AD-9) |
| Whatever a job sends out can be too much, misnamed or false | E01.18, E19.1, E20.7, INV-24 | One door, quotas, name rules, marks (django-kedro:AD-10, django-kedro:AD-18, django-kedro:AD-60, django-kedro:AD-62) |
| "Fixed" is read by the run, the replay, the approval and the bundle | E01.2, E07.1, E08.1, E09.1 | One fixed request with one digest (django-kedro:AD-15) |
| Node and dataset events feed graph, store, hook and lineage | E02.1, E04.14, E16, E29 | One event contract; node end defined once (django-kedro:AD-20, django-kedro:AD-27, django-kedro:AD-37) |
| A version is written, pinned, compared, exported and pruned | E04, E07, E08, E13, E15, E19 | One key set, one digest, one "latest" (django-kedro:AD-31 to django-kedro:AD-35) |
| A team plugs in its own part | E15, E17, E23, E25, E27, E32 | Six points (django-kedro:AD-7) |
| A run starts, or ends, with nobody present | E10, E18, E23, E31 | One request operation, rights read at that moment (django-kedro:AD-25, django-kedro:AD-43) |
| Grants cover pages, streams, loads, tokens, viewers, agents | E02.10, E04, E05, E10, E25 | One operations layer, one check (django-kedro:AD-4, django-kedro:AD-44) |
| Secrets reach a run and must not reach a reader or a builder | E20, INV-12 | One way in, one mask on the way out (django-kedro:AD-11, django-kedro:AD-12, django-kedro:AD-23) |
| Work that is kept to be used again can leak between projects | E01.11, E02.6, E06.3 | A project in every key (django-kedro:AD-61) |
| Images, files, logs and rows grow without end | E01.11, E08.3, E21.5 | One forecast, one floor, one prune order (django-kedro:AD-34, django-kedro:AD-60, django-kedro:AD-65) |

## Design paradigm and boundaries

**A modular monolith with a supervised edge.** One Django code base holds the operations and the record. Project code
lives only on the far side of a container. A team swaps parts round the edge, and the record in the middle stays.

```mermaid
flowchart LR
    B[Browser, API client] -->|HTTPS| W[web]
    H[Reporting hook, laptop load] -->|HTTPS, token| W
    B -->|viewer host, ticket| G
    W --- I[Identity provider]
    W --> D[(database)]
    S[supervisor] --> D
    G[gateway] --> D
    W -->|files in and out, local socket| G
    S -->|Podman API| P[Podman of the run account] --> J
    S -->|job spec on standard input| J
    J -->|standard output, exit code| S
    subgraph J[One container for each job]
      R[runner] --> K[Kedro and project code]
    end
    J <-->|the door: one Unix socket| G
    G -->|listed hosts only| X[Git host, package index, project data]
```

### The parts

Each part runs under an account of its own (django-kedro:AD-59). "Taken over" says what an attacker gets who controls that part.

| Part | Owns | May call | Rights in the database | Holds | Taken over, it gives |
|---|---|---|---|---|---|
| **web** | Console, API, sign-in, timers, operations | Database, gateway socket, identity provider | Read and write accounts, projects, grants, requests, timers; add sealed secrets and never read them; read the ledger; add audit events | TLS key, cookie key, provider secret, key of the refresh tokens, the *public* sealing key | All that any signed-in person could do: read every project, change grants, order prunes, import files, start runs of listed branches. No project secret, no other code run with one (django-kedro:AD-12), no change of a held version or a past audit event |
| **supervisor** | Jobs, containers, environments, logs, run states | Database, the run account's Podman socket | Read all of the above and the sealed secrets; write jobs, runs, logs, environments; add audit events | The *private* sealing key, the signing key | Every project secret, false states, false signatures. It listens on nothing, and reads from a job only checked JSON and log text |
| **gateway** | Doors, store writes, kept files, the relay, the viewer host | Database, listed hosts | Read jobs, pins, grants, tickets; add run events; write the store; add audit events | The TLS key of the viewer host | All stored data, read or altered, and calls to any host. The ledger is as good as this process |
| **database** | PostgreSQL 17, schemas `app` and `store` | Nothing | Superuser | Its data folder | Everything but the secrets, which are sealed |
| **runs** | Podman, containers, images | Nothing of the service | None | Images; the secrets inside live containers | Every live run of every project |
| **install** | Release files, migrations, backups. No process of its own while the service runs | All of it | Owner of both schemas | Backups | Everything. A person needs the machine's administrator to reach it |
| **runner** | One job, inside its container | Its door | None | The secrets of its run | One run |

### Module dependencies

An arrow means "may import", directly or through the next arrow. Continuous integration refuses any other import.

```mermaid
flowchart TD
    faces[faces: console, api, cli, later the agent door] --> engine
    engine[engine: jobs, environments, secrets, supervisor loop, executors, timers] --> evidence
    gateway[gateway: doors, store writer, relay, viewers] --> store
    evidence[evidence: export documents, bundle, lineage events] --> store
    store[store: datasets, versions, backends] --> record
    record[record: projects, fixed requests, runs, events, logs] --> access
    access[access: people, groups, grants, tokens, audit, flags, parts]
```

### Extension points

| Point | Seam in the code | First release | Later | The design's slot |
|---|---|---|---|---|
| Where a run executes | `executor` protocol: `submit`, `poll`, `cancel`, `link` | The product's container | Dagster, Airflow (django-kedro:AD-26), a cluster | Where a run executes |
| What starts a run when nobody is there | The `request_run` operation | The timer (django-kedro:AD-25) | An orchestrator the timer hands over to (django-kedro:AD-26) | Asked by |
| Where data lives | `backend` protocol: `open`, `append`, `seal`, `read`, `drop` | JSONB rows, files as they are (django-kedro:AD-35) | DuckLake (django-kedro:AD-66) | Where rows live |
| What a person looks at | `viewer` protocol: a build of static files | Kedro-Viz (django-kedro:AD-52) | Vizro as a live view (django-kedro:AD-70) | Open in; Dashboards |
| What an agent can reach | An operation (django-kedro:AD-4) | Nothing | The agent door (django-kedro:AD-48) | Asked by |
| What leaves the product | `exporter` protocol: `render(document)` | Evidence bundle (django-kedro:AD-50) | Workbook, decks (django-kedro:AD-68) | The Export button |

What the core keeps, whatever is plugged in, is the PRD's list of [seven
things](../prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md#extension-points).

### A run, end to end

```mermaid
sequenceDiagram
    participant U as Person
    participant W as web
    participant S as supervisor
    participant C as job container
    participant G as gateway
    U->>W: Request a run (commit, pipeline, values)
    W->>W: Check the grant and the form, write run "requested"
    S->>C: fetch job: resolve the commit on a listed branch
    C->>G: The code, as one archive
    S->>C: build job, only for a new environment key
    S->>C: check job: snapshot, plan, value rules
    S->>S: Pin input versions, store the fixed request and its digest
    Note over S: "waiting" if the project asks for approval, else "queued"
    S->>S: Claim: budget, grants again, no overlapping writes, carried versions
    S->>C: Create the sealed container, write the spec, close input
    C->>G: hello, on the door
    G-->>C: Acknowledged
    Note over S: "running"
    G->>C: Code, files with their times, rows
    C->>G: Events, node ends, versions, relayed connections
    C-->>S: Standard output and standard error
    S->>S: Mask, number, store, notify
    W-->>U: Events and lines, over one stream
    C->>G: The caches, then "the pipeline ended"
    C-->>S: Exit
    S->>S: End state, then the rest of the log
    G->>G: Seal or drop each pending version
    S->>S: Close the record, chain its digest into the audit
```

### Run states

The PRD's diagram holds. `web` records wishes, and the supervisor moves runs.

| Move | Made by | On |
|---|---|---|
| to `requested` | web | An accepted request. The page says which step goes on: reading, installing, checking |
| `requested` to `refused` | supervisor | A failed fetch, build or check, an input with no version, or a limit above the machine's budget |
| `requested` to `waiting` or `queued` | supervisor | The fixed request is stored |
| `waiting` to `queued` or `rejected` | web | A person's decision on the request digest (`E09`) |
| `requested`, `waiting` or `queued` to `cancelled` | supervisor | A cancel wish, or a grant that ended before the claim |
| `queued` to `running` | supervisor | The runner's hello, acknowledged |
| `queued` to `failed` | supervisor | The container did not start in two attempts |
| `running` to `succeeded` | supervisor | Exit code zero, **and** the runner said that the pipeline ended |
| `running` to `failed` | supervisor | Any other exit |
| `running` to `stopped` | supervisor | A limit ended the container, or a quota of django-kedro:AD-60 did |
| `running` to `cancelled` | supervisor | A cancel wish, and every process is gone |
| `running` to `lost` | supervisor | The container is gone and left no exit record |
| to `running`, then an end state | web on hook events; supervisor for `lost` | A reported run (django-kedro:AD-27) |

Nobody rewrites an end state. The record stays open until the log and the versions are closed.

**Repair.** At start, and every 5 seconds, the supervisor compares its rows with the containers that carry this
install's label:

| Row | Container | What the supervisor does |
|---|---|---|
| Claimed | None | Starts it |
| Claimed | Exists, hello not acknowledged | Removes it and starts again. No project code has run (django-kedro:AD-11) |
| Running | Running | Follows the log after the last stored line |
| Running | Exited | Moves the run to its end state |
| Ended, log not complete | Exited | Stores the rest of the log, then removes it |
| Running | None | Moves the run to `lost` |
| Ended and complete, or no row | Any | Stops and removes it |

### Threat model

| Who | What they try | What stops them |
|---|---|---|
| **Hostile project code** | Read the service, reach another run, leave the machine, use it up | Accounts, slots, no network, one door, limits and quotas held outside (django-kedro:AD-8 to django-kedro:AD-10, django-kedro:AD-59, django-kedro:AD-60) |
| **Hostile project code** | Forge a version, a state or another project's data | The gateway writes the ledger, the exit decides, claims are marked, no cache is shared (django-kedro:AD-17, django-kedro:AD-18, django-kedro:AD-30, django-kedro:AD-61) |
| **A hostile repository or lock** | Attack `git`, a build script, a parser or a path | Fetch, build and check are jobs, and names are checked (django-kedro:AD-6, django-kedro:AD-46, django-kedro:AD-62) |
| **Someone who may push to a repository** | Have their branch run with the project's secrets | Only listed branches run (django-kedro:AD-46). Whoever may push to a listed branch is trusted with them |
| **A signed-in stranger** | Register a repository of their own and run it here | Registering is a granted right (django-kedro:AD-44) |
| **A person without a grant** | Guess an id, open a stream, list | One check; lists start from what the person may see (django-kedro:AD-4, django-kedro:AD-44) |
| **A runner** | Use a form value to pick other code, a credential, a query or a path | The check job compares the catalog with and without the values (django-kedro:AD-16) |
| **A stolen token** | Read or start runs until someone notices | Scope, expiry, holder checked again, no approval, no import, no save (django-kedro:AD-29, django-kedro:AD-43, django-kedro:AD-64) |
| **Project text or pages in a browser** | Act as a colleague, or send away what they see | Text nodes only, a content policy, viewers on another host (django-kedro:AD-51, django-kedro:AD-52) |

**What this design does not protect against.** The install guide publishes this list and the last column of [the
parts](#the-parts).

- A flaw in the Linux kernel or in Podman. A container is not a virtual machine.
- Project code that misuses what its owner gave it. It can send data to any listed host, and whoever may push to a
  listed branch can change that code.
- A secret that a project prints in another form: encoded, reversed, or split over two lines.
- A false *reported* fact, whether the run was on a laptop, in an orchestrator or in a container.
- Any isolation, limit or fixed environment for a run that an orchestrator executes.
- The machine's administrator, a PostgreSQL superuser, or anyone who holds the signing key.
- A wrong clock, and runs that watch each other through shared processor caches.
- What an outside system returned, and personal data in values or names that outlives pruned rows.

## AI and probabilistic boundaries

The service calls no language model and has no learned component. Agents are outside clients that arrive with `E10`. A
Kedro pipeline may call a model; to this design that is project code with a listed host. Four rules wait for the agent
door:

- **Same operations, deterministic control.** A tool calls an operation of django-kedro:AD-4. Sign-in, grants, approval, state
  moves, limits and digests stay in service code. An agent's token cannot approve (INV-10) or accept a proposal
  (django-kedro:AD-38).
- **Text is data.** The agent door returns project text, log text and dataset values as data, never as a tool
  description, and filters by the caller's grants before it fetches any text.
- **A run is the task.** The run id is the task handle, so an agent can leave and return.
- **Bounds.** `E10` owns the request limit and the trial that grades Agent tasks (OKR-9). The core already bounds live
  runs for each person (django-kedro:AD-22). The service pays for no model, so it has no token budget to cap.

## Invariants and decisions

`[ADOPTED]` marks a choice that an operator ruling settled. *Lock* is the estate's `pixi.lock` of 2026-12-23, *source*
is installed code read for this design (Kedro 1.6.0, `kedro-dagster` 0.8.0), and *manual* is that of Podman 5.7.0.
Values marked *proposed* are this document's. What each choice beat, what it costs and what changed is in [one
table](#what-changed-on-2026-12-24), which a builder can skip.

### django-kedro:AD-1 — [NAME] stands alone and borrows the estate's design, not its code

- **Binds:** all, from Run
- **Prevents:** An install that needs the estate's platform, and two code bases that break each other.
- **Rule:** The product imports no `pyforge.*` or `django_pyforge` package and needs no service but PostgreSQL and
  Podman. It copies ideas from the platform host's supervised runs, and no code.

### django-kedro:AD-2 — One code base, three service processes, one database

- **Binds:** all, from Run
- **Prevents:** An epic that adds a worker or a broker alone.
- **Rule:** The release ships one locked environment with the commands `web`, `supervisor`, `gateway` and `database`.
  Each runs as a plain process under systemd, in its own account (django-kedro:AD-59). A new kind of process changes this spine
  first.

### django-kedro:AD-3 — The record does not know the engine

- **Binds:** E01, E04, E07, E08, E16, E19, from Run
- **Prevents:** A record that dies with the run engine if Kedro ships its own.
- **Rule:** `access`, `record`, `store` and `evidence` never import `engine` or `gateway`. Continuous integration also
  runs their tests with `engine` left out, on reported runs.

### django-kedro:AD-4 — Every act is a registered operation, whichever way it comes in

- **Binds:** all, from Run
- **Prevents:** A check, an audit event or a rule that holds in the console and not in the API (INV-8, INV-22).
- **Rule:** An operation is one function in a registry with a name, an input schema, the grant it needs, the ways in
  that it accepts, its flag, its refusal codes and its audit event. Every way in calls operations and never touches
  models. Django's admin site is not installed. One test walks the registry and calls every operation through every
  way in, as an anonymous caller, a person and an administrator with no grant, and expects a refusal (INV-7).

### django-kedro:AD-5 — A flag that is off refuses the action and never skips a check

- **Binds:** all, from Run
- **Prevents:** Switching off a capability and thereby opening a project (INV-20).
- **Rule:** Each operation and each part names one flag. Off means that the operation answers `capability_off`.
  Grants, approval, audit, masking, limits and egress rules carry no flag. Code reads flags through the OpenFeature
  SDK, from one definitions file in the estate's flagd format; the administrator's values live in the database, so
  that a change is an operation with an audit event.

### django-kedro:AD-6 — Project content runs and is parsed only inside a job

- **Binds:** all, from Run
- **Prevents:** Code execution in the service through a repository, a lock, a template, a pickle or a file (INV-1).
- **Rule:** No service process imports Kedro or Vizro, reads a repository, unpacks an archive, loads a pickle or opens
  a kept file. Seven kinds of job do that: `fetch`, `build`, `check`, `run`, `view`, `compare` and `export`, all rows
  of one `job` table with one supervisor; `E12` adds `generate`. A service process takes four things from a job: JSON
  checked against a schema and a size limit, log text, canonical rows, and bytes that it stores or serves unopened.

### django-kedro:AD-7 — A small core with six extension points, as seams inside the code [ADOPTED]

- **Binds:** E01, E02, E04, E08, E17, E19, from Run
- **Prevents:** Six plug-in schemes, and a default that takes a path no other part can.
- **Rule:** The [six points](#extension-points) are the only places where a part can be swapped. Four are Python
  protocols; two are operations. Each part registers by name in one module for its point, and an import contract
  refuses any other reference to it. A part states its flag, a schema for its settings, and what it weakens, from a
  closed list: isolation, limits, environment, cancel, log custody, atomic save, accessibility, freshness,
  completeness, signature. The run record keeps each part that a run touched, with that list (INV-25). A chosen part
  that is off or fails stops the act (INV-26). One test suite for each protocol runs against every part behind it.
- **Why:** Rulings 15 and 24: seams first, packages by others later (django-kedro:AD-71).

### django-kedro:AD-8 — Jobs run in rootless Podman, each in a numbered slot [ADOPTED]

- **Binds:** E01, E22, from Run
- **Prevents:** An escape that lands beside the service's secrets, and a copy of a 2 GB environment for every run.
- **Rule:** The `runs` account owns Podman, containers and images, and only the supervisor can open its Podman socket.
  Each live job holds one of 24 slots (*proposed*). A slot is a user id of its own on the host, inside one id mapping
  that all jobs share and that leaves the `runs` account out (`--userns=nomap` with `--user`, *manual*).
- **Why:** Rootless Podman has no idmapped mounts (*manual*), so it re-owns an image for each new mapping (general
  knowledge, for the containment trial to check). One mapping, one copy.

### django-kedro:AD-9 — Every job has the same sealed shape

- **Binds:** E01, E02, E07, E08, from Run
- **Prevents:** A build or a viewer weaker than a run, and limits that a job can switch off (INV-4, INV-5).
- **Rule:** No root, no Linux capability, no way to gain privileges, the default system call filter, no network device
  but loopback, a read-only root and one writable workspace volume. Three mounts more at most: the door, the client
  package (django-kedro:AD-28) and an attached host folder (django-kedro:AD-21), the last two read-only. Control groups hold processors, memory
  and process count. Podman's monitor holds the time limit (`--timeout`, *manual*), so it works while the supervisor
  is down. The `runs` account's storage is a file system of its own with a fixed size, so no job can fill the
  database's disk. Every 2 seconds the supervisor measures each workspace, bytes and files, and stops a job over its
  limit. No container is auto-removed, so the exit code waits. Only a `build` job has a writable root, because that
  root is its result.

### django-kedro:AD-10 — A job has one door, and nothing else is reachable

- **Binds:** E01, E19, E20, from Run
- **Prevents:** A token inside hostile code, a path to the database, and connections that nobody listed (INV-4,
  INV-17).
- **Rule:** The gateway opens one Unix socket for each job, in a folder that the supervisor mounts. The socket is the
  job's identity. Only the `gateway` and `runs` accounts can enter the folder's parent; the socket admits any user,
  because the job's user is not in a host group. Behind it are events, the store, files and the egress relay. **The
  relay refuses every host and port that an administrator has not listed**, for the project or, for `fetch` and
  `build` jobs, for the install. The runner gives each listed name a loopback address inside the container, which may
  bind low ports. The gateway resolves the name itself, refuses private, loopback, link-local and service addresses
  unless that exact address is listed, and records each connection, refused ones included.

### django-kedro:AD-11 — The job spec and the secrets enter on standard input

- **Binds:** E01, E07, E20, from Run
- **Prevents:** A secret in an image, a command line, a container's settings or a file, and a run that starts twice.
- **Rule:** The supervisor starts the container, writes one JSON job spec to its standard input, and closes it. The
  runner reads all of it, says hello on its door, and starts no project code before the gateway has **acknowledged**
  the hello. A container without that has run nothing, and the supervisor may start it once more.

### django-kedro:AD-12 — Only the supervisor opens a secret, only a run gets it, and only for the code it was sealed for

- **Binds:** E01, E05, E07, E20, from Watch; empty entries from Run
- **Prevents:** Secrets that a taken-over `web` reads or points at other code, or that a project writes into its own
  snapshot.
- **Rule:** `web` seals each secret with `age` to the install's public key and cannot open it. The seal also holds the
  project's repository address, directory, listed branches and listed hosts of that moment, and the supervisor refuses
  a run that differs. After such a change an owner enters the secrets again, or an administrator confirms it with a
  command on the machine. **A `run` job gets the project's secrets, a `fetch` job the git credential, and no other job
  any.** A secret is one environment variable, or one entry of Kedro's credentials configuration, set in the
  `after_context_created` hook and never written to disk. Kedro resolves every credential of the catalog before it
  selects a pipeline (*source*), so each job that loads the project gets an empty entry for a name without a value.

### django-kedro:AD-13 — An environment is an image, built from the lock alone, for one project

- **Binds:** E01, E06, E07, E08, from Run
- **Prevents:** A build for every commit, and a replay that quietly runs on something else.
- **Rule:** A `build` job installs what `uv.lock` or `pixi.lock` names into the release's base image and resolves
  nothing; then the supervisor commits its container as the image. The **environment key** is the SHA-256 of project,
  lock digest, environment name, platform and base image digest. The nearest lock counts, from the project directory
  up to the repository root. **Local packages that the lock names by path, the project among them, are not
  installed:** the runner puts their source folders on the import path. A project that needs them installed says so,
  and their tree digests join the key. A package that the lock names only as source is refused unless an owner allows
  it, since a `uv.lock` does not fix its build. The **code** is one archive of the commit's tree, or of folders that
  an owner listed. An administrator can load an image for named projects, matched by lock. Images and archives stay
  while a run record names them, unless an administrator removes an image; replay then refuses until a rebuild, and
  the comparison says so.
- **Why:** The reference project's lock names four local packages, itself among them. Installed, each commit to one
  would build 2.1 GB again.

### django-kedro:AD-14 — The service learns about a project from a check job

- **Binds:** E01, E02, E03, E19, from Run
- **Prevents:** Two readings of one project, and project code in the service (INV-1).
- **Rule:** A check job returns two JSON documents. The **snapshot** holds pipelines, nodes and edges with
  coordinates, dataset names and types, and parameters with value, JSON Schema and the mark *declared* or *inferred*.
  The **plan**, for one pipeline and one set of values, holds each dataset that it reads, writes or both, its path,
  whether the commit holds that path, the credentials it names, and each broken rule by parameter. Structure comes
  from Kedro's `get_project_snapshot`, values from its context, types from the hints of the node functions. Both are
  claims: a false plan makes its own run fail and opens nothing.

### django-kedro:AD-15 — Everything a run depends on is fixed before it starts, under one digest

- **Binds:** E01, E03, E04, E07, E08, E09, E19, from Run
- **Prevents:** Inputs that move while a run waits or an approver reads (INV-2), and two waiting runs that both build
  on the same old version.
- **Rule:** Before a run is `queued` or `waiting`, the supervisor stores its **fixed request**: commit id, archive
  digest, lock digest, image digest, pipeline, Kedro configuration, effective parameters, owner-set variables, names
  and change times of secrets, limits, listed hosts, parts, trigger, whether it keeps data, and a version id for each
  pinned input. That is each dataset that the store holds and the pipeline reads and does not write; one with no
  version refuses the run. **Carried** datasets and caches (django-kedro:AD-21) are the one thing fixed later: the supervisor
  resolves each when it claims the run, before the container exists, and adds it to the record. A replay takes those
  of its original. A change is a new request; a secret that changed since does not stop the run, and the record says
  so. The request's SHA-256 is the **request digest**, and an approval names it. At the claim the supervisor checks
  the requester's grant again, and drops and names each host that has left the list since.

### django-kedro:AD-16 — A form value never changes what the catalog reads, writes or loads

- **Binds:** E03, E07, E18, from Watch
- **Prevents:** A runner, or an agent, who picks a dataset class, a query, an address or a credential through a
  parameter.
- **Rule:** The check job resolves the catalog twice, with the commit's own values and with the request's. **Any
  difference refuses the request**, with two exceptions: the local path of an entry without a credential, if it stays
  in the workspace; and a field of a dataset that a project owner has named for this use.

### django-kedro:AD-17 — The supervisor decides a run's end from outside it

- **Binds:** E01, E07, from Run
- **Prevents:** Runs that say `running` for ever, an end state that project code chose (INV-6, INV-9), and a
  `sys.exit(0)` halfway that reads as a success.
- **Rule:** One function moves a run, by comparing and setting the old state, and writes a row with mover, reason and
  time. The end comes from the container's exit code, its times and its memory-kill mark. `succeeded` also needs the
  runner's word that the pipeline ended; exit code zero without it is `failed`, reason `ended_early`. That word can
  only make a result worse. The [repair table](#run-states) runs at start and every 5 seconds. A `lost` run keeps two
  times: last seen, and declared lost. When the supervisor's heartbeat is over 30 seconds old, the console shows "as
  of" that time.

### django-kedro:AD-18 — Every fact says whether the service saw it or was told

- **Binds:** E01, E02, E04, E07, E08, E16, from Run
- **Prevents:** A bundle that proves what a project merely said (INV-24).
- **Rule:** Each event, and each group of fields in a run record, carries `observed` or `reported`. `observed`: a
  service process fixed it, received it or compared it with something it holds, such as commit, values given, exit,
  bytes through the store. `reported`: code inside a run, a hook or an orchestrator said it, such as node states and
  fingerprints. Nothing turns `reported` into `observed`. The record feeds the design's **strip of four**: commit,
  package lock, parameters, inputs, in that order, each with one mark. The console draws `observed` with a solid edge,
  and `reported` with a dashed edge and a word; on a reported run the design says "Checked" for `observed`. Every page
  of a run, the API and every export show the marks.

### django-kedro:AD-19 — The door says which run is speaking, and the gateway says which version it gets

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A replay that reads the latest rows and still "matches": Kedro's dataset hooks carry no run id, and it
  ignores a version passed to `catalog.load` for a dataset that is not versioned.
- **Rule:** The runner uses `KedroSession`. On `load`, the gateway returns this run's own write if one exists, else
  the version that the record names for this run, else a refusal. On `save`, it adds to this run's version. The door's
  variable is set for the whole container, so every worker process of a Kedro runner inherits it.

### django-kedro:AD-20 — A node is done when Kedro has saved its outputs, and nothing kept depends on hearing it

- **Binds:** E02, E04, E16, E19, from Run
- **Prevents:** A green node whose save then fails, and a run that loses its data because a project turned its log
  down.
- **Rule:** Kedro calls `after_node_run` before it saves, and the dataset hooks once for each part of a generator node
  (*source*). So the client reports `running`, then `saving`, and `done` only when Kedro's runner has finished the
  node. That is a log line of the runner class, so the client passes `KedroSession.run` a runner whose own logger the
  project cannot silence. A node with no signal is `not reported` until the pipeline has ended well; then it is
  `done`. The runner program itself, not a hook, sends the caches and then `pipeline.ended`, after `KedroSession.run`
  returns. With exit code zero, that is enough to seal every version (django-kedro:AD-31).

### django-kedro:AD-21 — Each dataset of a run has one way in and one way out

- **Binds:** E01, E04, E07, E19, from Run
- **Prevents:** Runs that start with no data, and files that vanish with their container.
- **Rule:** The **workspace** is the checkout from the repository's root, after links are resolved. The service puts
  each dataset of the plan in the first class that fits:

| Class | It fits when | The run finds | Afterwards |
|---|---|---|---|
| **Store rows** | The catalog entry uses the product's dataset class | The pinned version, over the door | A new version, if written |
| **Carried** | An owner marked it as *adds to its past* | Its newest version at the claim, or nothing the first time | A new version |
| **Cache** | An owner marked it as *filled while it loads* | Its newest version at the claim, or nothing | A new version when the run succeeds |
| **In the commit** | The pipeline reads it and the commit holds its path | The commit's own file | Nothing. The record names the commit and pins nothing |
| **Kept file** | Its path lies in the workspace | The pinned version, if read and not written | A new version, if written |
| **Outside** | Anything else | What the source answers | A ledger row with the location, unpinned |

  A needed kept file without a version refuses the run, and the refusal offers two answers: import a file (django-kedro:AD-64), or
  mark it as a cache. The runner places a file **with its modification time**, because projects judge freshness by it.
  A version covers the dataset's path and the files beside it whose names begin with that path's name, because
  projects write markers there. A save that left no file makes a version that holds none. An administrator can attach
  a host folder; the runner copies the datasets named for it, unpinned. The rest of the workspace goes with the
  container, and the record lists its names.

### django-kedro:AD-22 — The supervisor claims runs by memory, and never two that write the same dataset

- **Binds:** E01, E04, E07, E19, from Run
- **Prevents:** A machine out of memory at its default settings, and a form that waits behind an hour-long run.
- **Rule:** Of the machine's memory, 3 GB stay for the service and 1 GB for a **short lane**, where `fetch`, `check`,
  `compare` and `export` jobs run one at a time with 1 GB each; an administrator can widen it. The rest is the budget
  for `run`, `build` and `view` jobs. The supervisor claims the oldest queued run whose memory fits, if the counts for
  person, project and install are not passed and no live run of the project writes or carries a dataset that this run
  writes or carries. Two runs may fill one cache. A run held by a count or a dataset is passed over; a run held by
  memory is not, so a large one gets its turn. A request above the whole budget is refused. At most 20 requests wait
  for a person and 100 for a project (*proposed*).

### django-kedro:AD-23 — The log is what the container printed, stored before anyone sees it

- **Binds:** E01, E02, E08, from Run
- **Prevents:** Lines lost on a restart, and a secret on a screen (INV-12).
- **Rule:** Each container logs to a file of Podman's `k8s-file` driver with a cap of 1 GB, never to the machine's
  journal, which may drop lines. The supervisor follows it, replaces each secret's value with its name, numbers the
  lines, cuts a line at 64 KB, and writes chunks of at most 64 KB or 250 ms to PostgreSQL. Only then may a reader see
  them. After a restart it continues from the last stored line. Past 100 MB it keeps the start and the end and marks
  the cut, as it does for a file that turned over unread. Free text from inside a run reaches a reader through this
  path only: events carry names, counts and error types.

### django-kedro:AD-24 — PostgreSQL is the queue and the bell; pages listen over one stream

- **Binds:** E01, E02, E04, from Run
- **Prevents:** A broker to install and secure on one machine, and a console that stalls with seven tabs open.
- **Rule:** Work waits as rows, claimed with `FOR UPDATE SKIP LOCKED`. `NOTIFY` carries an id only, and every listener
  also looks every 5 seconds. A live page holds one Server-Sent Events stream for states, node states, numbered lines
  and a beat every 5 seconds, and resumes from the last number it received. The stream checks the viewer's grant every
  60 seconds. HTTP/1.1 gives a browser about six connections to one host, so one browser holds four streams at most,
  further pages poll, and a page out of sight for 60 seconds closes its stream.

### django-kedro:AD-25 — A small timer starts a pipeline, and `web` runs it [ADOPTED]

- **Binds:** E18, from Watch
- **Prevents:** A scheduler that grows inside the product, and a clock that starts runs for someone who has left.
- **Rule:** The PRD's `E18` lines say what a timer may do. It runs in `web`, which alone may ask the identity
  provider. Every 5 seconds a worker claims the timers that are due, reads the groups of the person who set each one
  (django-kedro:AD-43), and calls `request_run` as that person, once for each timer and time. A timer names one commit, or the
  newest commit of a listed branch.

### django-kedro:AD-27 — The reporting hook makes claims, and the service derives the state [ADOPTED]

- **Binds:** E02, E16, from Run
- **Prevents:** A laptop that writes `succeeded` into the record, and a hook that breaks a pipeline.
- **Rule:** The hook sends numbered events with a token that can only report for one project: the start, with commit,
  whether the checkout has changes, lock digest, pipeline and values; node states; dataset names, types and locations
  without user or query part; and the end with an error type. The service marks the commit `observed` when a fetch
  finds it, stamps its own times beside the reported ones, and marks the rest `reported`. A dataset that the hook
  names gets an unpinned ledger row. The hook beats every 30 seconds, and sends from a background thread with a
  bounded queue.
- **Node ends:** A Dagster translation calls the node function itself (*source*), so no runner says when a node has
  saved. There the hook marks the remaining nodes `done` when `after_pipeline_run` fires, and `failed` on an error.
- **Run key:** Events are grouped by the dispatch id of django-kedro:AD-26, else by a variable that the scheduler sets for the
  whole run, else by the process, which shows as a partial run and says so.

### django-kedro:AD-28 — One client package, and the service brings its own copy into a run

- **Binds:** E01, E04, E16, E19, from Run
- **Prevents:** Three packages that disagree, and a lock that no longer "names every package".
- **Rule:** `<name>-client` holds the runner, the hook, the store dataset, the laptop loader and the command line. It
  is pure Python for Python 3.10 and later, needs only the standard library, and imports Kedro and pandas from the
  project when it must. Every job mounts the current release's copy read-only, ahead of any copy in the project's
  environment, and the record names its version and digest; a replay uses today's client and says so. A laptop
  installs it through the project's own lock, from the install's address. The service accepts protocol versions N and
  N-1.

### django-kedro:AD-29 — A run outside the product loads and cannot save, for three separate reasons [ADOPTED]

- **Binds:** E04, E16, from Repeat
- **Prevents:** A laptop's rows in the ledger through one missed check.
- **Rule:** No token scope allows a save. The API has no route for one. The `web` role has no right to insert into the
  store. Before the first node, the client looks for store datasets among the pipeline's outputs; without a door it
  stops there, names them, and points to an override in `conf/local`. A load gets one version id and keeps it for that
  whole Kedro run.

### django-kedro:AD-30 — The gateway is the only writer of the store

- **Binds:** E04, E07, E19, from Run
- **Prevents:** Project code with a database login, which could forge ledger rows and read other projects (INV-4,
  INV-9, INV-14).
- **Rule:** A run sends rows and files to its door. The gateway supplies version id and row number, parses and counts
  the rows, computes the digest, and writes with `COPY`. It checks the grant at each load; another project may only
  read. It has one worker process for each processor, at least two; each door belongs to one worker, and the viewer
  host has its own, so a large save does not hold up the relay. It serves 24 doors and 4 saves at once (*proposed*);
  further saves wait.

### django-kedro:AD-31 — One run writes one version of a dataset, pending until its node or its run has ended well

- **Binds:** E04, E07, E08, E19, from Run
- **Prevents:** A partial version that someone loads, and a good run whose data is thrown away.
- **Rule:** The keys are: `dataset`, unique by project and name; `dataset_version`, unique by run and dataset;
  `version_part`, unique by version and part number; `json_row`, by version and row number; `stored_file`, by project
  and digest; `version_file`, by version and path. The first save opens a `pending` version. Each save is one part and
  one transaction, and a repeated part changes nothing. The gateway seals a version as `held` when its node is done.
  **When the run succeeds it seals every version still pending.** After any other end it deletes those, and the record
  names each. Only the run itself reads a pending version.

### django-kedro:AD-32 — "Latest" is the newest held version of a succeeded run that is not a replay

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A replay that pushes last year's figures into next week's run.
- **Rule:** `latest` is the newest held version, optionally among those with given tags, from a run of the product
  that succeeded and is not a replay, or from an import. For a carried dataset or a cache, "newest" means the same.
  Versions of a failed run and of a replay load by exact id. A replay's versions carry a mark, never count for "keep
  the last N", and never feed a published view.

### django-kedro:AD-33 — Columns travel with their types, and a digest covers content, not storage

- **Binds:** E04, E07, E08, from Repeat; `file-v1` from Run
- **Prevents:** An integer that comes back as a float, and equal data with unequal digests on two backends.
- **Rule:** The client sends a column descriptor (name, order, logical type, unit, time zone, source type) and then
  rows as JSON arrays in that order. The ledger row holds the descriptor, and the row table the arrays. The save
  refuses, and names the column, for a type outside the closed list, for two columns of one name, for a name that is
  neither text nor a whole number, and for text with a zero character, which `jsonb` cannot store. Missing is `null`;
  not-a-number and both infinities are fixed words in a floating-point column. The digest `rows-v1` is a SHA-256 over
  the descriptor and the canonical text of the rows in order, whatever the parts and the backend. `file-v1` is a
  SHA-256 of a file's bytes, or of the sorted names and digests of several; modification times stand beside it and not
  in it. Nothing compares digests with different names.

### django-kedro:AD-34 — Pruning removes rows and never the ledger row

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A run record that points at nothing (INV-15).
- **Rule:** `web` writes a prune order, and the gateway deletes the rows or bytes and stamps the version `pruned`. No
  process may delete the ledger row of a held version. The gateway skips a version that an unfinished run names. A
  stored file goes when no version of its project names it. The owner's setting in the service wins over a number in
  the project's catalog.

### django-kedro:AD-35 — A storage backend implements five calls, and the ledger stays outside it [ADOPTED]

- **Binds:** E04, E15, E19, from Run
- **Prevents:** A second list of versions beside the ledger, and grants or pins written again for each backend.
- **Rule:** A backend implements `open` a version, `append` canonical rows or files, `seal` and return a location and
  size, `read`, and `drop`. It runs in the gateway. The ledger, keys, pins, grants, "latest", digests and prune orders
  stay outside it. An owner chooses a backend for each dataset. The first release ships `file`, which stores kept
  files as they are, and `postgresql-jsonb` for rows; DuckLake follows (django-kedro:AD-66). A backend that stores files writes the
  bytes first and the ledger row second, declares that its save is not one transaction, and has its orphans swept.

### django-kedro:AD-37 — Lineage is read from the ledger, never from a second graph

- **Binds:** E07, E08, E29, from Prove; the facts from Run
- **Prevents:** Two lineage graphs that disagree.
- **Rule:** Two facts make the graph: a version names the run and the node that wrote it, and a `run_input` row names
  each version that a run read, with the node and the mark of django-kedro:AD-18. One function turns a run record into OpenLineage
  events: the run by the product's id, a UUID as Kedro's is not; a stored dataset by install address and
  `project/dataset`, an outside one by OpenLineage's naming rules; and all facts in the `COMPLETE` event.

### django-kedro:AD-43 — Sign-in goes through the provider, and the service asks again

- **Binds:** E05, E09, E10, E18, E22, from Run; the provider from Repeat
- **Prevents:** A person who left a group last week and still starts runs.
- **Rule:** django-allauth handles OpenID Connect and local accounts. Every local account has a second factor, the
  recovery administrator included; a command on the machine makes a new code for it. `web` keeps the refresh token
  encrypted and reads the groups again, in the background, when they are 4 minutes old and their person, token or
  timer is active. A request that finds them over 5 minutes old waits for the provider, 5 seconds at most, and is
  denied on any failure. A project's token does not depend on a person. A timer or a token of a provider user needs
  the provider's **offline access**, and is refused without it. An approval, an import, and a change of a grant or a
  secret need a sign-in confirmed in the last 10 minutes.

### django-kedro:AD-44 — One grant table, one question: may this actor do this to this object?

- **Binds:** E01, E04, E05, E22, from Run
- **Prevents:** Two answers to one permission question, and code execution open to every account.
- **Rule:** A grant names a holder (person, group or project), a role and an object (install, project or dataset).
  **To register a project is a right on the install, and nobody holds it until an administrator grants it** (ruling
  23). `can(actor, verb, object)` is the only check, and every list starts from `visible_to(actor)`. A token belongs
  to a person or a project, is stored as a hash, is shown once, and carries scopes from `read`, `load`, `run` and
  `report` that cannot exceed its holder's grants.

### django-kedro:AD-45 — Audit events are added, chained and never changed

- **Binds:** all, from Run
- **Prevents:** A quiet edit of who did what (INV-16).
- **Rule:** No role of the service may update or delete an audit event. Each event stores the hash of the one before
  it, and the date until which it is kept. A cleanup by the `install` account removes events from the oldest end only,
  once each has passed its date, and leaves the last removed hash. The audit page and each bundle show the latest
  hash, and say that a database superuser can rewrite the chain.

### django-kedro:AD-46 — A project's own credential fetches its code, from listed hosts and listed branches [ADOPTED]

- **Binds:** E01, E05, E12, E20, from Run
- **Prevents:** One identity that reads every repository for everyone, an address inside the network, and a branch of
  the runner's own that receives the project's secrets.
- **Rule:** Each private project has its own credential: a deploy key pair that the service makes, or an HTTPS token.
  A fetch that works with it is the proof of the person's right; the service has no `git` identity of its own. It
  accepts `https` and `ssh` addresses on listed hosts, an SSH host with its host keys, and refuses a user or password
  in the address and a name that starts with a dash. A fetch job resolves a branch or tag to a full commit id and
  **refuses a commit that no listed branch contains** (ruling 23), because a git host may serve any commit by its id.
  A project lists its default branch until an owner adds more. A kept archive runs, in a replay too, only while a
  branch that held its commit is listed. The first release fetches no submodule and no large-file object.

### django-kedro:AD-47 — One HTTP API, generated from the operations

- **Binds:** all, from Run
- **Prevents:** An API that lags the console, and clients that break on an upgrade.
- **Rule:** The API is JSON under `/api/v1`, written with django-ninja over the operations. Its OpenAPI 3.1 file is
  committed, and continuous integration shows any change. An error has a stable `code`, the reason and one next act
  (INV-30). The API refuses an unknown field, and a request that sets requester, state, time or result. Lists page by
  cursor. A request that creates something accepts an idempotency key, and the console's forms send one. PostgreSQL
  counts sign-ins, failed tokens, run requests and hook events, and the service limits them.

### django-kedro:AD-49 — What leaves the product is rendered in a job and stamped

- **Binds:** E08, E27, from Prove
- **Prevents:** A number that nobody can trace, and project text parsed inside the service.
- **Rule:** An operation builds an **export document**: JSON about one run, one comparison or one dataset version,
  holding only what the person may read. An exporter's `render(document)` returns files, in an `export` job on the
  tool image, with no network and no project code. The core supplies a **stamp**: run ids, version ids and digests,
  record digest, who exported it and when, the marks, and an address to check it. The exporter prints the stamp where
  a reader sees it (INV-27). A rendered file stays 24 hours, for the person who asked.

### django-kedro:AD-50 — The evidence bundle is signed, and says what it does not prove

- **Binds:** E08, E09, from Prove
- **Prevents:** A manifest that whoever edits the bundle can simply compute again.
- **Rule:** When a run record closes, the supervisor stores its digest and adds it to the audit chain. That digest
  covers a digest of each field, so that a value blanked later on request leaves the rest checkable. A bundle is one
  ZIP file with the contents that `E08` lists, `SHA256SUMS`, and a manifest that the supervisor signs **in the format
  of `ssh-keygen -Y sign`**. A reviewer needs `sha256sum`, `ssh-keygen -Y verify` and the key's fingerprint from
  another way. The first page says what the bundle does not show.

### django-kedro:AD-51 — The service renders the console and draws the graph from numbers

- **Binds:** all with a page, from Run; the graph (E02) from Watch
- **Prevents:** A second application with its own state, and project markup inside the console.
- **Rule:** Pages are Django templates with a vendored htmx 2 and small modules. The service serves every script,
  style and font, and its content policy allows no other origin. Project text stays text. **The service draws the
  graph itself.** The check job lays it out with Graphviz once for each commit and pipeline, with namespaces open and
  folded, and returns coordinates; the service checks that they are numbers and draws the SVG. A run's page adds a
  class and a word for each state. Beside the graph stands a list with every fact it shows (INV-19). The design system
  owns every visual choice (INV-31).

### django-kedro:AD-52 — Pages that a project controls live on another host name

- **Binds:** E02, E22, E25, from Watch
- **Prevents:** A page made by project code that acts as the person who opened it, or sends what it shows to an
  unlisted host.
- **Rule:** The gateway serves viewers under a **host name of their own**, because cookies are scoped by host and not
  by port. It drops `Cookie` and `Set-Cookie` in both directions and sends `no-referrer`, since a ticket stands in the
  path. The policy of each response allows scripts, styles, data and connections from that host only, and adds
  `sandbox` without same-origin rights. A ticket is made for one person and one viewer, lasts 15 minutes, and is
  renewed while the person may see the project; the gateway checks the grant every 60 seconds. The first release ships
  one viewer, Kedro-Viz, as a **build**: a `view` job writes a static site with the project's own environment, and the
  store keeps its files.
- **With one name only,** the viewer is off and the page offers the built site as a download. An install on the
  loopback address has two names already: `localhost` for the console and `127.0.0.1` for viewers.

### django-kedro:AD-54 — One archive, one installer, two modes [ADOPTED]

- **Binds:** E06, E22, from Run; signed and complete offline from Prove
- **Prevents:** An offline path that nobody tests, and a published default secret (INV-11).
- **Rule:** A release is one archive: the packed service environment, the base image, the **tool image** (Python and
  DuckDB, for `compare` and `export` jobs), a sample project with its environment, systemd units, the installer, the
  client package and a package list. An online install downloads that same archive and follows the offline path. The
  service refuses to start with an example value. It listens on the loopback address until an administrator gives it a
  certificate or names a trusted proxy, and never serves plain HTTP on another address.
- **Supported mode:** one step as root makes the accounts of django-kedro:AD-59 with their id ranges, folders and units, the file
  system of the `runs` account, and a rule that lets a group of administrators start and stop the units. Nothing of
  the product runs as root afterwards. Upgrade, backup and restore need none, unless a release changes a unit or an
  account.
- **Trial mode:** no root; every process and container runs under the installer's own account. The foot of every page,
  every run record and the health page say "trial install": an escaped job reaches the service, its secrets and that
  person's files, and a job can fill the disk.

### django-kedro:AD-55 — An upgrade backs up first, adds before it removes, and leaves runs alone

- **Binds:** E21, from Watch
- **Prevents:** A failed upgrade that takes the data with it, and a backup that gives away every secret.
- **Rule:** The installer pauses new claims, backs up, puts the new release beside the old one, migrates and starts.
  Migrations only add; a later release removes what the previous one stopped using, so going back means starting the
  old release. Live containers keep running: a door opens again, and the client retries for 10 minutes. A backup holds
  everything but environment images, unless asked, and is **encrypted to a recovery key** whose private half the
  installer shows once and does not keep. After a restore a replay refuses until its environment is built again.

### django-kedro:AD-56 — The code is an island with its own lock

- **Binds:** all, from Run
- **Prevents:** A product that cannot leave the private tree it grows in, and an export that publishes what it hides.
- **Rule:** All code lives in one folder of the estate's product repository, `src/domains/<name>/`, with its own
  manifest, lock, tests, Apache-2.0 licence and continuous integration. Nothing in it reads a path outside it. Each
  merge goes to a public repository as a commit made for it, without the private history. The check for names, files
  and credentials of the earlier concept (INV-23) runs **outside that folder**, before the export, and neither the
  check nor its list is ever exported.

### django-kedro:AD-57 — Kedro sits behind one adapter, from release 1.6.0

- **Binds:** all with the client package, from Run
- **Prevents:** Kedro details in twenty places, and a base on parts that Kedro calls experimental.
- **Rule:** Only the client package's `kedro_adapter` module imports Kedro. It uses `bootstrap_project`,
  `KedroSession`, the inspection API, the documented hooks, the runner classes and the dataset base class, and neither
  Kedro's server nor its service session. Each release tests 1.6.0 and the newest 1.x. The runner switches Kedro's
  usage reporting off.

### django-kedro:AD-58 — The service follows the estate's pins and plans one move

- **Binds:** all, from Run
- **Prevents:** A stack that the estate cannot build.
- **Rule:** Python 3.14, Django 5.2, psycopg 3 and PostgreSQL 17; a team's own server may be 16 or 17. No
  `django.tasks`. The service moves to Django 6.2 when the estate's pin moves, before April 2028.

### django-kedro:AD-59 — Each service process has an account of its own

- **Binds:** E21, E22, from Run
- **Prevents:** One taken-over process that reads the keys, the Podman socket and the database files of the others.
- **Rule:** The root step makes six accounts without a login, one for each part of [the table](#the-parts) but the
  runner. **A secret stands in a folder that only its own account may read**; other settings stand in one file.
  PostgreSQL listens on a local socket only and maps each account to its role, so the machine holds no database
  password. The gateway's file socket accepts `web` and nobody else, by the caller's account. Release files belong to
  `install` and are read-only to the rest. A test starts a shell as each account and tries every other's folders and
  sockets.

### django-kedro:AD-60 — Everything that crosses a door, a log or a token has a quota, and the disk has a floor

- **Binds:** E01, E04, E16, E19, E21, from Run
- **Prevents:** One run that fills the disk under PostgreSQL and stops every project.
- **Rule:** The gateway counts, and the supervisor counts the log. An administrator can change each value (all
  *proposed*):

| Quota for each run | Default | At the limit |
|---|---|---|
| Rows of one version; bytes of one row | Set by the store trial; 1 MB | The save is refused, and its node fails |
| Dataset versions; kept bytes; kept files | 500; 10 GB; 100,000 | The run is `stopped`, by the quota's name |
| Events; events in one second | 100,000; 100 | `stopped`; the door slows down |
| Relayed connections at once; relayed bytes | 256; 20 GB | The connection is refused; `stopped` |
| Log kept; log written | 100 MB; 1 GB | The middle is cut; `stopped` |
| Files in the workspace | 1,000,000 | `stopped` |
| Reported run: events; events in one second for one token | 100,000; 50 | Refused with a code; the gap shows |

  **The floor:** with less than 10 GB free on the service's disk, the gateway takes no more bytes, the supervisor
  claims nothing, and the console says so; logs, audit events and states still have that space. On the `runs` file
  system there is no claim when the disk limits of all live jobs do not fit.

### django-kedro:AD-61 — Every kept result belongs to one project

- **Binds:** E01, E02, E06, E07, from Run
- **Prevents:** A project that gets another's code by naming its commit, or poisons an environment which another then
  runs with its secrets.
- **Rule:** The supervisor skips a job whose result it holds **for the same project**. The keys: `fetch` by project,
  commit and folder list; `build` by the environment key; `check` by project, archive, image, Kedro configuration,
  values, owner-set variables and client version; `view` by project, archive, image, versions shown and client
  version; `compare` by project, both version digests and tool image. Only an image that an administrator loaded may
  serve several projects, by name.

### django-kedro:AD-62 — Bytes leave a job only through its door, under checked names

- **Binds:** E01, E02, E08, E19, from Run
- **Prevents:** A service process that follows a link or a name that a project chose, while it holds a key.
- **Rule:** No service process reads a job's volume. The runner sends each file over the door: a relative name, a
  size, a time and the bytes. The gateway refuses a name that is absolute, holds `..`, a backslash or a control
  character, or is longer than 1,024 bytes, and stores the bytes under their digest. The runner sends regular files
  only and refuses a dataset whose path is a link. The code archive is one opaque file that only a job unpacks. Only
  an environment takes another way: Podman commits it.

### django-kedro:AD-63 — A comparison is computed in a job

- **Binds:** E07, E08, from Repeat
- **Prevents:** A comparison that cannot say what changed, and a service that opens a project's files.
- **Rule:** The service compares two run records field by field, and two versions by digest; equal digests are equal.
  For the rest, a `compare` job on the tool image gets both versions over its door, with no project code and no
  network, and returns counts: columns added, removed or retyped; rows added, removed and changed, by key columns that
  an owner named, else by position. It reads store rows, and kept files in Parquet, CSV or JSON lines, with DuckDB.
  Any other file is "different, as bytes". Digests with different names, and a pruned or unreadable version, are "not
  comparable".

### django-kedro:AD-64 — An import is an act of a signed-in owner, and no token can do it

- **Binds:** E19, from Run
- **Prevents:** A laptop token that uploads data which then becomes "latest", past ruling 12.
- **Rule:** An import gives a dataset a version whose origin is a person. The operation accepts one way in: a sign-in
  confirmed in the last 10 minutes, by a person with the owner role, in the console or through its API route. The walk
  of django-kedro:AD-4 tests that each kind of token is refused. The audit event names person, dataset, digest and reason. The
  bytes go from `web` to the gateway unopened.

### django-kedro:AD-65 — The service says how it is, how long it keeps things, and when the disk will fill

- **Binds:** E08, E17, E21, from Watch
- **Prevents:** An install that dies of a full disk while every page looks well.
- **Rule:** Each process writes a heartbeat every 5 seconds. One health operation turns heartbeats, free space, the
  oldest queued job, the log's delay and the last backup into `ok`, `degraded` or `down` with a reason, and a monitor
  on the machine reads the word without a sign-in. Logs and events stay as long as their run record, and run records
  and audit events until an administrator sets a period (`E08`); logs may get a shorter one. The page shows the day on
  which each file system reaches its floor at the rate of the last 30 days.

### Decisions for later releases

Each entry holds the contract only. What the first release must keep so that these doors stay open is one row of the
[conventions](#consistency-conventions).

### django-kedro:AD-26 — An orchestrator may execute a whole run, and the record says what that gives up

- **Binds:** E23, E24, from Hand over
- **Prevents:** A Dagster or Airflow run that looks as fixed and as isolated as one the product ran, and two clocks
  that start one pipeline.
- **Rule:** The `executor` protocol has four calls: `submit` takes the fixed request and a **dispatch id** and returns
  the orchestrator's own id; `poll`; `cancel`; `link`. The core checks, fixes, asks for approval and audits before
  `submit`. **The unit is one whole run**: one Dagster op or Airflow task calls the client's `run` command with the
  dispatch id. The client reads the fixed request with a token, loads the pinned versions, cannot save (django-kedro:AD-29), and
  reports. The run page says in a sentence each thing that the part weakens. A replay goes to the product's container.
  A part speaks to its orchestrator over the network and brings none of its libraries into the service. A timer stays
  `on` until the part confirms a schedule on the other side, and is then `handed over`; turning the part off leaves it
  `paused`.
- **Why:** Neither `kedro-dagster` nor `kedro-airflow` passes the product's values to the DAG that it generates.

### django-kedro:AD-36 — A reporting tool reads published views through a role of its own

- **Binds:** E13, from Grow
- **Prevents:** A dashboard that keeps reading after its grant is gone (INV-7).
- **Rule:** Publishing a dataset makes one view for it in a schema named `published`, which the gateway owns. Each
  reader is a PostgreSQL role for one grant holder, made by a command on the machine. Granting or revoking changes the
  right of that role in the same operation. One view holds one dataset, because a materialized view cannot filter rows
  for each reader.

### django-kedro:AD-38 — Meaning is a set of statements, and a proposal waits for a person

- **Binds:** E28, E30, from Show
- **Prevents:** Descriptions in three places, and an agent's guess that reads as fact (INV-28).
- **Rule:** A `metadata` module between `evidence` and `store` keeps **statements**: subject, field, value, origin
  (`project`, `person`, `agent`, `measured`), author, time, and status (`proposed`, `accepted`, `replaced`). An agent
  can only propose; an owner accepts, and both names stay. Relations between terms use a closed list of verbs. The
  fields follow the Open Data Contract Standard, so that a description leaves as one such file. A classification may
  tighten an export and never widens a grant. The estate's `boring-semantic-layer` keeps measures in project code, and
  the check job reports their names.

### django-kedro:AD-39 — A session is one run, one private lake and the time someone looks at it

- **Binds:** E31, from Leave nothing
- **Prevents:** Working data that outlives its purpose in a volume, a table or a backup (INV-29).
- **Rule:** An owner marks a pipeline *keeps no data*, and only the product's container may execute it. Its run gets a
  **session**, whose data lies in one folder that the gateway alone opens (django-kedro:AD-67). The run container ends as always;
  `view` and `export` jobs read through doors of their own. A session ends when its person ends it, after 15 minutes
  without a request, 2 hours after the run, or when the run does not succeed. Then the supervisor removes the
  containers, the gateway deletes the folder, both check that nothing is left, and an audit event says `removed`. The
  repair loop does the same after downtime. Swap and core dumps are off for its containers, and no backup includes a
  session. The page says what "removed" does not cover: disk blocks, a host's snapshot, and a file that somebody took.

### django-kedro:AD-40 — In a session the store dataset writes to DuckDB files in the folder

- **Superseded** by django-kedro:AD-67. It asked each project's lock for `duckdb`, and gave the client a second way to save.

### django-kedro:AD-41 — A run that keeps nothing leaves a receipt that says so

- **Binds:** E31, from Leave nothing
- **Prevents:** A receipt that carries data in disguise, and a promise of replay that nobody can keep.
- **Rule:** The record keeps the fixed request, times, state, sources read, and one ledger row for each dataset with
  the state `removed`: its shape and a fingerprint, or its name alone, as the owner chose. A secret of the install
  keys each fingerprint, so that nobody can test a guess. The run's log goes to an unlogged table that is dropped with
  the session; backups must leave unlogged data out, which `pg_dump` includes unless told. The receipt opens with what
  it cannot do: no replay, no comparison of rows, no "latest".

### django-kedro:AD-42 — An output leaves the session by hand, or waits in a tray for 72 hours at most [ADOPTED]

- **Binds:** E31, from Leave nothing
- **Prevents:** A timed run whose deck nobody ever sees, and an output that quietly becomes a store.
- **Rule:** While a session is open, a person looks at its dashboard or downloads what an exporter made. When a timer
  started the run, the exporter makes the files that the timer names, and the session ends. The files, never the
  working data, wait in a **tray** for whoever may see the project, and go after 72 hours (ruling 21), or sooner if
  the owner says so. The receipt says who fetched them, or that nobody did.

### django-kedro:AD-48 — An agent reaches the product through operations, and Kedro's tools stay on its own side

- **Binds:** E10, E26, from Ask
- **Prevents:** A tool that acts past the permission check, and other parties' servers inside the service.
- **Rule:** The agent door is the only agent server that the service runs, and each of its tools is an operation
  (django-kedro:AD-4). `kedro-mcp`, `kedro-skills` and `vizro-mcp` run beside the agent, in the developer's checkout, and hold no
  right in the product. None of them starts a run or reads a result; that is the gap the agent door fills.

### django-kedro:AD-53 — A project's page is read from stored facts, not written to a file

- **Binds:** E28, from Show
- **Prevents:** Documentation that is older than the last run.
- **Rule:** The page reads the snapshot of the newest commit that ran, the ledger and the accepted statements when
  someone opens it. Each block names its commit, run or author. A copy exists only as an export, with a stamp.

### django-kedro:AD-66 — DuckLake is the second backend, under the one ledger [ADOPTED]

- **Binds:** E13, E15, from Grow
- **Prevents:** Two answers to "which version", and a lake that a run can write.
- **Rule:** The backend `ducklake` implements the five calls of django-kedro:AD-35 inside the gateway: the catalog in PostgreSQL,
  the data in Parquet, DuckDB to read and write. Each project has a lake of its own. A dataset has one table for each
  column descriptor, partitioned by version id, and **a version is the rows that carry its id**. DuckLake keeps
  snapshots too, and nothing reads a version by one. The gateway commits the lake first and the ledger row second, and
  sweeps rows whose ledger row never came. A prune deletes the partition, expires the snapshots and removes the files.
  One writer at a time for each table, because DuckLake aborts an insert that meets a delete. No run, person or tool
  opens a lake: its own guide says that every writer must be trusted and every reader sees all metadata.
- **What must be built:** The research found no Kedro integration. None is needed in a project, which saves through
  its door as before. New are the backend, its sweep and prune, and a move between backends that keeps the digest.
- **DuckDB line:** The service uses DuckDB 2.0, the long-term line, with DuckLake 1.1, no Ibis, and extension files
  that ship in the release, with automatic download off. A project's own DuckDB may be 1.5 or 2.0, since no project
  process opens a lake.
- **Proved first, before `E15`:** write, read and prune one dataset of the reference project. The one table for each
  descriptor falls if opening a lake with 1,000 versions takes over 1 second (*proposed*), if a prune leaves files, or
  if saves at the same moment fail and not only wait.

### django-kedro:AD-67 — A session works in a private lake behind the same door

- **Binds:** E31, from Leave nothing; replaces django-kedro:AD-40
- **Prevents:** A second way to save, rows left behind in PostgreSQL, and two processes that write one database file.
- **Rule:** For a session, the gateway opens a lake whose **catalog is a DuckDB file**, beside its Parquet files in
  the session folder. PostgreSQL is not its catalog, because DuckLake keeps small inserts in the catalog itself. The
  run saves rows and kept files through its door and does not know the difference; later jobs read them the same way.
  So the gateway is the server that ruling 17 mentions, and a project's lock needs no DuckDB. The check job refuses a
  pipeline that writes outside the session, unless the owner allowed that dataset by name. An owner may put the folder
  in memory, inside the run budget.

### django-kedro:AD-68 — A workbook or a deck prints its source in cells and on slides

- **Binds:** E27, from Show
- **Prevents:** A stamp that Office removes, and a deck that a screen reader cannot read.
- **Rule:** The stamp of django-kedro:AD-49 is **printed text** on every sheet and slide. A custom property may repeat it and never
  carries it alone, because Office's Document Inspector removes custom properties, hidden sheets and notes. A detached
  signature over the file's digest goes with the export. The workbook uses XlsxWriter, which only writes, holds little
  in memory and takes text alternatives. The deck uses `python-pptx`, which documents no property for the text
  alternative, so `E27` tests that first. The Markdown deck is the text file and Marp's HTML; Marp's PPTX needs a
  browser and holds pictures of slides. A content credential inside the file (C2PA) is not used: an edited file no
  longer matches it, and the research found no Office program that shows one.

### django-kedro:AD-69 — A catalogue gets what it can read, beside a list of what it drops

- **Binds:** E29, E30, from Show
- **Prevents:** Lineage that arrives and cannot be joined, and a claim that a catalogue holds what it threw away.
- **Rule:** A sender for each catalogue uses the events of django-kedro:AD-37, on a listed host, behind a flag, and knows that
  catalogue's address and batch form: OpenMetadata wants its own path, a token and an `events` object, and reads only
  `COMPLETE` by default; DataHub takes a bare array and stores 26 of 38 standard facets, without run parameters. Each
  event carries the run's address, because the product's record stays the source. `E29` publishes the list of dropped
  fields for each catalogue that it names.

### django-kedro:AD-70 — A dashboard is a live view: one container, one socket, one ticket

- **Binds:** E25, from Show
- **Prevents:** A core that depends on Vizro, and a dashboard that anyone can open.
- **Rule:** The `viewer` protocol gets a second form: a web application of the project, in a container of its own,
  that serves one Unix socket in its door under a path prefix. The runner first places the versions asked for at their
  catalog paths, as in a run. The host name, ticket and policy of django-kedro:AD-52 hold. It ends after 15 minutes without a
  request and counts against the run budget. It learns nothing about who watches: it shows what its project may read.
  Its definition lives in the project's code and never in a form, because a Vizro configuration can name code to
  import. Nothing in the core knows Vizro, whose maintainers said in October 2026 that they are reducing public work.

### django-kedro:AD-71 — A part written by others is a package that an administrator listed

- **Binds:** E32, from Grow
- **Prevents:** Code that loads because someone installed it.
- **Rule:** A package publishes its class under one entry-point group for each protocol. It loads only if an
  administrator has listed it, its flag is on, and its protocol version fits. It is trusted code inside the service,
  and the page says so. It passes the same suite as the product's own parts.

### What changed on 2026-12-24

A builder can skip this table. A decision that is not in it kept its rule and lost words.

| Decision | Changed | Beat, or costs |
|---|---|---|
| django-kedro:AD-2 | Plain processes, not containers of a service image | Service containers, each with a Podman store of its own |
| django-kedro:AD-4 | Ways in and refusal codes joined the registry | Checks in each view, and Django's admin |
| django-kedro:AD-6 | `compare` is a job; no service process unpacks an archive | Reading `git` and locks in the service. Costs a container start for each commit and lock |
| django-kedro:AD-7 | Six seams in the code (ruling 24); packages went to django-kedro:AD-71 | Costs a fork for a part of one's own until `E32` |
| django-kedro:AD-8 | Slots in one id mapping | `--userns=auto`, a stronger wall that copies the image for each mapping; Docker, whose daemon runs as root |
| django-kedro:AD-9 | A file system for jobs, a count of files, the client mount, the exception for `build` | A quota for each job, which needs root while the service runs |
| django-kedro:AD-10 | Rights on folder and socket, low ports | A filtered network, which knows addresses and not names. Costs a relay on a security path, and redirect targets listed one by one |
| django-kedro:AD-11 | The hello is acknowledged | Environment options and Podman's secrets, which stay on the host |
| django-kedro:AD-12 | Which jobs get secrets; what the seal binds | Costs a second entry of secrets, or a command, after a change of hosts |
| django-kedro:AD-13 | No run image; local packages on the import path; a project in the key; how a job becomes an image | Folders on the host, which have no digest. Costs an unpack at each start |
| django-kedro:AD-14 | Paths, and whether the commit holds them, joined the plan | Reading the source, which misses pipelines made by code |
| django-kedro:AD-15 | Carried versions fixed at the claim; grant and hosts checked again there | Fixing all inputs at the queue. Costs inputs that age while a run waits |
| django-kedro:AD-16 | Refuses every difference, with two exceptions | A list of forbidden fields |
| django-kedro:AD-17 | `succeeded` needs the pipeline's end; two times for `lost` | Trusting the pipeline hooks |
| django-kedro:AD-18 | The strip of four | |
| django-kedro:AD-20 | The seal no longer depends on a log line | Costs a wrapper round one private detail of Kedro |
| django-kedro:AD-21 | Rewritten: six classes, two marks, times, markers | A shared folder; "store dataset only", which would change most of 146 path entries |
| django-kedro:AD-22 | Short lane, queue order, caps, carried datasets | A fixed number at once |
| django-kedro:AD-23 | A named log driver with a cap | Python's logging, or a broker first |
| django-kedro:AD-24 | Four streams for each browser | Celery with Redis; WebSockets |
| django-kedro:AD-25 | The timer runs in `web`; the hand-over went to django-kedro:AD-26 | A timer in the supervisor, which may ask no provider; `django-celery-beat` |
| django-kedro:AD-27 | Node ends under Dagster; the `report` scope | Waiting for an official OpenLineage plugin |
| django-kedro:AD-28 | A read-only mount; `verify` is gone | A client baked into kept images. Costs a package that may never gain a dependency |
| django-kedro:AD-30 | Worker processes and limits | A database role for each project; row-level security, on which PostgreSQL refuses `COPY FROM` |
| django-kedro:AD-31 | A success seals every pending version; files keyed by project | One version for each save |
| django-kedro:AD-33 | Rows are arrays; not-a-number, infinities, zero characters and names decided | An object for each row: names repeat, and equal names collide |
| django-kedro:AD-35 | The contract only; DuckLake no longer waits (ruling 20) | A backend that owns its versions |
| django-kedro:AD-37 | Naming, and the `COMPLETE` event | Events from inside the run |
| django-kedro:AD-43 | Offline access; groups read in the background; a second factor for recovery | Claims read once. If the provider is down, people lose access after 5 minutes, and runs go on |
| django-kedro:AD-44 | The right to register (ruling 23) | django-guardian, which the catalog lacks |
| django-kedro:AD-46 | Listed branches (ruling 23); SSH host keys | One service account. Costs the branch's history in each fetch |
| django-kedro:AD-50 | Signed as `ssh-keygen` does; digests by field | A command of our own: Python's standard library has no Ed25519 |
| django-kedro:AD-51 | Agrees with the design; folded layout | A single-page application; Kedro-Viz's React component |
| django-kedro:AD-52 | A host name, not a port; live views went to django-kedro:AD-70 | A second port, which shares cookies. If Kedro-Viz needs browser storage, viewers keep their host's origin and are apart by unguessable paths only |
| django-kedro:AD-54 | A packed environment; two modes (ruling 22) | |
| django-kedro:AD-55 | The backup is encrypted; what a restore loses | Costs a key that someone must store elsewhere |
| django-kedro:AD-56 | The check for old names runs outside the exported folder | Costs a second lock, which steward must accept |
| django-kedro:AD-26, 36, 38, 39, 41, 48, 53 | Moved to later releases and shortened | |
| django-kedro:AD-42 | 72 hours, for whoever may see the project | |
| django-kedro:AD-59 to django-kedro:AD-65 | New: accounts, quotas, caches, names, comparison, import, health | One service account; the container's limits alone; sharing by content; comparing bytes; a token scope for imports |
| django-kedro:AD-66 to django-kedro:AD-71 | New, for later releases | Plain Parquet files under the ledger, which no DuckDB tool opens as tables |

## Consistency conventions

| Concern | Convention |
|---|---|
| Words | The PRD's shared nouns, verbatim: *held*, *package lock*, *Kedro configuration*. New here: *door* (django-kedro:AD-10), *slot* (django-kedro:AD-8), *kept file*, *carried* and *cache* (django-kedro:AD-21), *import* (django-kedro:AD-64), *owner-set variable* (an environment variable that is no secret and stands in the record), *observed* and *reported* (django-kedro:AD-18), *stamp* (django-kedro:AD-49). A *session* is always a run that keeps nothing; a person has a *sign-in* |
| Product name | `[NAME]` in documents and `<name>` in paths until INV-21 is met. No package, table, header or variable carries another party's mark |
| Ids and addresses | Time-ordered UUIDs made in Python, kept through export and restore. Every project, pipeline, parameter, dataset, column, version and run has one stable path, the same in console and API |
| Times | UTC with microseconds in storage and JSON. The console shows the reader's zone and names it |
| Digests | Always `name:hex`, with the name of the method (django-kedro:AD-33) |
| JSON contracts | A schema file, a version field and one owner each ([contract index](#contract-index)). A reader refuses a version it does not know |
| Events | Past tense, `noun.verb`: `node.done`, `version.held`. Numbered from 1 in each run |
| Refusals | One `code` in snake case for each reason, shared by API, console and command line, with a sentence and one next act |
| Changes | One operation is one transaction. A request handler writes rows and calls no other system, with two exceptions: `web` asks the identity provider, within 5 seconds, and streams files to and from the gateway |
| Outside calls | Each has a timeout and happens in a job, in the gateway or at sign-in |
| Project bytes in a browser | The console shows a kept PNG as an image, with its type fixed by the service. Every other kept file is a download, never a page |
| Settings | One module, one file without secrets, one folder of secrets for each account. A missing or example value stops the start |
| Service log | JSON lines through structlog, without values of parameters, secrets or rows |
| Limits | Each has a default, a place where an administrator changes it, and a code that says it was hit |
| Removal | A project is archived and never deleted; a run record goes only by retention |
| Doors kept open for later | The run record has a `dispatch id`; a timer has a state `handed over`; the fixed request says whether the run keeps data; a ledger row can be `removed`, and its location names a backend and that backend's version; every operation lists its ways in, and every audit event says on whose behalf; each protocol has a version number; nobody but the gateway holds a right on the `store` schema |
| Tests | A containment or store claim is tested on a real Podman and a real PostgreSQL, never on a stand-in. A failing suite fails the build |

## Stack

Versions that the estate resolves or that this machine has. The web was not consulted, so nothing here is checked
against today's releases.

| Name | Version | Seen in |
|---|---|---|
| Python; Django; PostgreSQL | 3.14.10; 5.2.19; 17.12 | `pixi.lock` |
| psycopg | 3.2.10, the last build there on libpq 17 | `pixi.lock`, library catalog |
| django-ninja; django-allauth; uvicorn | 1.8.0; 65.23.2; 0.58.0 | `pixi.lock` |
| age; cryptography; openfeature-sdk | 1.3.2; 51.0.1; 0.11.0 | `pixi.lock` |
| APScheduler, trigger classes only; cron-descriptor | 3.11.3; 2.3.21 | `pixi.lock` |
| openlineage-python; cyclonedx-python-lib | 1.56.0; 11.14.0 | `pixi.lock` |
| Graphviz, uv, pixi, in the base image | 14.1.2; 0.14.0; 0.85.0 | `pixi.lock` |
| pixi-pack, for the service environment | 0.7.12 | `pixi.lock` |
| django-structlog; whitenoise; opentelemetry-sdk | 12.0.0; 6.12.0; 1.46.2 | `pixi.lock` |
| DuckDB, in the tool image from Repeat | 2.0.1 | `pixi.lock` |
| htmx, vendored | 2.0.11 | Research of 2026-12-23 |
| Podman; OpenSSH | 5.7.0, the oldest that works comes from the containment trial; the host's own | This machine |
| Kedro, in a project | 1.6.0 to the newest 1.x (1.9.0 today) | `pixi.lock`, research |
| Kedro-Viz, in a project | 12.6.0 | `pixi.lock` |
| Later: DuckLake; XlsxWriter; python-pptx; Vizro in a project | 1.1; 3.2.9; 1.0.2; whatever its lock holds | Research, `pixi.lock` |

**What the design needs and the [library catalog](../../../../../../docs/reference/library-llms-full.md) lacks:** Podman, from
the host's own packages; an entry for django-ninja; htmx as a vendored file; DuckLake and its extension files; and an
accessibility scanner for INV-19, for which axe-core, driven by the catalog's Playwright, is the candidate. A small
middleware sets the content policy until Django 6.2, and `uvicorn` terminates TLS.

## Structural seed and operations

### Deployment

```mermaid
flowchart TB
  subgraph host[One Linux machine]
    W[web: console and API :8443]
    S[supervisor]
    G[gateway: viewer host :8444]
    D[(database: PostgreSQL 17, local socket)]
    F[kept files, archives]
    subgraph run[runs: a file system of its own]
      P[Podman] --> J1[job]
      P --> J2[job]
      I[environment images]
    end
    S --> P
    G --- F
    G ---|door folder| J1
    G ---|door folder| J2
  end
```

A developer's machine and continuous integration run the same archive as an install does. Nothing in `record` or
`store` may assume one machine. The product pays for no outside service; its costs are disk and memory, which the
health page shows. The service writes its own figures to its database, for the OKRs below. OpenTelemetry export is off
until an administrator names a collector.

**When a part is down**

| Down | What still works | What does not |
|---|---|---|
| web | Live runs, their logs and saves | Console, API, timers. The hook loses what it cannot send by the end of its run, and the gap shows |
| supervisor | Console, live containers, the time limit | New runs, cancel, new log lines, disk limits. The page shows its age |
| gateway | Console, logs | Viewers, downloads, saves, loads, relayed connections; the client retries for 10 minutes, then the node fails |
| database | Live containers | Everything else. The console answers 503 |
| service disk at its floor | Reading, logs, audit | Saves, imports and new runs, each with `storage_full` |
| database refuses writes | Live containers until their next save | Everything that writes; `web` shows what it can read and says so |
| `runs` file system full | The service | Live jobs fail at their next write; no claim until space returns |
| git host | Runs of a commit already fetched | New commits |
| identity provider | Runs; the recovery administrator | Sign-in, provider users' timers, and after 5 minutes everyone who signed in through it |

### Folders

```text
src/domains/<name>/
  pixi.toml  pixi.lock  LICENSE  SECURITY.md
  service/src/<name>/     host access record store evidence engine gateway faces
  client/src/<name>_client/  runner hook dataset loader cli kedro_adapter
  contracts/              one schema for each row of the contract index
  images/                 job base, tool image
  install/                installer, units, sample project
  conformance/            one suite for each protocol of an extension point
  tests/                  hostile and sample projects, real Podman and PostgreSQL
```

### Entities

```mermaid
erDiagram
    PROJECT ||--o{ RUN : has
    PROJECT ||--o{ TIMER : has
    PROJECT ||--o{ PROJECT_SECRET : holds
    PROJECT ||--o{ SNAPSHOT : "is described by"
    PROJECT ||--o{ CODE_ARCHIVE : keeps
    PROJECT ||--o{ ENVIRONMENT : keeps
    PROJECT ||--o{ DATASET : owns
    ACCESS_GRANT }o--o| PROJECT : "opens"
    ACCESS_GRANT }o--o| DATASET : "opens"
    RUN ||--|| FIXED_REQUEST : "was asked as"
    FIXED_REQUEST }o--|| CODE_ARCHIVE : names
    FIXED_REQUEST }o--|| ENVIRONMENT : names
    RUN ||--o{ JOB : "is done by"
    RUN ||--o{ RUN_EVENT : records
    RUN ||--o{ LOG_CHUNK : printed
    RUN ||--o{ RUN_INPUT : read
    RUN_INPUT }o--|| DATASET_VERSION : names
    RUN |o--o{ DATASET_VERSION : wrote
    DATASET ||--o{ DATASET_VERSION : has
    DATASET_VERSION ||--o{ VERSION_PART : "arrived in"
    DATASET_VERSION ||--o{ JSON_ROW : holds
    DATASET_VERSION ||--o{ VERSION_FILE : holds
    VERSION_FILE }o--|| STORED_FILE : names
    AUDIT_EVENT }o--o| RUN : "may concern"
```

### How the design meets the OKRs

| OKR | Passable / Good | What meets it | Where the figure comes from |
|---|---|---|---|
| Time to first run (OKR-1) | 60 / 30 min | One archive with the sample project's image inside (django-kedro:AD-54) | The installer's clock, on a clean machine |
| Unaided run (OKR-3); Design tasks passed (OKR-13) | 60% / 80%; 5 / 7 | Form from the snapshot; a next act in every refusal (django-kedro:AD-14, django-kedro:AD-47) | Watched sessions |
| Matching replays (OKR-4) | 95% / 99% | Pinned inputs, image digests, one digest method (django-kedro:AD-15, django-kedro:AD-33). A writer that stamps a date fails by bytes, and the comparison then counts rows (django-kedro:AD-63) | Nightly set |
| Time to a true state (OKR-5) | 5 min / 60 s | A 5-second loop and Podman's own time limit (django-kedro:AD-17) | End time in Podman against the time of the move |
| Reviewer's answers (OKR-6) | 30 / 15 min | First page of the bundle, with the comparison inside (django-kedro:AD-50) | Watched sessions |
| Page time (OKR-7) | 1 s / 500 ms | Lists page by cursor. Only the first page after 5 idle minutes may wait for another system, the provider (django-kedro:AD-43) | Server timing, 95th percentile |
| Log delay (OKR-8) | 3 s / 1 s | 250 ms chunks, then a notification (django-kedro:AD-23, django-kedro:AD-24) | Podman's line time against the time of sending |
| Agent tasks (OKR-9) | 6 / 8 of 10 | Same operations (django-kedro:AD-4) | Scripted trial |
| Estate pipelines (OKR-10) | 3 / 8 of 12 | Six classes of dataset (django-kedro:AD-21), listed hosts (django-kedro:AD-10); see the reference project | Each pipeline here and on the host, against the same answers |
| Runs on record (OKR-11), Started here (OKR-12) | 90% / 98%; 30% / 60% | The hook needs no container (django-kedro:AD-27); the timer (django-kedro:AD-25) | The record |
| From a figure to its run (OKR-14) | 5 / 3 min | A stamp on each export, a day question on each dataset (django-kedro:AD-32, django-kedro:AD-49) | Watched sessions |

Outside teams (OKR-2) waits for the estate's own use (ruling 14).

### Gates before a release

- **Boundaries:** import contracts; the registry walk of django-kedro:AD-4; the hostile project; the accounts test of django-kedro:AD-59; the
  full suite on a network that blocks and logs every unlisted host.
- **Data:** one replay after a newer version exists; the suite of each protocol; a diff of every contract.
- **Operations:** an upgrade from the last release and back; a restore on a clean machine; the load test at the PRD's
  reference load, with four saves at once.
- **People and supply:** the accessibility scan with a keyboard and a screen-reader walk; `osv-scanner`, `bandit` and
  a secret scan; the package list and the signature.

### The reference project

The estate's Kedro project, `src/shared/packages/pyforge-atlas/`, is the first customer (ruling 14). Figures were read
from the tree and the *lock* on 2026-12-24. **It needs no change to a node or a catalog entry to run `seed_gaps`.**

| Dataset of `seed_gaps` | Class (django-kedro:AD-21) | First run | Later runs |
|---|---|---|---|
| `seed_lts_registry`, `seed_cwe_categories`, `seed_spdx_schema` | In the commit: they lie at `../../../../.agents/…`, inside the checkout | Read from the code archive | The same |
| `core_packages_enumerated`, `pypi_conda_mapping`, `vulnerability_cwe_categories`, `pypi_intelligence_enriched` | Kept files that other pipelines write | Pinned from an import | Pinned at the newest version |
| `pypi_endoflife_raw`, `seed_spdx_upstream_list_raw` | Cache, by the owner's mark: they fill themselves during `load`, and `save` raises | Absent, and the record says so | The last good copy, with its time, then fetched again |
| Four `seed_gaps_…_report` files | Kept files that this pipeline writes | One new version each | One new version each |

| Concern | What is there | What it takes |
|---|---|---|
| Settings by the owner | 12 pipelines, 147 datasets. Of the 31 that the default pipeline reads and does not write, 7 are in the commit, 19 cache what they fetch, and 5 come from outside with no path | Two *cache* marks for `seed_gaps`, 19 for the default pipeline; *carried* for the incremental tables, the snapshot history and the refreshed stores. Nothing makes `query_plane_estate_source`: it needs an import |
| Time of files | Stores judge freshness by modification time, and write `….staleness.json` beside themselves | The times and markers of django-kedro:AD-21 |
| Environment | One lock at the repository root; 485 packages, 4 of them local, 2.1 GB unpacked; Kedro 1.6.0 | Local packages on the import path (django-kedro:AD-13). Its code finds the project folder from its own path, which works there and not when installed. One new lock a week would add about 110 GB of images a year |
| Code | 31,347 files, 345 MB; pipelines read `.agents/…/data`, `recipes/`, sibling packages and the estate's flag file, without which its live sources stay off | An owner lists the folders, about 8 MB for `seed_gaps` |
| Addresses | 35, each with a variable that overrides it | Each host on the project's list, two for `seed_gaps`. A source that fails returns its last copy or nothing, and the run succeeds, so the run page lists what was not reachable |
| Values from a form | One, `cross_channel`, changes a `url`; five change paths in the workspace | The owner names that one field (django-kedro:AD-16) |
| Credentials | 8 names, all resolved before any pipeline runs | Secrets for the ones in use, empty entries for the rest (django-kedro:AD-12) |
| Runs started elsewhere | Terminal, agent tools, a weekly job; a Dagster translation that nothing found starts | **The one change to the project:** the client package in its lock and its settings (`E16`) |

**What does not run here as it is.** The refresh of the vulnerability store starts a second pixi environment with a
command of its own, which no job has. The store then keeps its last good copy, and a run on the host, reported by the
hook, must refresh it, or its packages join the project's environment. That is the keeper's choice.

### What must be proved first

**No trial places by hand what the design says the product does.** So the first code is the **thin path**: the root
step, the supervisor, one door with the relay, the client's runner, and a command that signs in and calls operations,
with no console. The trials run on it, on three hosts: the estate's workstation (Ubuntu 26.04, Podman 5.7.0); a
virtual machine of 4 processors and 16 GB with the same system, set up by the root step; and one that enforces
SELinux. Nothing else is built before the first two trials are read; the row on Kedro-Viz waits for `E02`. Bars marked
*proposed* are this document's.

**The containment trial**, before release Run. A hostile project runs beside an honest one, with the supervisor alive,
then stopped for 60 seconds.

| What is tried or measured | Falls if it succeeds, or misses the bar | Then |
|---|---|---|
| Read a service account's files, keys or sockets, from a job or from a shell as `web`, `gateway` or `runs` | django-kedro:AD-59 | A container for each part, mounting only its own |
| Reach another job's process, door or workspace | django-kedro:AD-8 | A fixed id range for each slot, then a virtual machine for each run |
| Reach an unlisted host or a private address, also by a name that changes its answer | django-kedro:AD-10 | A filtered network joins the relay |
| Outlive the time limit, raise a limit, ignore the stop | django-kedro:AD-9 | A watchdog in the `runs` account |
| Stop the honest run's saves by filling the disk at full speed, with bytes or with empty files | django-kedro:AD-9 | A quota for each workspace, set in the root step |
| Stop the honest run by flooding the door, or lose its log lines by printing 10 GB while the supervisor is down | django-kedro:AD-60, django-kedro:AD-23 | Limits for each connection in the kernel; a log driver of our own |
| Send a file named `../x`, or a link to `/etc/passwd` | django-kedro:AD-62 | The runner sends numbers, and the plan holds the names |
| Get the other project's code by naming its commit, or its environment by copying its lock | django-kedro:AD-61 | Nothing is kept between jobs |
| From a Kedro-Viz page, read or set the console's cookie, call the console, load an outside font | django-kedro:AD-52 | Viewers off by default |
| Bar: the 2.1 GB environment starts in the 20th slot within 10 seconds of the first, with one copy on disk (*proposed*) | django-kedro:AD-8 | Environments as read-only volumes that no slot owns |
| Bar: the Podman socket and a door open across accounts, also under SELinux | django-kedro:AD-8, django-kedro:AD-10 | A policy file in the installer, or those hosts wait |

**The reference run**, before release Run. `seed_gaps` goes from `request_run` to a closed record on the 16 GB
machine: fetch, build, check, import of its four files through the operation of django-kedro:AD-64, claim, run, versions, record.
Its outputs are compared with a run on the host against the same recorded answers. Then it runs again, with one source
cut off; with Kedro's logger set to `WARNING`; and 20 times warm, with five times for each run: claimed, created,
acknowledged, project loaded, first node.

| If this happens | This falls | Then |
|---|---|---|
| A dataset fits no class, or needs a change of its catalog entry | django-kedro:AD-21 | Another class, or the PRD's target of no changed line |
| The second run does not find the last good copies, or a store judges them fresh by a wrong time | django-kedro:AD-21 | Whole folders are carried, not datasets |
| A version is missing after a success with logging turned down | django-kedro:AD-20, django-kedro:AD-31 | Seal at the end only |
| The project fails with its packages on the import path | django-kedro:AD-13 | Local packages are installed, in a layer above |
| Outputs differ for a reason other than the sources | django-kedro:AD-15 | What shaped them joins the fixed request |
| From claim to first node takes over 10 seconds at the 95th percentile (*proposed*) | django-kedro:AD-11 | Warm containers that wait for a spec. Over 60 seconds, ruling 10 goes back to the operator |

**The store trial**, before `E04`. A mixed-type table of 10,000, 100,000 and 1,000,000 rows is saved and loaded from
an ordinary and a generator node, under all three of Kedro's runners, alone and four at once. Its columns hold
not-a-number, infinities and missing values. Then one case at a time: the gateway killed in the middle of a save; a
node that calls `sys.exit(0)`; two runs that carry one dataset, both requested before the first ends; a replay after a
newer version exists.

| If this happens | This falls | Then |
|---|---|---|
| Fewer than 20,000 rows a second for one save, or for four together (*proposed*) | django-kedro:AD-30 | A faster wire form, or `E15` moves before `E07` |
| Rows take over 3 times the space of a typed table (*proposed*) | django-kedro:AD-33, django-kedro:AD-35 | JSONB keeps a low size limit |
| The carried dataset holds only one of the two additions | django-kedro:AD-15, django-kedro:AD-22 | A request waits while a writer is unfinished |
| A run that ended early reads as `succeeded` | django-kedro:AD-17 | The service counts ended nodes against the plan |
| A value comes back changed | django-kedro:AD-33 | That type leaves the list |

## Contract index

Each file is to be written by its owning epic under `src/domains/<name>/contracts/`. None exists yet.

| Contract | Owning epic | Planned file |
|---|---|---|
| Operations: grant, ways in, flag, codes, audit type (django-kedro:AD-4), generated | E22, then every epic | `operations.json` |
| Public API (django-kedro:AD-47), generated | E22, then every epic | `openapi.json` |
| Job spec (django-kedro:AD-11) | E01 | `job-spec.schema.json` |
| Fixed request, request digest, and what the claim adds (django-kedro:AD-15) | E01 | `fixed-request.schema.json` |
| Environment key and image labels, which a packed environment must match (django-kedro:AD-13) | E01, used by E06 | `environment-key.md` |
| Snapshot and plan (django-kedro:AD-14) | E01; parameters by E03 | `snapshot.schema.json`, `plan.schema.json` |
| Run events and run record (django-kedro:AD-18, django-kedro:AD-20, django-kedro:AD-27) | E01 and E16; node states by E02 | `run-event.schema.json`, `run-record.schema.json` |
| Door protocol: hello, events, load, save, files, relay, quotas (django-kedro:AD-10, django-kedro:AD-60, django-kedro:AD-62) | E01; files by E19; rows by E04 | `door.openapi.json` |
| Column descriptor and canonical rows (django-kedro:AD-33) | E04 | `columns.schema.json` |
| Four protocols of the extension points (django-kedro:AD-7) | `backend` E19, `executor` E01, `viewer` E02, `exporter` E08 | one Python protocol each |
| Comparison result (django-kedro:AD-63) | E07 | `comparison.schema.json` |
| Export document and stamp (django-kedro:AD-49), bundle layout (django-kedro:AD-50) | E08 | `export-document.schema.json`, `bundle.md` |

## Capability map

Every epic also keeps django-kedro:AD-1 to django-kedro:AD-6, django-kedro:AD-18, django-kedro:AD-45, django-kedro:AD-47, django-kedro:AD-51 and django-kedro:AD-56 to django-kedro:AD-58, and uses `access`, `record` and
`faces`.

| Epic | Lives in | Governed by |
|---|---|---|
| **Release Run** | | |
| E22 Bring the service up and sign in | `install/`, `host`, `access` | django-kedro:AD-8, django-kedro:AD-43, django-kedro:AD-44, django-kedro:AD-52, django-kedro:AD-54, django-kedro:AD-59 |
| E01 Run a pipeline from a page | `engine`, `gateway`, `record`, `client` | django-kedro:AD-7 to django-kedro:AD-15, django-kedro:AD-17, django-kedro:AD-21 to django-kedro:AD-24, django-kedro:AD-28, django-kedro:AD-44, django-kedro:AD-46, django-kedro:AD-60 to django-kedro:AD-62 |
| E16 Record a run started elsewhere | `client`, `record` | django-kedro:AD-20, django-kedro:AD-27 to django-kedro:AD-29, django-kedro:AD-60 |
| E19 Keep the files a run reads and writes | `store`, `gateway`, `client` | django-kedro:AD-7, django-kedro:AD-10, django-kedro:AD-14, django-kedro:AD-15, django-kedro:AD-19 to django-kedro:AD-22, django-kedro:AD-28, django-kedro:AD-30 to django-kedro:AD-32, django-kedro:AD-34, django-kedro:AD-35, django-kedro:AD-60, django-kedro:AD-62, django-kedro:AD-64 |
| **Release Watch** | | |
| E02 Watch a run as it happens | `faces`, `record`, `gateway` | django-kedro:AD-7, django-kedro:AD-9, django-kedro:AD-14, django-kedro:AD-20, django-kedro:AD-23, django-kedro:AD-24, django-kedro:AD-27, django-kedro:AD-52, django-kedro:AD-61, django-kedro:AD-62 |
| E03 Start a run from a typed form | `faces`, `record` | django-kedro:AD-14 to django-kedro:AD-16 |
| E20 Use a project's secrets | `engine`, `access` | django-kedro:AD-10 to django-kedro:AD-12, django-kedro:AD-46 |
| E18 Start a pipeline on a timer | `engine`, run by `web` | django-kedro:AD-16, django-kedro:AD-25, django-kedro:AD-43 |
| E21 Upgrade, back up and restore | `install/`, `host` | django-kedro:AD-55, django-kedro:AD-59, django-kedro:AD-60, django-kedro:AD-65 |
| **Release Repeat** | | |
| E04 Keep every dataset version | `store`, `gateway`, `client` | django-kedro:AD-7, django-kedro:AD-15, django-kedro:AD-19 to django-kedro:AD-22, django-kedro:AD-24, django-kedro:AD-28 to django-kedro:AD-35, django-kedro:AD-44, django-kedro:AD-60 |
| E05 Give each person the access they need | `access` | django-kedro:AD-12, django-kedro:AD-43, django-kedro:AD-44, django-kedro:AD-46 |
| E07 Replay a run and see what changed | `engine`, `store` | django-kedro:AD-9, django-kedro:AD-11 to django-kedro:AD-13, django-kedro:AD-15 to django-kedro:AD-17, django-kedro:AD-19, django-kedro:AD-21, django-kedro:AD-22, django-kedro:AD-30 to django-kedro:AD-34, django-kedro:AD-37, django-kedro:AD-61, django-kedro:AD-63 |
| E17 See and switch the parts | `access`, `faces`, `conformance/` | django-kedro:AD-7, django-kedro:AD-65 |
| **Release Prove** | | |
| E08 Export a run as evidence | `evidence` | django-kedro:AD-7, django-kedro:AD-9, django-kedro:AD-13, django-kedro:AD-15, django-kedro:AD-23, django-kedro:AD-31, django-kedro:AD-33, django-kedro:AD-37, django-kedro:AD-49, django-kedro:AD-50, django-kedro:AD-62, django-kedro:AD-63, django-kedro:AD-65 |
| E06 Install on one machine, with or without the internet | `install/` | django-kedro:AD-13, django-kedro:AD-54, django-kedro:AD-61 |
| **Later releases** | | |
| E09 Approve a run | `record`, `faces` | django-kedro:AD-15, django-kedro:AD-43, django-kedro:AD-50 |
| E10 Agent door | `faces` | django-kedro:AD-43, django-kedro:AD-48 |
| E26 One agent, end to end | `faces` | django-kedro:AD-48 |
| E27 Workbook and decks | `evidence` | django-kedro:AD-49, django-kedro:AD-68 |
| E28 Project page | `faces`, `metadata` | django-kedro:AD-38, django-kedro:AD-53 |
| E29 Lineage | `evidence` | django-kedro:AD-37, django-kedro:AD-69 |
| E25 Dashboards | `gateway`, `engine` | django-kedro:AD-52, django-kedro:AD-70 |
| E31 Runs that keep no data | `gateway`, `engine` | django-kedro:AD-39, django-kedro:AD-41, django-kedro:AD-42, django-kedro:AD-67 |
| E23 Dagster | `engine` | django-kedro:AD-26 |
| E24 Airflow | `engine` | django-kedro:AD-26 |
| E15 DuckLake | `store`, `gateway` | django-kedro:AD-35, django-kedro:AD-66 |
| E13 Reporting tools | `store`, `gateway` | django-kedro:AD-36, django-kedro:AD-66 |
| E30 Meaning | `metadata`, `evidence` | django-kedro:AD-38, django-kedro:AD-69 |
| E11 Cluster | `engine`, `install/` | Its own executor behind the four calls of django-kedro:AD-26, designed in `E11` |
| E32 Parts by others | `access`, `conformance/` | django-kedro:AD-71 |
| E12 Templates | `engine`, `faces` | django-kedro:AD-46 |
| E14 Template updates | `engine`, `faces` | As E12 |

## Explicitly deferred decisions

| Deferred | Owner | Decide when |
|---|---|---|
| Which fields of a catalog entry count as its path; two entries that share one path | E19 | The reference run ends |
| How the runner finds the source folder of a local package | E01 | The reference run ends |
| A credential for a private package index in a build | E20 | The first project whose lock names one |
| A project secret that is a file | E20 | The first catalog credential that needs one |
| Listed hosts with a wildcard | E01 | The reference run meets one |
| Oldest Podman version and tested hosts | E22 | The containment trial ends |
| Which private detail of Kedro's runner marks a node as done | E02 | The store trial ends |
| The sandbox policy with Kedro-Viz | E02 | Its spike |
| Lock formats beyond `uv.lock` and `pixi.lock` | E01 | A named team brings one |
| Closed list of logical types; polars beside pandas; an index that is not a range; sizes at which rows warn and refuse; partitions of the row table | E04 | The store trial ends |
| The fingerprint of a file read outside the store | E08 | Before `E07` compares runs |
| How an administrator blanks a value inside a record (django-kedro:AD-50 leaves room for it) | E08 | Counsel has answered the PRD's row on personal data |
| Role names beyond viewer, runner, owner | E05 | `E05` is sliced |
| Mapping of run states to task states; an agent's own identity | E10 | `E10` is taken up |
| The door without a shared host: a token, a registry, a second supervisor | E11 | `E11` is taken up |
| How a timer's schedule is made in Dagster or Airflow; tested versions | E23 | `E23` is taken up |
| Verbs between terms | E30 | `E30` is taken up |

## Open questions

| Question | The design assumes | Who answers | Needed by |
|---|---|---|---|
| Are six accounts at install acceptable, where ruling 22 speaks of one for runs? (django-kedro:AD-59) | Yes, in the one root step | Operator | E22 |
| Can an install give viewers a host name of their own? (django-kedro:AD-52) | Yes; with one name the viewer is a download | Operator | E02 |
| May a script of an owner import files, with a token made for that alone? (django-kedro:AD-64) | No: a signed-in person only | Operator | E19 |
| Is the thin path, with its three trials, the first work, before `E22` is sliced further? | Yes | Product manager | The Spec |
| Who runs the two virtual machines, and may the estate's continuous integration use them? | The owner of `E01`, on the workstation | Steward | The trials |
| May the product's folder have its own lock? (django-kedro:AD-56) | Yes | Steward | E22 |
| Does the estate's identity provider give this service offline access? (django-kedro:AD-43) | Yes | Steward | E05 |
| Which DuckDB does the reference project keep? Its lock pairs Ibis 12.0.0 with DuckDB 2.0.1, and the research found one call that breaks; the project's source does not name that call | Its own choice; the store does not depend on it | Keeper of the project | The reference run |
| Who refreshes the vulnerability store of the reference project? | A run on the host, reported | Keeper of the project | OKR-10 at Excellent |
| May a receipt show row counts and fingerprints of data that was not kept? (django-kedro:AD-41) | Yes, or the name alone if the owner chose so | Operator | E31 |
| Is SELinux on the first hosts outside the estate? | Not known | Product manager | E06 |

## Assumptions

Nobody has confirmed these. Each stands until the person named above, or the epic's owner, changes it.

- **The reference project** is `pyforge-atlas`: rulings name "the estate's own Kedro work", and no other Kedro project
  was found in this repository.
- **django-kedro:AD-59, django-kedro:AD-64, django-kedro:AD-52:** six accounts, imports by signed-in people only, and a second host name.
- **Every value marked *proposed***, and these: the loops of 5 seconds, 3 GB for the service and 1 GB for short jobs,
  10 GB of free disk, 15 idle minutes and 2 hours for a session, a beat of 30 seconds and 3 minutes to `lost`, 10
  minutes of retry, 15 minutes for a ticket, 4 of 5 minutes for groups.
- **General knowledge that no input states, for a trial or a first spike to check.** Podman: images re-owned for each
  id mapping, what its log file does at the cap, one account's socket opened by another through a group, a committed
  container as an environment, storage on a file system of its own (django-kedro:AD-8, django-kedro:AD-9, django-kedro:AD-13, django-kedro:AD-23, django-kedro:AD-59). PostgreSQL:
  accounts mapped to roles on a local socket, unlogged tables, notifications (django-kedro:AD-24, django-kedro:AD-41, django-kedro:AD-59). Browsers: about
  six connections to one host, one lock across tabs, `localhost` and `127.0.0.1` as two hosts for cookies (django-kedro:AD-24,
  django-kedro:AD-52). Git hosts: a commit served by its id from outside every branch (django-kedro:AD-46). `ssh-keygen -Y` as a common tool
  (django-kedro:AD-50, django-kedro:AD-54). `systemd` rights for a group (django-kedro:AD-54). APScheduler's trigger classes used alone (django-kedro:AD-25). DuckLake:
  tables partitioned by a column, and a prune that is a delete (django-kedro:AD-66).
- **Kedro-Viz** as a build of one commit, not a live server, is enough for people (django-kedro:AD-52).

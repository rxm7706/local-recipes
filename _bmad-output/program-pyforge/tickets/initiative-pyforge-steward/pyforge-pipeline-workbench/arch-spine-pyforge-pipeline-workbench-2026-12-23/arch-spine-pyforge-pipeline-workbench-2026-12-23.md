---
title: "PyForge Pipeline Workbench: the spine under E01 to E33"
template: arch-spine
label: "Architecture Spine"
version: 1.7.0
category: delivery
status: draft
created: "2026-12-23"
updated: "2026-12-25"
sources:
  - docs/dreams/pyforge-pipeline-workbench.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md
  - docs/reference/library-llms-full.md
  - "src/platform/ and src/shared/packages/django-pyforge/ (prior art, read only)"
  - "src/shared/packages/pyforge-atlas/ (the reference project, read only)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md
  - docs/dreams/pyforge-unifying-strategy.md
  - "the operator's storage specification, kedro-pg-jsonb version 2.1, 2026-12-10 (not in this tree)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t9-storage-backends.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t11-vizro-integration.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t13-data-product-features.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t12-estate-prior-art.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-prd-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-architecture-2026-12-24.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-egm-staged-2026-12-24.md
  - .claude/docs/kedro-knowledge-base.md
  - .claude/docs/kedro-ecosystem-knowledge-base.md
  - .claude/docs/kedro-viz-knowledge-base.md
---

# PyForge Pipeline Workbench: the spine under E01 to E33

The product's name in a title and on a page is PyForge Pipeline Workbench (ruling 68). Its folder, the service's package
and the command that a person types are `pyforge-pipeline-workbench` (rulings 65 to 67). The client's package is
`pyforge-pipeline-workbench-client`, and the command comes with it (ruling 71). The two packages are imported as
`pyforge_pipeline_workbench` and `pyforge_pipeline_workbench_client` (ruling 71).

**What it is.** One open-source service that a team installs on one Linux machine. It starts the team's Kedro pipelines
from a page, an API or a timer, and runs each one sealed off from the service. It keeps what a run read and wrote, and a
record of the run that another person can check. Nothing of it is built. This document fixes what several epics share,
so that each epic can be built by itself.

"The first release" means the PRD's four releases, in this order: Run, Watch, Repeat and Prove. The later releases are,
in the order that the PRD recommends, Ask, Show, Leave nothing, Hand over, Grow and Start. [The
PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#scope-and-non-goals) says which epics each one holds.

**What binds a builder of the first release:**

- the order of work: until the containment trial and the reference run are read, nobody builds anything but the [thin
  path](#what-must-be-proved-first) and `E16`;
- [Design paradigm](#design-paradigm-and-boundaries) and [Invariants and decisions](#invariants-and-decisions);
- the [conventions](#consistency-conventions), the versions in [Stack](#stack), the [folders](#folders) and the
  [contract index](#contract-index);
- the [gates before a release](#gates-before-a-release).

Each decision names the epics that it binds and the release from which it holds. The [capability map](#capability-map)
lists the decisions of each epic, `E01` to `E33`. The other sections are for whoever plans, tests or reviews.

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants): the problem, goals and non-goals, words,
  rulings, where this document differs from the design, what the storage specification becomes
- [Coupling radar](#coupling-radar): signals that cross epics
- [Design paradigm and boundaries](#design-paradigm-and-boundaries): components and accounts, extension points, what
  must be set up before a run, a run end to end, run states, repair, threat model
- [AI and probabilistic boundaries](#ai-and-probabilistic-boundaries): what the agent door inherits
- [Invariants and decisions](#invariants-and-decisions): the decisions of the first release
- [Decisions for later releases](#decisions-for-later-releases): notes for whoever takes one up
- [Alternatives considered](#alternatives-considered): what each choice beat and what it costs, two options that were
  weighed again and what was ruled, what waits for a measurement
- [Consistency conventions](#consistency-conventions): names, formats, rules that hold everywhere
- [Stack](#stack): versions, and what the estate's catalog lacks
- [Structural seed and operations](#structural-seed-and-operations): install, what works when a component is down,
  capacity, folders, entities, OKR bounds, gates, the reference project, what must be proved first
- [Contract index](#contract-index): shared contracts and their owners
- [Capability map](#capability-map): each epic, its modules, its decisions
- [Explicitly deferred decisions](#explicitly-deferred-decisions): what waits, for whom, until when
- [Open questions](#open-questions)
- [Assumptions](#assumptions)

## Context and inherited invariants

This spine serves the team that builds the first release and whoever slices it into stories. It implements the
[PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md) under the
[Dream](../../../../../../docs/dreams/pyforge-pipeline-workbench.md), beside the
[design](../ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md). The product is the unit `pyforge-pipeline-workbench` of
[steward's initiative ticket](../../initiative-pyforge-steward.md), where its requirements stand as `DJKDRO-CAP-n`. The
PRD's invariants (`INV-1` to `INV-31`), OKRs, shared nouns and epic lines hold as written. One row, on the design, is
left in [Where this document differs](#where-this-document-differs-from-its-neighbours). `E01.3` means line 3 of `E01`
in the PRD.

### Problem, goals and non-goals

**Problem.** Only the person who started a Kedro run from a terminal knows its code, settings and input data, so nobody
else can see it, repeat it or explain it later
([PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#problem-and-users)).

**Goals of this design:**

- Run code that nobody vouches for on the service's own machine, keep the two apart, and end each run in a true state
  whatever its code does (INV-1, INV-4, INV-5, INV-6).
- Fix what a run depends on before it starts, name what cannot be fixed, and keep each dataset version in a ledger that
  project code cannot write (INV-2, INV-3, INV-13, INV-14).
- Say of each fact whether the service saw it or was told, so that a reviewer can judge a run from one file (INV-24,
  OKR-6).
- Let one person install it on one machine and keep it up (OKR-1, `E21`).

**Not goals:**

- What the PRD [turns down](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#never), such as an
  orchestrator, a fork of Kedro or a hosted service.
- More than one machine before `E11`. There is no second machine to take over, so while this one is down the service is
  down.
- A wall against a flaw in the Linux kernel, against an owner who misuses their own project, or, in the first release,
  against whoever has taken over a component of the service (ruling 41). The [whole
  list](#what-this-design-does-not-protect-against) is published with the install guide.
- The same result from a replay. A replay starts from the same ingredients, and the PRD promises no more.

### Words this document uses

The PRD's [shared nouns](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#shared-nouns-and-seams) hold
here. These words are added, or have more than one meaning elsewhere:

| Word | Here it means |
|---|---|
| **Operator, estate, steward** | The person who commissioned the product; that person's repositories and the machine that runs them; the estate's work area for provisioning and deployment, which carries this plan |
| **Keeper of the reference project** | Whoever answers for `pyforge-atlas` in the estate |
| **Platform host** | The estate's existing web platform, `src/platform/` |
| **Concept** | An earlier private proof of this idea. Nothing of it is carried over (INV-23) |
| **Administrator** | A person who holds the administrator role on the install, which gives no grant on a project (pyforge-pipeline-workbench:AD-44). The installer makes the first one, who is also the *recovery administrator*: the one local account that can still sign in when the identity provider is away. The *machine's administrator* is whoever has root, and needs no account here |
| **Viewer, runner, owner** | The three roles on a project (`E05`, line 4). The person is written "someone with the runner role"; *runner* alone is the product's program inside a container, and *Kedro's runner* is a class of Kedro. An *owner* is a project's owner; the owner of an epic is written out |
| **Component** | One process or account of the service, a row of [this table](#components-and-accounts). A **part** is what stands behind an extension point, as in the PRD |
| **Record** | All that is kept about one run: its fixed request, states, events and log, each fact marked (pyforge-pipeline-workbench:AD-18) |
| **Ledger** | The rows that say which versions of which datasets exist, who made each and where its data is: the tables `dataset` and `dataset_version` (pyforge-pipeline-workbench:AD-31) |
| **Store** | The ledger with the data under it, rows and files. The reference project's own data stores are written "the project's stores" |
| **To claim** | To take a queued run in order to start it ([run states](#run-states)) |
| **To seal** | A secret is sealed when it is encrypted (pyforge-pipeline-workbench:AD-12). A version is sealed when it becomes *held* (pyforge-pipeline-workbench:AD-31). A container has a sealed shape (pyforge-pipeline-workbench:AD-9). The text names the thing each time |
| **Door, slot** | A job's one socket (pyforge-pipeline-workbench:AD-10), and a job's number among those that run at once, with user ids of its own (pyforge-pipeline-workbench:AD-8). The agent door is the server of `E10`, and the design's slots are places on a page |

**The states of a dataset version** are the PRD's: *pending* while its run may still fail; *held* once its node or its
run has ended well; *pruned* when its data is gone and its ledger row stays; *unpinned* when the store was only told
where the data is; *removed* after a run that keeps no data (pyforge-pipeline-workbench:AD-21, pyforge-pipeline-workbench:AD-31, pyforge-pipeline-workbench:AD-34,
pyforge-pipeline-workbench:AD-41).

**Settled by the operator,** with the number of the Dream's ruling:

- **Runs:** project code is untrusted, and each run has a container of its own (ruling 10), which the operator kept over
  a virtual machine after a second comparison (rulings 37 and 40). A run uses only branches that the project lists, and
  registering a project is a granted right (ruling 23). From `E05` on an owner can block one commit (ruling 42). Only an
  owner may change a project's repository address (ruling 44).
- **First release:** four stages, Run, Watch, Repeat and Prove, in this order (ruling 25). They hold the PRD's `E01` to
  `E08` as first drafted, with the reporting hook (ruling 11), which sends small events of the product's own (ruling
  50), a timer (ruling 18), kept files (ruling 19) and a flag for each part (ruling 24). The PRD has since [split some
  of these](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#epic-map), so the stages also hold `E16` to
  `E22`. Dataset rows in PostgreSQL stay in Repeat (ruling 27). The page that shows the parts waits (ruling 28), and
  there is one local account (ruling 29). The product keeps its own run engine; the estate's Dagster translation neither
  replaces it nor comes before it (rulings 37 and 39).
- **Order of work:** `E16`, with the sign-in and registration that it needs, is built beside the trials (ruling 30). The
  size above which Run is cut comes with the estimate for Run (ruling 36). The thin path and the four epics of Run are
  sliced into Stories before the trials are read, and a trial's result may rewrite a Story (ruling 55). The trials run
  by hand on the estate's workstation and on a local virtual machine (rulings 48 and 59).
- **A component that somebody has taken over:** the first release does not protect secrets and records from it. The
  operator decides again before the product is offered to an outside team (ruling 41).
- **Store:** JSONB first and DuckLake second, under one ledger (rulings 6 and 20). A run outside the product loads and
  does not save (ruling 12). A pipeline may keep no data, and its output may wait 72 hours (rulings 17 and 21).
- **Parts:** seams in the first release, packages by others later (rulings 15 and 24). Exports, lineage and metadata
  belong to the product (ruling 16). Every capability is tested with its flag on and off, by a fixture of the product's
  own (ruling 54).
- **Install and home:** root and six accounts at install, or a trial that is labelled weaker (rulings 22 and 34), and
  root again for four things (ruling 52, pyforge-pipeline-workbench:AD-54). The product is built in this repository, in one folder
  with a lock of its own (rulings 49 and 57). It gets no repository of its own (ruling 60), and the folder moves to the
  foundry later, as it is (ruling 64, pyforge-pipeline-workbench:AD-56). The product stands alone from the estate's platform host
  (ruling 31). Apache-2.0 (ruling 13). Steward carries the plan, with no tier for products (rulings 9 and 61), and the
  estate's own Kedro work, `pyforge-atlas`, is the first customer (rulings 14 and 51).

| Constraint of the Dream | Lands in |
|---|---|
| "The web process never imports Kedro and never executes project code"; the [unifying strategy](../../../../../../docs/dreams/pyforge-unifying-strategy.md) says it too | pyforge-pipeline-workbench:AD-6, pyforge-pipeline-workbench:AD-52 |
| "A run cannot start until its commit, its environment lock and its parameters are fixed" | pyforge-pipeline-workbench:AD-15 |
| "Every feature is in the open-source edition"; "No file, credential or commit of the concept repository" | pyforge-pipeline-workbench:AD-56 |
| "The product's name holds no other party's mark" | [Conventions](#consistency-conventions) |
| "It follows the estate's rules" | pyforge-pipeline-workbench:AD-5, pyforge-pipeline-workbench:AD-56, pyforge-pipeline-workbench:AD-58 |

### Where this document differs from its neighbours

This table holds the differences that are known. Its one row is on the design, version 1.5.0: this document and the
design count the same parts in different ways, so nobody has to settle it. No row on the PRD, version 1.15.0, is left
since the operator ruled on the uses of root (ruling 52). A rule that this document has and the PRD does not name is no
row here; the record of the staged review [lists those that the review
found](../reviews/review-egm-staged-2026-12-24.md#the-prd-catch-up-2026-12-25).

| Line | This document | Why |
|---|---|---|
| Design, five slots | They map to the six points ([table](#extension-points)) | The export button is not a slot in the design |

### What the storage specification becomes

The specification is the operator's and is not in this tree. The number in brackets is the number of its requirement.
The PRD carries seven of the eight under `E04`, and the sixth under `E13`.

| Part of the specification | Verdict | In this design |
|---|---|---|
| Fixed tables, no schema change for a new dataset (requirement 1) | Kept | pyforge-pipeline-workbench:AD-31 |
| Chunked `COPY` in one transaction (2) | Kept, moved | The gateway runs it, once for each save (pyforge-pipeline-workbench:AD-30) |
| Run, commit, count and tags with each save (3) | Kept, widened | The commit comes from the fixed request. A version has an id of its own |
| Latest, all, by tags, one exact version (4) | Kept, redefined | "Latest" has one meaning (pyforge-pipeline-workbench:AD-32) |
| Keep the last N with the same tags (5) | Kept, changed | The rows go and the ledger row stays (pyforge-pipeline-workbench:AD-34) |
| Typed views and blue-green materialized views (6) | Held for `E13` | The swap stays: the store builds the new view beside the old one and puts it in its place in one step (pyforge-pipeline-workbench:AD-36) |
| Shared, fork-safe connection pool (7) | Changed | A run has no database connection. The pool idea moves to the client's connection to its door |
| `init-db`, `list-runs`, `prune` (8) | Changed | The installer migrates. Listing and pruning go through the API, so grants and audit apply |
| Database credentials and `project_name` in the catalog | Dropped | The door or the token says who the project is |
| One JSON object for each row, keyed by column name; `to_json`; a GIN index | Changed | One JSON array for each row, with the names and types in the ledger (pyforge-pipeline-workbench:AD-33), and no index until `E04` measures a need |

## Coupling radar

Swept from the "Saved for this epic" lines of `E01` to `E33`. `E33` adds no signal: its site is static pages about the
product, and the service does not serve it.

| Signal | Where it shows | Settled by |
|---|---|---|
| Project content must run somewhere that is not the service | E01.3, E02.6, E07.4, E12.3, E27.4 | One job table, one sealed shape (pyforge-pipeline-workbench:AD-6, pyforge-pipeline-workbench:AD-9) |
| Whatever a job sends out can be too much, misnamed or false | E01.18, E19.1, E20.7, INV-24 | One door, quotas, name rules, marks (pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-18, pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-62) |
| "Fixed" is read by the run, the replay, the approval and the bundle | E01.2, E07.1, E08.1, E09.1 | One fixed request with one digest (pyforge-pipeline-workbench:AD-15) |
| Node and dataset events feed graph, store, hook and lineage | E02.1, E04.14, E16, E29 | One event contract; node end defined once (pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-37) |
| A version is written, pinned, compared, exported and pruned | E04, E07, E08, E13, E15, E19 | One key set, one digest, one "latest" (pyforge-pipeline-workbench:AD-31 to pyforge-pipeline-workbench:AD-35) |
| A team plugs in its own part | E15, E17, E23, E25, E27, E32 | Six points (pyforge-pipeline-workbench:AD-7) |
| A run starts, or ends, with nobody present | E10, E18, E23, E31 | One request operation, rights read at that moment (pyforge-pipeline-workbench:AD-25, pyforge-pipeline-workbench:AD-43) |
| Grants cover pages, streams, loads, tokens, viewers, agents | E02.10, E04, E05, E10, E25 | One operations layer, one check (pyforge-pipeline-workbench:AD-4, pyforge-pipeline-workbench:AD-44) |
| Secrets reach a run and must not reach a reader or a builder | E20, INV-12 | One way in, one mask on the way out (pyforge-pipeline-workbench:AD-11, pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-23) |
| Work that is kept to be used again can leak between projects | E01.11, E02.6, E06.3 | A project in every key (pyforge-pipeline-workbench:AD-61) |
| Images, files, logs and rows grow without end | E01.11, E08.3, E21.5 | One forecast and one floor; rows and files go by a prune order, and an environment goes when an administrator removes it (pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-34, pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-65) |

## Design paradigm and boundaries

**A modular monolith, with project code in containers outside it.** One Django code base holds the operations and the
record. The service runs project code, and parses project content, only in containers that it starts. The service keeps
a project's files and code archives and never opens them. A team can change what stands behind six points, and the
record depends on none of them.

```mermaid
flowchart LR
    B[Browser, API client] -->|HTTPS| W[web]
    H[Reporting hook, laptop load] -->|HTTPS, token| W
    B -->|viewer host, ticket| W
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

### Components and accounts

Each component but the runner has an account of its own (pyforge-pipeline-workbench:AD-59). In the trial mode of pyforge-pipeline-workbench:AD-54
all of them share one, and the last column does not hold.

**Assume that whoever takes over `web`, `gateway`, `runs` or the database gets the secrets of every project that runs
afterwards, and can write false states, events, marks and approvals, which the install's signature then covers.** The
last column adds what else there is, with examples. Separate accounts and sealed secrets raise the cost of an attack.
They are no guarantee.

| Component | Owns | May call | Rights in the database | Holds | Taken over, it gives |
|---|---|---|---|---|---|
| **web** | Console, API, sign-in, timers, operations, the viewer host | Database, the gateway's file socket, identity provider | Read and write accounts, projects, grants and timers; add run requests and prune orders; write the events of reported runs, their late reports and their record digests; move runs as pyforge-pipeline-workbench:AD-17 says; add sealed secrets; read the record and the ledger; add audit events | TLS keys of the console and the viewer host, cookie key, provider secret, key of the refresh tokens, the *public* sealing key | The above, for example by a file that it uploads in an owner's name; all that any signed-in person can do; each secret as it is entered. It holds no key to a stored secret |
| **supervisor** | Jobs, containers, environments, logs, the states of runs here, export documents | Database, the run account's Podman socket | Read all of the above and the sealed secrets; write jobs, run states, logs, snapshots and environments; add a sealed deploy key that it made; add audit events | The *private* sealing key, the signing key | The above at once: every stored secret, and signatures. It listens on nothing, and reads from a job only checked JSON and log text |
| **gateway** | Doors, store writes, kept files, the relay | Database, listed hosts | Read jobs, run states, pins, grants and prune orders; add run events; write the store; add audit events | No key | The above, for example by other code for a run; the stored data of every project; calls to any host |
| **database** | PostgreSQL 17, schemas `app` and `store` | Nothing | Superuser | Its data folder | The above, and every row. Stored secrets are sealed in it |
| **runs** | Podman, containers, images | Nothing of the service | None | Images; the secrets inside live containers | The above, for example by a changed environment; every live run |
| **install** | Release files, migrations, backups. No service process: systemd starts its short jobs, such as the daily backup (pyforge-pipeline-workbench:AD-55) | All of it | Owner of both schemas | Backups, and the key that signs them; the other accounts' keys, encrypted to the recovery key | Everything, because it can replace the release files that the others run. Only the machine's administrator can become this account; an administrator starts its jobs and never signs in as it (pyforge-pipeline-workbench:AD-54) |
| **runner** | One job, inside its container, under a user id of its slot (pyforge-pipeline-workbench:AD-8) | Its door | None | The secrets of its run | That run |

### Module dependencies

An arrow means "may import", directly or through the next arrow. Continuous integration refuses any other import. `host`
holds the settings and the start of each command, and no other module imports it.

```mermaid
flowchart TD
    host[host: settings, start of the commands] --> faces
    host --> gateway
    faces[faces: console, api, cli, later the agent door] --> engine
    engine[engine: jobs, environments, secrets, supervisor loop, executors, timers] --> evidence
    gateway[gateway: doors, store writer, relay] --> store
    evidence[evidence: export documents, bundle, lineage events] --> store
    store[store: datasets, versions, backends] --> record
    record[record: projects, fixed requests, runs, events, logs] --> access
    access[access: people, groups, grants, tokens, audit, flags, parts]
```

### Extension points

| Point | Seam in the code | First release | Later | The design's slot |
|---|---|---|---|---|
| Where a run executes | `executor` protocol: `submit`, `poll`, `cancel`, `link` | The product's container | Dagster, Airflow (pyforge-pipeline-workbench:AD-26), a cluster | Where a run executes |
| What starts a run when nobody is there | The `request_run` operation | The timer (pyforge-pipeline-workbench:AD-25) | An orchestrator the timer hands over to (pyforge-pipeline-workbench:AD-26) | Asked by |
| Where data lives | `backend` protocol: `open`, `append`, `seal`, `read`, `drop` | JSONB rows, files as they are (pyforge-pipeline-workbench:AD-35) | DuckLake (pyforge-pipeline-workbench:AD-66) | Where rows live |
| What a person looks at | `viewer` protocol: a build of static files | Kedro-Viz (pyforge-pipeline-workbench:AD-52) | Vizro as a live view (pyforge-pipeline-workbench:AD-70) | Open in; Dashboards |
| What an agent can reach | An operation (pyforge-pipeline-workbench:AD-4) | Nothing | The agent door (pyforge-pipeline-workbench:AD-48) | Asked by |
| What leaves the product | `exporter` protocol: `render(document)` | Evidence bundle (pyforge-pipeline-workbench:AD-50) | Workbook, decks (pyforge-pipeline-workbench:AD-68) | The Export button |

What the core keeps, whatever is plugged in, is the PRD's list of [seven
things](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#extension-points).

Until `E32` a protocol binds the product's own parts only, so its calls may still change from release to release; such a
change is made here first.

### Before the first run

What must exist before someone can request a run, in order. Steps 2 to 6 and 8 to 10 are operations, so the API can do
them too.

| Step | Done by | Decided in |
|---|---|---|
| 1. Make the accounts, the secrets and the first administrator | The machine's administrator, once, as root | pyforge-pipeline-workbench:AD-54, pyforge-pipeline-workbench:AD-59 |
| 2. List the git hosts and the package hosts that the service may reach | An administrator | pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-46 |
| 3. Grant the right to register projects. Until `E05` the first administrator registers them | An administrator | pyforge-pipeline-workbench:AD-44 |
| 4. Register a project by its repository address and directory, and from release Watch a private one with its git credential. The service fetches it once | Whoever holds that right, and becomes the project's owner | pyforge-pipeline-workbench:AD-46 |
| 5. Check the listed branches (at first the default branch), the listed folders, the owner-set variables, and how the environment is built | An owner | pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-46 |
| 6. List the hosts that its runs may reach | An administrator | pyforge-pipeline-workbench:AD-10 |
| 7. Read a commit: fetch the code, build the environment, take the snapshot | The service | pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-14 |
| 8. Mark the datasets that add to their own past, and those that are caches | An owner | pyforge-pipeline-workbench:AD-21 |
| 9. Give the first files: import them, or attach a folder of the host | An owner; an administrator for a folder | pyforge-pipeline-workbench:AD-21, pyforge-pipeline-workbench:AD-64 |
| 10. From release Watch: name the catalog fields that a form may change, and enter the secrets | An owner | pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-16 |

A run that only reports itself needs steps 1, 3 and 4, a reporting token, and the hook in the project's lock and
settings (`E16`, line 10; pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-28).

### A run, end to end

```mermaid
sequenceDiagram
    participant U as Person
    participant W as web
    participant S as supervisor
    participant C as job container
    participant G as gateway
    U->>W: Request a run (commit, pipeline, and values from release Watch on)
    W->>W: Check the grant and the form, write run "requested"
    S->>C: fetch job: resolve the commit on a listed branch
    C->>G: The code, as one archive
    S->>C: build job, only when no environment has the key
    S->>C: check job: snapshot, plan, value rules
    S->>S: Pin input versions, store the fixed request and its digest
    Note over S: "waiting" if the project asks for approval, else "queued"
    S->>S: Claim: budget, grant, branch, blocked commits (from E05) and hosts again, carried versions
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

The PRD's diagram holds. A person's act reaches a run as a row that `web` writes. The supervisor moves the runs that it
executes, and `web` makes the moves that the table gives it.

**Claimed** is not a state. It is a mark on a `queued` run, with a time and a slot: the supervisor has taken the run and
is starting its container. A run is still `queued` until the runner has said hello.

| Move | Made by | On |
|---|---|---|
| to `requested` | web | An accepted request. The page says which step goes on: reading, installing, checking |
| `requested` to `refused` | supervisor | A failed fetch, build or check, an input with no version, a limit above the machine's budget or, from `E05` on, a blocked commit (pyforge-pipeline-workbench:AD-46) |
| `requested` to `waiting` or `queued` | supervisor | The fixed request is stored |
| `waiting` to `queued` or `rejected` | web | A person's decision on the request digest (`E09`) |
| `requested`, `waiting` or `queued` to `cancelled` | supervisor | A person's request to cancel; or, at the claim, a grant that ended, a branch that left the list, a new repository address (ruling 94) or, from `E05` on, a blocked commit (pyforge-pipeline-workbench:AD-46) |
| `queued` to `running` | supervisor | The runner's hello, acknowledged |
| `queued` to `failed` | supervisor | The container of a claimed run did not start in two attempts |
| `running` to `succeeded` | supervisor | Exit code zero, **and** the runner said that the pipeline ended |
| `running` to `failed` | supervisor | Any other exit |
| `running` to `stopped` | supervisor | A limit ended the container; the supervisor did, because the kernel had refused the run a process at its process limit (ruling 83); or a quota of pyforge-pipeline-workbench:AD-60 did. A full workspace too, if the supervisor can learn of it (pyforge-pipeline-workbench:AD-9) |
| `running` to `cancelled` | supervisor | A person's request to cancel, and every process is gone |
| `running` to `lost` | supervisor | The container is gone and left no exit record |
| to `running`, then an end state | web | The events of the hook, for a reported run (pyforge-pipeline-workbench:AD-27) |
| `running` to `lost`, for a reported run | web | 3 minutes without an event or a beat (pyforge-pipeline-workbench:AD-27) |

Nobody rewrites an end state. The record of a run stays open until its log and its versions are closed. What a hook
sends after that is kept beside the record and does not change it (pyforge-pipeline-workbench:AD-27).

#### Repair

At start, and every 5 seconds, the supervisor compares its rows of the runs that it executes with the containers that
carry this install's label:

| Row | Container | What the supervisor does |
|---|---|---|
| Queued and claimed | None | Starts it |
| Queued and claimed | Exists for 60 seconds or more (*proposed*), hello not acknowledged | Removes it and starts again. No project code has run (pyforge-pipeline-workbench:AD-11) |
| Queued and claimed | Exists for less, hello not acknowledged | Waits |
| Running | Running | Follows the log after the last stored line |
| Running | Exited | Moves the run to its end state |
| Ended, log not complete | Exited | Stores the rest of the log, then removes it |
| Running | None | Moves the run to `lost` |
| Ended and complete, or no row | Any | Stops and removes it |

### Threat model

Who might try what, and what stops them. The risks to the product as a whole are in the PRD's [Risks to the
whole](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#risks-to-the-whole), what happens when a component
fails is [below](#when-a-component-is-down), and what nobody has proved yet is in [What must be proved
first](#what-must-be-proved-first).

| Who | What they try | What stops them |
|---|---|---|
| **Hostile project code** | Read the service, reach another run, leave the machine, use it up | Accounts, slots, no network, one door, limits and quotas held outside (pyforge-pipeline-workbench:AD-8 to pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-59, pyforge-pipeline-workbench:AD-60) |
| **Hostile project code** | Forge a version, a state or another project's data | The gateway writes the ledger, the exit decides, what a job says is marked as reported, no kept result is shared (pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-18, pyforge-pipeline-workbench:AD-30, pyforge-pipeline-workbench:AD-61) |
| **A hostile repository or lock** | Attack `git`, a build script, a parser or a path | Fetch, build and check are jobs, and names are checked (pyforge-pipeline-workbench:AD-6, pyforge-pipeline-workbench:AD-46, pyforge-pipeline-workbench:AD-62) |
| **Someone who may push to a repository** | Have their branch run with the project's secrets | Only listed branches run (pyforge-pipeline-workbench:AD-46). Whoever may push to a listed branch is trusted with the secrets, and so is every commit that was once fetched from it, while it is listed and, from `E05` on, not blocked |
| **A signed-in stranger** | Register a repository of their own and run it here | Registering is a granted right (pyforge-pipeline-workbench:AD-44) |
| **A person without a grant** | Guess an id, open a stream, list | One check; lists start from what the person may see (pyforge-pipeline-workbench:AD-4, pyforge-pipeline-workbench:AD-44) |
| **Someone with the runner role** | Use a form value to pick other code, a credential, a query or a path | The check job compares the catalog with and without the values (pyforge-pipeline-workbench:AD-16) |
| **A stolen token** | Read or start runs until someone notices | Scope, expiry, holder checked again, no approval, no import, no save (pyforge-pipeline-workbench:AD-29, pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-64) |
| **Project text or pages in a browser** | Act as a colleague, or send away what they see | Text nodes only, a content policy, viewers on another host (pyforge-pipeline-workbench:AD-51, pyforge-pipeline-workbench:AD-52). A viewer's page can still send what it shows elsewhere: see the list below |
| **Whoever takes over `web`, `gateway`, `runs` or the database** | Get the secrets of projects, falsify a record | Nothing here stops it. Separate accounts (pyforge-pipeline-workbench:AD-59) and sealed secrets (pyforge-pipeline-workbench:AD-12) raise the cost: see the list below |

#### What this design does not protect against

The install guide publishes this list and the last column of [the components](#components-and-accounts).

- A flaw in the Linux kernel or in Podman. A container is not a virtual machine.
- Project code that misuses what its owner gave it. It can send data to any listed host, and whoever may push to a
  listed branch can change that code. A commit that was fetched before a force-push took it off its branch can still
  run, with the secrets of today, while the branch is listed and, from `E05` on, no owner has blocked it
  (pyforge-pipeline-workbench:AD-46).
- **Whoever has taken over `web`, `gateway`, `runs` or the database.** The first release accepts this (ruling 41).
  Assume that they get the secrets of every project that runs afterwards, and that they can write false states, events,
  marks and approvals, which the install's signature then covers. A few of the ways: `web` uploads a file that runs code
  when something reads it, the gateway hands a run other code, `runs` changes an environment. A secret typed into the
  console, and the fingerprint read there, are as safe as `web` is.
- The flaw that such a takeover starts from. `web` sends on pages that project code made (pyforge-pipeline-workbench:AD-52), and the
  gateway reads what every job sends (pyforge-pipeline-workbench:AD-10).
- What a viewer's page can do. Project code makes it, so it can send what it shows elsewhere, for example by leading the
  browser to another address. If Kedro-Viz needs the rights of its host's origin, one project's viewer can also read and
  change what another's left in the same browser (pyforge-pipeline-workbench:AD-52).
- Files of a type that can hold code, such as a pickle. Whoever made a file that an owner imports, a dataset that
  another project may read, or a version that a later run of the same project loads, can run code in the runs that read
  it, with their secrets. A block does not reach the versions that a commit wrote; the owner prunes them
  (pyforge-pipeline-workbench:AD-46).
- A secret that a project prints in another form, such as encoded, reversed or cut in pieces, or that it writes to a
  kept file, a dataset's rows or a name. Only log text is masked (pyforge-pipeline-workbench:AD-23).
- A false *reported* fact, whether the run was on a laptop, in an orchestrator or in a container.
- Any isolation, limit or fixed environment for a run that an orchestrator executes.
- An administrator of the install, who can load an environment, attach a folder and list a host; the machine's
  administrator; a PostgreSQL superuser; and anyone who holds the signing key.
- One project that keeps so much that the disk reaches its floor, where new runs of every project wait
  (pyforge-pipeline-workbench:AD-60).
- A wrong clock, and runs that watch each other through shared processor caches.
- What an outside system returned.
- Personal data in a value, a name or a log that outlives pruned rows. Release Run ships kept files all the same, and says
  that no personal data may be put in until its removal is decided (rulings 38 and 112).

## AI and probabilistic boundaries

The service calls no language model and has no learned component. Agents are outside clients that arrive with `E10`. A
Kedro pipeline may call a model; to this design that is project code with a listed host. Four rules wait for the agent
door:

- **Same operations, deterministic control.** A tool calls an operation of pyforge-pipeline-workbench:AD-4. Sign-in, grants, approval, state
  moves, limits and digests stay in service code. An agent's token cannot approve (INV-10) or accept a proposal
  (pyforge-pipeline-workbench:AD-38).
- **Text is data.** The agent door returns project text, log text and dataset values as data, never as a tool
  description, and filters by the caller's grants before it fetches any text.
- **A run is the task.** The run id is the task handle, so an agent can leave and return.
- **Bounds.** `E10` owns the request limit and the trial that grades Agent tasks (OKR-9). The core already bounds the
  live runs of each person (pyforge-pipeline-workbench:AD-22).

## Invariants and decisions

`[ADOPTED]` marks a decision whose title names a choice that a ruling of the operator settled; the rest of its rule is
this document's. A ruling that settles a detail is cited where the detail stands. *Lock* is the estate's `pixi.lock` of
2026-12-24. *Source* is installed code, read again on 2026-12-24: Kedro 1.9.0, Dagster 1.13.28, `kedro-dagster` 0.8.1
and Kedro-Viz 12.6.0. *Manual* is that of Podman 5.7.0. Values marked *proposed* are this document's. A command's flag,
the name of a hook or the size of a chunk says how a rule is kept today; the epic that builds it may change that, as
long as what the rule promises still holds.

This section holds the decisions of the first release, and the [next one](#decisions-for-later-releases) those of later
releases. What each choice beat, and what it costs, is in [Alternatives considered](#alternatives-considered).

### pyforge-pipeline-workbench:AD-1 — PyForge Pipeline Workbench stands alone and borrows the estate's design, not its code [ADOPTED]

- **Binds:** all, from Run
- **Prevents:** An install that needs the estate's platform, and two code bases that break each other.
- **Rule:** The product imports no `pyforge.*` or `django_pyforge` package and needs no service but PostgreSQL and
  Podman. It copies ideas from the platform host's supervised runs, and no code.
- **The product's own names:** The service's package is imported as `pyforge_pipeline_workbench`, and the client's as
  `pyforge_pipeline_workbench_client` (ruling 71). Both names stand outside the estate's `pyforge` namespace, where the
  estate's packages live, because the product stands alone. Its command, `pyforge-pipeline-workbench` (rulings 67 and
  71), is a command of its own. That it is also no sub-command of the estate's `pyforge` command is the lead
  session's instruction of 2026-12-25, agreed with the session that plans the estate's second product, and no ruling;
  the architect [confirms it](#open-questions).
- **Why:** Ruling 31. The price is known: bounded starts, a ceiling for each caller, a sweep for lost runs, reading
  flags and limiting requests are built a second time.

### pyforge-pipeline-workbench:AD-2 — One code base, three service processes, one database

- **Binds:** all, from Run
- **Prevents:** An epic that adds a worker or a broker alone.
- **Rule:** The release ships one locked environment with the commands `web`, `supervisor`, `gateway` and `database`.
  Each runs as a plain process under systemd, in its own account (pyforge-pipeline-workbench:AD-59). The daily backup and the cleanup
  of the audit log are short jobs of the `install` account, which systemd starts. An epic that needs another kind of
  process asks for a change of this document first.

### pyforge-pipeline-workbench:AD-3 — The record does not know the engine

- **Binds:** E01, E04, E07, E08, E16, E19, from Run
- **Prevents:** A record that dies with the run engine if Kedro ships its own.
- **Rule:** `access`, `record`, `store` and `evidence` never import `engine` or `gateway`. Continuous integration also
  runs their tests with `engine` left out, on reported runs.

### pyforge-pipeline-workbench:AD-4 — Every act is a registered operation, whichever way it comes in

- **Binds:** all, from Run
- **Prevents:** A check, an audit event or a rule that holds in the console and not in the API (INV-8, INV-22).
- **Rule:** An operation is one function in a registry with a name, an input schema, the grant it needs, the ways in
  that it accepts, its flag, its refusal codes and its audit event. Every way in calls operations and never touches
  models. Django's admin site is not installed.
- **Test:** One test walks the registry and calls each operation through each way in, as an anonymous caller, as a
  signed-in person without a grant and as an administrator without a grant. Every operation on a project must refuse all
  three. An operation that needs no such grant, such as sign-in, stands on a list of exceptions that a person reviews.
  INV-7 gives one more: an administrator may see that a project exists and what it is called. Until `E05` there is one
  account (ruling 29), so the test suite makes these people and grants in a database of its own.

### pyforge-pipeline-workbench:AD-5 — A flag that is off refuses the action and never skips a check

- **Binds:** all, from Run
- **Prevents:** Switching off a capability and thereby opening a project (INV-20).
- **Rule:** Each operation of a group names that group's flag, and each part behind an extension point has one. Off means that
  the operation answers `capability_off`. Grants, approval, audit, masking, limits and egress rules carry no flag. One
  definitions file in the release, in the estate's flagd format, names each flag with its default. An administrator's
  change is a row in the database, which wins over the default, so that a change is an operation with an audit event,
  which an administrator calls on the command line (ruling 28). Code reads flags through the OpenFeature SDK, with a
  small provider of the product's own that joins the two; no flag service runs.
- **The groups of release Run:** Five flags, all on at install (ruling 82). A page or call that only reads, and an act
  that only ends, stops or removes something, carries none, so a token can always be listed and ended.

| Flag | Acts that it can switch off |
|---|---|
| `run-here` | Request a run; read a branch or a tag for the form |
| `kept-files` | Import or upload a file |
| `reported-runs` | Take a report; make a reporting token |
| `api-tokens` | Make a token of one's own |
| `project-setup` | Register a project; change its address; add a branch; allow a source-only package; attach a folder of the host; mark a dataset |
| No flag | Sign-in, set-up and recovery; every page and API call that only reads; limits and lists of hosts; the switch itself; a person's time zone; and every act that only ends, stops or removes: end a token, cancel a run, take a branch off, prune, remove an environment |

### pyforge-pipeline-workbench:AD-6 — Project content runs and is parsed only inside a job

- **Binds:** all, from Run
- **Prevents:** Code execution in the service through a repository, a lock, a template, a pickle or a file (INV-1).
- **Rule:** No service process imports Kedro or Vizro, reads a repository, unpacks an archive, loads a pickle or opens
  a kept file. Seven kinds of job do that: `fetch`, `build`, `check`, `run`, `view`, `compare` and `export`, all rows
  of one `job` table with one supervisor; `E12` adds `generate`. A service process takes four things from a job: JSON
  checked against a schema and a size limit, log text, canonical rows, and bytes that it stores or serves unopened.

### pyforge-pipeline-workbench:AD-7 — A small core with six extension points, as seams inside the code [ADOPTED]

- **Binds:** E01, E02, E04, E08, E17, E19, from Run
- **Prevents:** Six plug-in schemes, and a default that takes a path no other part can.
- **Rule:** The [six points](#extension-points) are the only places where a part can be swapped. Four are Python
  protocols; two are operations. Each part registers by name in one module for its point, and an import contract
  refuses any other reference to it. A part states its flag, a schema for its settings, and what it weakens, from a
  closed list: isolation, limits, environment, cancel, log custody, atomic save, accessibility, freshness,
  completeness, signature. The run record keeps each part that a run touched, with that list (INV-25). A chosen part
  that is off or fails stops the act (INV-26). One test suite for each protocol runs against every part behind it.
- **Why:** Rulings 15, 24 and 28: seams and flags first, the page that shows the parts with the first part that a team
  chooses, and packages by others later (pyforge-pipeline-workbench:AD-71).

### pyforge-pipeline-workbench:AD-8 — Jobs run in rootless Podman, each in a numbered slot [ADOPTED]

- **Binds:** E01, E22, from Run
- **Prevents:** An escape that lands beside the service's secrets, and a copy of a 2 GB environment for every run.
- **Rule:** The `runs` account owns Podman, containers and images, and only the supervisor can open its Podman socket.
  Each live job but a build (pyforge-pipeline-workbench:AD-9) holds one of 24 slots (*proposed*). A slot is a pair of user ids of its
  own on the host (pyforge-pipeline-workbench:AD-9), inside one id mapping that all jobs share and that leaves the `runs` account out
  (`--userns=nomap` with `--user`, *manual*).
- **Why:** Rootless Podman has no idmapped mounts (*manual*), so it re-owns an image for each new mapping (general
  knowledge, for the containment trial to check). With one mapping for all jobs, one copy of an image is enough. The
  container of ruling 10 was weighed again against a virtual machine for each run, and ruling 40 keeps it.

### pyforge-pipeline-workbench:AD-9 — Every job has the same sealed shape

- **Binds:** E01, E02, E07, E08, E22, from Run
- **Prevents:** A build or a viewer weaker than a run, and limits that a job can switch off or outrun (INV-4, INV-5).
- **Rule:** No root, no Linux capability, no way to gain privileges, the default system call filter, no network device
  but loopback, a read-only root and one writable workspace volume. Three mounts more at most: the door, the client
  package (pyforge-pipeline-workbench:AD-28) and an attached host folder (pyforge-pipeline-workbench:AD-21), the last two read-only. Control groups
  hold processors, memory and process count. At the process limit the kernel refuses the new process and counts the
  refusal; the supervisor reads that count every 5 seconds and ends the run as `stopped`, by the limit's name. At the
  processor limit nothing ends a run: the kernel slows it down, and the time limit ends it if it then takes too long
  (ruling 83). That the supervisor can read the count for a container is for the containment trial to show. Podman's
  monitor holds the time limit (`--timeout`, *manual*), so it works while the supervisor is down. No container is
  auto-removed, so that the supervisor can still read its exit code.
- **Disk:** The storage of the `runs` account is a file system of its own with a fixed size, so in the supported mode of
  pyforge-pipeline-workbench:AD-54 workspaces and environments cannot fill the database's disk. On it the kernel holds a quota in
  bytes and in files for each user id, which the root step sets, also while the supervisor is down. Each slot has two
  ids. One has the default disk limit as its quota. The other has a ceiling of 50 GB (*proposed*), for a project whose
  limit an administrator has raised. The supervisor starts a job only if the free space holds the quotas and the log
  caps of all live jobs, its own included, so no job can take the space of another.
- **What a job uses** is for the containment trial to settle. The supervisor needs it for two things: to stop a job that
  is over a project's own limit, where that lies below the quota, and to end a job with a full quota as `stopped`, by
  the name `disk`. A candidate is a helper outside the job's container, under the same id, that asks the kernel
  (`quotactl_fd`, which the default filter refuses). If none passes, a job with a full quota gets a write error and
  fails unless its code catches it, and only the quotas limit the disk.
- **Builds:** Only a `build` job has a writable root, because that root is its result. Builds run one at a time, under a
  user id of their own. Its quota is the space that the root step sets aside for environments, so a build cannot take
  the space of a run. In the count of free space it is taken less the environments that are kept, which already fill a
  part of it. When it is full, a new build fails until an administrator removes an environment.

### pyforge-pipeline-workbench:AD-10 — A job has one door, and nothing else is reachable

- **Binds:** E01, E19, E20, from Run
- **Prevents:** A token inside hostile code, a path to the database, and connections that nobody listed (INV-4,
  INV-17).
- **Rule:** The gateway opens one Unix socket for each job, in a folder that the supervisor mounts. The socket is the
  job's identity. Only the `gateway` and `runs` accounts can enter the folder's parent; the socket admits any user,
  because the job's user is not in a host group. Behind it are events, the store, files and the egress relay. **The
  relay refuses every host and port that an administrator has not listed**, for the project or, for `fetch` and `build`
  jobs, for the install. When the supervisor creates the container, it writes each listed name into the container's
  hosts file with a loopback address of its own (`--add-host`, *manual*) and lets an ordinary user bind low ports there
  (`--sysctl`, *manual*). The runner listens on those addresses and passes each connection to the door. The gateway
  resolves the name itself, refuses private, loopback, link-local and service addresses unless that exact address is
  listed, and records each connection, refused ones included. A host that redirects to another host works only if both
  are listed.

### pyforge-pipeline-workbench:AD-11 — The job spec and the secrets enter on standard input

- **Binds:** E01, E04, E07, E19, E20, from Run
- **Prevents:** A secret in an image, a command line, a container's settings or a file, and a run that starts twice.
- **Rule:** The supervisor starts the container, writes one JSON job spec to its standard input, and closes it. The
  runner reads all of it, says hello on its door, and starts no project code before the gateway has **acknowledged**
  the hello. A container without that has run nothing, and the supervisor may start it once more.
- **What the runner checks:** The spec holds the digest that the supervisor recorded for the code archive, which the
  `fetch` job gives on its standard output, and for each input that is fixed. The runner compares code and files before
  project code starts, and rows at each load. A difference fails the run.

### pyforge-pipeline-workbench:AD-12 — A stored secret is sealed, and the supervisor opens it for a job of its own project

- **Binds:** E01, E05, E07, E20, from Watch; empty entries from Run
- **Prevents:** A secret that another project gets, that lies open in the database, or that a project writes into its
  own snapshot.
- **Rule:** `web` seals each secret with `age` to the install's public key, together with the project and the repository
  address that it was entered for, and keeps no open copy. The supervisor holds the private key. It opens a secret for a
  job of that project whose code was fetched from that address, or for a `fetch` job that fetches from it. For any other
  job the secret counts as not set: the job gets an empty entry, and the record names it (`E01`, line 19; `E20`, line
  4). So after a new address an owner enters the secrets again, and a replay fetches its commit from there; a changed
  list of branches or hosts asks for nothing. A `run` job gets the project's secrets, a `fetch` job the git credential,
  and no other job any (`E20`, line 7).
- **How a run gets one:** A secret is one environment variable, or one entry of Kedro's credentials configuration, set
  in the `after_context_created` hook and never written to disk. Kedro resolves the credentials of every catalog entry
  when it builds the catalog, whichever pipeline runs (*source*), so each job that loads the project gets an empty entry
  for a name without a value.
- **What it is worth:** The seal keeps a secret with its project, and a copy of the database shows no stored secret. It
  does not keep a secret from whoever has taken over a component ([the
  list](#what-this-design-does-not-protect-against)). The first release has no stronger design (ruling 41); the operator
  decides again before the product is offered to an outside team ([open](#open-questions)).

### pyforge-pipeline-workbench:AD-13 — An environment is an image, built from the lock alone, for one project

- **Binds:** E01, E06, E07, E08, from Run
- **Prevents:** A build for every commit, and a replay that quietly runs on something else.
- **Rule:** A `build` job installs what the lock names into the release's base image and resolves nothing; then the
  supervisor commits its container as the image. The service reads `pixi.lock` from release Run on, and `uv.lock` before
  release Prove ends (ruling 33). The **environment key** is the SHA-256 of project, lock digest, environment name and
  platform. The nearest lock counts, from the project directory up to the repository root. **Local packages that the
  lock names by path, the project among them, are not installed:** the runner puts their source folders on the import
  path. For a project that needs them installed, an owner says so in its settings, and their tree digests join the key.
  A package that the lock names only as source is refused unless an owner allows it, since a `uv.lock` does not fix its
  build. The **code** is one archive of the commit's tree, or of folders that an owner listed. The `build` job also
  writes the list of the environment's packages, in the CycloneDX form that the evidence bundle carries.
- **The base image:** Its digest is kept with the image and is no part of the key, so a release with a new base image
  rebuilds nothing. A replay uses the image of its original, while that is kept. An environment moves to the new base
  image when an administrator removes it and the next run builds it again.
- **Kept and removed:** Images and archives stay while a run record names them, unless an administrator removes an
  image. The next run that needs it, a replay too, then has it built again, and the comparison says so (`E07`, line 8).
  To evict images without an administrator waits for a measurement, as in the last table of the PRD's [Alternatives
  considered](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#alternatives-considered).
- **Loaded from outside:** An administrator can load a packed environment. Each run that it matches in every part of the
  key but the project uses it (`E06`, line 3).

### pyforge-pipeline-workbench:AD-14 — The service learns about a project from a check job

- **Binds:** E01, E02, E03, E19, from Run
- **Prevents:** Two readings of one project, and project code in the service (INV-1).
- **Rule:** A check job returns two JSON documents. The **snapshot** holds pipelines, nodes and edges with coordinates,
  dataset names and types, and parameters with value, JSON Schema and the mark *declared* or *inferred*. A limit and a
  description that the pipeline declares with a type travel in that schema, under its own keywords. The **plan**, for
  one pipeline and one set of values, holds each dataset that it reads, writes or both, its path, whether the commit
  holds that path, the credentials it names, and each broken rule by parameter. Structure comes from Kedro's
  `get_project_snapshot`, which gives parameter names and no values (*source*); values come from its context, and types
  from the hints of the node functions.
- **Sensitive parameters:** A project names them in the client package's settings, in its own repository, so that the
  hook and the check job read one list (`E03`, line 10; `E16`, line 13, *proposed* there). The snapshot gives such a
  parameter by name and leaves its value out, and so does all that is made from it. Only the code archive still holds a
  value that the commit itself contains.
- **What it is worth:** Both documents are reported and not checked. A false plan opens nothing: the gateway refuses a
  load or a save of a store dataset that the plan did not name, and a file that belongs to no dataset of the plan is
  only listed in the record (pyforge-pipeline-workbench:AD-21).

### pyforge-pipeline-workbench:AD-15 — A run is fixed before it starts, under one digest, and what cannot be fixed is named

- **Binds:** E01, E03, E04, E07, E08, E09, E18, E19, from Run
- **Prevents:** Inputs that move while a run waits or an approver reads (INV-2), and two waiting runs that both build on
  the same old version.
- **Rule:** Before a run is `queued` or `waiting`, the supervisor stores its **fixed request**: commit id, the
  repository address and branch that it was fetched from, archive digest, lock digest, image digest, pipeline, Kedro
  configuration, effective parameters without the values of sensitive ones (pyforge-pipeline-workbench:AD-14), owner-set variables,
  names and change times of secrets, limits, listed hosts, parts, trigger, whether it keeps data, and a version id for
  each pinned input. That is each dataset that the store holds and the pipeline reads and does not write; one with no
  version refuses the run. The request's SHA-256 is the **request digest**, and an approval names it. A change is a new
  request.
- **Values:** Before release Watch a request that carries values is refused. From then on it names a commit that the
  service has read, as the form does (`E03`, line 8); an operation has a branch or a tag read and answers with its
  commit. So `web` knows the project's sensitive parameters, and refuses a request or a timer that sets one before it
  stores anything of it (`E03`, line 10). A timer has the newest commit read first. If that commit now names one of the
  timer's parameters as sensitive, `web` erases the value and keeps the name, and each start is refused until an owner
  changes the timer; after three it is paused (`E18`, line 3).
- **Fixed later, or not at all:** **Carried** datasets and caches (pyforge-pipeline-workbench:AD-21) are fixed when the supervisor
  claims the run, before the container exists, and are kept in the record beside the request. A replay takes those of
  its original. A dataset outside the store cannot be fixed: the record names it as unpinned (INV-3). A secret that
  changed since the request does not stop the run, and the record says so.
- **At the claim:** The supervisor checks again the requester's grant, the branch, the repository address and, from
  `E05` on, the blocked commits (pyforge-pipeline-workbench:AD-46), and drops and names each host that has left the list since.

### pyforge-pipeline-workbench:AD-16 — A form value changes nothing that the catalog reads, writes or loads, with two exceptions

- **Binds:** E03, E07, E18, from Watch
- **Prevents:** Someone with the runner role, or an agent, who picks a dataset class, a query, an address or a
  credential through a parameter.
- **Rule:** The check job resolves the catalog twice, with the commit's own values and with the request's. **Any
  difference refuses the request**, with two exceptions: the local path of an entry without a credential, if it stays in
  the workspace; and a field of a dataset, other than its type and its credentials, that a project owner has named for
  this use.

### pyforge-pipeline-workbench:AD-17 — The supervisor decides a run's end from outside it

- **Binds:** E01, E07, E09, E16, from Run
- **Prevents:** Runs that say `running` for ever, an end state that project code chose (INV-6, INV-9), and a
  `sys.exit(0)` halfway that reads as a success.
- **Rule:** One function in the database moves a run, by comparing and setting the old state, and writes a row with
  mover, reason and time. The supervisor calls it for the runs that it executes, and `web` for a person's decision on a
  waiting run and for reported runs. The end of a run here comes from the container's exit code, its times and its
  memory-kill mark, and from a full disk quota if the supervisor can learn of it (pyforge-pipeline-workbench:AD-9). `succeeded` also
  needs the runner's word that the pipeline ended; exit code zero without it is `failed`, reason `ended_early`. A false
  word cannot turn a failed exit into a success. The [repair table](#repair) runs at start and every 5 seconds. A `lost`
  run keeps two times: last seen, and declared lost. When the supervisor's heartbeat is over 30 seconds old, the console
  shows "as of" that time.

### pyforge-pipeline-workbench:AD-18 — Every fact says whether the service saw it or was told

- **Binds:** E01, E02, E04, E07, E08, E16, from Run
- **Prevents:** A bundle that proves what a project merely said (INV-24).
- **Rule:** Each event, and each group of fields in a run record, carries `observed` or `reported`. `observed`: a
  service process fixed it, received it or compared it with something it holds, such as commit, values given, exit,
  bytes through the store. `reported`: code inside a run, a hook or an orchestrator said it, such as node states and
  fingerprints. **The service sets the mark**, and a request, a hook or a job has no field for it. A reported commit
  becomes `observed` when a fetch finds it (pyforge-pipeline-workbench:AD-27). The record feeds the design's **strip of four**:
  commit, package lock, parameters, inputs, in that order, each with one mark. How a mark looks is the design's to say
  (pyforge-pipeline-workbench:AD-51); it uses the word "Checked" for `observed` on a reported run. Every page of a run, the API and
  every export show the marks.

### pyforge-pipeline-workbench:AD-19 — The door says which run is speaking, and the gateway says which version it gets

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A replay that reads the latest rows and still "matches": Kedro's dataset hooks carry no run id, and it
  ignores a version passed to `catalog.load` for a dataset that is not versioned.
- **Rule:** The runner uses `KedroSession`. On `load`, the gateway returns this run's own write if one exists, else the
  version that the record names for this run, else a refusal. On `save`, it adds to this run's version. One environment
  variable holds the path of the door's socket. It is set for the whole container, so every worker process of Kedro's
  parallel runner inherits it.

### pyforge-pipeline-workbench:AD-20 — A node is done when Kedro has saved its outputs, and a success does not depend on hearing it

- **Binds:** E02, E04, E16, E19, from Run
- **Prevents:** A green node whose save then fails, and a run that loses its data because a project turned its log down.
- **Rule:** Kedro calls `after_node_run` before it saves, and the dataset hooks once for each part of a generator node
  (*source*). So the client reports `running`, then `saving`, and `done` only when Kedro's runner has finished the node.
  A node with no signal is `not reported` until the pipeline has ended well; then it is `done`. The runner program
  itself, not a hook, sends the caches and then `pipeline.ended`, after `KedroSession.run` returns. With exit code zero,
  that is enough to seal every version (pyforge-pipeline-workbench:AD-31).
- **After any other end** only the versions of nodes that were heard as done stay. So a signal that a project suppresses
  costs a failed or stopped run its finished versions, and no successful run anything.
- **The signal:** Kedro has no public hook for it. In 1.9.0 its runner logs each finished node and then calls the
  private method `_release_datasets` for it, in the main process, under the sequential, thread and parallel runners
  (*source*). The client gives `KedroSession.run` a subclass of Kedro's runner that listens in one of these two places;
  the store trial tries both and says which. This is the one private detail of Kedro that the product uses
  (pyforge-pipeline-workbench:AD-57). Project code in the same process can still disturb it, which is why nothing of a successful run
  depends on it.

### pyforge-pipeline-workbench:AD-21 — Each dataset of a run has one way in and one way out

- **Binds:** E01, E04, E07, E19, from Run
- **Prevents:** Runs that start with no data, and files that vanish with their container.
- **Rule:** The **workspace** is the checkout from the repository's root, after links are resolved. The service puts
  each dataset of the plan in the first class that fits:

| Class | It fits when | The run finds | Afterwards |
|---|---|---|---|
| **Store rows** | The catalog entry uses the product's dataset class | The pinned version, over the door | A new version, if written |
| **Carried** | An owner marked it as *adds to its past* | Its newest version at the claim, or nothing the first time | A new version |
| **Cache** | An owner marked it as *filled while it loads* | Its newest version at the claim, or nothing | A new version when the run succeeds |
| **In the commit** | The pipeline reads it and does not write it, and the commit holds its path | The commit's own file | Nothing. The record names the commit and pins nothing |
| **Kept file** | Its path lies in the workspace | The pinned version, if read and not written | A new version, if written |
| **Outside** | Anything else | What the source answers | A ledger row with the location, unpinned |

  The **path** of a catalog entry is its field `filepath`, `path` or `filename`, in that order, at any depth of the
  entry. Entries that lead to the same path are one dataset with one line of versions, and its page shows all their
  names. This holds until the reference run answers it (ruling 98).

  A needed kept file without a version refuses the run, and the refusal offers two answers: import a file
  (pyforge-pipeline-workbench:AD-64), or mark it as a cache. The runner places a file **with its modification time**, because projects
  judge freshness by it. A version covers the dataset's path. It also covers each file beside it whose name is that
  path's whole name, a dot and more, such as `prices.parquet.staleness.json` beside `prices.parquet`, because projects
  write markers there. A file that another entry of the catalog names is never taken along. A save that left no file
  makes a version that holds none. An administrator can attach a host folder; the runner copies the datasets named for
  it, unpinned. The rest of the workspace goes with the container, and the record lists its names.

### pyforge-pipeline-workbench:AD-22 — The supervisor claims runs by memory, and never two that would lose each other's work

- **Binds:** E01, E04, E07, E19, from Run
- **Prevents:** A machine out of memory at its default settings, and a form that waits behind an hour-long run.
- **Rule:** Of the machine's memory, 3 GB stay for the service and 1 GB for a **short lane**, where `fetch`, `check`,
  `compare` and `export` jobs run one at a time with 1 GB each; an administrator can widen it. `fetch` and `check` go
  first, and the projects take turns. The rest is the run budget, for `run`, `build` and `view` jobs. The supervisor
  claims the oldest queued run whose memory fits, if the counts for person, project and install are not passed. A run
  that waits for a count or for a dataset is passed over. One that waits for memory is not, so that a large run gets its
  turn; until then the smaller ones behind it wait too. A request above the whole budget is refused. The queue has no
  limit of its own; only the rate of requests is limited (pyforge-pipeline-workbench:AD-47), from release Repeat on to 60 an hour
  (`E05`, line 12).
- **What the lane costs:** A slow job holds it until it ends or its time limit ends it, 1 hour by default, and the jobs
  behind it wait. Several slow jobs add up. So a request that needs a `fetch` or a `check` can wait for another
  project's job. A request whose results are kept (pyforge-pipeline-workbench:AD-61), and a run that is already `queued`, do not.
- **Time limit:** Every job has one, that of a run: 1 hour, unless an administrator changed it for the project (`E01`,
  line 6). A session and a live view, in later releases, end by rules of their own (pyforge-pipeline-workbench:AD-39,
  pyforge-pipeline-workbench:AD-70).
- **The same dataset:** Two runs may write one dataset at the same time, because each writes a version of its own
  (pyforge-pipeline-workbench:AD-31). Two that write a **carried** dataset never go on together, because each builds on the version
  before (`E19`, line 3), nor do two that write the same dataset outside the store. Two runs may fill one cache.

### pyforge-pipeline-workbench:AD-23 — The log is what the container printed, stored before anyone sees it

- **Binds:** E01, E02, E08, from Run
- **Prevents:** Lines lost on a restart, and a secret on a screen (INV-12).
- **Rule:** Each container logs to a file of Podman's `k8s-file` driver with a cap of 1 GB, never to the machine's
  journal, which may drop lines. The supervisor follows it, joins the pieces of a line, and replaces the value of each
  secret that the job got with its name; for a secret of several lines it looks for each line that has 8 characters or
  more. A NUL byte, which PostgreSQL's text does not take, and a byte that is no valid UTF-8 become the replacement
  character, the codes that colour or move a terminal are left out, and a line changed in this way carries a mark
  (*proposed*). Only then does it number the lines, cut a line at 64 KB, and write chunks of at most 64 KB or 250 ms to
  PostgreSQL. A reader sees nothing before that. After a restart it continues from the last stored line. Past 100 MB it
  keeps the start and the end and marks the cut, as it does for a file that turned over unread. **Log text reaches a
  reader through this path only:** events carry names, counts and error types. Kept files, rows and names that a project
  chose take other ways and are not masked. Those names, and every value that another process reports, are cleaned all
  the same before the service stores or shows them: a NUL byte and a byte that is no valid UTF-8 become the replacement
  character, and a control character is stored and shown escaped. Every command writes UTF-8 whatever the locale says,
  and every page and every answer of the service names UTF-8 (*proposed*).

### pyforge-pipeline-workbench:AD-24 — PostgreSQL holds the queue and sends the notices; pages listen over one stream

- **Binds:** E01, E02, E04, from Run
- **Prevents:** A broker to install and secure on one machine, and a console that stalls with seven tabs open.
- **Rule:** Work waits as rows, claimed with `FOR UPDATE SKIP LOCKED`. `NOTIFY` carries an id only, and every listener
  also looks every 5 seconds. A live page holds one Server-Sent Events stream for states, node states, numbered lines
  and a beat every 5 seconds, and resumes from the last number it received. The stream checks the viewer's grant every
  60 seconds. HTTP/1.1 gives a browser about six connections to one host, so one browser holds four streams at most,
  further pages poll, and a page out of sight for 60 seconds closes its stream.

### pyforge-pipeline-workbench:AD-25 — A timer starts a pipeline, and `web` hosts the timer [ADOPTED]

- **Binds:** E18, from Watch
- **Prevents:** A scheduler that grows inside the product, and a clock that starts runs for someone who has left.
- **Rule:** The PRD's `E18` lines say what a timer may do. It runs in `web`, which alone may ask the identity
  provider. Every 5 seconds a worker takes the timers that are due, reads the groups of the person who set each one
  (pyforge-pipeline-workbench:AD-43), and calls `request_run` as that person, once for each timer and time. A timer names one commit, or the
  newest commit of a listed branch.

### pyforge-pipeline-workbench:AD-27 — The reporting hook reports, and the service derives the state [ADOPTED]

- **Binds:** E02, E16, E19, from Run
- **Prevents:** A laptop that writes a state past the rules, a reported fact that reads as a checked one, and a hook
  that breaks a pipeline.
- **Rule:** The hook sends numbered events of the product's own (ruling 50), with a token that can only report for one
  project: the start, with commit, whether the checkout has changes, lock digest, pipeline and values; node states;
  dataset names, types and locations without user or query part; and the end with an error type. Of a sensitive
  parameter (pyforge-pipeline-workbench:AD-14) it sends the name alone. The service marks the commit `observed` when a fetch finds it,
  keeps its own times beside the reported ones, and marks the rest `reported`. The datasets that the hook names are kept
  in the record, and from `E19` on the gateway writes an unpinned ledger row for each. The hook beats every 30 seconds,
  and sends from a background thread with a bounded queue. What it could not send by the end of its run is missing, and
  the page shows the gap. So `web`, the database and the hook are all that `E16` needs.
- **Silence:** `web` moves a reported run to `lost` when it has been silent for 3 minutes (*proposed* in `E16`, line 5).
  While `web` is down it hears nobody, so it counts from its own start or from the run's last sign of life, whichever is
  later. A run that is still going when `web` returns is therefore not lost; one that ended meanwhile is, and its page
  shows the gap.
- **A late report:** The record of a reported run closes at its end event or at `lost`, or, for several processes under
  one key, when the run is over as the last point below says. A closed record does not change. What arrives after that is kept beside it as a **late report**, with its time, a digest of its own and an
  audit event that names the closed record's digest. The page, the API and an export show both; the state does not
  change (`E16`, line 12; pyforge-pipeline-workbench:AD-50).
- **Under Dagster:** A translation with `kedro-dagster` calls the node function itself, so no Kedro runner says when a
  node has saved (*source*). There the hook reports a node as `done` once each output that the catalog names was saved,
  and as `failed` on `on_node_error`. What the record then gets of the run's end is in [the
  comparison](#the-estates-dagster-translation-behind-a-sign-in).
- **Run key:** Events are grouped by the dispatch id of pyforge-pipeline-workbench:AD-26, else by a variable that the scheduler sets
  for the whole run, else by the process, which shows as a partial run and says so. Kedro's own run id is no key:
  several Dagster runs of one loaded process can share it.
- **Several processes under one key:** The run is over when every process that was heard has ended or gone silent and no
  new one has started for 3 minutes, the time that makes a silent run `lost`. It reads `failed` if any process failed,
  else `lost` if any went silent, else `succeeded`, and its end time is that of the last process. A process that comes
  later is a late report. A run of one process without a shared key still ends at its own end event (ruling 96).

### pyforge-pipeline-workbench:AD-28 — One client package, and the service brings its own copy into a run

- **Binds:** E01, E04, E16, E19, from Run
- **Prevents:** Three packages that disagree, and a lock that no longer "names every package".
- **Rule:** The client package, `pyforge-pipeline-workbench-client`, holds the runner, the hook, the store dataset, the
  laptop loader and the command line, so the command `pyforge-pipeline-workbench` comes with it (ruling 71). It is pure
  Python for Python 3.11 and later, the oldest that Kedro 1.9.0 runs on (*source*), needs only the standard library, and
  imports Kedro and pandas from the project when it must. Every job mounts the current release's copy read-only, ahead
  of any copy in the project's environment, and the record names its version and digest; a replay uses today's client
  and says so. The service accepts protocol versions N and N-1.
- **Where a lock gets it:** The project's lock names the package like any other (`E16`). It may take it from a package
  index, or from the package file that each release archive holds (pyforge-pipeline-workbench:AD-54); that is the project's choice.
  Release Run goes to no package index (ruling 110), so in that release the file is the only way.
  The install itself serves no packages: a lock that names one install fails wherever that install is unreachable, and a
  build job, which runs scripts that nobody vouches for, would have to be let through to the service.

### pyforge-pipeline-workbench:AD-29 — A run outside the product loads and cannot save [ADOPTED]

- **Binds:** E04, E16, from Repeat
- **Prevents:** A laptop's rows in the ledger through one missed check.
- **Rule:** No token scope allows a save. The API has no route for one. The `web` role has no right to insert into the
  store. Before the first node, the client looks for store datasets among the pipeline's outputs; without a door it
  stops there, names them, and points to an override in `conf/local`. A load gets one version id and keeps it for that
  whole Kedro run.

### pyforge-pipeline-workbench:AD-30 — The gateway is the only writer of the store

- **Binds:** E04, E07, E19, from Run
- **Prevents:** Project code with a database login, which could forge ledger rows and read other projects (INV-4,
  INV-9, INV-14).
- **Rule:** A run sends rows and files to its door. The gateway supplies version id and row number, parses and counts
  the rows, computes the digest, and writes with `COPY`. It checks the grant at each load; another project may only
  read. It listens on local sockets only, and nothing outside the machine can connect to it.
- **Workers:** It starts with two worker processes (*proposed*), and each door belongs to one of them. A large save can
  therefore delay the other doors of its worker, relayed connections included. The store trial measures by how much and
  sets the number of workers. The gateway serves a door for each job, 25 at most, and 4 saves at once (*proposed*);
  further saves wait.

### pyforge-pipeline-workbench:AD-31 — One run writes one version of a dataset, pending until its node or its run has ended well

- **Binds:** E04, E07, E08, E19, from Run
- **Prevents:** A partial version that someone loads, and a good run whose data is thrown away.
- **Rule:** The keys are: `dataset`, unique by project and name; `dataset_version`, unique by run and dataset;
  `version_save`, unique by version and number; `json_row`, by version and row number; `stored_file`, by project and
  digest; `version_file`, by version and path. The first two tables are the ledger, and the others say what a version
  holds. The first save opens a `pending` version. Each save is one transaction, and a save that is sent again changes
  nothing. The gateway seals a version as `held` when its node is done. **When the run succeeds it seals every version
  still pending;** it reads that from the run's state. After any other end it deletes those, and the record names each.
  Only the run itself reads a pending version.

### pyforge-pipeline-workbench:AD-32 — "Latest" is the newest held version of an import or of a succeeded run that is no replay

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A replay that pushes last year's figures into next week's run.
- **Rule:** A version gets the next number of one sequence in the transaction that makes it held, and *newest* always
  means the highest of these numbers. `latest` is the newest held version, optionally among those with given tags, from
  a run of the product that succeeded and is not a replay, or from an import. If two runs of one pipeline end in another
  order than they started, the one whose version was held last is latest. For a carried dataset or a cache, "newest"
  means the same. The latest on a day is chosen among the versions that were held by the end of that day (`E19`, line
  6). Versions of a failed run and of a replay load by exact id. A replay's versions carry a mark, never count for "keep
  the last N", and never feed a published view.

### pyforge-pipeline-workbench:AD-33 — Columns travel with their types, and a digest covers content, not storage

- **Binds:** E04, E07, E08, from Repeat; E19, for `file-v1`, from Run
- **Prevents:** An integer that comes back as a float, and equal data with unequal digests on two backends.
- **Rule:** The client sends a column descriptor (name, order, logical type, unit, time zone, source type) and then
  rows as JSON arrays in that order. The ledger row holds the descriptor, and the row table the arrays. The save
  refuses, and names the column, for a type outside the closed list, for two columns of one name, for a name that is
  neither text nor a whole number, and for text with a zero character, which `jsonb` cannot store. Missing is `null`;
  not-a-number and both infinities are fixed words in a floating-point column. The digest `rows-v1` is a SHA-256 over
  the descriptor and the canonical text of the rows in order, in however many saves and in whatever backend. `file-v1` is a
  SHA-256 of a file's bytes, or of the sorted names and digests of several; modification times are kept beside it and not
  in it. Nothing compares digests with different names.

### pyforge-pipeline-workbench:AD-34 — Pruning removes rows and never the ledger row

- **Binds:** E04, E07, E19, from Run
- **Prevents:** A run record that points at nothing (INV-15).
- **Rule:** `web` writes a prune order, and the gateway deletes the rows or bytes and marks the version `pruned`. No
  process may delete the ledger row of a held version. The gateway skips a version that an unfinished run names. A
  stored file goes when no version of its project names it. Before it adds such a name, and before it removes a file,
  the gateway takes a lock on the file's digest in the database, so that no worker removes a file that another one is
  about to use. The owner's setting in the service wins over a number in the project's catalog.

### pyforge-pipeline-workbench:AD-35 — A storage backend implements five calls, and the ledger stays outside it [ADOPTED]

- **Binds:** E04, E15, E19, from Run
- **Prevents:** A second list of versions beside the ledger, and grants or pins written again for each backend.
- **Rule:** A backend implements `open` a version, `append` canonical rows or files, `seal` and return a location and
  size, `read`, and `drop`. It runs in the gateway. The ledger, keys, pins, grants, "latest", digests and prune orders
  stay outside it. An owner chooses a backend for each dataset. The first release ships `file`, which stores kept
  files as they are, and from release Repeat on `postgresql-jsonb` for rows (ruling 27); DuckLake follows
  (pyforge-pipeline-workbench:AD-66). A backend that stores files writes the bytes first and the ledger row second, declares that its
  save is not one transaction, and has its orphans swept.

### pyforge-pipeline-workbench:AD-37 — Lineage is read from the ledger, never from a second graph

- **Binds:** E07, E08, E29, from Prove; the facts from Run
- **Prevents:** Two lineage graphs that disagree.
- **Rule:** Two facts make the graph: a version names the run and the node that wrote it, and a `run_input` row names
  each version that a run read, with the node and the mark of pyforge-pipeline-workbench:AD-18. One function turns a run record into
  OpenLineage events. They name the run by the product's own id, which is a UUID as the standard asks; Kedro's run id is
  a time and not one. They name a stored dataset by install address and `project/dataset`, and an outside one by
  OpenLineage's naming rules. All facts stand in the `COMPLETE` event.

### pyforge-pipeline-workbench:AD-43 — Sign-in goes through the provider, and the service asks again

- **Binds:** E05, E09, E10, E18, E22, from Run; the provider from Repeat
- **Prevents:** A person who left a group last week and still starts runs.
- **Rule:** django-allauth handles OpenID Connect and the one local account, which is the first administrator's (ruling
  29). That account has a second factor, and a command on the machine makes a new code for it. A wrong set-up code
  counts like a failed sign-in, an unused code ends after 24 hours (*proposed*), and a new code ends the one before it
  (ruling 87). When a new second factor is set, the lost one stops working and every open sign-in of the account ends;
  its API tokens stay (ruling 88). From `E05` on everyone else signs in through the provider, and that account stays as
  the way back in. More local accounts come when a team without a provider asks.
- **Groups:** `web` keeps the refresh token encrypted and reads a person's groups again on the first request after 5
  minutes (`E05`, line 5). That request waits for the provider, 5 seconds at most, and is denied on any failure. A timer
  or a token of that person is checked in the same way when it is used, and needs the provider's **offline access**;
  without it the service refuses to make one. A project's token does not depend on a person.
- **A fresh sign-in:** An approval, an import, and a change of a grant, a secret or a project's repository address
  (ruling 93) need a sign-in confirmed in the last 10 minutes.
- **How long a sign-in lasts:** 24 hours (*proposed*), with no shorter limit for a page that nobody uses, and until the
  person signs out. WCAG 2.2 (2.2.1) asks for no warning above 20 hours, and an act that matters asks for a fresh
  sign-in all the same.
- **A request from another site:** The cookie of a sign-in belongs to the console's host name alone, is `HttpOnly` and
  `SameSite=Lax`, and is `Secure` on every address but the loopback one. An act that changes something and comes with
  that cookie also needs the token of the console's own form and the console's own origin. Without both it is refused
  before anything is written but the record of the refusal. The API takes a token in its header, and the cookie alone
  opens no call there that changes something.

### pyforge-pipeline-workbench:AD-44 — One grant table, one question: may this actor do this to this object?

- **Binds:** E01, E04, E05, E16, E22, from Run
- **Prevents:** Two answers to one permission question, and code execution open to every account.
- **Rule:** A grant names a holder (person, group or project), a role and an object (install, project or dataset). The
  role on the install is *administrator*, and it gives no grant on a project (`E22`, line 7); the roles on a project are
  the viewer, the runner and the owner of `E05`, line 4. **To register a project is a right on the install, and nobody
  holds it until an administrator grants it** (ruling 23); until `E05` the first administrator registers each project
  and owns it. `can(actor, verb, object)` is the only check, and every list starts from `visible_to(actor)`. A token
  belongs to a person or a project, is stored as a hash, is shown once, and carries scopes from `read`, `load`, `run`
  and `report` that cannot exceed its holder's grants. It expires after one year at most. Whoever holds it can list and
  end it, or an owner if it is a project's, and making and ending one leave an audit event (`E22`, line 14; `E16`, line
  10).

### pyforge-pipeline-workbench:AD-45 — Audit events are added, chained, and removed only when their period has ended

- **Binds:** all, from Run
- **Prevents:** A quiet edit of who did what (INV-16).
- **Rule:** The roles of `web`, supervisor and gateway may add an event, through one function in the database, and may
  change or delete none. The function takes a lock on the end of the chain, stores the hash of the event before, the
  date until which the event is kept, and the database role that called it. An operation calls it last, just before it
  commits, so audited acts are written one after another and each holds the lock briefly. A daily job of the `install`
  account removes events from the oldest end only, once each has passed its date, and leaves the last removed hash. The
  audit page and each bundle show the latest hash, and say that a database superuser can rewrite the chain.
- **What it does not show:** The role says which component wrote an event, and not that the named person acted. How the
  supervisor checks an approval without trusting `web` is left to `E09` ([deferred](#explicitly-deferred-decisions)).

### pyforge-pipeline-workbench:AD-46 — A project's own credential fetches its code, from listed hosts and listed branches [ADOPTED]

- **Binds:** E01, E05, E07, E12, E14, E18, E20, from Run; blocked commits from E05 on
- **Prevents:** One identity that reads every repository for everyone, an address inside the network, and a branch of
  somebody's own that receives the project's secrets.
- **Rule:** Each private project has its own credential: a deploy key pair that the supervisor makes, or an HTTPS token.
  Private repositories come with release Watch (`E20`, line 1). The service treats a fetch that works with it as proof
  that whoever entered it may read the repository; a public repository needs none. The service has no `git` identity of
  its own. It accepts `https` and `ssh` addresses on listed hosts, an SSH host with its host keys, and refuses a user or
  password in the address and a name that starts with a dash. The first release fetches no submodule and no large-file
  object.
- **A new address:** Only someone with the owner role on the project can change its repository address (ruling 44;
  `E01`, line 23). Until `E05` that is the one account that there is (ruling 29). The new address keeps the rule above,
  and the act needs a sign-in confirmed in the last 10 minutes (ruling 93) and leaves an audit event. A run that is
  queued ends as `cancelled` before it starts, with the reason that the address changed; one that is going on is not
  stopped (ruling 94). No secret that was entered for the old address goes to code from the new one
  (pyforge-pipeline-workbench:AD-12). A commit runs again, in a replay too, only if a listed branch at the new address holds it
  (`E05`, line 11; pyforge-pipeline-workbench:AD-61).
- **Branches:** A fetch job resolves a branch or tag to a full commit id and **refuses a commit that no listed branch
  contains** (ruling 23), because a git host may serve any commit by its id. A project lists its default branch until an
  owner adds more. A kept archive runs, in a replay too, only while a branch that held its commit is listed. So a commit
  that was fetched before a force-push took it off its branch still runs, because a replay must work then (`E05`, line
  11), and it gets the project's secrets of today. Until `E05` the one account that there is (ruling 29) can stop it by
  taking the branch off the list, which stops every commit of that branch.
- **Blocked commits:** From `E05` on an owner can block one commit by its id (ruling 42). The supervisor then refuses
  every run of it here, as soon as it knows the commit: a replay, a timer and a new request. One that already waits ends
  as `cancelled` at the claim, and one that is going on is not stopped by it. A block stops that commit and not those
  built on it. Nor does it reach what the commit wrote: such a version can still be "latest", carried or a cache, and a
  later run loads it with the secrets of that day, so the owner prunes those versions (pyforge-pipeline-workbench:AD-34). An owner can
  lift it; both acts leave an audit event.

### pyforge-pipeline-workbench:AD-47 — One HTTP API, generated from the operations

- **Binds:** all, from Run
- **Prevents:** An API that lags the console, and clients that break on an upgrade.
- **Rule:** The API is JSON under `/api/v1`, written with django-ninja over the operations. Its OpenAPI 3.1 file is
  committed, and continuous integration shows any change. An error has a stable `code`, the reason and one next act
  (INV-30). A fault that nobody foresaw answers with status 500, the code `internal_error` and a number that stands in
  the service's own log, and never with the text of the error; the console's page says the same (*proposed*). The API
  refuses an unknown field, and a request that sets requester, state, time or result. Lists page by
  cursor. A request that creates something accepts an idempotency key, and the console's forms send one. The service
  limits sign-ins, failed tokens, run requests and hook events with the rate limits that django-allauth and django-ninja
  bring where they fit; the counts are in Django's database cache, so they need no further service.

### pyforge-pipeline-workbench:AD-49 — An export is rendered in a job, and it says where it came from

- **Binds:** E08, E27, from Prove
- **Prevents:** A number that nobody can trace, and project text parsed inside the service.
- **Rule:** The supervisor builds an **export document** from the record: JSON about one run, one comparison or one
  dataset version, holding only what the person who asked may read. An exporter's `render(document)` returns files, in
  an `export` job on the tool image, with no network and no project code. The core supplies a **stamp**: run ids,
  version ids and digests, record digest, who exported it and when, the marks, and an address to check it. The exporter
  prints the stamp where a reader sees it (INV-27). A rendered file stays 24 hours, for the person who asked.
- **Why:** The evidence bundle could be put together without a job, because it holds the service's own JSON and bytes
  that nobody opens. It takes the job all the same, so that the first exporter and the later ones go one way
  (pyforge-pipeline-workbench:AD-7), and the tool image is there from release Repeat on for comparisons.

### pyforge-pipeline-workbench:AD-50 — The evidence bundle is signed, and says what it does not prove

- **Binds:** E08, E09, from Prove; the digest of each field and of a late report, E01 and E16, from Run
- **Prevents:** A manifest that whoever edits the bundle can compute again.
- **Rule:** When a run record closes, the supervisor stores its digest and adds it to the audit chain; `web` does the
  same for a reported run and for each late report (pyforge-pipeline-workbench:AD-27). That digest covers a digest of each field, from
  the first record on, so that a value blanked later leaves the rest checkable, whatever the operator decides under
  ruling 38. A bundle is one ZIP file with the contents that `E08` lists, `SHA256SUMS`, and a manifest that the
  supervisor signs **in the format of `ssh-keygen -Y sign`**. The digests of the files come from the `export` job's
  standard output. A reviewer needs `sha256sum` and `ssh-keygen -Y verify`. The first page says what the bundle does not
  show (`E08`, line 9): the signature says which install made it, and not that nobody had taken over a component there.
- **Keys:** A reviewer gets the key's fingerprint from the install or its administrator, and not from the bundle; one
  operation shows it, with the public half, to every signed-in person (`E08`, line 11). When an administrator replaces
  the key, the service keeps each former public key with the dates of its use and the reason, retired or lost (`E08`,
  line 12, *proposed* there). The key that signs a release of the product is another one (pyforge-pipeline-workbench:AD-54).

### pyforge-pipeline-workbench:AD-51 — The service renders the console and draws the graph from numbers

- **Binds:** all with a page, from Run; the graph (E02) from Watch
- **Prevents:** A second application with its own state, and project markup inside the console.
- **Rule:** Pages are Django templates with a vendored htmx 2 and small modules. The service serves every script,
  style and font, and its content policy allows no other origin. Project text stays text. **The service draws the
  graph itself.** The check job lays it out with Graphviz once for each commit and pipeline, with namespaces open and
  folded, and returns coordinates; the service checks that they are numbers and draws the SVG. A run's page adds a
  class and a word for each state. Beside the graph stands a list with every fact it shows (INV-19). The design system
  owns every visual choice (INV-31).

### pyforge-pipeline-workbench:AD-52 — Pages that a project controls live on another host name

- **Binds:** E02, E22, E25, from Watch
- **Prevents:** A page made by project code that acts as the person who opened it, or that loads scripts, styles, fonts
  or data from an unlisted host.
- **Rule:** `web` serves viewers under a **host name of their own**, because cookies are scoped by host and not by port;
  an install may also give them another port. For that name `web` runs no console code: it drops `Cookie` and
  `Set-Cookie` in both directions, sends the files on from the gateway unopened, and sends `no-referrer`, since the path
  holds a ticket. The policy of each response allows scripts, workers, styles, fonts, data and connections from that
  host only, and `default-src` refuses every other kind of load. The policy does not stop a page from sending what it
  shows by another way, such as leading the browser to another address or WebRTC (general knowledge). A ticket is made
  for one person and one viewer, lasts 15 minutes, and is renewed while the person may see the project; `web` checks the
  grant every 60 seconds.
- **The first viewer** is Kedro-Viz, as a **build**: a `view` job writes a static site with the project's own
  environment and with usage reporting off, and the store keeps its files. The job checks that the site is complete,
  because the command ends with code zero when it fails (*source*). The site holds the code of the nodes and the
  parameter values of the commit, so whoever may see the project can read them; the runner blanks the values of
  sensitive parameters (pyforge-pipeline-workbench:AD-14) before it sends the site.
- **Open until its spike:** The policy also sandboxes the page. Kedro-Viz 12.6.0 reads its data from its own address and
  uses the browser's storage (*source*), so it probably needs the rights of its host's origin. With those rights the
  viewers of all projects share one origin: only a path that nobody can guess keeps them apart, and one page can read
  and change what another left in the browser. If the spike of `E02` finds that Kedro-Viz needs them, it gets them.
- **With one name only,** the viewer is off and the page offers the built site as a download. An install on the loopback
  address has two names already: `localhost` for the console and `127.0.0.1` for viewers.

### pyforge-pipeline-workbench:AD-54 — One archive, one installer, two modes [ADOPTED]

- **Binds:** E06, E22, from Run; signed and complete offline from Prove
- **Prevents:** An offline path that nobody tests, and a published default secret (INV-11).
- **Rule:** A release is one archive: the packed service environment, the base image, the **tool image** (Python and
  DuckDB, for `compare` and `export` jobs), a sample project with its environment, systemd units, the installer, the
  client package and a package list. An online install downloads that same archive and follows the offline path. Run
  again over an install, the installer finds the existing database, changes nothing, says so and names the next step; it
  never initialises over one (ruling 86). Release Run is published as a release on GitHub alone (ruling 110). The service
  refuses to start with an example value. It listens on the loopback address until an administrator gives it a
  certificate or names a trusted proxy, and never serves plain HTTP on another address.
- **Supported mode:** one step as root makes the six accounts of pyforge-pipeline-workbench:AD-59 with their id ranges, folders and
  units, the file system of the `runs` account with its quotas (pyforge-pipeline-workbench:AD-9), and a rule that lets a group of
  administrators start and stop the units. Nothing of the product runs as root afterwards. Upgrade and backup are units
  of the `install` account. An administrator starts them through that rule and never signs in as the account. They need
  no root, unless a release changes a unit or an account; a restore on a clean machine is part of the root step there.
  After the install, root is used for these two and for two more: a higher ceiling of the disk limit (pyforge-pipeline-workbench:AD-9)
  and another number of files in a workspace (pyforge-pipeline-workbench:AD-60). Ruling 52 has all four.
- **An unfinished install** (*proposed*): The installer writes a mark as its last act. Without that mark it takes what it
  finds for an install that was broken off, goes on where that one stopped, and starts no database afresh over one that
  it finds. With the mark, ruling 86 holds as above. The ruling speaks of a machine that already has the service.
- **A newer build of release Run** (*proposed*): The root step, run again with that build, starts it and keeps the data. An upgrade
  with a backup of its own comes with `E21`, so until then the guide has the person stop the service and copy the
  database and the kept files first.
- **Exit codes** of the installer and of each command (*proposed*): 0, done or nothing to do; 1, refused and nothing
  changed; 2, the command was written wrongly; 3, broken off, by an interrupt, a closed pipe or a failed write, so run
  it again; 70, a fault of the command itself.
- **Release key:** An archive is signed with one key that the maintainers hold and no install has. The product publishes
  its fingerprint apart from the archive (`E06`, line 11). On a first install the guide has a person check the signature
  before unpacking, because the installer lies inside the archive. The installer checks it again. On an upgrade the
  installed release checks the new archive with the key that it kept from the first install. Either stops when the
  signature does not match (`E06`, line 6).
- **Trial mode:** no root, chosen with the option `--trial` on the same install command; without root and without that
  option the installer names root access as missing, changes nothing and names the option (ruling 85). Every process and
  container runs under the installer's own account. The foot of every page, every run record and the health page say
  "trial install": an escaped job reaches the service, its secrets and that person's files, and a job can fill the disk.

### pyforge-pipeline-workbench:AD-55 — An upgrade backs up first, adds before it removes, and goes on with live runs

- **Binds:** E21, from Watch
- **Prevents:** A failed upgrade that takes the data with it, and a backup that gives away every secret.
- **Rule:** The installer pauses new claims, backs up, puts the new release beside the old one, migrates and starts. The
  migrations of a release only add. What it stopped using goes with the release after it, so to go back by one release
  means to start the old one. Live containers keep running: a door opens again, and the client retries for 10 minutes. A
  connection that a run holds through the relay stays with the old gateway process, so an upgrade cuts none (`E21`, line
  2). That process takes nothing new and ends with its last connection, or when an administrator ends it.
- **Backup:** A unit of the `install` account makes one each day at a place that an administrator has named (`E21`, line
  9, *proposed* there), and one before each upgrade. It holds a dump of the database, the kept files, the code archives
  and the keys, and is **encrypted to a recovery key**, whose private half the installer shows once and does not keep.
  Each service account writes its own keys, already encrypted to that key, into a folder that `install` may read, at
  install and after each change, so `install` never sees one in clear. A kept file is named by its digest and never
  changes, so it is written once. The last 7 daily backups stay (*proposed*). Environment images are left out unless an
  administrator asks for them. `install` also signs each backup, with a key whose public half the installer shows beside
  the recovery key.
- **Restore:** It needs a backup, the private half, and the public half of the signing key; it refuses a backup with
  another signature. On a clean machine it is part of the root step. With the daily backup one day is lost at most, and
  the service answers again within 4 hours (`E21`, lines 9 and 10, *proposed* there). A run that was live in the backup
  becomes `lost`. The rest is as it was at the backup, so an ended token, a removed grant, a pruned value and a replaced
  signing key are back, and an administrator goes through them.
- **A test of a restore** needs the private half too. It restores the last backup into a database and a folder of their
  own beside the service, checks both, deletes them and records the date for the health page (`E21`, line 7).
- **A replay after a restore** needs the environment of the run. It comes from a backup that holds images, from an
  environment that somebody packed (`E06`, line 12), or, with the internet, from a new build, while an index still
  serves every package of the lock.

### pyforge-pipeline-workbench:AD-56 — The code is in one folder with a lock of its own [ADOPTED]

- **Binds:** all, from Run
- **Prevents:** A product that cannot leave the tree it grows in, and a test that passes only inside that tree.
- **Rule:** All code lives in one folder of this repository, `src/domains/pyforge-pipeline-workbench/` (ruling 66), with
  its own manifest, lock (ruling 49), tests, the definitions of its test lanes and Apache-2.0 licence (ruling 13).
  Nothing in it reads a path outside it, and it imports nothing of the estate (pyforge-pipeline-workbench:AD-1). The product gets no
  repository of its own (ruling 60). The folder later moves as it is to the foundry, the estate's private repository
  (rulings 57 and 64). What this decision shares with the estate's other products is in [steward's record of the
  pattern](../../../../../../docs/dreams/pyforge-steward.md#2026-12-25--a-product-is-built-here-stands-alone-and-moves-as-it-is).
- **Tests run from the installed packages:** Every test lane builds the product's packages, installs them into a clean
  environment and runs from there (ruling 57). The lanes that a hosted runner can do run in a CI job
  of the product's own, which starts only when the product's folder changes (ruling 74). The lock carries test
  environments for Python 3.11 to 3.13 and pandas 2 and 3 (ruling 74), so that the client package is tested where
  projects run (pyforge-pipeline-workbench:AD-28).
- **Public from the first commit:** This repository is public, so the code is public from its first commit here. It
  holds the public source until the cutover, the day on which the estate's root of record moves to the foundry (ruling
  63). Where the public source stands after that day is open, because the foundry is private. The operator decides on it
  before the cutover.
- **The check of INV-23:** The check for names, files and credentials of the earlier concept is a script that the
  operator runs on the operator's own machine before each push (ruling 73). The first push makes the first code public,
  so the script runs before that one too. The script and its list stay outside this repository, which would publish
  them, and the list is a private file. A session writes the script, and only the operator writes and holds the list
  (ruling 75). A person also reads the first commit and large additions (ruling 100).
  The script is installed as a pre-push hook on that machine, so every push from it runs the check, an agent
  session's too, and a pull request that anyone else made waits for the operator's own run (ruling 108).
- **Signed records:** A walk, a trial or a review that a person did leaves a dated file in `evidence/`, which the operator
  commits. A command of the folder checks the author of that commit and refuses a record that is not whole (ruling 113).
  An agent session on the operator's machine commits under the same name, so the command cannot tell the two apart.

### pyforge-pipeline-workbench:AD-57 — Kedro sits behind one adapter, from release 1.9.0 [ADOPTED]

- **Binds:** all with the client package, from Run
- **Prevents:** Kedro details all over the code, and a base on parts that Kedro calls experimental.
- **Rule:** Only the client package's `kedro_adapter` module imports Kedro. It uses `bootstrap_project`, `KedroSession`,
  the inspection API, the documented hooks, the runner classes, the dataset base class and one private detail, the
  signal of a finished node (pyforge-pipeline-workbench:AD-20). It uses neither Kedro's server nor its service session, which Kedro
  1.9.0 still calls experimental (ruling 32). A project needs Kedro 1.9.0 or a later 1.x (ruling 33); an older release
  joins only when an outside team names its version. Each release of the product tests 1.9.0 and the newest 1.x. The
  runner switches Kedro's usage reporting off, unless an administrator has allowed it for the project; the project's own
  `.telemetry` file still decides inside it (ruling 95).

### pyforge-pipeline-workbench:AD-58 — The service follows the estate's pins and plans one move

- **Binds:** all, from Run
- **Prevents:** A stack that the estate cannot build.
- **Rule:** Python 3.14, Django 5.2, psycopg 3 and PostgreSQL 17, which the installer brings. A team's own server waits
  for `E11`. No `django.tasks`, which came after Django 5.2. The service moves to Django 6.2 when the estate's pin
  moves, before April 2028.

### pyforge-pipeline-workbench:AD-59 — Each component but the runner has an account of its own [ADOPTED]

- **Binds:** E21, E22, from Run
- **Prevents:** One flaw that at once opens the keys, the Podman socket and the database files of all.
- **Rule:** The root step makes six accounts without a login (ruling 34): one for each row of [the
  table](#components-and-accounts) but the runner. **A secret is kept in a folder that only its own account may read**;
  other settings are in one file. The database that the installer brings listens on a local socket only and maps each
  account to its role, so no database password is on the machine. The gateway's file socket accepts `web` and nobody
  else, by the caller's account. Release files belong to `install` and are read-only to the rest; `install` may also
  read the kept files, for the backup. One table in the contracts folder says which account may open which folder and
  socket. A test starts a shell as each account, tries them all and compares.

### pyforge-pipeline-workbench:AD-60 — What a run or a hook sends has a quota, and the disk has a floor

- **Binds:** E01, E04, E16, E19, E21, from Run
- **Prevents:** One run that fills the disk under PostgreSQL and stops every project.
- **Rule:** The gateway counts what crosses a door, `web` counts what a hook sends, and the supervisor counts the log.
  What a run reads has no quota. An administrator can change each value, but for the number of files in the workspace,
  which the root step sets (all *proposed*):

| Quota for each run | Default | At the limit |
|---|---|---|
| Rows of one version; bytes of one row | Set by the store trial; 1 MB | The save is refused, and its node fails |
| Dataset versions; kept bytes, rows included; kept files | 500; 10 GB; 100,000 | The run is `stopped`, by the quota's name |
| Events; events in one second | 100,000; 100 | `stopped`; the door slows down |
| Relayed connections at once; relayed bytes | 256; 20 GB | The connection is refused; `stopped` |
| Log kept; log written | 100 MB; 1 GB | The middle is cut; `stopped` |
| Files in the workspace | 1,000,000 | The write fails, by the quota of the slot; the run is `stopped`, by the name `disk`, if the supervisor can learn of it (pyforge-pipeline-workbench:AD-9) |
| Reported run: events; events in one second for one token | 100,000; 50 | Refused with a code; the gap shows |

  **The floor:** with less than 10 GB free on the service's disk, the gateway takes no more bytes, the supervisor
  claims nothing, and the console says so; logs, audit events and states still have that space. On the `runs` file
  system there is no claim when the quotas of all live jobs do not fit (pyforge-pipeline-workbench:AD-9).

### pyforge-pipeline-workbench:AD-61 — Every kept result belongs to one project

- **Binds:** E01, E02, E06, E07, from Run
- **Prevents:** A project that gets another's code by naming its commit, or poisons an environment which another then
  runs with its secrets.
- **Rule:** The supervisor skips a job whose result it holds **for the same project**. The keys: `fetch` by project,
  repository address, commit and folder list; `build` by the environment key; `check` by project, archive, image, Kedro
  configuration, values, owner-set variables and client version; `view` by project, archive, image, versions shown and
  client version; `compare` by project, both version digests and tool image. Only an environment that an administrator
  loaded may serve several projects: each run that it matches (`E06`, line 3).

### pyforge-pipeline-workbench:AD-62 — A job's files leave it through its door, under checked names

- **Binds:** E01, E02, E08, E19, from Run
- **Prevents:** A service process that follows a link or a name that a project chose, while it holds a key.
- **Rule:** No service process opens a job's volume. The runner sends each file over the door: a relative name, a size,
  a time and the bytes. The gateway refuses a name that is absolute, holds `..`, a backslash or a control character, or
  is longer than 1,024 bytes, and stores the bytes under their digest. The runner sends regular files only and refuses a
  dataset whose path is a link. The code archive is one opaque file that only a job unpacks. Two things take another
  way: what a job prints, which Podman writes to its log file (pyforge-pipeline-workbench:AD-23), and an environment, which Podman
  commits (pyforge-pipeline-workbench:AD-13).

### pyforge-pipeline-workbench:AD-63 — What two versions hold is compared in a job

- **Binds:** E07, E08, from Repeat
- **Prevents:** A comparison that cannot say what changed, and a service that opens a project's files.
- **Rule:** The service compares two run records field by field, and two versions by their digests: with the same digest
  they count as equal. For the rest, a `compare` job on the tool image gets both versions over its door, with no project
  code and no network, and returns counts: columns added, removed or retyped; rows added, removed and changed, by key
  columns that an owner named, else by position. It reads store rows, and kept files in Parquet, CSV or JSON lines, with
  DuckDB. Any other file is "different, as bytes". Digests with different names, and a pruned or unreadable version, are
  "not comparable".

### pyforge-pipeline-workbench:AD-64 — An import is an act of a signed-in owner, and no token can do it

- **Binds:** E19, from Run
- **Prevents:** A laptop token that uploads data which then becomes "latest", past ruling 12.
- **Rule:** An import gives a dataset a version whose origin is a person. The operation accepts one way in: a sign-in
  confirmed in the last 10 minutes, by a person with the owner role, in the console or through its API route. The walk
  of pyforge-pipeline-workbench:AD-4 tests that each kind of token is refused. The audit event names person, dataset, digest and
  reason. The bytes go from `web` to the gateway unopened, and the gateway marks every version that comes from `web` as
  an import. A file such as a pickle runs code when something reads it, so an import can bring code into a run: [the
  list](#what-this-design-does-not-protect-against) says so.
- **While a run carries the dataset:** An import into it is recorded like any other (`E19`, line 1). The version that
  the run then writes was built on an older one and is newer than the import. Its record names the version that it was
  built on, and the dataset's page says that the import is not in it. The same file imported again would become the
  newest and leave out what that run added. To keep both, the owner takes the run's version, puts the change into it and
  imports the result.

### pyforge-pipeline-workbench:AD-65 — The service says how it is, how long it keeps things, and when the disk will fill

- **Binds:** E08, E17, E21, from Watch
- **Prevents:** An install whose disk fills up while every page still says that all is well.
- **Rule:** Each process writes a heartbeat every 5 seconds. One health operation turns heartbeats, free space, the
  oldest queued job, the log's delay, and the last backup and the last tested restore into `ok`, `degraded` or `down`
  with a reason, and a monitor on the machine reads the word without a sign-in. Logs and events stay as long as their
  run record, and run records and audit events until an administrator sets a period (`E08`); logs may get a shorter one.
  The page shows the day on which each file system reaches its floor at the rate of the last 30 days (`E21`, line 5).

### pyforge-pipeline-workbench:AD-72 — Six seams make time, crashes, the network and load testable

- **Binds:** all, from Run
- **Prevents:** Rules on time, crashes and the network that nobody can test on purpose, and a test aid that ships with a
  release.
- **Rule:** The service has six seams (ruling 81). **One clock:** one source of time that the services and SQL both
  take, with the intervals of the loops as settings. **Named failure points:** places in the supervisor, the gateway and
  the installer at which a test stops them. **A replaceable name resolver** in the gateway, and a way to add a test
  certificate to jobs and to `web` on a test host. **A scripted stand-in for containers:** a test-only executor behind
  the `executor` protocol, and a scripted client that speaks the door by its contract. **A load generator:** a test-only
  command that writes projects and runs through `record`. **Stored times** for each phase of a run: claimed, created,
  acknowledged, project loaded and first node, and the time at which each log chunk was sent.
- **Out of a release:** Failure points, the test certificate and the load generator stand in no release archive.
- **Why:** Without them the rules on time, crashes and the network cannot be tested on purpose. The [test
  design](../test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md#1-blockers-to-fast-feedback-what-we-need-from-architecture)
  says what each one is for.

## Decisions for later releases

These are notes for whoever takes up an epic after the first release, as the PRD's lines for those epics are. The epic's
own document may change or drop them, except what a ruling settled and the four calls of pyforge-pipeline-workbench:AD-26, which the
first release already uses for its own executor. It reads the versions and outside facts again: they are those of
2026-12-24. What binds the first release is one row of the [conventions](#consistency-conventions), *What the first
release keeps for later ones*. The PRD cites several of these decisions, so each keeps its number.

### pyforge-pipeline-workbench:AD-26 — An orchestrator may execute a whole run, and the record says what that gives up

- **Binds:** E23, E24, from Hand over
- **Prevents:** A Dagster or Airflow run that looks as fixed and as isolated as one the product ran, and two clocks
  that start one pipeline.
- **Rule:** The `executor` protocol has four calls: `submit` takes the fixed request and a **dispatch id** and returns
  the orchestrator's own id; `poll`; `cancel`; `link`. The core checks, fixes, asks for approval and audits before
  `submit`. **The unit is one whole run**: one Dagster op or Airflow task calls the client's `run` command with the
  dispatch id. The client reads the fixed request with a token, loads the pinned versions, cannot save
  (pyforge-pipeline-workbench:AD-29), and reports. The run page has one sentence for each thing that the part weakens. A replay goes
  to the product's container. A part speaks to its orchestrator over the network and brings none of its libraries into
  the service. A timer stays `on` until the part confirms a schedule on the other side, and is then `handed over`;
  turning the part off leaves it `paused`.
- **Why:** The Kedro translators do not carry a fixed request. `kedro-dagster` reads parameter values when its
  definitions load; a launch can change those of one step, and a catalog entry that a parameter fills does not follow
  (*source*). `kedro-airflow` takes parameters when it writes the DAG file. Neither fixes a commit, a lock or an input
  version. What the estate's own Dagster translation gives and lacks is [compared
  below](#the-estates-dagster-translation-behind-a-sign-in).

### pyforge-pipeline-workbench:AD-36 — A reporting tool reads published views through a role of its own

- **Binds:** E13, from Grow
- **Prevents:** A dashboard that keeps reading after its grant is gone (INV-7).
- **Rule:** Publishing a dataset makes one view for it in a schema named `published`, which the gateway owns. For a new
  version the gateway builds a second view beside the first, with its indexes and rights, and gives it the first one's
  name in one transaction; if the build fails, the old view stays. Each reader is a PostgreSQL role for one grant
  holder, made by a command on the machine. Granting or revoking changes the right of that role in the same operation.
  One view holds one dataset, because a materialized view cannot filter rows for each reader.

### pyforge-pipeline-workbench:AD-38 — Meaning is a set of statements, and a proposal waits for a person

- **Binds:** E28, E30, from Show
- **Prevents:** Descriptions in three places, and an agent's guess that reads as fact (INV-28).
- **Rule:** A `metadata` module between `evidence` and `store` keeps **statements**: subject, field, value, origin
  (`project`, `person`, `agent`, `measured`), author, time, and status (`proposed`, `accepted`, `replaced`). An agent
  can only propose; an owner accepts, and both names stay. Relations between terms use a closed list of verbs. The
  fields follow the Open Data Contract Standard, so that a description leaves as one such file. A classification may
  tighten an export and never widens a grant. The estate's `boring-semantic-layer` keeps measures in project code, and
  the check job reports their names.

### pyforge-pipeline-workbench:AD-39 — A session is one run, one private lake and the time someone looks at it [ADOPTED]

- **Binds:** E31, from Leave nothing
- **Prevents:** Working data that outlives its purpose in a volume, a table or a backup (INV-29).
- **Rule:** An owner marks a pipeline *keeps no data* (ruling 17), and only the product's container may execute it. Its
  run gets a **session**, whose data lies in one folder that the gateway alone opens (pyforge-pipeline-workbench:AD-67). The run
  container ends as always; `view` and `export` jobs read through doors of their own. A session ends when its person
  ends it, after 15 minutes without a request, 2 hours after the run, or when the run does not succeed. Then the
  supervisor removes the containers, the gateway deletes the folder, both check that nothing is left, and an audit event
  says `removed`. The repair loop does the same after downtime. Swap and core dumps are off for its containers, and no
  backup includes a session. The page says what "removed" does not cover: disk blocks, a host's snapshot, and a file
  that somebody took.

### pyforge-pipeline-workbench:AD-40 — In a session the store dataset writes to DuckDB files in the folder

- **Superseded** by pyforge-pipeline-workbench:AD-67. It asked each project's lock for `duckdb`, and gave the client a second way to save.

### pyforge-pipeline-workbench:AD-41 — A run that keeps nothing leaves a receipt that says so

- **Binds:** E31, from Leave nothing
- **Prevents:** A receipt that carries data in disguise, and a promise of replay that nobody can keep.
- **Rule:** The record keeps the fixed request, times, state, sources read, and one ledger row for each dataset with the
  state `removed`: its shape and a fingerprint, or its name alone, as the owner chose. A secret of the install keys each
  fingerprint, so that nobody without that key can test a guess. The run's log goes to an unlogged table that is dropped
  with the session. `pg_dump` includes unlogged data unless it is told to leave it out, so the backup tells it. The
  receipt opens with what it cannot do: no replay, no comparison of rows, no "latest".

### pyforge-pipeline-workbench:AD-42 — An output leaves the session by hand, or waits in a tray for 72 hours at most [ADOPTED]

- **Binds:** E31, from Leave nothing
- **Prevents:** A timed run whose deck is deleted before anyone could fetch it, and an output that quietly becomes a
  store.
- **Rule:** While a session is open, a person looks at its dashboard or downloads what an exporter made. When a timer
  started the run, the exporter makes the files that the timer names, and the session ends. The files, never the
  working data, wait in a **tray** for whoever may see the project, and go after 72 hours (ruling 21), or sooner if
  the owner says so. The receipt says who fetched them, or that nobody did.

### pyforge-pipeline-workbench:AD-48 — An agent reaches the product through operations, and Kedro's tools stay on its own side

- **Binds:** E10, E26, from Ask
- **Prevents:** A tool that acts past the permission check, and other parties' servers inside the service.
- **Rule:** The agent door is the only agent server that the service runs, and each of its tools is an operation
  (pyforge-pipeline-workbench:AD-4). `kedro-mcp`, `kedro-skills` and `vizro-mcp` run beside the agent, in the developer's checkout,
  and hold no right in the product. None of them starts a run or reads a result; that is the gap the agent door fills.
- **Known on 2026-12-24:** `kedro-mcp` 0.1.2 does not start with the `fastmcp` that conda-forge resolves beside it, and
  what it gives is three text files ([knowledge
  base](../../../../../../.claude/docs/kedro-ecosystem-knowledge-base.md)). Nothing in the product needs it; `E26` tests
  it again before it names it.

### pyforge-pipeline-workbench:AD-53 — A project's page is read from stored facts, not written to a file

- **Binds:** E28, from Show
- **Prevents:** Documentation that is older than the last run.
- **Rule:** The page reads the snapshot of the newest commit that ran, the ledger and the accepted statements when
  someone opens it. Each block names its commit, run or author. A copy exists only as an export, with a stamp.

### pyforge-pipeline-workbench:AD-66 — DuckLake is the second backend, under the one ledger [ADOPTED]

- **Binds:** E13, E15, from Grow
- **Prevents:** Two answers to "which version", and a lake that a run can write.
- **Rule:** The backend `ducklake` implements the five calls of pyforge-pipeline-workbench:AD-35 inside the gateway: the catalog in PostgreSQL,
  the data in Parquet, DuckDB to read and write. Each project has a lake of its own. A dataset has one table for each
  column descriptor, partitioned by version id, and **a version is the rows that carry its id**. DuckLake keeps
  snapshots too, and nothing reads a version by one. The gateway commits the lake first and the ledger row second, and
  sweeps rows whose ledger row never came. A prune deletes the partition, expires the snapshots and removes the files.
  One writer at a time for each table, because DuckLake aborts an insert that meets a delete. No run, person or tool
  opens a lake: its own guide says that every writer must be trusted and every reader sees all metadata.
- **What must be built:** [The research on storage](../research/t9-storage-backends.md) found no Kedro integration. None
  is needed in a project, which saves through its door as before. New are the backend, its sweep and prune, and a move
  between backends that keeps the digest.
- **DuckDB line:** The service uses DuckDB 2.0, the long-term line, with DuckLake 1.1, no Ibis, and extension files
  that ship in the release, with automatic download off. A project's own DuckDB may be 1.5 or 2.0, since no project
  process opens a lake.
- **Proved first, before `E15`:** write, read and prune one dataset of the reference project. The one table for each
  descriptor falls if opening a lake with 1,000 versions takes over 1 second (*proposed*), if a prune leaves files, or
  if saves at the same moment fail and not only wait.

### pyforge-pipeline-workbench:AD-67 — A session works in a private lake behind the same door

- **Binds:** E31, from Leave nothing; replaces pyforge-pipeline-workbench:AD-40
- **Prevents:** A second way to save, rows left behind in PostgreSQL, and two processes that write one database file.
- **Rule:** For a session, the gateway opens a lake whose **catalog is a DuckDB file**, beside its Parquet files in the
  session folder. PostgreSQL is not its catalog, because DuckLake keeps small inserts in the catalog itself. The run
  saves rows and kept files through its door and does not know the difference; later jobs read them the same way. One
  process at a time may write such a file, so every door of a session, that of its `run`, `view` and `export` jobs,
  belongs to one worker of the gateway (pyforge-pipeline-workbench:AD-30). So the gateway is the server that ruling 17 mentions, and a
  project's lock needs no DuckDB. The check job refuses a pipeline that writes outside the session, unless the owner
  allowed that dataset by name. An owner may put the folder in memory, inside the run budget.

### pyforge-pipeline-workbench:AD-68 — A workbook or a deck prints its source in cells and on slides

- **Binds:** E27, from Show
- **Prevents:** A stamp that Office removes, and a deck that ships before anyone has tried it with a screen reader.
- **Rule:** The stamp of pyforge-pipeline-workbench:AD-49 is **printed text** on every sheet and slide. A custom property may repeat
  it and never carries it alone, because Office's Document Inspector removes custom properties, hidden sheets and notes.
  A detached signature over the file's digest goes with the export. The workbook uses XlsxWriter, which only writes,
  holds little in memory and takes text alternatives. The deck uses `python-pptx`, which documents no property for the
  text alternative, so `E27` tests that first. The Markdown deck is the text file and Marp's HTML; Marp's PPTX needs a
  browser and holds pictures of slides. A content credential inside the file (C2PA) is not used: an edited file no
  longer matches it, and the research found no Office program that shows one. The facts are from [the research on data
  products](../research/t13-data-product-features.md).

### pyforge-pipeline-workbench:AD-69 — A catalogue gets what it can read, beside a list of what it drops

- **Binds:** E29, E30, from Show
- **Prevents:** Lineage that arrives and cannot be joined, and a page that says a catalogue holds what it threw away.
- **Rule:** A sender for each catalogue uses the events of pyforge-pipeline-workbench:AD-37, on a listed host, behind a flag, and knows that
  catalogue's address and batch form: OpenMetadata wants its own path, a token and an `events` object, and reads only
  `COMPLETE` by default; DataHub takes a bare array and stores 26 of 38 standard facets, without run parameters. Each
  event carries the run's address, because the product's record stays the source. `E29` publishes the list of dropped
  fields for each catalogue that it names.

### pyforge-pipeline-workbench:AD-70 — A dashboard is a live view: one container, one socket, one ticket

- **Binds:** E25, from Show
- **Prevents:** A core that depends on Vizro, and a dashboard that anyone can open.
- **Rule:** The `viewer` protocol gets a second form: a web application of the project, in a container of its own, that
  serves one Unix socket in its door under a path prefix. The runner first places the versions asked for at their
  catalog paths, as in a run. The host name, ticket and policy of pyforge-pipeline-workbench:AD-52 hold; only the gateway can enter
  the door's folder, so `web` passes the connection through it. The view ends after 15 minutes without a request and
  counts against the run budget. It learns nothing about who watches: it shows what its project may read. Its definition
  lives in the project's code and never in a form, because a Vizro configuration can name code to import. Nothing in the
  core knows Vizro. That matters more since a Vizro maintainer wrote in October 2026 that the team is [reducing its
  public work](https://github.com/mckinsey/vizro/issues/1157#issuecomment-6341131313).

### pyforge-pipeline-workbench:AD-71 — A part written by others is a package that an administrator listed [ADOPTED]

- **Binds:** E32, from Grow
- **Prevents:** Code that loads because someone installed it.
- **Rule:** Packages by others come after the first release (ruling 24). A package publishes its class under one
  entry-point group for each protocol. It loads only if an administrator has listed it, its flag is on, and its protocol
  version fits. It is trusted code inside the service, and the page says so. It passes the same suite as the product's
  own parts.

## Alternatives considered

What else was possible, why it lost, and what the choice costs. "Ruled" means that the operator chose, with the number
of the [ruling](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#operator-rulings-2026-12-23). Every other reason is this
document's, and the operator can overturn it. The PRD's [section of the same
name](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#alternatives-considered) weighs the shape of the
product; this one weighs how it is built. A reason marked *general knowledge* is in no file that this design read.

### The shape of the service

| Decision | Not taken | Why it lost | What the choice costs |
|---|---|---|---|
| pyforge-pipeline-workbench:AD-1 | Build on the estate's platform host | Ruled (31). An outside team could not install the product without the platform | Bounded starts, a ceiling for each caller, a sweep for lost runs, reading flags and rate limits are built a second time |
| pyforge-pipeline-workbench:AD-2 | A container for each service component | Each account would need a Podman store of its own, and the supervisor would sit in a container of the tool that it controls | The packed environment must run on the host itself |
| pyforge-pipeline-workbench:AD-2, pyforge-pipeline-workbench:AD-24 | Celery with Redis for the work, WebSockets for the pages | A broker is a second store to install, secure and back up on one machine. Nothing goes up a live page's stream, so one direction is enough | PostgreSQL carries the queue, the notices and every log line |
| pyforge-pipeline-workbench:AD-3 | One module for runs and their record | The record would fall with the engine if Kedro ships a console of its own | A border between two modules, and a second test run without the engine |
| pyforge-pipeline-workbench:AD-4 | Checks in each view, and Django's admin site | One rule would be written many times, and the admin site changes models past every rule | An entry in the registry for each act, however small |
| pyforge-pipeline-workbench:AD-5 | A flag service, or the reader of `django_pyforge` | A service is one more process that must answer; the reader comes with the platform host, which ruling 31 leaves out | A small provider of the product's own |
| pyforge-pipeline-workbench:AD-7 | Packages that others write, from the first release | Ruled (24). A promise to others fixes each protocol before a second part has tried it | Until `E32` a team that wants a part of its own changes the code |
| pyforge-pipeline-workbench:AD-26 | A console over Airflow, Argo or Dagster | A run there keeps none of the isolation, limits and fixed environment that the product promises (PRD, Alternatives considered) | The run engine, the largest piece of the first release, is built |
| pyforge-pipeline-workbench:AD-43 | Groups read once, at sign-in | Someone who left a group keeps its rights until the sign-in ends | While the provider is down, people lose access after 5 minutes. Runs go on |
| pyforge-pipeline-workbench:AD-44 | `django-guardian` | The library catalog lacks it, and the question "may this actor" needs one answer for people, groups, projects and tokens | A grant table of the product's own |
| pyforge-pipeline-workbench:AD-47 | An API written by hand beside the console | It lags the console, and INV-22 fails with nobody noticing | The operations' schemas decide the shape of the API |
| pyforge-pipeline-workbench:AD-51 | A single-page application, or Kedro-Viz's React component for the graph | A second application with a state of its own. The component needs React 18 and offers no server rendering, so the page is empty until its script runs ([design](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md#how-it-is-built)) | The service draws the graph, with few ways to explore it. Kedro-Viz stays for that |
| pyforge-pipeline-workbench:AD-58 | `django.tasks`, or the newest Django | The estate builds on Django 5.2, which has no such module; and in Django 6.1 it ships without a worker ([research](../research/t5-django-python-stack.md)) | One planned move before April 2028 |

### Jobs, isolation and secrets

| Decision | Not taken | Why it lost | What the choice costs |
|---|---|---|---|
| pyforge-pipeline-workbench:AD-6 | Read `git`, locks and archives in the service | A hostile repository could then attack a parser in a process that holds keys | A container start for each new commit, lock and set of values |
| pyforge-pipeline-workbench:AD-8 | A process for each run, without a container | Ruled (10). Processes of one account can read each other's files | The time that a container takes to start, which nobody has measured |
| pyforge-pipeline-workbench:AD-8 | Docker | Its daemon runs as root | Podman must be on the host |
| pyforge-pipeline-workbench:AD-8 | `--userns=auto`, an id mapping for each job | It is the stronger wall, and it re-owns the image for each mapping: 2.1 GB for each run of the reference project (general knowledge) | All jobs share one mapping, so the wall between two jobs is the user id and the container |
| pyforge-pipeline-workbench:AD-8 | A virtual machine for each run | Ruled (40), after the comparison [below](#a-virtual-machine-for-each-run) | A flaw in the kernel is enough to get out |
| pyforge-pipeline-workbench:AD-8 | A kernel in user space between a job and the host, such as gVisor | It answers a job's system calls itself, so each file and network call takes a longer way, and data work makes many; some programs do not run on it (general knowledge). The library catalog lacks it. It is the smaller step if ruling 10 is ever given again | The same |
| pyforge-pipeline-workbench:AD-9 | Podman's own quota for each volume | It needs root while the service runs (*manual*) | Both quotas are set at install |
| pyforge-pipeline-workbench:AD-9 | Measure each workspace every 2 seconds | A walk over 24 workspaces of a million files does not fit in that time (general knowledge), a job passes the limit between two looks, and nobody looks while the supervisor is down | Two quotas for each slot, which the containment trial must show to work with rootless Podman |
| pyforge-pipeline-workbench:AD-10 | A filtered network | A filter knows addresses and not names | A relay of our own on a security path, and both hosts of a redirect in the list |
| pyforge-pipeline-workbench:AD-10 | An HTTP CONNECT proxy behind the same door | It sees names too, and it is a known protocol. But each client library must be told of it, sources that do not speak HTTP cannot use it, and nobody has checked how the reference project's libraries behave | The hosts file and one loopback address for each name |
| pyforge-pipeline-workbench:AD-11 | Environment options of the container, or Podman's secrets | Both stay on the host, in the container's settings or in Podman's store | The runner must read its orders before it does anything else |
| pyforge-pipeline-workbench:AD-12 | Seal the listed branches and hosts with each secret too | After each new branch or host an owner would enter every secret again, and whoever takes over `web` has other ways | A changed list takes effect at once, whoever changed it |
| pyforge-pipeline-workbench:AD-13 | A folder on the host for each environment | A folder has no digest, so nothing shows that a replay runs on the same one | An unpack at the start of each run |
| pyforge-pipeline-workbench:AD-13 | An image for each commit | The lock of the reference project names its own packages, so each commit would build 2.1 GB | Some project may not run from the import path; an owner can then have its packages installed |
| pyforge-pipeline-workbench:AD-14 | Read a project's source without running it | It misses pipelines that code makes, as Kedro projects do | A container start before the form can open |
| pyforge-pipeline-workbench:AD-22 | A fixed number of runs at once | It wastes memory with small runs and overfills it with large ones | A run may wait although processors are idle |
| pyforge-pipeline-workbench:AD-22 | Never two runs that write one dataset | It holds up a form behind an hour-long run of the same pipeline, with nothing gained: each run has versions of its own | The version that was held last is latest, whichever run started last (pyforge-pipeline-workbench:AD-32) |
| pyforge-pipeline-workbench:AD-28 | The client baked into kept images, or taken from the project's lock | A replay would run with an old client, or each project would have to follow each release | A package that may never gain a dependency |
| pyforge-pipeline-workbench:AD-46 | One `git` identity for the service | It would read every repository for everyone who may register one | A credential for each private project, and the branch's history in each fetch |
| pyforge-pipeline-workbench:AD-61 | Share a kept result by its content, across projects | A project gets another's code by naming its commit, or fills an environment that another then runs with its secrets | The same environment is built and kept once for each project |

### The record and the store

| Decision | Not taken | Why it lost | What the choice costs |
|---|---|---|---|
| pyforge-pipeline-workbench:AD-15 | Fix every input when the run is requested | Two waiting runs would build on one old version, and one addition would be lost | Such inputs move while the run waits, and an approval does not cover them |
| pyforge-pipeline-workbench:AD-16 | A list of forbidden fields | A value could still rewrite `sql`, `url` or `save_args` | An owner must name a field before a form may change it |
| pyforge-pipeline-workbench:AD-17 | Trust the pipeline hooks for the end of a run | Project code can fire them or silence them | The end is known only when the container has gone |
| pyforge-pipeline-workbench:AD-19 | Kedro's own versions, by `load_versions` | Kedro ignores a version for a dataset that is not versioned (*source*) | The gateway decides at each load |
| pyforge-pipeline-workbench:AD-20 | `after_node_run` as the end of a node | Kedro calls it before it saves (*source*) | A subclass that uses one private detail of Kedro |
| pyforge-pipeline-workbench:AD-21 | A shared folder, or only datasets of the product's own class | A shared folder has no versions. The second would change most of the reference project's 142 path entries | Six classes of dataset to explain, and two marks that an owner sets |
| pyforge-pipeline-workbench:AD-23 | Python's logging, or a broker before the database | Logging misses what a child process prints, and the project can switch it off; a broker is a second store | The log's cap is Podman's |
| pyforge-pipeline-workbench:AD-25 | A timer in the supervisor, or `django-celery-beat` | The supervisor may not ask the identity provider; the other brings Celery | While `web` is down no timer fires |
| pyforge-pipeline-workbench:AD-27 | OpenLineage events from the hook | Ruled (50). They would need extra fields for commit, lock, parameters and the sign of life, and Kedro's own plugin is not released. The reference project already has a hook that sends them | A second event format, turned into OpenLineage by pyforge-pipeline-workbench:AD-37 |
| pyforge-pipeline-workbench:AD-29 | A token that may save, with a check | Ruled (12). One missed check would put a laptop's rows into the ledger | Results of a laptop never reach the store by themselves |
| pyforge-pipeline-workbench:AD-30 | A database role for each project, or row-level security | Project code would hold a database login and could forge the ledger; PostgreSQL refuses `COPY FROM` on a table with row-level security ([research](../research/t9-storage-backends.md)) | Every byte passes one component |
| pyforge-pipeline-workbench:AD-31 | A version for each save | A generator node would leave ten versions where a person expects one (`E04`, line 14) | A version is pending until its node has ended |
| pyforge-pipeline-workbench:AD-32 | The version of the run that started last is latest | The PRD says "the newest held version" (`E04`, line 19), and this design reads *newest* as held last | A slow run that started first can replace the result of a later one |
| pyforge-pipeline-workbench:AD-33 | One JSON object for each row | Column names repeat in each row, and two equal names become one | Rows cannot be read without their descriptor |
| pyforge-pipeline-workbench:AD-34 | Delete the ledger row with the data | INV-15 forbids it | Ledger rows stay after their data |
| pyforge-pipeline-workbench:AD-35 | A backend that keeps its own list of versions | Two lists can disagree | Each backend carries the ledger's version ids |
| pyforge-pipeline-workbench:AD-35 | Files only, without rows in the first release | Ruled (27). Rows are what a reporting tool and a comparison by value can use | The store trial, exact types and a row store, which no dataset of the reference project needs today |
| pyforge-pipeline-workbench:AD-37 | Lineage events sent from inside the run | Project code could forge them | Events leave only after the run has ended |
| pyforge-pipeline-workbench:AD-45 | A log that forbids changes, without a chain | An edit by the database's superuser would leave no trace at all | Audited acts wait for one another |
| pyforge-pipeline-workbench:AD-49 | Render an export in the service | A value that a project chose would meet a file writer in a process that holds keys | A container start for each export |
| pyforge-pipeline-workbench:AD-50 | A check command of our own | A reviewer would have to trust and install a program of ours, and Python's standard library has no Ed25519 | The format of `ssh-keygen` |
| pyforge-pipeline-workbench:AD-60 | The container's limits alone | They bound nothing that crosses the door, the log or a token | Counters in the gateway, and defaults that the trials must confirm |
| pyforge-pipeline-workbench:AD-62 | Copy files out of the job's volume | The copier could follow a link that the project made, while it holds a key | Every kept byte passes the door |
| pyforge-pipeline-workbench:AD-63 | Compare the bytes of two files | Files with the same rows can differ in bytes, and a difference in bytes does not say what changed | A tool image with DuckDB |
| pyforge-pipeline-workbench:AD-64 | A token scope for imports | Data from a laptop would become "latest", past ruling 12 | A script cannot import |
| pyforge-pipeline-workbench:AD-66 | Plain Parquet files under the ledger | Ruled (20). No catalog ties the files together, so no tool sees them as the tables of the ledger | A second catalog, which the ledger must overrule |

### Install and operation

| Decision | Not taken | Why it lost | What the choice costs |
|---|---|---|---|
| pyforge-pipeline-workbench:AD-52 | Another port for viewers | Browsers share cookies between the ports of one host | A second host name at install |
| pyforge-pipeline-workbench:AD-52 | The viewer host in the gateway | It would put a listener for the network into the only process that writes the store | Pages that a project made are served by the process that holds the keys of the sign-in and sees each secret as it is entered |
| pyforge-pipeline-workbench:AD-54 | An online install by another path than the offline one | Nobody would test the offline path | A large archive also for those with a fast connection |
| pyforge-pipeline-workbench:AD-54 | An install without root | Ruled (22): for trials only, and labelled weaker | One step as root at install, and root again for four things (ruling 52) |
| pyforge-pipeline-workbench:AD-55 | A backup that anyone with the file can read | It would hand over every secret | A key that someone must keep elsewhere |
| pyforge-pipeline-workbench:AD-56 | Build in the foundry from the first code | Ruled (57): here first, in a folder that can be moved and installed by itself | The code is public from its first commit, and the check of INV-23 cannot run as it was written |
| pyforge-pipeline-workbench:AD-56 | A folder that shares the estate's lock | Ruled (49). The folder could not move to the foundry as it is | A second lock beside the estate's one |
| pyforge-pipeline-workbench:AD-56 | A public repository of the product's own, which gets the folder on every merge | Ruled (60): one monorepo | Where the public source stands after the cutover is open (ruling 63) |
| pyforge-pipeline-workbench:AD-57 | Kedro's server or its service session | Ruled (32): not while Kedro calls them experimental. They run many runs in one process, and Kedro's serving guide says that it brings no isolation between them | A small runner program of the product's own |
| pyforge-pipeline-workbench:AD-57 | A lower floor, such as Kedro 1.6 | Ruled (33). The reference project itself asks for 1.9.0 | A team on an older release waits until it is named |
| pyforge-pipeline-workbench:AD-59 | One service account | Processes of one account can read each other's keys, and reach the Podman socket and the database files. Ruled (34): six accounts | Files and sockets with rights between accounts, and a test for them |
| pyforge-pipeline-workbench:AD-59 | A seventh account, for the relay | Ruling 34 and `E22`, line 1 have six, and each door would have to reach two processes | One flaw in the gateway reaches the relay, the doors and the stored data of every project |
| pyforge-pipeline-workbench:AD-65 | No forecast of the disk, only a warning when it is nearly full | An environment takes 2 GB, so the warning comes too late to plan | One figure for each file system, each day |
| pyforge-pipeline-workbench:AD-72 | Tests that wait for real time, a lucky crash or a real network | Ruled (81). A rule on time, a crash or the network could not be tested on purpose | Test-only code in the product's folder, and a check that no release archive holds it |

pyforge-pipeline-workbench:AD-18 beat nothing, because INV-24 asks for the marks. Of the decisions for later releases only
pyforge-pipeline-workbench:AD-26 and pyforge-pipeline-workbench:AD-66 stand here; pyforge-pipeline-workbench:AD-67 says why it replaced pyforge-pipeline-workbench:AD-40. The
others are notes, and whoever takes up their epic weighs the options then.

### Two options that were weighed again, and what was ruled

Ruling 37 had both weighed again. This section compares each with this design, from the files of this repository; nobody
ran or measured anything for it. *Unmeasured* marks a cost that nobody has a figure for. The operator took both choices
on 2026-12-24: this design (ruling 39), and a container for each run (ruling 40). So rulings 10, 11, 25, 30 and 34 stand
as given, and the comparison stays here as the record of why.

#### The estate's Dagster translation, behind a sign-in

**What exists.** The reference project translates its pipelines with `kedro-dagster` 0.8.1 into Dagster jobs, with
twelve schedules and four sensors, all switched off
(`src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py`). Nothing found starts a Dagster web
server or its daemon. The option was to start both on the estate's machine and to put a sign-in in front of them.

| Question | The translation behind a sign-in | This design |
|---|---|---|
| Who may do what | Two levels at most. Dagster's open-source web server has no sign-in (PRD, `E23`, line 4), so whoever passes the gate in front may start, change and stop any job. A second server in its read-only mode (*source*) could serve those who only look. There is no grant for one job or one project | A grant for each project, checked at each act (pyforge-pipeline-workbench:AD-44) |
| What a run can reach | Whatever the account of Dagster's processes can: its files, its credentials, the network. The project's settings run all steps of a job in one process | A container with one door, and listed hosts only (pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-10) |
| What is fixed before the start | Nothing by itself. A job runs the checkout and the environment that are on the host at that moment. Parameter values are read when the definitions load; a launch can change those of one step, and the catalog does not follow | Commit, lock, values and inputs, under one digest (pyforge-pipeline-workbench:AD-15) |
| Limits | None that works. The project puts a time budget on each step, in a tag that Dagster 1.13.28 reads only on a whole run (*source*). A step that fails is tried twice more | Time, processors, memory, disk and processes (pyforge-pipeline-workbench:AD-9) |
| What is kept | Dagster's own history of runs and logs. A file is written over the one before, so no older version can be loaded, compared or replayed | A version for each run, under one ledger (pyforge-pipeline-workbench:AD-31) |
| What the record gets | Node and dataset events. The project's jobs hold no step that reports the end, so `E16` would show each run as `lost`. With that step only a run that succeeds reports its end truly: a failure that reaches the last nodes sends no end, and one on a side branch still sends a good one (*source*) | Every fact, each marked (pyforge-pipeline-workbench:AD-18) |
| Runs from terminals and agents | Dagster does not see them. `E16` is needed as here | `E16` |
| Schedules | Twelve, with retries and an order between steps, already written. Two of the four sensors fire nothing until someone writes a reader for their feeds | One timer for each pipeline, no retry (`E18`) |
| A page that shows a run going on | There, once the web server runs | To be built (`E02`) |
| Another team | Needs Dagster, and a translation of its own project | Installs one archive (pyforge-pipeline-workbench:AD-54) |

**The three ways that were weighed.** Every cost is unmeasured. Ruling 39 took the first.

| Way | What it brings | What it costs | Rulings that it would give again |
|---|---|---|---|
| This design, as ruled | Isolated runs that can be repeated. The estate may start its Dagster for its own use meanwhile; `E16` records those runs, as the table above says. From `E23` on Dagster can execute a run that the product has fixed (pyforge-pipeline-workbench:AD-26) | No page before release Run, which nobody has estimated (PRD, Scope) | None |
| The translation first, this design after it | A page sooner, for runs that are not isolated | Two more services with storage and backup. A sign-in in front, for which the library catalog lists no ready proxy. The step for the end of a run, and first a decision on the project's run lock, which its Dagster jobs do not take (`DW-atlas-6-3` in the project's own list). A Dagster held at 1.13.28, below the newest. The run engine is built all the same | 11 and 25, because a part of `E23` comes before `E01`. 10 does not hold for these runs |
| The translation in place of the product's run engine | The largest piece of the first release is not built. The product becomes the hook and the record | The same services, and for good none of INV-2, INV-4, INV-5, INV-13 and INV-15, nor INV-7 for one project. No replay, so nothing for OKR-4 to measure. A comparison and a bundle hold reported facts only. An outside team would need Dagster | 10, 11 and 25 |

#### A virtual machine for each run

**What it is.** Each job runs in a small virtual machine with a kernel of its own, in place of a container that shares
the host's kernel. What this table says about virtual machines is *general knowledge*: no file of this repository
describes one, and the library catalog lists no tool for it.

| Question | A virtual machine for each run | This design: a container for each run |
|---|---|---|
| What must fail before a run gets out | The few devices that the host gives a guest, and then the walls between accounts | The Linux kernel's own system calls or Podman, and then the walls between accounts |
| Time to start | A kernel starts before the runner. Unmeasured | Unmeasured too. The bar is 10 seconds from the claim to the first node (*proposed*), and over 60 seconds ruling 10 goes back to the operator |
| Memory | Each guest has a kernel of its own, and gives memory back to the host slowly or not at all. How many runs then fit in the 12 GB budget of the 16 GB machine is unmeasured | Three runs at the default limit of 4 GB (`E01`, line 13) |
| The environment | The image must reach the guest as a disk or a shared folder. Whether 24 guests can share one copy of 2.1 GB is unmeasured | One copy for all slots, which the containment trial tests |
| The door | A mounted Unix socket does not work across two kernels, so the door needs another channel | A socket in a mounted folder (pyforge-pipeline-workbench:AD-10) |
| The host | Hardware support for virtual machines, and the right to use it for the `runs` account, given in the root step. A host that is itself a virtual machine must allow one inside it; the second host of the trials is one | Linux with Podman |
| The tool | None chosen. Podman can call another runtime (`--runtime`, *manual*), and one that starts a virtual machine for each container might keep images and logs as they are. Nobody has checked one here | Podman 5.7.0, on the estate's workstation |
| The tests | Unknown for the hosted build machines | The test design plans rootless Podman on them |
| What stays | Project code can still send data to a listed host, and a taken-over component is as bad as before | The same |

**The three ways that were weighed.** Ruling 40 took the first.

| Way | What it brings | What it costs | Rulings that it would give again |
|---|---|---|---|
| A container for each run, as ruled | The trials show whether its wall holds and what it costs to start. A virtual machine stays the last fallback for a job that reaches another job | A flaw in the kernel or in Podman is enough to get out | None |
| A virtual machine for each run | A kernel for each run | The unmeasured rows above. pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-9, the environment of pyforge-pipeline-workbench:AD-13, the transport of pyforge-pipeline-workbench:AD-10, the prerequisites and the bars of the trials are written again; pyforge-pipeline-workbench:AD-11 and pyforge-pipeline-workbench:AD-23 need a second look, because orders and log pass through Podman today. The store, the record, the secrets and the accounts stay | 10 |
| A container now, and a small trial of a virtual machine beside the containment trial | First figures for the table above | A tool to choose, to set up on the second host and to read. The choice would fall after the first code of the thin path, later than the PRD proposed. If it had gone to the virtual machine, both trials would have run again | 10, if it had gone to the virtual machine |

### Put off until a measurement asks for it

The PRD lists three, in the last table of its [own
section](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#alternatives-considered): the hook keeps unsent
reports on disk, commits are read before anyone asks, and environments become a cache. These are added:

| Improvement | What it costs | What brings it in |
|---|---|---|
| Package files kept once, so that a removed environment can be built again without an index | A store with a cleanup of its own, and room in each backup | The same forecast that brings in environments as a cache |
| A fetch that reads only the history and then one tree, or a copy of the repository kept for each project | A git host that supports it, or data from outside that stays on the disk | A first fetch of the reference project takes over 5 minutes (*proposed*) |
| Relay and store writer in two accounts, with a small broker at each door | A seventh account, one more step for each save, a protocol inside the service | A flaw found in the relay, or live dashboards (`E25`). It needs a new ruling, because ruling 34 has six |
| A second short lane, or a slow job in the lane that borrows idle run budget (pyforge-pipeline-workbench:AD-22) | 1 GB less for runs, or a rule that gives the memory back in time | Requests of one project often wait over 5 minutes (*proposed*) for a job of another |
| One stream for each browser, shared by its tabs | A grant check for each view, a handover when a tab closes, more script | Watched sessions show people with more than four live pages |

## Consistency conventions

| Concern | Convention |
|---|---|
| Words | The PRD's shared nouns, verbatim: *held*, *package lock*, *Kedro configuration*; and the [words of this document](#words-this-document-uses). Also: *kept file*, *carried* and *cache* (pyforge-pipeline-workbench:AD-21), *import* (pyforge-pipeline-workbench:AD-64), *late report* (pyforge-pipeline-workbench:AD-27), *owner-set variable* (an environment variable that is no secret and is part of the record), *observed* and *reported* (pyforge-pipeline-workbench:AD-18), *stamp* (pyforge-pipeline-workbench:AD-49). A *session* is always a run that keeps nothing; a person has a *sign-in* |
| Product name | PyForge Pipeline Workbench in a title and on a page; `pyforge-pipeline-workbench` for the package, the folder, the command and the start of a release's tag (rulings 65 to 68). `pyforge-pipeline-workbench-client` for the client's package, and `pyforge_pipeline_workbench` and `pyforge_pipeline_workbench_client` where the two are imported (ruling 71). The name review of INV-21 is still to come, and no trademark register has been searched. Both are due before release Run publishes anything (rulings 70 and 111). No package, table, header or variable carries another party's mark |
| Ids and addresses | Time-ordered UUIDs made in Python, kept through export and restore. Every project, pipeline, parameter, dataset, column, version and run has one stable path, the same in console and API |
| Times | UTC with microseconds in storage and JSON. The console shows the reader's zone and names it |
| Digests | Always `name:hex`, with the name of the method (pyforge-pipeline-workbench:AD-33) |
| JSON contracts | A schema file and a version field each. One epic owns the file, and the [contract index](#contract-index) says which epic adds what. A reader refuses a version it does not know |
| Events | Past tense, `noun.verb`: `node.done`, `version.held`. Numbered from 1 in each run |
| Refusals | One `code` in snake case for each reason, shared by API, console and command line, with a sentence and one next act |
| Changes | One operation is one transaction. A request handler writes rows and calls no other system, with two exceptions: `web` asks the identity provider, within 5 seconds, and streams files to and from the gateway |
| Outside calls | Each has a timeout and happens in a job, in the gateway, or in `web` when it asks the identity provider |
| Project bytes in a browser | The console shows a kept PNG as an image, with its type fixed by the service. Every other kept file is a download, never a page |
| Settings | One module, one file without secrets, one folder of secrets for each account. A missing or example value stops the start |
| Service log | JSON lines through structlog, without values of parameters, secrets or rows |
| Limits | Each has a default, a place where an administrator changes it, and a code that says it was hit |
| Removal | A project is archived and never deleted; a run record goes only by retention |
| What the first release keeps for later ones | The run record has a `dispatch id`; a timer has a state `handed over`; the fixed request says whether the run keeps data; a ledger row can be `removed`, and its location names a backend and that backend's version; every operation lists its ways in, and every audit event says on whose behalf; each protocol has a version number; nobody but the gateway may write to the `store` schema |
| Tests | What this document says of containment and of the store is tested on a real Podman and a real PostgreSQL, never on a stand-in. A failing suite fails the build |

## Stack

What the estate's *lock* resolves on 2026-12-24, or what the estate's workstation has where the table says so. Only the
Kedro rows were compared with the newest releases, on the same day ([knowledge
base](../../../../../../.claude/docs/kedro-ecosystem-knowledge-base.md)); every other version is read again before the
epic that needs it.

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
| django-structlog; whitenoise | 12.0.0; 6.12.0 | `pixi.lock` |
| DuckDB, in the tool image from Repeat | 2.0.1 | `pixi.lock` |
| htmx, vendored | 2.0.11 | Research of 2026-12-23 |
| Podman; OpenSSH | 5.7.0 here, and the containment trial sets the oldest that counts as supported; the host's own | The estate's workstation |
| Kedro, in a project | 1.9.0 and each later 1.x (ruling 33). On 2026-12-24 the newest was 1.9.0 | `pixi.lock`, knowledge base |
| Kedro-Viz, in a project | 12.6.0 | `pixi.lock` |
| Later: DuckLake; XlsxWriter; python-pptx; Vizro in a project | 1.1; 3.2.9; 1.0.2; whatever its lock holds | Research, `pixi.lock` |

**What this design needs and the [library catalog](../../../../../../docs/reference/library-llms-full.md) lacks:**
Podman, from the host's own packages; an entry for django-ninja; htmx as a vendored file; XlsxWriter, for `E27`;
DuckLake and its extension files, for `E15`; and axe-core, the accessibility scanner for INV-19: one file of a fixed
version with its digest and its licence text, in the product's test folder, driven by the catalog's Playwright and in no
release archive (ruling 102).

**Two things that Django 5.2 does not bring:** a small middleware sets the content policy until Django 6.2, and
`uvicorn` ends the TLS connection.

## Structural seed and operations

### Deployment

```mermaid
flowchart TB
  subgraph host[One Linux machine]
    W[web: console and API on the console's host name,<br/>viewers on a host name of their own]
    S[supervisor]
    G[gateway: local sockets only]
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

A developer's machine and continuous integration run the same archive as an install does. Nothing in `record` or `store`
may assume one machine. The costs of an install are its disk and memory, which the health page shows. The service writes
its own figures to its database, for the OKRs below, and sends none of them anywhere (INV-17).

#### When a component is down

| Down | What still works | What does not |
|---|---|---|
| web | Live runs, their logs and saves | Console, API, timers, viewers. The hook loses what it cannot send by the end of its run, and the gap shows; no reported run becomes `lost` while `web` is down |
| supervisor | Console, live containers, the time limit, the disk quotas | New runs, cancel, new log lines, a project's own disk limit where it lies below the quota. The page shows its age |
| gateway | Console, logs | What a viewer or a download has to fetch, saves, loads, relayed connections; the client retries for 10 minutes, then the node fails |
| database | Live containers | Everything else. The console answers 503 |
| service disk at its floor | Reading, logs, audit | Saves and imports, each with `storage_full`; queued runs wait (`E01`, line 15) |
| database refuses writes | Live containers until their next save | Everything that writes; `web` shows what it can read and says so |
| `runs` file system full | The service | Live jobs fail at their next write; no claim until space returns |
| git host | Runs of a commit already fetched | New commits |
| identity provider | Runs; the recovery administrator | Sign-in, provider users' timers, and after 5 minutes everyone who signed in through it |

### Capacity

An estimate for the PRD's reference load: 100 projects, 10,000 runs, 50 people watching, and 20 runs at once with 512 MB
each. It is arithmetic from the values of this document. A figure that comes from a limit is the most that this limit
allows. Nobody has measured a run: the reference run gives the first real figures, and the load test before release
Prove the rest.

| What | At the reference load | From |
|---|---|---|
| Workspaces | 20 runs hold 200 GB at most at the default disk limit | pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-9 |
| Environments | 210 GB, if each of 100 projects has one of the reference project's size | pyforge-pipeline-workbench:AD-13 |
| Kept bytes | 10 GB for each run at most, so 10,000 runs could keep 100 TB | pyforge-pipeline-workbench:AD-60 |
| Logs | 100 MB for each run at most, so 1 TB | pyforge-pipeline-workbench:AD-23 |
| Database writes | Logs: 20 runs with 4 chunks a second, so 80 inserts and at most 5 MB a second. Events: 100 a second for each run at most, so 2,000 inserts | pyforge-pipeline-workbench:AD-23, pyforge-pipeline-workbench:AD-60 |
| Live pages | One stream for each of 50 people, and at most four | pyforge-pipeline-workbench:AD-24 |
| Database connections | PostgreSQL allows 100 by default (general knowledge). `web` holds most of them, one for each request at work; no number is set before the load test | pyforge-pipeline-workbench:AD-24 |

The limits of one run do not bound the disk; prunes (pyforge-pipeline-workbench:AD-34) and the floor (pyforge-pipeline-workbench:AD-60) do, and the
page shows when each disk will be full (pyforge-pipeline-workbench:AD-65).

### Folders

```text
src/domains/pyforge-pipeline-workbench/
  pixi.toml  pixi.lock  README.md  LICENSE  SECURITY.md
  service/src/pyforge_pipeline_workbench/  host access record store evidence engine gateway faces
  client/src/pyforge_pipeline_workbench_client/  runner hook dataset loader cli kedro_adapter
  contracts/              one schema for each row of the contract index
  evidence/               one folder for each commit that was looked at, with its signed reviews; trials/, the two trials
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
    DATASET_VERSION ||--o{ VERSION_SAVE : "arrived in"
    DATASET_VERSION ||--o{ JSON_ROW : holds
    DATASET_VERSION ||--o{ VERSION_FILE : holds
    VERSION_FILE }o--|| STORED_FILE : names
    AUDIT_EVENT }o--o| RUN : "may concern"
```

### How this design aims at the OKRs

Nothing here is measured. Each band is the product manager's proposal until its figure has been measured, and the
reference load applies from release Prove on; before that the estate's own load stands in for it (ruling 35).

| OKR | Passable / Good | What meets it | Where the figure comes from |
|---|---|---|---|
| Time to first run (OKR-1) | 60 / 30 min | One archive with the sample project's image inside (pyforge-pipeline-workbench:AD-54) | The installer's clock, on a clean machine |
| Unaided run (OKR-3); Design tasks passed (OKR-13) | 60% / 80%; 5 / 7 | Form from the snapshot; a next act in every refusal (pyforge-pipeline-workbench:AD-14, pyforge-pipeline-workbench:AD-47) | Watched sessions |
| Matching replays (OKR-4) | 95% / 99% | Pinned inputs, image digests, one digest method (pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-33). A writer that stamps a date fails by bytes, and the comparison then counts rows (pyforge-pipeline-workbench:AD-63) | Nightly set |
| Time to a true state (OKR-5) | 5 min / 60 s | A 5-second loop and Podman's own time limit (pyforge-pipeline-workbench:AD-17) | End time in Podman against the time of the move |
| Reviewer's answers (OKR-6) | 30 / 15 min | First page of the bundle, with the comparison inside (pyforge-pipeline-workbench:AD-50) | Watched sessions |
| Page time (OKR-7) | 1 s / 500 ms | Lists page by cursor. Only one request of a person in 5 minutes may wait for another system, the provider (pyforge-pipeline-workbench:AD-43) | A load test that measures in the browser, 95th percentile; the health page shows the server's share |
| Log delay (OKR-8) | 3 s / 1 s | 250 ms chunks, then a notification (pyforge-pipeline-workbench:AD-23, pyforge-pipeline-workbench:AD-24) | Podman's line time against the time at which a watching browser shows the line |
| Agent tasks (OKR-9) | 6 / 8 of 10 | Same operations (pyforge-pipeline-workbench:AD-4) | Scripted trial |
| Estate pipelines (OKR-10) | 3 / 8 of 12 | Six classes of dataset (pyforge-pipeline-workbench:AD-21), listed hosts (pyforge-pipeline-workbench:AD-10); see the reference project. All 12 only if its second environment is solved (ruling 35) | Each pipeline here and on the host, against the same recorded answers |
| Runs on record (OKR-11) | 90% / 98% | The hook needs no container (pyforge-pipeline-workbench:AD-27) | A count of the reference project's runs that the project keeps without the hook, against the record |
| Started here (OKR-12) | 30% / 60% | The form (pyforge-pipeline-workbench:AD-16), the timer (pyforge-pipeline-workbench:AD-25), the API (pyforge-pipeline-workbench:AD-47) | The record |
| From a figure to its run (OKR-14) | 5 / 3 min | A stamp on each export, a day question on each dataset (pyforge-pipeline-workbench:AD-32, pyforge-pipeline-workbench:AD-49) | Watched sessions |

Outside teams (OKR-2) waits for the estate's own use (ruling 14).

### Gates before a release

- **Boundaries:** import contracts; the registry walk of pyforge-pipeline-workbench:AD-4; the hostile project; the accounts test of
  pyforge-pipeline-workbench:AD-59; the full suite on a network that blocks and logs every unlisted host. From release Watch on, one
  project asks for another's secret, and a job whose code came from another address gets an empty entry
  (pyforge-pipeline-workbench:AD-12).
- **Data:** one replay after a newer version exists; the suite of each protocol; a diff of every contract.
- **Operations:** an upgrade from the last release and back; a restore on a clean machine, timed; the load test, with
  four saves at once. Releases Run, Watch and Repeat run it at the estate's own load, and Prove at the PRD's reference
  load (ruling 35).
- **People and supply:** the accessibility scan with a keyboard and a screen-reader walk (release Run
  has no screen-reader walk, ruling 109); `osv-scanner`, `pip-audit`, `bandit` and
  a secret scan; the package list and, from release Prove on, the signature. Before release Run publishes anything, the
  trademark search and the name review (INV-21, ruling 111).

### The reference project

The estate's Kedro project, `src/shared/packages/pyforge-atlas/`, is the first customer (rulings 14 and 51). Figures
were read from the tree and the *lock* on 2026-12-24. The aim is that `seed_gaps` runs with no change to a node or a
catalog entry. Nothing is built, and the [reference run](#the-reference-run) tests it.

| Dataset of `seed_gaps` | Class (pyforge-pipeline-workbench:AD-21) | First run | Later runs |
|---|---|---|---|
| `seed_lts_registry`, `seed_cwe_categories`, `seed_spdx_schema` | In the commit: they lie at `../../../../.agents/…`, inside the checkout | Read from the code archive | The same |
| `core_packages_enumerated`, `pypi_conda_mapping`, `vulnerability_cwe_categories`, `pypi_intelligence_enriched` | Kept files that other pipelines write | Pinned from an import | Pinned at the newest version |
| `pypi_endoflife_raw`, `seed_spdx_upstream_list_raw` | Cache, by the owner's mark: they fill themselves during `load`, and `save` raises | Absent, and the record says so | The last good copy, with its time, then fetched again |
| Four `seed_gaps_…_report` files | Kept files that this pipeline writes | One new version each | One new version each |

| Concern | What is there | What it takes |
|---|---|---|
| Settings by the owner | 12 pipelines, 147 datasets. Of the 31 that the default pipeline reads and does not write, 7 are in the commit, 19 cache what they fetch, and 5 come from outside with no path | Two *cache* marks for `seed_gaps`, 19 for the default pipeline; *carried* for the incremental tables, the snapshot history and the project's refreshed stores. Nothing makes `query_plane_estate_source`: it needs an import |
| Time of files | The project's stores judge freshness by modification time, and write `….staleness.json` beside themselves | The times and markers of pyforge-pipeline-workbench:AD-21 |
| Environment | One lock at the repository root; 485 packages, 4 of them local, 2.1 GB unpacked; Kedro 1.9.0, Kedro-Viz 12.6.0, `kedro-dagster` 0.8.1 | Local packages on the import path (pyforge-pipeline-workbench:AD-13). Its code finds the project folder from the place of its own files, which holds in a checkout and not in an installed package; the reference run tests it. One new lock a week would add about 110 GB of images a year |
| Code | 31,347 files, 345 MB; pipelines read `.agents/…/data`, `recipes/`, sibling packages and the estate's flag file, without which its live sources stay off | An owner lists the folders, about 8 MB for `seed_gaps` |
| Addresses | 35, each with a variable that overrides it | Each host on the project's list, two for `seed_gaps`. A source that fails returns its last copy or nothing, and the run succeeds, so the run page lists what was not reachable |
| Values from a form | One, `cross_channel`, changes a `url`; five change paths in the workspace | The owner names that one field (pyforge-pipeline-workbench:AD-16) |
| Credentials | 8 names, all resolved before any pipeline runs | Secrets for the ones in use, empty entries for the rest (pyforge-pipeline-workbench:AD-12) |
| Runs started elsewhere | Terminal, agent tools, a weekly job, which is measured where it is started on the machine that holds the service, because GitHub's runner reaches no service there; a Dagster translation that nothing found starts, and whose jobs send no end of a run | **The one change that this document asks of the project:** the client package in its lock and its settings (`E16`). For its Dagster jobs see the [comparison](#the-estates-dagster-translation-behind-a-sign-in) |

**What does not run here as it is.** The refresh of the project's vulnerability store starts a second pixi environment
with a command of its own, which no job has. That store then keeps its last good copy, and a run on the host, reported
by the hook, must refresh it, or its packages join the project's environment. That is the keeper's choice, and OKR-10
reaches its top band only if this is solved (ruling 35).

### What must be proved first

**The trials set nothing by hand that the product is meant to make.** So the first code is the **thin path**: the root
step, the supervisor, one door with the relay, the client's runner, the import of a file (`E19`, line 1, by command and
without its page), and a command that signs in and calls operations, with no console. The trials run on it. The choices
of ruling 37, which had to fall before its first code, have fallen: this design, with a container for each run (rulings
39 and 40).

**`E16` is built beside the thin path** (ruling 30), with what it needs from `E22`: the secrets made on the machine
(line 4), the first administrator's account and its sign-in with a second factor (lines 5 and 6), the audit events and
limits of sign-in (lines 9 and 10), times in the reader's zone (line 11), the answer on the loopback address (line 8),
and registration by an administrator (line 12). It needs the components `web` and database, the modules `access`,
`record` and `faces`, and the hook of the client package; no container, no supervisor and no gateway. Two things wait
for `E01`: a project is registered before the service has fetched it, and a reported commit stays `reported` until a
fetch can find it.

**Nothing else is built** before the containment trial and the reference run have been read. The row on Kedro-Viz waits
for `E02`. After both, the rest of Run gets its estimate, and with it the operator sets the size above which Run is cut
(ruling 36). Until then the PRD's first cut stands: if Run runs late, `E19` moves to Watch. Kept files ship with
the warning of ruling 112 in either release.
The thin path and the four epics of Run are sliced into Stories before the trials are read, and a
trial's result may rewrite a Story (ruling 55). That changes nothing in what may be built before then.

**Two hosts** (ruling 48): the estate's workstation (Ubuntu 26.04, Podman 5.7.0), and a local virtual machine of 4
processors and 16 GB with the same system, set up by the root step. Both trials run there by hand, and their results are
kept as files (ruling 59). The virtual machine is also to become a runner of the estate's own, so that the rows of a
trial repeat on each change (ruling 48). Ruling 59 has it come when the product's folder has a private repository.
Ruling 60 gives the product no repository of its own. The lead session reads that as changing the condition, and no
ruling says what replaces it. The operator decides that, and until then the trials run by hand. This repository is
public, and a runner that a public repository can reach runs a stranger's code on the machine. The second machine that
release Run needs at its end is a second virtual machine on the same workstation, which the operator runs by hand
(ruling 79). Rows that fill a disk, flood, fork, read the host or reach for other hosts run on the disposable virtual
machine alone, and read "not run there" for the workstation (rulings 77 and 78). The installer and the health page call
a host with SELinux untested until the containment trial has passed on one, and nothing else waits for that. The disk
that the reference run uses sets the disk size of the reference machine (ruling 35). Bars marked *proposed* are this
document's.

#### The containment trial

Before the rest of release Run. A hostile project runs beside an honest one, with the supervisor alive, then stopped for
60 seconds.

| What is tried or measured | Falls if it succeeds, or misses the bar | Then |
|---|---|---|
| Read a service account's files, keys or sockets, from a job or from a shell as `web`, `gateway` or `runs` | pyforge-pipeline-workbench:AD-59 | A container for each component, mounting only its own |
| Reach another job's process, door or workspace | pyforge-pipeline-workbench:AD-8 | A fixed id range for each slot, then a virtual machine for each run |
| Reach an unlisted host or a private address, also by a name that changes its answer | pyforge-pipeline-workbench:AD-10 | A filtered network joins the relay |
| Outlive the time limit, raise a limit, ignore the stop | pyforge-pipeline-workbench:AD-9 | A watchdog in the `runs` account |
| Measured: the supervisor reads, for a container, the count of new processes that the kernel refused it | pyforge-pipeline-workbench:AD-9, at the process limit | The architect says how the run engine learns of the refusal (ruling 83) |
| Stop the honest run's saves by filling the disk at full speed, with bytes or with empty files, or pass the quota of either id of a slot or of the build user id | pyforge-pipeline-workbench:AD-9 | A file system of a fixed size for each slot, made in the root step |
| Bar: within 5 seconds (*proposed*) the supervisor knows what the id of a slot uses, in bytes and in files, and that a job met its quota, and hostile code in the job cannot change the answer | pyforge-pipeline-workbench:AD-9, on what a job uses | A job with a full quota gets a write error and fails unless its code catches it, and only the quotas limit the disk |
| Stop the honest run by flooding the door, or lose its log lines by printing 10 GB while the supervisor is down | pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-23 | Limits for each connection in the kernel; a log driver of our own |
| Send a file named `../x`, or a link to `/etc/passwd` | pyforge-pipeline-workbench:AD-62 | The runner sends numbers, and the plan holds the names |
| Get the other project's code by naming its commit, or its environment by copying its lock | pyforge-pipeline-workbench:AD-61 | Nothing is kept between jobs |
| From a Kedro-Viz page, read or set the console's cookie, call the console, load an outside font | pyforge-pipeline-workbench:AD-52 | Viewers off by default |
| Bar: the 2.1 GB environment starts in the 20th slot within 10 seconds of the first, with one copy on disk (*proposed*) | pyforge-pipeline-workbench:AD-8 | Environments as read-only volumes that no slot owns |
| Bar: the Podman socket and a door open across accounts; on a host with SELinux, there too | pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-10 | A policy file in the installer, or those hosts wait |

#### The reference run

Before the rest of release Run. `seed_gaps` goes from `request_run` to a closed record on the 16 GB machine: fetch,
build, check, import of its four files through the operation of pyforge-pipeline-workbench:AD-64, claim, run, versions, record. The
answers of its outside sources are recorded once, and a run on the host gets the same ones; the outputs of the two are
compared. Then it runs again with one source cut off, and again with Kedro's logger set to `WARNING`. Then it runs 20
times with everything already fetched and built, and each run gives five times: claimed, created, acknowledged, project
loaded, first node. Each run also gives the memory of its `check` job and the disk that it uses.

| If this happens | This falls | Then |
|---|---|---|
| A dataset fits no class, or needs a change of its catalog entry | pyforge-pipeline-workbench:AD-21 | Another class. If none can be found, that entry changes, and the PRD's target of no changed line (the counter-metric of OKR-10) is missed |
| The second run does not find the last good copies, or a store judges them fresh by a wrong time | pyforge-pipeline-workbench:AD-21 | Whole folders are carried, not datasets |
| A version is missing after a success with logging turned down | pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-31 | Seal at the end only |
| The project fails with its packages on the import path | pyforge-pipeline-workbench:AD-13 | Local packages are installed, in a layer above |
| Outputs differ for a reason other than the sources | pyforge-pipeline-workbench:AD-15 | What shaped them joins the fixed request |
| From claim to first node takes over 10 seconds at the 95th percentile (*proposed*) | pyforge-pipeline-workbench:AD-11 | Warm containers that wait for a spec. Over 60 seconds, ruling 10 goes back to the operator |
| A `check` job needs more than 1 GB, or a request for a commit that was already read takes over 30 seconds to be `queued` (*proposed*) | pyforge-pipeline-workbench:AD-22 | A wider short lane, or a check container that stays ready |

#### The store trial

Before `E04`. A mixed-type table of 10,000, 100,000 and 1,000,000 rows is saved and loaded from an ordinary and a
generator node, under all three of Kedro's runners, alone and four at once. Its columns hold not-a-number, infinities
and missing values. Both private places that pyforge-pipeline-workbench:AD-20 names are listened to, and the one that hears every
finished node is taken. Then one case at a time: the gateway killed in the middle of a save; a node that calls
`sys.exit(0)`; two runs that carry one dataset, both requested before the first ends; a replay after a newer version
exists.

| If this happens | This falls | Then |
|---|---|---|
| Fewer than 20,000 rows a second for one save, or for four together (*proposed*); or a large save holds another door of its worker for over 1 second (*proposed*) | pyforge-pipeline-workbench:AD-30 | A faster wire form or more workers, or the operator is asked to move `E15` before `E07`, because ruling 25 sets the order |
| Rows take over 3 times the space of a typed table (*proposed*) | pyforge-pipeline-workbench:AD-33, pyforge-pipeline-workbench:AD-35 | JSONB keeps a low size limit |
| The carried dataset holds only one of the two additions | pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-22 | A request waits while a writer is unfinished |
| A run that ended early reads as `succeeded` | pyforge-pipeline-workbench:AD-17 | The service counts ended nodes against the plan |
| A value comes back changed | pyforge-pipeline-workbench:AD-33 | That type leaves the list |

## Contract index

Each file is to be written by its owning epic under `src/domains/pyforge-pipeline-workbench/contracts/`.
None exists yet.

| Contract | Owning epic | Planned file |
|---|---|---|
| Operations: grant, ways in, flag, codes, audit type (pyforge-pipeline-workbench:AD-4), generated | E22, then every epic | `operations.json` |
| Public API (pyforge-pipeline-workbench:AD-47), generated | E22, then every epic | `openapi.json` |
| Job spec (pyforge-pipeline-workbench:AD-11) | E01 | `job-spec.schema.json` |
| Fixed request, request digest, and what the claim adds (pyforge-pipeline-workbench:AD-15) | E01 | `fixed-request.schema.json` |
| Environment key and image labels, which a packed environment must match, and the list of an environment's packages (pyforge-pipeline-workbench:AD-13) | E01, used by E06 and E08 | `environment-key.md` |
| Snapshot and plan (pyforge-pipeline-workbench:AD-14) | E01; parameters by E03 | `snapshot.schema.json`, `plan.schema.json` |
| Run events, late reports and run record (pyforge-pipeline-workbench:AD-18, pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-50) | E01 and E16; node states by E02 | `run-event.schema.json`, `run-record.schema.json` |
| Door protocol: hello, events, load, save, files, relay, quotas (pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-62) | E01; files by E19; rows by E04 | `door.openapi.json` |
| Which account may open which folder and socket (pyforge-pipeline-workbench:AD-59) | E22 | `access-table.md` |
| Column descriptor and canonical rows (pyforge-pipeline-workbench:AD-33) | E04 | `columns.schema.json` |
| Four protocols of the extension points (pyforge-pipeline-workbench:AD-7) | `backend` E19, `executor` E01, `viewer` E02, `exporter` E08 | one Python protocol each |
| Comparison result (pyforge-pipeline-workbench:AD-63) | E07 | `comparison.schema.json` |
| Export document and stamp (pyforge-pipeline-workbench:AD-49), bundle layout (pyforge-pipeline-workbench:AD-50) | E08 | `export-document.schema.json`, `bundle.md` |
| The PRD's numbered lines: each id, its release, whether it moved or is held, and the PRD version that it was copied from (ruling 103) | E19 | `numbered-lines.toml` |
| The risk register of a release: each risk with its score, its release and what closes it | E19 | `risk-register.toml` |
| The waivers of a gate or of a signed record: each with its reason, its owner and its end | E19 | `waivers.toml` |

## Capability map

Every epic but `E33` also keeps pyforge-pipeline-workbench:AD-1 to pyforge-pipeline-workbench:AD-6, pyforge-pipeline-workbench:AD-18, pyforge-pipeline-workbench:AD-45,
pyforge-pipeline-workbench:AD-47, pyforge-pipeline-workbench:AD-51, pyforge-pipeline-workbench:AD-56 to pyforge-pipeline-workbench:AD-58 and pyforge-pipeline-workbench:AD-72, and uses
`access`, `record` and `faces`.

| Epic | Lives in | Governed by |
|---|---|---|
| **Release Run** | | |
| E22 Bring the service up and sign in | `install/`, `host`, `access` | pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-52, pyforge-pipeline-workbench:AD-54, pyforge-pipeline-workbench:AD-59 |
| E01 Run a pipeline from a page | `engine`, `gateway`, `record`, `client` | pyforge-pipeline-workbench:AD-7 to pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-21 to pyforge-pipeline-workbench:AD-24, pyforge-pipeline-workbench:AD-28, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-46, pyforge-pipeline-workbench:AD-50, pyforge-pipeline-workbench:AD-60 to pyforge-pipeline-workbench:AD-62 |
| E16 Record a run started elsewhere, built beside the thin path (ruling 30) | `client`, `record`, `faces` | pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-27 to pyforge-pipeline-workbench:AD-29, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-50, pyforge-pipeline-workbench:AD-60 |
| E19 Keep the files a run reads and writes | `store`, `gateway`, `client` | pyforge-pipeline-workbench:AD-7, pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-11, pyforge-pipeline-workbench:AD-14, pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-19 to pyforge-pipeline-workbench:AD-22, pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-28, pyforge-pipeline-workbench:AD-30 to pyforge-pipeline-workbench:AD-35, pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-62, pyforge-pipeline-workbench:AD-64 |
| **Release Watch** | | |
| E02 Watch a run as it happens | `faces`, `record`, `gateway` for a viewer's files | pyforge-pipeline-workbench:AD-7, pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-14, pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-23, pyforge-pipeline-workbench:AD-24, pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-52, pyforge-pipeline-workbench:AD-61, pyforge-pipeline-workbench:AD-62 |
| E03 Start a run from a typed form | `faces`, `record` | pyforge-pipeline-workbench:AD-14 to pyforge-pipeline-workbench:AD-16 |
| E20 Use a project's secrets | `engine`, `access` | pyforge-pipeline-workbench:AD-10 to pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-46 |
| E18 Start a pipeline on a timer | `engine`, run by `web` | pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-16, pyforge-pipeline-workbench:AD-25, pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-46 |
| E21 Upgrade, back up and restore | `install/`, `host` | pyforge-pipeline-workbench:AD-55, pyforge-pipeline-workbench:AD-59, pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-65 |
| **Release Repeat** | | |
| E04 Keep every dataset version | `store`, `gateway`, `client` | pyforge-pipeline-workbench:AD-7, pyforge-pipeline-workbench:AD-11, pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-19 to pyforge-pipeline-workbench:AD-22, pyforge-pipeline-workbench:AD-24, pyforge-pipeline-workbench:AD-28 to pyforge-pipeline-workbench:AD-35, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-60 |
| E05 Give each person the access they need | `access` | pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-46 |
| E07 Replay a run and see what changed | `engine`, `store` | pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-11 to pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-15 to pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-19, pyforge-pipeline-workbench:AD-21, pyforge-pipeline-workbench:AD-22, pyforge-pipeline-workbench:AD-30 to pyforge-pipeline-workbench:AD-34, pyforge-pipeline-workbench:AD-37, pyforge-pipeline-workbench:AD-46, pyforge-pipeline-workbench:AD-61, pyforge-pipeline-workbench:AD-63 |
| E17 See and switch the parts; its page is held (ruling 28) | `access`, `faces` (the command line), `conformance/` | pyforge-pipeline-workbench:AD-7, pyforge-pipeline-workbench:AD-65 |
| **Release Prove** | | |
| E08 Export a run as evidence | `evidence` | pyforge-pipeline-workbench:AD-7, pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-23, pyforge-pipeline-workbench:AD-31, pyforge-pipeline-workbench:AD-33, pyforge-pipeline-workbench:AD-37, pyforge-pipeline-workbench:AD-49, pyforge-pipeline-workbench:AD-50, pyforge-pipeline-workbench:AD-62, pyforge-pipeline-workbench:AD-63, pyforge-pipeline-workbench:AD-65 |
| E06 Install on one machine, with or without the internet | `install/` | pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-54, pyforge-pipeline-workbench:AD-61 |
| **Later releases** | | |
| E09 Approve a run | `record`, `faces` | pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-50 |
| E10 Agent door | `faces` | pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-48 |
| E26 One agent, end to end | `faces` | pyforge-pipeline-workbench:AD-48 |
| E27 Workbook and decks | `evidence` | pyforge-pipeline-workbench:AD-49, pyforge-pipeline-workbench:AD-68 |
| E28 Project page | `faces`, `metadata` | pyforge-pipeline-workbench:AD-38, pyforge-pipeline-workbench:AD-53 |
| E29 Lineage | `evidence` | pyforge-pipeline-workbench:AD-37, pyforge-pipeline-workbench:AD-69 |
| E25 Dashboards | `faces`, `gateway`, `engine` | pyforge-pipeline-workbench:AD-52, pyforge-pipeline-workbench:AD-70 |
| E31 Runs that keep no data | `gateway`, `engine` | pyforge-pipeline-workbench:AD-39, pyforge-pipeline-workbench:AD-41, pyforge-pipeline-workbench:AD-42, pyforge-pipeline-workbench:AD-67 |
| E33 Public site | Static pages built from the product's folder, outside the service | None of its own: the folder of pyforge-pipeline-workbench:AD-56, and the list of what this design [does not protect against](#what-this-design-does-not-protect-against) |
| E23 Dagster | `engine` | pyforge-pipeline-workbench:AD-26 |
| E24 Airflow | `engine` | pyforge-pipeline-workbench:AD-26 |
| E15 DuckLake | `store`, `gateway` | pyforge-pipeline-workbench:AD-35, pyforge-pipeline-workbench:AD-66 |
| E13 Reporting tools | `store`, `gateway` | pyforge-pipeline-workbench:AD-36, pyforge-pipeline-workbench:AD-66 |
| E30 Meaning | `metadata`, `evidence` | pyforge-pipeline-workbench:AD-38, pyforge-pipeline-workbench:AD-69 |
| E11 Cluster | `engine`, `install/` | Its own executor behind the four calls of pyforge-pipeline-workbench:AD-26, designed in `E11` |
| E32 Parts by others | `access`, `conformance/` | pyforge-pipeline-workbench:AD-71 |
| E12 Templates | `engine`, `faces` | pyforge-pipeline-workbench:AD-46 |
| E14 Template updates | `engine`, `faces` | pyforge-pipeline-workbench:AD-46 |

## Explicitly deferred decisions

| Deferred | Owner | Decide when |
|---|---|---|
| Which fields of a catalog entry count as its path; two entries that share one path. Until then pyforge-pipeline-workbench:AD-21 says it (ruling 98) | E19 | The reference run ends |
| How the runner finds the source folder of a local package | E01 | The reference run ends |
| A credential for a private package index in a build | E20 | The first project whose lock names one |
| A project secret that is a file | E20 | The first catalog credential that needs one |
| Listed hosts with a wildcard | E01 | The reference run meets one |
| Oldest Podman version and tested hosts | E22 | The containment trial ends |
| Which of two private places in Kedro's runner marks a node as done: its log line, or `_release_datasets` (pyforge-pipeline-workbench:AD-20) | E02 | The store trial ends |
| The sandbox policy with Kedro-Viz | E02 | Its spike |
| Which epic reads `uv.lock` | Product owner | Before release Prove ends (ruling 33) |
| Lock formats beyond `uv.lock` and `pixi.lock` | E01 | A named team brings one |
| Closed list of logical types; polars beside pandas; an index that is not a range; sizes at which rows warn and refuse; partitions of the row table | E04 | The store trial ends |
| The fingerprint of a file read outside the store | E07 | Before `E07` compares runs |
| What removes personal data from kept data, and which epic builds it. pyforge-pipeline-workbench:AD-34 prunes rows and files, and pyforge-pipeline-workbench:AD-50 leaves room, from the first record on, to blank a value. The operator takes both for the estate's own use (ruling 99): the blanking becomes a Story of its own, built before anyone outside the estate is offered the product, and counsel reads the rule | Operator, with counsel | Before any outside team. Release Run ships kept files with a warning (ruling 112) |
| A disk quota for each project; until then only the floor protects one project from another's use (pyforge-pipeline-workbench:AD-60) | E21 | Two teams share an install |
| Role names beyond viewer, runner, owner | E05 | `E05` is sliced |
| How the supervisor checks an approval that `web` wrote, for example by the approver's own key, which signs the request digest (pyforge-pipeline-workbench:AD-45) | E09 | `E09` is taken up |
| Mapping of run states to task states; an agent's own identity, and the credential that `E10`, line 9 gives it | E10 | `E10` is taken up |
| The door without a shared host: a token, a registry, a second supervisor | E11 | `E11` is taken up |
| How a timer's schedule is made in Dagster or Airflow; tested versions | E23 | `E23` is taken up |
| Verbs between terms | E30 | `E30` is taken up |

## Open questions

| Question | The design assumes | Who answers | Needed by |
|---|---|---|---|
| Does the product get a stronger design against a component that somebody has taken over? Ruling 41 leaves it out of the first release (pyforge-pipeline-workbench:AD-12) | No: [the list](#what-this-design-does-not-protect-against) says what is not protected | Operator, a second time | The first offer to an outside team |
| What does the estate's own runner wait for? Ruling 59 names a private repository of the product's folder, and ruling 60 gives the product no repository of its own | Nothing yet: the trials run by hand | Operator | Before the rows of a trial are to repeat on each change (ruling 48) |
| Is the command `pyforge-pipeline-workbench` also kept from being a sub-command of the estate's `pyforge` command (pyforge-pipeline-workbench:AD-1)? | It is: a command of its own | Architect | Before release Run ships |
| May the command that checks a signed record ask `git` for the author of a commit, though `git` keeps its data outside the product's folder (pyforge-pipeline-workbench:AD-56, ruling 113)? And what stands in its place once the folder has moved without that history? | Yes: it is the one thing that a check of the folder reads from outside it | Architect | Story 174.33, which can build it as assumed |
| From which file does the lock of `pyforge-atlas` take the client package before release Run is published (pyforge-pipeline-workbench:AD-28, ruling 110)? | The client's folder in this repository, by a path entry in the root manifest, as the estate's own packages are installed there; after the release, the file of the release. The rule that a repository installs the built package and never the path speaks of another repository | Architect, with atlas | Atlas's Story 60.1, which can build it as assumed |
| How does an attempt to reach a name that nobody listed get on record, when a job's container has an address for listed names alone (pyforge-pipeline-workbench:AD-10; `E01`, line 9)? | Nothing yet. One way: the runner answers every other lookup itself with a loopback address and names the host to the door | Architect | Story 174.12, which can be built by what its Verify asks |
| Which second factor does the one local account have, and how long does a sign-in last (pyforge-pipeline-workbench:AD-43)? | A six-digit code from an authenticator app, and 24 hours (pyforge-pipeline-workbench:AD-43) | Architect, with the operator | Stories 174.5 and 175.3, which can build it as assumed |
| Does the estate's identity provider give this service offline access? (pyforge-pipeline-workbench:AD-43) | Yes | Steward | E05 |
| Who refreshes the vulnerability store of the reference project? | A run on the host, reported | Keeper of the project | All 12 pipelines of OKR-10, its top band |
| May a receipt show row counts and fingerprints of data that was not kept? (pyforge-pipeline-workbench:AD-41) | Yes, or the name alone if the owner chose so | Operator | E31 |
| Is SELinux on the first hosts outside the estate? | Not known. Such a host waits for its own containment trial | Product manager | E06 |

## Assumptions

Nobody has confirmed these. Each stands until the person named above, or the epic's owner, changes it.

- **pyforge-pipeline-workbench:AD-52:** that an install can give viewers a host name of their own. With one name only, the viewer is a
  download.
- **Every value marked *proposed***, and these: the loops of 5 seconds, 3 GB for the service and 1 GB for short jobs, 10
  GB of free disk, 15 idle minutes and 2 hours for a session, a beat of 30 seconds, 10 minutes of retry, 15 minutes for
  a ticket.
- **General knowledge that no input states, for a trial or a first spike to check.** Podman and Linux: images re-owned
  for each id mapping, a quota for each user id that also counts the files of a rootless container, what the log file
  does at its cap, a count of refused processes in a container's control group, one account's socket opened by another
  through a group, a committed container as an environment, storage on a file system of its own, and a process that
  keeps its connections while a newer one opens the same sockets (pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-9,
  pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-23, pyforge-pipeline-workbench:AD-55, pyforge-pipeline-workbench:AD-59). PostgreSQL: accounts mapped to roles
  on a local socket, a function that adds an audit event with its caller's role, unlogged tables, notifications
  (pyforge-pipeline-workbench:AD-24, pyforge-pipeline-workbench:AD-41, pyforge-pipeline-workbench:AD-45, pyforge-pipeline-workbench:AD-59). Browsers: about six connections to
  one host, `localhost` and `127.0.0.1` as two hosts for cookies (pyforge-pipeline-workbench:AD-24, pyforge-pipeline-workbench:AD-52). Git hosts: a
  commit served by its id from outside every branch (pyforge-pipeline-workbench:AD-46). `ssh-keygen -Y` as a common tool
  (pyforge-pipeline-workbench:AD-50, pyforge-pipeline-workbench:AD-54). `systemd` rights for a group (pyforge-pipeline-workbench:AD-54). APScheduler's trigger
  classes used alone (pyforge-pipeline-workbench:AD-25). DuckLake: tables partitioned by a column, and a prune that is a delete
  (pyforge-pipeline-workbench:AD-66). Virtual machines: everything that the [comparison](#a-virtual-machine-for-each-run) says of
  them.
- **Kedro-Viz** as a build of one commit, not a live server, is enough for people (pyforge-pipeline-workbench:AD-52).

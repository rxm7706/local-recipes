---
title: Every Kedro run can be watched, repeated and proved, by a person or by an agent
type: dream
owner: steward
# owner: ruled by the operator on 2026-12-23 (ruling 9 below). Steward owns the platform host and the
# foundry cutover, and this product is the first tenant built on both.
status: dreamt
fold-exemption: different-lifecycle   # the lead session's reading, not a ruling: a product with its own
                                      # users, releases and repository, which no station's chain can carry
                                      # as a dated entry.
---

# Every Kedro run can be watched, repeated and proved

> **Seed Dream.** Captured on 2026-12-23 from the operator's words in one working session, with ten research
> tracks run the same day. It grows from `django-kedro`, a Django service the operator began in 2023 to create
> and serve Kedro projects over an HTTP API. `django-kedro` is the working name of this Dream only. The product
> gets a name of its own (open question 2).

## The Dream

A team that writes its pipelines in Kedro opens one page and sees every project it owns. Someone picks a
pipeline, fills in a form built from that pipeline's own typed parameters, and presses run. The graph lights up
node by node, and the log scrolls beside it. When the run ends, its page says exactly what ran: the commit, the
locked environment, the parameters, and the version of every dataset it read and wrote. A year later, anyone
allowed to can press replay and run it again from the same commit, environment, parameters and input versions,
or lay two runs side by side and see what changed between them.

An AI agent comes in by the same door as a person. It lists the pipelines, reads what a parameter means, asks
for a run and waits for a person to approve it. It has no path a person lacks, and what it does lands in the
same record.

An auditor asks how a number was produced. The answer is one export: the run, its inputs, its code, its
environment and who approved it.

All of it is open source. No paid tier holds back sign-on, roles or the audit record. A team installs it on one
machine or on a cluster, behind its own identity provider, with or without a route to the internet.

Three words in the title need their limits said. *Watched* means the state of each node and the log, while the
run is going. *Repeated* means the same ingredients, which is not a promise of the same result: a pipeline that
calls an outside system, or draws a random number without a seed, can answer differently. *Proved* means a
receipt of what the product fixed and what it saw, in a form someone else can check. It is not a proof of what
an outside system returned, and it covers only the runs the product started or was told about.

## Why now

The research tracks of 2026-12-23 reported these from the sources named. The lead session read the reports,
not the sources, except where a line says *measured*.

- **Kedro grew a server, and left the rest open.** Kedro 1.9.0 (2026-12-07) is current. Since 1.5.0
  (2026-06-29) it ships `kedro server start`, and 1.8.0 marked that server experimental. Kedro's own serving
  guide says it "does not include authentication, authorisation, request queuing, async job execution, run
  history, or per-request session isolation". It serves one project for each process.
- **The request is seven years old and still open.** Kedro issue 143 (2019-10-25) asked for run status and for
  triggering runs from a front end. Kedro-Viz issue 2483 (2025-09-13) asks for a run console with live logs,
  parameter editing, run history and cancel, and is open. Kedro's service issue 5262 counted 51 such requests
  in December 2025.
- **Nobody sells this.** The market track found no vendor that sells or hosts a control plane for Kedro
  projects. That is a negative search result, not a proof.
- **Some general orchestrators charge for the governed part, and some do not.** Dagster keeps single sign-on
  and audit logs in its Pro tier and Prefect keeps single sign-on and roles in Enterprise; Dagster's
  open-source edition has no sign-in at all. Airflow and Argo Workflows give sign-in and roles in their
  open-source editions, so a team already on one of those has that part.
- **Agents now have a standard door.** The Model Context Protocol's current revision is 2026-07-28, with long
  work handled by a tasks extension. Kedro's own MCP server gives guidance only: it can neither inspect a
  pipeline nor launch a run.
- **Record-keeping has dates.** Regulation (EU) 2026/1744 moved the EU AI Act's high-risk obligations to
  2027-12-02 and 2028-08-02. Article 12 of the Act asks for automatic event logging, and Articles 19 and 26
  ask that logs be kept at least six months. Whether any of that binds a given user is for that user's
  counsel; a run record that is complete by default serves them either way.

## What is real

**The concept.** `django-kedro` is a private repository the operator began in 2023 as a proof of an idea, for
one trusted team. It does three things: it creates a Kedro project from a starter template and opens a pull
request for it, it runs a pipeline of a registered project at a given commit, and it starts Kedro-Viz for a
project. It set out to do more than it finished: roles and user groups, a data catalog with a record of the
data each run touched, packaging and publishing a project. The lead session read it on 2026-12-23; what it
read stays out of this public tree.

**The estate already carries most of the parts.** *Measured* in `docs/reference/library-llms-full.md` §§ 4, 5,
7, 11, 13, 13a and 18:

| Need | What the catalog lists |
|---|---|
| Web host and sign-in | `django` 5.2 with `wagtail`, `channels` and `daphne`, `django-allauth`, `fido2` |
| Background work | `django-celery-beat`, `apscheduler`, `redis-py` |
| Kedro | `kedro`, `kedro-viz`, `kedro-datasets`, `kedro-mcp`, `kedro-skills`, `kedro-dagster`, `dagster` |
| Storage | `psycopg` 3, `postgresql` 17, `pgvector`, `duckdb`, `polars`, `pandas`, `ibis-framework`, `minio`, `garage`, `seaweedfs`, `liquibase` |
| Data checks | `pandera`, `great-expectations` |
| Agent access | `mcp`, `fastmcp`, `django-mcp-server`, `a2a-sdk`, `fasta2a`, `pydantic-ai` |
| Evidence | `openlineage-python`, `opentelemetry-*` with Django, Celery and psycopg instrumentation, `django-structlog`, `cyclonedx-bom` |
| Environments | `pixi-pack`, `conda-lock`, `conda-pack` |
| Templates | `copier`, `cookiecutter`, `cruft` |
| Supply chain | `osv-scanner`, `pip-audit`, `bandit`, `deptry`, `go-sops`, `age` |
| Flags | `openfeature-sdk` with the flagd provider |
| Deployment | `gunicorn`, `django-health-check`, `kubernetes-helm` |

The same catalog lists `dlt` and `litellm` as not available on the estate's Python.

**The platform host already does the hard parts once.** The estate track read, and did not run, `src/platform/`:
sign-in through OpenID Connect only, long jobs as supervised runs with ceilings for each caller, an MCP
endpoint for each mounted portal, an event stream, server-rendered pages with htmx, and a Helm chart with an
identity realm kept as code.

**The foundry is a skeleton with a named slot.** *Measured*: `rxm7706/python-foundry` holds 209 kB, with
`pyforge-core`, `pyforge-marshal`, `pyforge-steward` and the platform's configuration. The target tree in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md` names
`src/domains/<slug>/` and says nothing yet about what lives there.

**A storage design exists.** The operator's `kedro-pg-jsonb` specification, version 2.1 of 2026-12-10, stores
DataFrames as JSONB rows in two fixed PostgreSQL tables: no schema change when a dataset changes shape, chunked
`COPY` in one transaction, a record of every save with its commit and tags, loading a past version, retention
by tag, and typed views for reporting tools.

## Operator rulings (2026-12-23)

Each is quoted as written.

1. **Scope.** "the existing repo is the concept - we want modernize and build this as marketable / usable
   product refreshed for 2027"
2. **What leads.** Offered four product theses (a governed control plane, a lean run console, agent-native
   pipelines, a project factory): "A,B,C,D All of them make sense - a modern UI / intuitive User Experience
   will be a selling point too."
3. **Licence.** "Fully open source"
4. **Home.** "we can have the intial dream, prd and tickets in local-rcipes - but make this a fresh foundary
   product -- first of many"
5. **Name.** A new brand, not `django-kedro`. None is chosen.
6. **Storage.** "its one storage option / backed - can you include its concept / goals and features into this
   product", and of three shapes offered: "Ledger, JSONB first — One dataset-version ledger in product; JSONB
   backend first, Parquet backend later".
7. **Parts.** "there are skills, agents and modern libraries which are in local-recipes ... which could be very
   useful to build and modernize / design this product"
8. **Method.** "use bmad-method 7.3 agents and skills -- to bring together the plan, prd for this product" and
   "i expect a high level of intelligent autonomous product design and delivery"
9. **Where the chain hangs.** Of three homes offered (under steward, an initiative of its own, a new product
   tier): "Under steward — Spec folder in steward's initiative, as foundry Dreams have; detectors pass today".
10. **Trust in project code.** Of three offered: "Untrusted, container per run". Each run gets its own
    container and none of the service's credentials.
11. **The first release.** Of four offered: "E01-E08 plus reporting hook". The console, isolated runs, the
    dataset ledger, access, the one-machine install, replay and the evidence bundle, and with them a Kedro hook
    so that a run started from a terminal or a scheduler also lands in the record.
12. **Runs outside the product.** Of three offered: "Load only". In the first release a run on a laptop reads
    dataset versions with a token and does not save to the store.
13. **Licence.** Of three offered: "Apache-2.0".
14. **The first customer.** Of three offered (the operator's own team, three outside teams found before the
    build, or build and then look): "Own team first — Build for your own estate's Kedro work; outside users
    come after it proves itself".
15. **Pluggable by design.** "kedro, kedro-viz and vizro were all built by the same team and go together - the
    have skills and mcp features that allow for and end to end autonomous agentic sdlc and experience ...
    orchestrators can be airflow or dagster - using feature flags, storage can be postgresql, duck db or
    parquet - congurable experience with options for a pluggable customizable experience is what people want"
16. **What a modern data product carries.** "expoting to excel, powertoint, marp , self documentation, lineage
    and intelligent ontology and metdata are now features of modern data products"
17. **Pipelines that keep nothing.** "one feature that would be great is full temporal pipelines - where no data
    is stored, only code -- people will use it set conditions / variables / run periodically or on demand - the
    pipeline runs end to end and creates a dashboard / slides or excel to output - and when the session ends
    all data is removed - a duckdb server would be an option to implement a no-data / temporal only pipeline"
18. **Periodic runs.** Of three offered (a timer now and orchestrators later, orchestrators only, on demand
    only at first): "Timer now, orchestrators later — Small built-in timer per pipeline; hands over when
    Dagster or Airflow is plugged in".
19. **Input files.** Asked whether the first release may keep files beside the JSONB rows, so that the estate's
    own project has inputs to run on: "Yes, kept files too".
20. **What DuckDB is for.** Of three readings of ruling 15 offered (DuckDB only reads, DuckDB stores too,
    DuckLake): "DuckLake". The catalog lives in PostgreSQL, the data in Parquet, and DuckDB reads and writes
    it.
21. **A timed output nobody watched.** Of three offered: "Tray, up to 72 hours". The output of a timed run
    that keeps no data may wait in the product for up to 72 hours, and is then deleted.
22. **Root at install.** Asked whether one privileged step at install is acceptable: "Both, documented". The
    supported install uses root once to make a separate account for runs; a mode with no root exists for
    trials and is labelled weaker.
23. **Who may register a project.** Of three offered: "Granted right". An administrator grants the right to
    register projects to named people or groups, and a runner may run only the branches a project lists.
24. **Plug-ins in the first release.** Of three offered: "Seams first". The first release has clear seams
    inside the code and a flag for each part, with the product's own adapters; packages that others can write
    come later.
25. **The order of the first release.** Shown the four stages the PRD names (Run, Watch, Repeat, Prove): "Yes,
    as ordered — Run, Watch, Repeat, Prove; Sofia slices Run first".
26. **The right to build on the concept.** Asked whether the operator holds it: "Yes, mine".

## What the concept gets right, and what does not transfer

It gets five things right, and they stay. A project is a git repository and a directory in it. A run names the
commit it runs. The log reaches the browser while the run is still going. The pipeline graph is one click away.
A new project starts from a template and arrives as a pull request, never as a push to a shared branch.

A proof for one trusted team and a product for strangers are different things, so five things are decided
afresh.

- **Where a pipeline runs.** The product runs each one somewhere it can do no harm to the service or to its
  neighbours.
- **Who is acting.** The product knows who asked, and what they may touch.
- **What is carried.** No vendored third-party tree, sample project, sample data or hand-kept environment file
  comes along.
- **The history.** The product is rebuilt from this seed in a new tree. Nothing is copied from the concept's
  commits.
- **The name.** Kedro's marks belong to LF Projects, whose trademark policy says "A trademark should not be
  used as part of your product name" and allows "<your product name> for <mark>".

## What it looks like when real

**The console.** One page lists projects, and each project lists its pipelines, runs and datasets. A run form
is generated from the pipeline's typed parameters, so nobody types YAML to change a threshold. The graph shows
each node's state as it changes. Everything a mouse can reach, a keyboard can reach.

**The run engine.** A run is a commit, a locked environment, a set of parameters and the versions of its
inputs, fixed before it starts. It executes in isolation, with a time limit and a cancel that works, and it
ends in a state someone moved it to. A restart of the service never leaves a run that claims to be running.

**The store.** One ledger records every version of every dataset a run wrote: which run, which commit, how many
rows, what schema, where it lives. The first backend keeps the rows in PostgreSQL as JSONB, as the operator's
specification sets out, so a team needs no second storage system to start. A Parquet backend follows under the
same ledger. A project reads another project's dataset only when it has been granted it.

**The evidence.** Every run page is also a record: who asked, who approved, what ran, what it read and wrote.
It exports as one bundle in open formats that other tools already read. A run started somewhere else, from a
terminal or a scheduler, reports itself through a hook, so the record is not only the runs the console
launched.

**The agent door.** The same projects, pipelines, parameters, runs and datasets are tools an agent can call.
A run an agent asks for waits for a person where the project says it must. An hour-long run is a task the
agent can come back to.

**The factory.** A new project is a template, a few answers and a pull request. A template that changes can
update the projects made from it.

**The install.** One command brings up a single machine. One chart brings up a cluster. Both work with no
route to the internet, from a packed environment.

**The parts a team chooses.** The product has a small core and four places where a team plugs in what it
already has, each switched by a flag. Where a run executes: the product's own isolated runner, or Dagster or
Airflow when a team has one. Where dataset rows live: PostgreSQL, DuckDB or Parquet, under the one ledger. What
a person looks at: Kedro-Viz for the pipeline, and Vizro for dashboards over what the runs wrote. What an agent
can reach: the product's own door, beside Kedro's and Vizro's agent tools and skills, so that an agent can
write a pipeline, run it with a person's approval, and show the result. A team that turns nothing on gets a
product that works. A team that turns something on changes one setting, not its code.

**Runs that keep nothing.** A team marks a pipeline as one that keeps no data. Someone sets its conditions and
variables and runs it, now or on a timer. It reads its sources, works in a database that lives only as long as
the session, and ends in what was asked for: a dashboard to look at, a deck, a workbook. When the session ends
the working data is gone, the container with it, and the product holds the code, the settings and a receipt.
The receipt for such a run says less, and says so: which code, which environment, which parameters, which
sources were read and what they looked like at the time, and that no rows were kept. It cannot be replayed
against data that has since changed, and the product does not pretend it can.

**What people carry away.** A run, a comparison or a dataset leaves the product in the form its reader uses: a
workbook, a slide deck, a Markdown deck, or the evidence bundle. Each export says which run and which versions
it was made from, so a number on a slide can be traced back.

**The product explains itself.** Every project has a page nobody wrote by hand: its pipelines, its parameters
and what they mean, its datasets and their columns, and how each has changed. It is rebuilt from the project
and the ledger after every run, so it is never older than the last run.

**Lineage and meaning.** Because the ledger knows which run read and wrote which version, the path from a raw
file to a reported figure is a graph a person can walk and a standard record another tool can read. On top of
it sits what the data means: who owns a dataset, what a column is, which terms a team uses and how they relate.
An agent may propose a description or a term; a person accepts it, and the record says who did.

## Constraints

- The web process never imports Kedro and never executes project code.
  `docs/dreams/pyforge-unifying-strategy.md` already says "Do not import Kedro or Vizro into Django views".
- A run cannot start until its commit, its environment lock and its parameters are fixed.
- Every feature is in the open-source edition.
- The product's name holds no other party's mark.
- No file, credential or commit of the concept repository is carried into the product.
- Built on the estate, it follows the estate's rules: Dream, Spec and Story before code, each capability
  behind a flag, and the pins the catalog states (Python 3.14, the Django 5.2 line, PostgreSQL below 18).

## Non-goals

- **Not an orchestrator.** It launches and records runs. Ruling 18 gives each pipeline a small timer, and that
  is where the product's scheduling stops: no dependencies between pipelines, no backfills, no retries across
  jobs. Teams that need those keep the orchestrator they have: ruling 15 makes Dagster and Airflow places a
  run can execute, behind a flag, the timer hands over to them, and the reporting hook of ruling 11 records
  what they run.
- **Not a fork of Kedro or of Kedro-Viz.** It uses what they publish and gives back what it finds.
- **Not an experiment tracker.** Kedro removed its own; MLflow and its Kedro plugin fill that place.
- **Not a hosted service.** It is software a team runs.
- **Not a second engine yet.** Kedro first. Another framework is a later Dream entry.

## Open questions for the Spec

1. Answered by ruling 9: steward carries the chain, in a Spec folder under steward's initiative. What stays
   open is whether a second foundry product should bring a tier of its own.
2. What is the product called?
3. The foundry is private and the product is open source. How does the code reach the public?
4. Answered by ruling 10: project code is untrusted, and each run has a container. What a container costs
   on every start is still to be measured.
5. Answered by rulings 11 and 22: one machine first, with root used once at install. When a cluster install
   with an identity provider follows stays open.
6. Which git hosts, beyond GitHub?
7. Does the run engine reuse the platform host's supervised runs, or stand alone so that the product installs
   without the platform?
8. How far does the product lean on Kedro's experimental server and service session?
9. Which Model Context Protocol revision does the agent door target, and does it speak A2A as well?
10. Answered in part by ruling 26: the operator holds the right to build on the concept. Whether any other
    private repository is an input stays open; none has been read.
11. Answered by ruling 14: the estate's own Kedro work is the first customer. The stress test of 2026-12-23
    found no evidence that enough outside teams run Kedro on their own machines, need checked figures and lack
    a platform that already does the job; that question waits until the product has proved itself at home.
12. Answered by ruling 11: both, in the first release. The run button and the reporting hook ship together.
13. Answered by ruling 18: a small timer for each pipeline, which hands over when an orchestrator is plugged
    in. What a timer may not do is in the non-goals.
14. For a run that keeps no data, what may the receipt hold about the data: its shape and a fingerprint, or
    nothing at all? Ruling 21 answers the other half: a timed output waits in a tray for up to 72 hours.

## Kinships

- [[pyforge-steward]]: the platform host, supervised runs, deployment and the foundry cutover.
- [[foundry-regenerate-not-fold]] and [[foundry-capability-ledger]]: a foundry product is rebuilt from its
  seed, and each of its capabilities gets a row.
- [[pyforge-unifying-strategy]]: the lanes, and the rule that keeps Kedro out of Django views.
- [[pyforge-atlas]]: the estate's Kedro home, with a session-backed MCP face to learn from.
- [[pyforge-warden]]: the dependency and vulnerability gate a run's environment should pass.
- [[pyforge-mason]]: packing a locked environment for a host with no internet.
- [[pyforge-herald]]: the docs, the decks and the public face.
- [[feature-flag-governance]]: every capability ships off, behind a flag.

## Realization log

- **2026-12-23.** Seeded. Nothing is built and no Spec is minted. Ten research tracks ran; their digests are
  not in this tree yet, and the three that describe the concept's private source stay out of it.
- **2026-12-23, the stress test.** A press release and its hard questions, written the same day under
  `_bmad-output/django-kedro/`, judged that the concept survives but narrower than this Dream, named the
  customer as its weakest point, and proposed shipping the record before the run button. It found three lines
  here that said more than the research supports: that the orchestrators charge for sign-in (true of two, not
  of Airflow or Argo), that replay returns the same run, and that the record is complete. All three are
  corrected above, and open questions 11 and 12 carry what it left unsettled.
- **2026-12-24, the Spec unit.** The planning set moved into steward's initiative as the Spec unit
  `django-kedro`, at `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/`: a PRD, an
  architecture spine, a design, a test design, the stress test, a naming study, two independent reviews and
  nine research digests from public sources. Steward's ticket carries 38 capability lines, `DJKDRO-CAP-1` to
  `DJKDRO-CAP-38`, and five epics for the Run stage with no Story yet. Four other digests, which draw on
  private sources, stay out of this repository. Every document is a draft:
  the name, the OKR bands and the stop rules are open, so no capability line is marked ready, this Dream stays
  `dreamt`, and nothing is built.

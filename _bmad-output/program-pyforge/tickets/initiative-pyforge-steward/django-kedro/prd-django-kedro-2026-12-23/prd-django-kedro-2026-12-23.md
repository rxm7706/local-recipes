---
title: "Kedro runs a team can watch, repeat and prove"
template: prd
label: "Initiative PRD"
version: 1.6.0
status: draft
created: "2026-12-23"
updated: "2026-12-24"
sources:
  - docs/dreams/django-kedro.md
  - docs/reference/library-llms-full.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/naming-django-kedro-2026-12-23/naming-django-kedro.md
  - "src/shared/packages/pyforge-atlas/ (the reference project, read only)"
  - "the operator's storage specification, kedro-pg-jsonb version 2.1, 2026-12-10 (not in this tree)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/reviews/review-prd-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t4-kedro-ecosystem.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t5-django-python-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t6-market.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t7-agents-governance.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t9-storage-backends.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t11-vizro-integration.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t13-data-product-features.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/research/t10-library-catalog.md
---

# Kedro runs a team can watch, repeat and prove

`django-kedro` is a working name. This document says "the product" until the product has a name of its own.

**What to read, and what to skip.**

| Who reads | Read | Skip |
|---|---|---|
| Anyone, first (about ten minutes) | [Problem and users](#problem-and-users), the four releases and "Never" in [Scope](#scope-and-non-goals), [Journeys](#journeys) | The rest |
| The operator | The same, then the decision table in [Deferred decisions and risks](#deferred-decisions-and-risks) | The numbered lines in the epic map |
| Whoever slices or builds an epic | [Invariants](#invariants), [Shared nouns and seams](#shared-nouns-and-seams), and that epic with its numbered lines, each of which its own document must carry | Every other epic's numbered lines |

## Table of Contents

- [Problem and users](#problem-and-users): who this is for, what it is, what it does not promise
- [OKRs](#okrs): how a release is graded, what counts while the estate is the only user, the bar for the interface
- [Scope and non-goals](#scope-and-non-goals): four named releases, what the first customer needs first, what waits,
  what never comes, supported versions
- [Invariants](#invariants): rules that every epic keeps
- [Shared nouns and seams](#shared-nouns-and-seams): the words, the run states, the extension points, the outside
  systems
- [Journeys](#journeys): four people and an agent
- [Capabilities Matrix](#capabilities-matrix): parts, epics and OKRs on one page
- [Epic map](#epic-map): `E01` to `E33`, in build order
- [Deferred decisions and risks](#deferred-decisions-and-risks): what someone must still decide, what is settled
- [Assumptions](#assumptions): what the operator has not confirmed

## Problem and users

**For** the people who will design this, slice it into tickets and build it. It builds on five documents:

- the Dream, [Every Kedro run can be watched, repeated and proved](../../../../../../docs/dreams/django-kedro.md). Its 26
  [operator rulings](../../../../../../docs/dreams/django-kedro.md#operator-rulings-2026-12-23) are settled, and "ruling 11"
  here means number 11 there;
- the [architecture spine](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md), whose
  decisions are cited as `django-kedro:AD-n`, because a bare `AD-n` in this initiative is steward's own;
- the [user-experience system](../ux-system-django-kedro-2026-12-23/ux-system-django-kedro.md), called "the design";
- the [stress test](../prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md);
- the [library catalog](../../../../../../docs/reference/library-llms-full.md).

The **operator** is the person who commissioned the product. The **estate** is the operator's own set of repositories
and the machine that runs them. **Steward** is the part of the estate that carries this plan (ruling 9). The
**foundry** is the estate's private repository where the product is built (ruling 4). **The Spec** is this unit of steward's
initiative ticket, a draft since 2026-12-24. Linked facts come from research digests of 2026-12-23; the author read the digests, not the
pages behind them.

**The problem.** A team writes its pipelines in Kedro and runs them from terminals. Nobody else can see what is
running. A run's code, settings and input data are known only to the person who started it, so a year later nobody can
repeat it from the same ingredients or explain it. The person who has it worst is the one who must answer "how was
this number made?" from memory. Kedro users have asked for run status and a way to start runs from a page since 2019
([issue 143](https://github.com/kedro-org/kedro/issues/143)).

**What this is.** One open-source service that a team installs itself. It lists the team's Kedro projects, starts a
run from a form, shows the run as it happens, keeps what the run wrote, and holds a receipt for it. A run started
somewhere else reports itself through a hook. The core is small. A team plugs in the orchestrator, the store, the
dashboards and the agent tools that it already has.

**What the three words do not promise.** They name less than they seem to, and every page of the product keeps to
that.

| Word | It means | It does not mean |
|---|---|---|
| **Watched** | The state of each node and the log, while a run goes on. A run that only reports itself shows what its hook sent, without a log | That the product sees a run which nobody started here or reported here |
| **Repeated** | The same commit, packages, parameters and input versions, started again | The same result. A pipeline that calls an outside system, or draws a random number without a seed, can answer differently |
| **Proved** | A receipt of what the product fixed and what it saw, in a form that another person can check | That the result is right, or that an outside system told the truth |

**Why now.** Kedro's own server is marked experimental
([release notes](https://github.com/kedro-org/kedro/blob/main/RELEASE.md)) and leaves sign-in, queues and run history
to others ([serving guide](https://docs.kedro.org/en/stable/extend/serving/)). A detailed request for a run console is
open ([Kedro-Viz issue 2483](https://github.com/kedro-org/kedro-viz/issues/2483)). Dagster and Prefect sell single
sign-on in paid tiers ([Dagster](https://dagster.io/pricing), [Prefect](https://www.prefect.io/pricing)). Airflow and
Argo Workflows give sign-in and roles away, so a team on one of those already has that part. The Dream's
[Why now](../../../../../../docs/dreams/django-kedro.md#why-now) holds the rest.

**The first customer is the estate itself** (ruling 14). Its Kedro work is one project, `pyforge-atlas`, with 12
pipelines. People start them in a terminal, agents through the project's own tools, and a weekly job starts them too.
A Dagster translation with twelve schedules exists, and nothing found starts it. A 34-page Vizro dashboard exists,
without sign-in.

**What that leaves untested.** The stress test found no evidence that enough outside teams run Kedro on their own
machines, need checked figures and lack a platform that already does the job. Success on the estate cannot answer
that: the estate builds the product, owns the project it runs, and has one maintainer. The estate's use can show that
the product works. It cannot show that anyone else wants it.

Five invented characters stand for the users:

| Who | Their job | What they cannot do today |
|---|---|---|
| **Mirela**, keeper of the estate's pipelines | Runs them, and answers for what they wrote | See in one place which runs happened, who or what started them, and which one wrote a file |
| **Ana**, data scientist | Runs pipelines, changes thresholds, explains results | Show a colleague a run, or repeat one from last spring |
| **Jonas**, platform engineer | Installs services and keeps them safe | Offer Kedro to a team without giving everyone a shell |
| **Ruth**, reviewer | Reconstructs how a number was made | Get the code, data and approver of a run from one place |
| **Ana's agent**, an AI assistant | Does work for Ana and waits when told to | Start a governed Kedro run, or wait for a person's approval |

**Not for** a team that has no Kedro pipelines, or one that needs an orchestrator first.

## OKRs

Every band below is the product manager's proposal, and the operator has agreed none of them. The product sends no
usage data home (No silent calls, INV-17). Each figure therefore comes from a release rehearsal, from watched
sessions, or from an install's own figures.

The **reference machine** is Linux on x86-64 with 4 processors and 16 GB of memory. The **reference load** is 100
projects, 10,000 stored runs, 50 people watching, and 20 runs at once that are each limited to 512 MB, because 20 runs
at the default limit do not fit that machine (django-kedro:AD-22). The **reference project** is the estate's own, `pyforge-atlas`.

**Objective 1. The estate's own Kedro work runs here, and then an outside team installs the product and does real work
with it in a day.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same source answers, each release | E01, E19, E20 |
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them | 0% | 90% | 98% | 100% | A run counter that the project keeps, against the record, weekly from release Run | E16, E23 |
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |
| **OKR-3** Unaided run | Share of Kedro users new to the console who change a parameter, run, and find the result without help in 5 minutes, less the time the pipeline and its first install take | Not possible | 60% | 80% | 90% | Watched sessions with 10 people, before each release that changes the console | E02, E03 |
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

**Objective 2. A person can start from a figure, reach what made it, repeat it, and hand over the receipt.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |
| **OKR-4** Matching replays | Share of replays whose output digests equal the original's, over a reference set of deterministic pipelines | Not measured | 95% | 99% | 100% | Nightly reference set; the administrator page counts real replays | E04, E07 |
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-6** Reviewer's answers | Time for a reviewer who had no part in the run, with only the evidence bundle, to answer five questions: who asked, who approved, what code, what data, what changed | Not possible | 30 min | 15 min | 5 min | Watched sessions with 3 reviewers, before the release that ships the bundle and yearly | E08, E09, E29 |

**Objective 3. The console and the agent door keep up with the people and agents who use them.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-13** Design tasks passed | Of the design's [8 tasks](../ux-system-django-kedro-2026-12-23/EXPERIENCE.md#testing-with-outside-people), those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped | E02, E03, E07, E16, E17, E19 |
| **OKR-7** Page time | 95th percentile time to a usable project, run or dataset page, at the reference load, for a commit the service has already read | No console exists | 1 s | 500 ms | 200 ms | Load test each release; the administrator page | E02, E03, E28 |
| **OKR-8** Log delay | 95th percentile time from a run writing a line to a watching browser showing it, at the reference load | No console exists | 3 s | 1 s | 300 ms | Load test each release; the administrator page | E02 |
| **OKR-9** Agent tasks | Tasks out of the 10 [listed under `E10`](#e10-let-an-agent-work-through-the-same-door) that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |

**What the bands rest on.** OKR-10 counts the project's own pipelines. OKR-2 is set from the size of other Kedro
add-ons ([kedro-boot](https://github.com/takikadiri/kedro-boot) had 44 GitHub stars on 2026-12-23,
[kedro-dagster](https://github.com/stateful-y/kedro-dagster) 24), not from demand that anyone measured. In OKR-4, each
replay that does not match is listed with its cause, such as a file writer that stamps a date (django-kedro:AD-33); one miss
without a cause fails the release. In OKR-3 and OKR-13, ten people find problems and do not prove a share: 8 of 10 can
mean anything from 49% to 94%.

**What counts while the estate is the only user**

| Read as a grade | Read as findings, not a grade | Waits for outside teams |
|---|---|---|
| OKR-4, 5, 7, 8, 10, 11 and 12; OKR-1 on the estate's machine; OKR-9 once `E10` ships | OKR-3, 6, 13 and 14, because the estate has neither ten people who are new to the console nor a reviewer with no part in the build | OKR-2 |

The first release has succeeded on the estate when OKR-10, OKR-11 and OKR-12 reach Good and stay there for 8 weeks
(*proposed*). The same bar comes before anyone outside is offered the product.

**Counter-metrics**

- **OKR-10** is honest only if the project did not bend to fit: lines of the reference project's nodes and catalog
  that changed so that it runs here. Target: 0. The hook in its lock and its settings is the one change expected.
- **OKR-11** is honest only if reporting costs nothing: runs that failed, or ended more than 5 seconds later, because
  of the hook. Target: 0.
- **OKR-12** is honest only if nobody is pushed: runs started in a terminal because the product was down or refused,
  by reason. Watched without a target.
- **OKR-1** is honest only if speed does not cost safety: ways in which the trial install without root is weaker and
  does not say so. Target: 0.
- **OKR-2** is honest only if teams stay: teams that stop within 90 days, and median days to a first answer on an
  issue. The first is watched without a target; the target for the second is 7 days or less.
- **OKR-3**, **OKR-7** and **OKR-13** are honest only if nobody is shut out: open accessibility failures. Target: 0.
- **OKR-4** is honest only if runs are not refused to protect the figure: share of run requests refused because
  something could not be fixed, by reason.
- **OKR-8** is honest only if no line is lost: lines a run wrote that the stored log lacks and does not mark as cut.
  Target: 0.
- **OKR-14** is honest only if the path is true: figures whose stamp names a run that did not make them. Target: 0.

### The bar for the interface

Ruling 2 says "a modern UI / intuitive User Experience will be a selling point too". A build meets that when all seven
lines below hold. The design says how each page looks and behaves; this table says what makes a build fail.

| What must be true | Who or what checks it | The build fails when |
|---|---|---|
| A newcomer finishes the main task alone | Watched sessions, Unaided run (OKR-3) | It falls below Passable |
| People read the pages correctly: which run made a figure, what changed, what was only reported | Watched sessions, Design tasks passed (OKR-13) | It falls below Passable |
| Every refusal says why and what to do next | A test for each refusal code (INV-30) | One code has no reason or no next act |
| No page claims more than the service knows | A test with a cut connection, and one with a reported run (INV-24; `E02`, line 7) | A page says "running" with no time or source |
| A keyboard or a screen reader is enough | A scan, a keyboard walk and a screen-reader walk (INV-19) | One step of a journey cannot be finished |
| It looks like one designed product | A build check on the design's tokens, and a visual comparison of its [five moments](../ux-system-django-kedro-2026-12-23/EXPERIENCE.md#key-screens) in both themes at 1440, 820 and 375 pixels (INV-31) | One value comes from outside the tokens, or a difference that nobody accepted |
| With every optional part off, the pages are whole | The same comparison with every flag off (`E17`, line 3) | A page shows a gap, a greyed control or the name of a part |

## Scope and non-goals

This is a new product. Nothing of the concept repository comes with it (INV-23).

**In now: the first release.** Ruling 11 sets what it holds: `E01` to `E08` and the reporting hook. Rulings 18 and 19
add the timer and the kept files. That is too much to finish in one piece, so it comes as four named releases. The
estate installs each one as soon as it is done. Nobody outside is offered the product before the fourth.

| Release | What the estate can do when it is done | Epics | What must be proved before it starts |
|---|---|---|---|
| **Run** | See every run of its project on one page, whoever started it. Run one real pipeline, `seed_gaps`, from a page and keep what it wrote | E22, E01, E16, E19 | The [containment trial and the reference run](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md#what-must-be-proved-first) |
| **Watch** | Leave the terminal for daily work: follow the graph and the log, change a parameter in a form, use credentials, put a pipeline on a timer, upgrade without losing the record | E02, E03, E20, E18, E21 | Which of Kedro's runners report their nodes (`E02`, line 5) |
| **Repeat** | Keep dataset rows, sign in through a provider with roles, replay a run and see what changed, see and switch the parts | E04, E05, E07, E17 | The store trial |
| **Prove** | Hand a reviewer one signed file, and install from one signed archive on a clean machine without internet | E08, E06 | A restore on a clean machine (`E21`) |

**Why this order.** Run puts the page's run button and the hook side by side, because ruling 11 ships them together.
The hook gives the estate a use on the first day, since it needs no container. Kept files come before rows, because
the reference project reads and writes files. If Run runs late, `E19` moves to Watch; `E01` and `E16` stay together.

**Is this too much?** Fifteen epics before anyone outside sees the product is a lot for one maintainer, and nobody has
estimated any of them. The trials come first, then an estimate for Run alone. Two parts could wait if the operator
chooses: `E04`, because no dataset of the reference project needs rows in PostgreSQL today, and the offline half of
`E06`. Ruling 11 holds both, so nothing is cut here; the choice is a row in
[Deferred decisions and risks](#deferred-decisions-and-risks).

### What the estate's own project needs first

The spine reads the
[reference project](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md#the-reference-project)
in detail. In order, it needs this:

| Need | Why | Carried by |
|---|---|---|
| A Linux machine with Podman, and root access once | Runs get an account that owns nothing else (ruling 22) | E22 |
| The hook and a token, in the project's lock and settings | Runs from terminals, agent tools and the weekly job reach the record with no other change | E16 |
| An environment image from the lock at the repository's root: 485 packages, 2.1 GB unpacked, and four packages of the estate's own | The project's lock is not in its own folder | E01 |
| The repository's tree at the commit, or listed folders of it | Pipelines read files outside the project's folder | E01 |
| Listed hosts: two for `seed_gaps`, up to 35 for all pipelines | A run reaches no host that nobody listed | E01 |
| First files for `seed_gaps`: four that other pipelines wrote, from a read-only folder of the host or by upload | `git` ignores the project's data folder | E01, then E19 |
| An empty entry for each credential the project names and nobody has set | Kedro looks up every credential of the catalog before it picks a pipeline | E20; for `seed_gaps`, E01 |
| Datasets that add to their own past, some 16 of them | A run in a fresh container has no past | E19 |

**Later, each with what brings it in.** The order is the recommended one, and the operator's to change.

| Release | Epics | What brings it in |
|---|---|---|
| **Ask** | E09 Approval; E10 Agent door | The first release in use. The estate's agents already start runs, and nobody approves them |
| **Show** | E27 Exports; E28 Project page; E29 Lineage; E25 Vizro dashboards; E26 One agent, end to end; E33 Public site | Someone other than the runner needs the figures. `E27` starts with the workbook. `E33`: the first public code |
| **Leave nothing** | E31 Runs that keep no data | `E27` ships one file format, and `E25` for a live dashboard |
| **Hand over** | E23 Dagster; E24 Airflow | `E23`: the estate starts its Dagster daemon. `E24`: an outside team that runs Airflow, since the estate has none. Until then the hook records what an orchestrator runs |
| **Grow** | E15 DuckLake; E13 Reporting tools; E30 Meaning; E11 Cluster; E32 Parts by others | A dataset passes the size JSONB accepts; a tool must read the ledger; a second person asks what a column means; a team outgrows one machine; a team wants a part the product lacks |
| **Start** | E12 New project; E14 Template updates | A team without a Kedro project; then ten projects made by `E12` |

No epic yet, and a named user must ask first: an agent-to-agent protocol; a run of part of a pipeline; a message to
someone when a timed run fails.

**Never**

- **Not an orchestrator.** This is the request to expect first and turn down. Each pipeline may have one timer
  (`E18`), and the product's scheduling stops there: no dependency between pipelines, no past dates filled in, no
  retry. A team that needs those keeps its orchestrator, which starts runs through the API, reports through the hook,
  or executes a run from `E23` on.
- **Not a fork of Kedro or Kedro-Viz.** Findings and fixes go upstream.
- **Not an experiment tracker.** Metrics and models stay in MLflow.
- **Not a catalogue of a company's data.** It holds the meaning of what its own runs read and wrote, and sends that to
  the catalogue a team already has.
- **Not a hosted service**, and no feature waits behind a paid tier.
- **Not a code editor.** Pipeline changes go through git.
- **Not a compliance certificate.** The product keeps records. Whether they satisfy a law is for the user's counsel.

**Not a second engine yet.** Kedro comes first. Another framework needs a new Dream entry.

**Beside what already exists**

| Tool | What it does well, and keeps | What the product does with it |
|---|---|---|
| Kedro's experimental server | One project behind one HTTP call, in one process | Does not depend on it while it is marked experimental (django-kedro:AD-57); adds many projects, people, history and isolation |
| Kedro-Viz | Exploring a pipeline's structure and its latest full run ([workflow view](https://docs.kedro.org/projects/kedro-viz/en/stable/workflow-view/)) | Shows live node states for every run, and opens Kedro-Viz for exploration |
| Vizro | Dashboards over a project's data; it has [no sign-in of its own](https://github.com/mckinsey/vizro/issues/1157) | Opens a project's dashboard for a signed-in person, and says which versions it shows (`E25`) |
| MLflow, with [kedro-mlflow](https://github.com/Galileo-Galilei/kedro-mlflow) | Metrics, models and model versions | Records the MLflow run id beside the run when a project uses it |
| Dagster and Airflow | Schedules, dependencies, retries across jobs | Records what they run (`E16`); later hands them a whole run (`E23`, `E24`) |
| `kedro-mcp`, `kedro-skills`, `vizro-mcp` | Guide an agent that writes a pipeline or a dashboard; none starts a run or reads a result | Adds the missing half, an agent door to run and read, beside them (`E10`, `E26`) |
| DataHub, OpenMetadata and other catalogues | Search, glossaries and lineage over all of a company's data; no Kedro connector was found in either | Sends its lineage and descriptions to them (`E29`, `E30`) |

### Supported versions

| Part | First release | Why |
|---|---|---|
| The service | Python 3.14 and Django 5.2 | The versions the estate builds on, from the Dream's constraints. Django 5.2 has security support [until April 2028](https://www.djangoproject.com/download/) |
| The database | PostgreSQL 17 on one machine. A team's own server may be 16 or 17, and not yet 18 | The estate stays below 18 (django-kedro:AD-58) |
| A team's projects | Kedro 1.6 to the newest 1.x release, on any Python those releases support | 1.6.0 is the first release whose project snapshot accepts run-time values (django-kedro:AD-57). A run uses its own environment, so its versions need not match the service's |
| Package lock | `uv.lock` and `pixi.lock` | Others wait for a team that brings one (django-kedro:AD-13) |
| Server host | Linux on x86-64, with Podman | One host to prove first. A host with SELinux counts as supported only if the containment trial passes on it |
| Browser | The current and previous major versions of Chrome, Edge, Firefox and Safari | |

## Invariants

Each rule passes or fails. The check after each rule is how a machine or a named observer decides.

**How far they reach.** INV-2, INV-4, INV-5, INV-6 and INV-9 bind a run that the product's own runner executes. A run
that an orchestrator executes, or that a hook reports, was not started, isolated or limited here, so it cannot keep
them. Its record says so line by line instead (INV-24, INV-25; django-kedro:AD-18, django-kedro:AD-26, django-kedro:AD-27).

**Runs**

- **INV-1 — No project code in the web process:** The web process, like every other process of the service, shall load
  neither Kedro nor any project's code. *Check: a sample project whose import writes a marker file leaves no marker
  from a service process, and Kedro is absent from their loaded modules.*
- **INV-2 — Fixed before start:** IF the full commit id, the package lock, the parameters or the version of a pinned
  input of a run is not fixed, THEN the run engine shall refuse to start the run. A pinned input is one that the store
  holds and the pipeline does not itself produce (django-kedro:AD-15). *Check: one refused request for each missing item.*
- **INV-3 — Honest data:** IF a run reads or writes a dataset that the store does not hold, THEN the run engine shall
  mark that dataset as unpinned in the run record. *Check: a sample project that reads one file and writes another
  outside the store.*
- **INV-4 — Isolated runs:** The run engine shall execute each run in a container of its own that holds no credential
  of the service or of another project (ruling 10). *Check: a hostile sample project fails to read the service's
  secrets, files and database, and fails to reach another run.*
- **INV-5 — Limited runs:** The run engine shall enforce a time, processor, memory, disk and process-count limit on
  every run from outside the run's own processes. *Check: five sample projects, each of which exceeds one limit and
  tries to ignore it.*
- **INV-6 — True end states:** IF the processes of a run are gone, THEN the run engine shall move the run to an end
  state within the Passable band of Time to a true state (OKR-5), counted from when the service is up. *Check: kill
  the run, the engine and the host in turn.*

**People and permissions**

- **INV-7 — Refuse by default:** IF a person or an agent holds no grant on a project, THEN the service shall refuse
  every read and every action on that project, its logs and live streams included. One thing stands outside the rule:
  an administrator may see that a project exists and what it is called. *Check: a test for each operation, run by a
  signed-in person with no grant, by an administrator with no grant and by an anonymous caller.*
- **INV-8 — One set of rules:** The service shall apply the same permission check, approval rule and audit record to a
  request from the console, the API, the command line, a timer or the agent door. *Check: each operation is tested
  once for each way in.*
- **INV-9 — Facts come from the service:** IF a request tries to set the requester, state, times or results of a run,
  THEN the service shall reject the request. *Check: one rejected request for each field.*
- **INV-10 — People approve:** The service shall accept an approval only from a person who confirmed their sign-in in
  the console within the last 10 minutes. An agent that drives that person's own browser in those minutes is beyond
  this rule. *Check: an approval is refused when it comes with an API token, through the agent door, or from an older
  sign-in.*
- **INV-11 — No shared defaults:** IF a secret still holds a published default value, THEN the service shall refuse to
  start. *Check: start the service with each documented example value.*
- **INV-12 — Masked secrets:** IF the value of a stored secret appears in log text or in an error message, THEN the
  run engine shall mask the value before anyone can read the text. A secret that a project prints in another form,
  such as reversed, is not caught, and the install guide says so. *Check: a sample project that prints its own
  secret.*

**Data and record**

- **INV-13 — One row for each version:** The store shall write one ledger row, and no second one, for each dataset
  version that it keeps, with the run or the upload that made it. *Check: a run that writes five datasets, one of them
  empty, adds five rows that name that run.*
- **INV-14 — Projects stay apart:** IF a project asks to read another project's dataset without a grant, or to
  overwrite or prune it with or without one, THEN the store shall refuse. A process outside the run decides (django-kedro:AD-30).
  *Check: a project that writes another project's name into its own catalog is refused all three, against each
  backend.*
- **INV-15 — The record outlives the data:** IF retention removes the rows or files of a dataset version, THEN the
  store shall keep that version's ledger row, marked as pruned. *Check: prune, then open the run that wrote the
  version.*
- **INV-16 — Append-only audit:** The service shall give no role a way to change or delete an audit event before its
  retention period ends. Whoever runs the database as its superuser can still rewrite it, and the guide says so
  (django-kedro:AD-45). *Check: every role, the administrator included, fails to do so through every way in.*

**Delivery**

- **INV-17 — No silent calls:** The product and the runs that it starts shall open no network connection to a host
  that an administrator has not listed. *Check: the full test suite passes on a network that blocks and logs every
  other host, with a browser on the same network that opens every page.*
- **INV-18 — Everything is open:** The product shall ship every feature in one open-source edition under Apache-2.0
  (ruling 13). *Check: no licence key, account or paid tier appears in the source or the documentation.*
- **INV-19 — Usable by keyboard and screen reader:** The console shall meet level AA of the Web Content Accessibility
  Guidelines 2.2 on every page of its own. A page that Kedro-Viz or a dashboard draws is not its own, and the console
  says so before it opens one. *Check: an automated scan of every page, a keyboard-only walk and a screen-reader walk
  through the console steps of the journeys, each release.*
- **INV-20 — Behind a flag:** WHILE the flag of a capability is off, the service shall refuse the acts of that
  capability, with every permission, approval and audit check still in force. *Check: turn each flag off in turn; its
  acts are refused through every way in, and no act that was refused before is now allowed.*
- **INV-21 — A clean name:** The product's name, package names and domain shall contain no mark of another party.
  *Check: a written name review before the first public package.*

**Across parts, exports and pages**

- **INV-22 — The API can do what the console can:** The service shall offer every operation of the console through its
  HTTP API. *Check: a walk through the list of operations finds a route for each one.*
- **INV-23 — Nothing of the concept:** The product's repository shall contain no file, name, credential or commit of
  the concept repository. *Check: a scan for its known names before the first commit and on every merge, kept outside
  the public repository so that the scan does not publish them.*
- **INV-24 — Observed or reported:** The service shall mark each fact in a run record as observed by the service or as
  reported to it (django-kedro:AD-18). *Check: a hook that sends a false result; the record shows the result as reported, on every
  page and in every export.*
- **INV-25 — A plug-in admits what it weakens:** WHERE a plug-in weakens a guarantee, the service shall name that
  guarantee on every run that the plug-in touched. *Check: a sample plug-in that declares each weakening in turn.*
- **INV-26 — No silent fallback:** IF a chosen plug-in does not load or answer, THEN the service shall refuse the act
  that needs it. *Check: stop each plug-in in turn; no run moves to another place and no check is passed over.*
- **INV-27 — Exports say where they came from:** The service shall print on every export, where a reader sees it, the
  runs and dataset versions that the export was made from. *Check: run Office's Document Inspector on a workbook and a
  deck; the printed source is still there.*
- **INV-28 — A proposal is not a fact:** The service shall show a text or term that an agent proposed as a proposal
  until a person accepts it. *Check: a proposal appears in no export and on no page as fact before a person accepts
  it.*
- **INV-29 — Nothing is left:** WHEN the session of a run that keeps no data ends, the run engine shall remove every
  container, volume, table and file of that session. *Check: end a session in each possible way, then list what the
  host holds.*
- **INV-30 — Every refusal explains itself:** WHEN the service refuses or ends something, the service shall name the
  reason and one next act. *Check: a test for each refusal code, through the console and the API.*
- **INV-31 — One look:** The console shall take every colour, size and font from the design's
  [tokens](../ux-system-django-kedro-2026-12-23/DESIGN.md). *Check: the build rejects any other value.*

**Where each quality is held.** A number appears once, in the place named.

| Quality | Rule or band |
|---|---|
| Isolation | INV-1, INV-4; between projects in the store, INV-14 |
| Sign-in and permissions | INV-7, INV-8, INV-10, INV-11; roles in `E05` |
| Audit | INV-9, INV-13, INV-15, INV-16, INV-24; retention in `E08` |
| Speed of the console and the log | OKR-7, OKR-8 |
| Limits for each run | INV-5; default values in `E01` |
| Install without internet | INV-17; packed install in `E06` |
| Interface | INV-19, INV-30, INV-31, and [the bar for the interface](#the-bar-for-the-interface) |
| Supported versions | [Supported versions](#supported-versions) |

## Shared nouns and seams

Two words changed in this version, because the design found that each meant two things on one page. "Package lock" was
"environment lock", and a held version was a "committed" one, which reads like a git commit.

| Noun | What it is | Major states | Record held by |
|---|---|---|---|
| **Project** | A git repository and one directory in it that holds a Kedro project with its pipelines | registered, archived | Service |
| **Package lock** | The file at the commit that names every package version a run uses | present, missing | The project's repository; its digest is in the run record |
| **Fixed request** | What one run depends on, set before it starts: commit, package lock, parameters, Kedro configuration (which set of Kedro's settings applies) and the version of each pinned input. It has one digest, and nobody edits it: a change is a new request | none | Service |
| **Run** | One execution of one pipeline, here, in an orchestrator or elsewhere | see the diagram below | Service |
| **Run record** | Everything known about a run, each fact marked as observed or reported. A person reads it as the run's receipt | open, closed | Service |
| **Dataset** | A named output or input of a project | none | Store |
| **Dataset version** | What one run wrote to one dataset, or one upload: rows or files, columns and types, digest, tags | pending, held, pruned, unpinned; removed, after a run that keeps no data | Store |
| **Ledger** | The one list of all dataset versions, one row for each, whatever holds the data | none | Store |
| **Grant** | A right that a person, a group or another project holds: on a project, on a dataset, or to register projects | active, revoked | Service |
| **Approval** | A person's decision on one fixed request | waiting, approved, rejected | Service |
| **Audit event** | One recorded act: a sign-in, a grant change, a run request, an approval, a cancel, an export, a prune | none | Service |
| **Timer** | One schedule on one pipeline, with fixed values | on, paused, handed over | Service |
| **Plug-in** | A part that takes one of the six extension points, behind a flag. Until `E32`, every one is the product's own | off, on, not answering | Service |
| **Export** | A file made from one run, comparison or dataset version. The evidence bundle is the first kind | none | The person who took it |
| **Session** | The time that the working data of a run that keeps no data exists | open, ended | Service, as a receipt |

The project secret (`E20`), the template (`E12`) and the glossary term (`E30`) are left to their epics.

How the main nouns relate:

```mermaid
erDiagram
    PROJECT ||--o{ RUN : "has"
    PROJECT ||--o{ TIMER : "has"
    PROJECT ||--o{ DATASET : "owns"
    PROJECT ||--o{ ACCESS_GRANT : "is covered by"
    DATASET ||--o{ DATASET_VERSION : "has"
    RUN ||--|| FIXED_REQUEST : "was asked as"
    RUN ||--o{ DATASET_VERSION : "writes"
    RUN }o--o{ DATASET_VERSION : "reads"
    RUN ||--|| RUN_RECORD : "is described by"
    FIXED_REQUEST ||--o| APPROVAL : "may need"
    RUN ||--o| SESSION : "may live in"
    RUN_RECORD ||--o{ EXPORT : "leaves as"
```

The states of a run. Only the service moves a run between them. While a run is `requested`, the service reads the
commit, builds the environment if it is new, and fixes the request; the page says which of these it is doing.

```mermaid
stateDiagram-v2
    [*] --> requested
    [*] --> running : a hook reports a run
    requested --> refused : something is not fixed
    requested --> cancelled
    requested --> waiting : the project asks for approval
    requested --> queued
    waiting --> rejected
    waiting --> queued : a person approves
    waiting --> cancelled
    queued --> cancelled
    queued --> failed : its container cannot start
    queued --> running
    running --> succeeded
    running --> failed
    running --> cancelled
    running --> stopped : a limit was reached
    running --> lost : the processes are gone, or a reported run went silent
    refused --> [*]
    rejected --> [*]
    succeeded --> [*]
    failed --> [*]
    cancelled --> [*]
    stopped --> [*]
    lost --> [*]
```

An approval that no longer counts is not a state: what changed is a new request, and it waits with no approval.

### Extension points

The Dream names four places where a team plugs in what it has. The spine adds two, what starts a run and what leaves
the product. With every plug-in off, the defaults make a whole product. Ruling 24 sets the pace: the first release has
clear seams inside the code and a flag for each part, with the product's own parts (`E17`). Packages that others can
write come later (`E32`).

**Whatever is plugged in, the core keeps seven things:** the permission check, the fixed request, the approval, the
audit event, the ledger, the marks for observed and reported, and the source printed on every export.

| Point | Default | Plug-ins | What the core does all the same | What a plug-in must declare when it weakens it |
|---|---|---|---|---|
| **Where a run executes** | The product's own container (`E01`) | Dagster (`E23`), Airflow (`E24`), a cluster (`E11`) | Fixes the request and asks for approval before it hands over; marks everything that comes back as reported | Isolation, limits, environment, cancel, who holds the log |
| **What starts a run when nobody is there** | The timer (`E18`) | An orchestrator that the timer hands over to (`E23`) | Never lets two clocks start one pipeline | Whose rights apply at the moment of the start |
| **Where data lives** | Files as they are (`E19`), rows as JSONB in PostgreSQL (`E04`) | DuckLake, with its catalog in PostgreSQL and its data in Parquet (`E15`) | Writes the ledger, checks grants, fixes versions, computes digests, orders each prune | That data and ledger row are not one transaction |
| **What a person looks at** | The console's own pages, with Kedro-Viz to explore (`E02`) | Vizro dashboards (`E25`) | Signs the person in, checks the grant, names the versions shown | Accessibility, how old the data may be |
| **What an agent can reach** | Nothing, until `E10` | The agent door, beside Kedro's and Vizro's own agent tools (`E10`, `E26`) | Gives an agent the rights of its person and no more | Nothing: an agent tool may weaken no guarantee |
| **What leaves the product** | The evidence bundle (`E08`) | Workbook, slide deck, Markdown deck (`E27`) | Holds back what the reader may not see, and prints the source | Completeness, signature |

### Seams

What crosses to each outside system, and who owns the other side.

```mermaid
flowchart LR
    P[Person] --> C[Console and API]
    A[Agent] --> D[Agent door]
    L[Run on a laptop, in a job or an orchestrator] -->|hook: reports| C
    C --> S[Service]
    D --> S
    S --> R[Run engine]
    R --> K[One container for each run, with Kedro inside]
    K --> T[Store]
    S --> T
    S --- I[Identity provider]
    R --- G[Git hosts and package indexes]
    R -.->|later| O[Dagster or Airflow]
    T -.->|later| B[Reporting tools]
    S --> E[Evidence bundle and other exports]
    S -.->|later| M[Metadata catalogue]
```

| Outside system | What crosses | Owner of the other side |
|---|---|---|
| Kedro, inside the run | The project's tree, typed parameters, credentials, hook events for nodes and datasets | The Kedro project |
| Git hosts and package indexes | Commits and packages in; from `E12`, pull requests out | The team's hosts |
| Identity provider | Sign-in and group claims, by OpenID Connect | The team |
| PostgreSQL | Service data, the ledger, the JSONB rows, later the DuckLake catalog | The team, or the installer on one machine |
| Podman | One container for each run, build, view or export | The host |
| Dagster and Airflow | From `E16`, reports in; from `E23`, whole runs out | The team |
| Agent clients | Tools and long-running tasks, by the Model Context Protocol | The agent's vendor |
| Reporting tools | Read-only typed views, from `E13` | The team |
| Evidence readers and metadata catalogues | OpenLineage events, a CycloneDX list of packages, a signed manifest of digests; from `E30`, dataset descriptions | Each reader |

**Parts to build with.** The [library catalog](../../../../../../docs/reference/library-llms-full.md) lists a candidate for
most of the later epics: `dagster` and `kedro-dagster`, `vizro`, `duckdb`, `openpyxl`, `python-pptx`, `marp-cli`,
`openlineage-python`, `cyclonedx-bom`, `kedro-skills`, `kedro-mcp`, `vizro-mcp` and `boring-semantic-layer`. It lists
no Airflow package and no DuckLake. The spine's
[Stack](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md#stack) names what the first
release needs beyond the catalog.

## Journeys

**Mirela gets the estate's runs into one place, and then runs one there.** This is the first customer's path, through
releases Run and Watch.

1. Mirela installs the service on the estate's machine and signs in as its first administrator (`E22`).
2. She registers the project and adds the hook to its lock. That night's runs, from a terminal, an agent and the
   weekly job, stand in one list, each marked as reported (`E16`).
3. She lists the two hosts that `seed_gaps` reads, uploads its four input files and starts it from a page (`E01`,
   `E19`).
4. The run ends. She sees four new file versions and which run wrote them, and downloads one (`E19`).
5. She gives a second pipeline its credential and puts it on a timer (`E20`, `E18`).
6. A week later someone asks where a figure came from. She picks the dataset and the day, and opens the run that wrote
   it (`E19`).

**Ana runs a pipeline, and in spring starts it again.** She starts on the project page and ends with a result she can
explain.

1. Ana signs in and sees only the projects she holds a grant on (`E05`).
2. She opens the churn project, picks the scoring pipeline and changes one threshold in a form (`E03`).
3. She starts the run. The commit, package lock, parameters and inputs are fixed before it begins (`E01`).
4. She watches the nodes change state and reads the log (`E02`).
5. The run page lists the four dataset versions it wrote (`E04`).
6. In spring a colleague asks about the figure. Ana replays the run. Three outputs match. The fourth differs, and the
   comparison names the input that nobody had pinned (`E07`).

**Jonas installs the service on a machine with no internet.** He starts with one archive and ends with a service his
team can sign in to.

1. Jonas copies the archive to a clean machine, checks its signature and runs one command (`E06`, `E22`).
2. The installer names a missing prerequisite and changes nothing. He adds it and runs the command again (`E22`).
3. He connects the team's identity provider and maps groups to project roles (`E05`).
4. He loads the packed environment of the team's first project and starts a sample run (`E06`, `E01`).
5. He lowers the memory limit for one project and sees a run stop when it passes the limit (`E01`).

**Ruth reconstructs a run she never saw.** She starts with a figure in a report and ends with one file.

1. Ruth finds the dataset version that was in use on the report's date and opens the run that wrote it (`E19`).
2. She sees who asked, the commit, the parameters and the versions it read. One input came from outside the store and
   is marked as unpinned (`E01`, `E04`).
3. She compares the run with the one before it and sees which parameter changed (`E07`).
4. She exports the evidence bundle and checks its signature and digests on her own computer (`E08`).
5. For a project that asks for approval, the bundle also names the approver (`E09`).

**Ana's agent asks, and a person decides.** The agent starts with Ana's question and ends with a comparison. `E10`
carries the agent's steps and `E09` the decision.

```mermaid
sequenceDiagram
    participant A as Ana's agent
    participant S as Service
    participant O as Project owner
    A->>S: List pipelines, read what a parameter means
    A->>S: Request a run for Ana with one changed value
    S-->>A: Task accepted, waiting for approval
    S->>O: Show the fixed request, and what differs from the last run
    O->>S: Approve in the console, after confirming who they are
    S-->>A: Task working
    Note over A,S: An hour passes and the agent may disconnect
    A->>S: Ask for the task again
    S-->>A: Finished, with the versions written
    A->>S: Compare with the previous run
```

**Ana makes the board pack and leaves nothing behind.** Later than the first release.

1. Ana opens a pipeline that keeps no data, sets the month and asks for a dashboard and a workbook (`E31`).
2. The run ends. She shows the dashboard in a meeting and takes the workbook (`E25`, `E27`).
3. She ends the session. The working data is gone, and a receipt says that no rows were kept (`E31`).
4. Next month a timer runs it at night. The workbook waits in the tray for up to 72 hours (`E18`, `E31`).

## Capabilities Matrix

The rows follow the Dream's parts. Access is added, because the other parts all lean on it. An epic with two
capabilities may move an OKR through only one of them. The Spec gives each capability its id; this document mints
none.

| Capability | What it lets someone do | Owning epics | OKRs moved |
|---|---|---|---|
| **Console** | See projects, pipelines, runs and datasets, and start and watch a run | E01, E02, E03 | OKR-3, OKR-7, OKR-8, OKR-12, OKR-13 |
| **Run engine** | Run fixed code in isolation to a true end state, on demand or on a timer, again, or without a trace | E01, E07, E11, E18, E20, E31 | OKR-1, OKR-4, OKR-5, OKR-10, OKR-12, OKR-13 |
| **Store** | Keep, load, share and prune every dataset version | E04, E13, E15, E19 | OKR-2, OKR-4, OKR-10, OKR-13, OKR-14 |
| **Evidence** | Bring every run into the record, and hand a reviewer one file that explains it | E08, E09, E16 | OKR-6, OKR-11, OKR-13 |
| **Parts** | Plug in the orchestrator and the dashboards a team already has, and later a part of its own | E17, E23, E24, E25, E32 | OKR-2, OKR-11, OKR-12, OKR-13, OKR-14 |
| **Exports** | Take a run, a comparison or a dataset away in the reader's own format | E27 | OKR-14 |
| **Meaning** | Read what a project does, where a figure came from and what a column means | E28, E29, E30 | OKR-6, OKR-7, OKR-9, OKR-14 |
| **Agent door** | Let an agent do what its person may do, and wait for approval | E10, E26 | OKR-9 |
| **Factory** | Start a project from a template and keep it current | E12, E14 | OKR-2 |
| **Install** | Bring the service up on one machine or a cluster, offline too, and keep it up, with public pages that say how | E06, E11, E21, E22, E33 | OKR-1, OKR-2, OKR-12 |
| **Access** | Decide who may see, run, approve and administer | E05, E09, E22 | OKR-1, OKR-2, OKR-6 |

## Epic map

**Take up `E22` first, then `E01`.** `E22` is small and gives every later epic a place to stand. `E01` answers the
riskiest question of the product: what isolating a run costs. `E16` can be built beside `E01`, because the record does
not know the run engine (django-kedro:AD-3).

**Least certain:** `E15`. Ruling 20 chose DuckLake, no Kedro integration for it was found, and nobody has tried it
here. In the first release, `E04` is least certain: rows as JSONB may cost disk space and exact column types, and the
store trial measures both before the epic promises a size.

**What was split.** An old id keeps the part that is still its own.

| Old epic | What left it, and where it went |
|---|---|
| E01 | Accounts, registration and the first administrator to `E22`; secrets and private repositories to `E20` |
| E04 | Files, the first ledger rows and the dataset pages to `E19`. `E04` keeps the rows |
| E05 | Local accounts and invitations to `E22` |
| E06 | The first install to `E22`; upgrade, backup, restore and the administrator page to `E21`. `E06` keeps the signed, packed, offline release |

A numbered line belongs to its epic's own document. Values marked *proposed* are starting points, not agreements.
"Storage requirement" means a requirement of the operator's storage specification. A line that moved keeps its number,
so that older references still land. `E22` comes first below, because the order is the build order.

```mermaid
flowchart LR
    subgraph Run
      E22 --> E01
      E22 --> E16
      E01 --> E19
    end
    subgraph Watch
      E02
      E03 --> E18
      E20
      E21
    end
    subgraph Repeat
      E04 --> E05
      E04 --> E07
      E04 --> E17
    end
    subgraph Prove
      E08 --> E06
    end
    E01 --> E02
    E01 --> E03
    E01 --> E20
    E22 --> E21
    E19 --> E04
    E18 --> E17
    E05 --> E08
    E07 --> E08
    E21 --> E06
```

### E22: Bring the service up and sign in

*Release Run. New: split from `E01`, `E05` and `E06`.*

- **Capabilities:** Install, Access. **Moves:** OKR-1. **Needs:** nothing.
- **Delivers:** an engineer runs one command on one Linux machine and signs in as the first administrator, who invites
  people to local accounts and registers a project by its repository address and directory.
- **Done when:** a machine that holds only the prerequisites reaches a signed-in, empty list of projects, and shows
  the same page after a restart.

Saved for this epic:

1. The installer shall use root access once, to make a separate account for runs (ruling 22, django-kedro:AD-54). *Check: after the
   install, no process of the product runs as root, and every container belongs to the account for runs.*
2. WHERE an engineer installs without root, the service shall label itself a trial with weaker isolation, on every
   page and in every run record (ruling 22). *Check: install without root; look for the label on each page.*
3. IF a prerequisite is missing, THEN the installer shall name it before it changes the machine. *Check: remove each
   prerequisite in turn; the machine is the same before and after.*
4. The installer shall create every secret on the machine itself. *Check: two installs share no secret value.*
5. WHERE no identity provider is configured, the service shall offer local accounts with a second factor. *Check: a
   sign-in with a password alone is refused.*
6. The service shall create no account without an administrator's invitation or, from `E05`, a sign-in through the
   provider. *Check: a sign-up without either is refused through every way in.*
7. The service shall give an administrator no grant on a project that somebody else registered. *Check: an
   administrator opens one and is refused; adding a grant leaves an audit event.*
8. IF no certificate and no trusted proxy is configured, THEN the service shall answer on the machine's own loopback
   address only. *Check: a request from another machine gets no answer.*
9. The service shall record each sign-in, refused sign-in, invitation and registration as an audit event. *Check: one
   event for each act, with who and when.*
10. The service shall limit failed sign-ins and failed tokens to 10 a minute from one address (*proposed*). *Check:
    the eleventh is refused.*
11. The service shall store each time in UTC and show it in the reader's own time zone, which the page names. *Check:
    two readers in two zones open one run.*
12. The service shall let nobody but an administrator register a project; `E05` widens this (ruling 23). *Check: any
    other account tries through every way in.*
13. WHERE an administrator has lost the second factor, the installer shall give a new set-up code on the machine
    itself. *Check: get back in with the code, and once only.*

### E01: Run a pipeline from a page

*Release Run. Narrower than before: see [What was split](#epic-map).*

- **Capabilities:** Console, Run engine. **Moves:** OKR-1, OKR-5, OKR-10. **Needs:** `E22`.
- **Delivers:** a person picks a pipeline and a commit of a registered project, and gets a run in a container of its
  own with a stored log, a run record and a true end state. The person can cancel it. The same acts work through the
  HTTP API. The runner ships in the **client package**, one versioned package that also holds the hook and the store's
  dataset class (django-kedro:AD-28). Until `E05`, only the administrator who registered a project holds a grant on it.
- **Done when:** on a clean machine a sample project succeeds from the page and from the API, and a hostile sample
  project is contained while the service keeps answering.

Saved for this epic:

1. WHEN a person registers a project, the service shall fetch it once before it accepts the registration. *Check: an
   address that nobody can read is refused. `E20` adds private repositories.*
2. WHEN a person names a branch or a tag, the service shall resolve it to a full commit id before the run waits or
   queues (django-kedro:AD-15). *Check: move the branch after the request; the run uses the old commit.*
3. The run engine shall read a project's pipelines and parameters in a container, in the project's own environment.
   *Check: a sample project whose import writes a marker leaves it in the container only.*
4. IF the project directory resolves to a place outside the checkout, THEN the service shall refuse the project.
   *Check: a repository with a link that points outside.*
5. IF the commit holds no supported package lock, THEN the service shall refuse the run and show the command that
   makes one. *Check: a commit without a lock; the shown command makes one that is accepted.*
6. The run engine shall apply these default limits, *proposed*, which an administrator can change for each project: 1
   hour, 2 processors, 4 GB of memory, 10 GB of disk, 256 processes. *Check: lower each for one project and see its
   run stop.*
7. WHEN a person cancels a run, the run engine shall stop every process of the run within 30 seconds (*proposed*).
   *Check: a run that ignores the stop signal.*
8. Moved to `E20`, line 2.
9. The run engine shall block every host that an administrator has not listed for the project, and name on the run
   page each host that the run could not reach (django-kedro:AD-10). *Check: a sample that calls one listed and one unlisted host.*
10. The run engine shall turn off Kedro's own usage reporting, which is
    [on by default](https://docs.kedro.org/en/stable/about/telemetry/), unless an administrator allows it. *Check: a
    run on a network that logs every call.*
11. WHILE a run record is kept, the run engine shall keep the code and the environment that the run used, until an
    administrator removes an environment (django-kedro:AD-13). *Check: remove one; the record says so and still opens.*
12. The run engine shall record for each run the time from its claim to its first node (the reference run sets the
    bar). *Check: the figure stands on the administrator page.*
13. WHILE the memory limits of the live runs fill the machine's budget, the run engine shall hold further runs in the
    queue and show why they wait (django-kedro:AD-22). *Check: on the reference machine a fourth default run waits and says so.*
14. WHERE an administrator attaches a folder of the host to a project, the run engine shall give it to runs as
    read-only (django-kedro:AD-21). *Check: a sample that tries to write there.*
15. IF free disk cannot hold the disk limits of all live runs, THEN the run engine shall start no further run (django-kedro:AD-9).
    *Check: fill the disk; the queued run waits and says why.*
16. The service shall fetch code only over HTTPS or SSH, from hosts that an administrator listed (django-kedro:AD-46). *Check: a
    file address, a private network address and an unlisted host are each refused.*
17. WHILE version 1 of the API is supported, no release shall change or remove one of its fields (django-kedro:AD-47). *Check: the
    build compares the API's description with that of the last release.*
18. IF a run sends the service more log, rows, files or events than its limits allow, THEN the service shall stop the
    run and name the limit. *Check: one sample that floods each; the service and the other runs go on.*
19. WHERE the project's catalog names a credential that nobody has set, the run engine shall start the run with an
    empty entry for it (django-kedro:AD-12). *Check: `seed_gaps`, whose catalog names eight.*
20. The run engine shall name in the run record the version and digest of the client package that it added to the run,
    beside the package lock (django-kedro:AD-28). *Check: read both for one run.*

### E16: Record a run started elsewhere

*Release Run. New: ruling 11's reporting hook.*

- **Capability:** Evidence. **Moves:** OKR-11, OKR-13. **Needs:** `E22`.
- **Delivers:** a run started from a terminal, an agent's tool, a scheduled job or an orchestrator reports itself:
  commit, package lock, parameters, node states, datasets and end. It stands in the same list as the others, marked as
  reported.
- **Done when:** the reference project's runs from a terminal, an agent's tool and its weekly job all stand in one
  list, and a service that is switched off has not stopped or failed any of them.

Saved for this epic:

1. The hook shall send nothing until the project has set an address and a token. *Check: a run without them on a
   network that logs every call.*
2. The service shall limit a project's reporting token to reports on that one project. *Check: the token fails to
   read, to start a run and to report on another project.*
3. IF the service does not answer, THEN the hook shall let the pipeline go on, and hold up its end by 5 seconds at
   most (*proposed*). *Check: stop the service in the middle of a run; compare the exit code and the time.*
4. The hook shall send no log text and no error message, because the service cannot know which secrets to mask
   (django-kedro:AD-27). *Check: a sample that prints its own secret; search the database for it.*
5. IF a reported run is silent for 3 minutes (*proposed*), THEN the service shall move it to `lost` and show when it
   was last heard. *Check: kill the process on the laptop.*
6. WHERE several processes report under one run key, the service shall show one run (django-kedro:AD-27). *Check: a pipeline that
   runs as several processes with a key; without one, each part says that it is a part.*
7. The console shall name what it cannot offer for a reported run: no cancel, no log, no isolation. *Check: read the
   page of one reported run.*
8. WHEN a reported commit is in the registered repository, the service shall mark that commit as observed (from `E01`
   on). *Check: report one commit that exists and one that does not.*
9. The service shall accept reports from the client package of its own version and of the version before. *Check: both
   versions report in the release's tests.*

### E19: Keep the files a run reads and writes

*Release Run. New: split from `E04`, by ruling 19.*

- **Capability:** Store. **Moves:** OKR-10, OKR-13, OKR-14. **Needs:** `E01`.
- **Delivers:** the ledger opens with files. A dataset that the project's catalog keeps as a file inside the checkout
  becomes a **kept file**: a run finds the right version at its usual path, and what it writes becomes a new version.
  A dataset page lists the versions and the run that wrote each. The project's catalog stays as it is.
- **Done when:** `seed_gaps` reads four uploaded files and leaves four new versions, and a person who has a dataset's
  name and a date reaches the run that wrote it.

Saved for this epic:

1. WHEN a project owner uploads a file for a dataset in the console, the store shall record it as a version made by
   that person. *Check: a first run reads the upload, and its record names the person; the same upload with a token is
   refused (ruling 12).*
2. WHEN a run starts, the run engine shall place the fixed version of each kept file at its path in the catalog.
   *Check: the digest inside the container equals the ledger's.*
3. WHERE an owner marks a dataset as one that adds to its own past, the run engine shall also give a run that
   dataset's previous version. *Check: request two runs before the first ends; the dataset then holds what both
   added.*
4. IF a run ends before a node has finished, THEN the store shall keep no version from that node. *Check: kill a run
   while it writes a file.*
5. WHEN a run writes a dataset outside the store, the store shall record its location without any user name or
   password, and mark it as unpinned. *Check: a location that holds both.*
6. WHEN a person asks which version of a dataset was the latest on a day, the console shall name it and the run or
   upload that made it. *Check: three versions over two days.*
7. WHERE a kept file is a PNG picture, the console shall show it on its version's page. *Check: a node that saves a
   chart; the chart needs no dashboard.*
8. IF a waiting or live run has fixed a version, THEN the store shall not prune that version. *Check: order a prune
   while such a run waits.*
9. WHERE the commit itself holds an input file, the run engine shall give the run that file and record it under the
   commit. *Check: `seed_gaps`, whose three seed files are in the repository.*
10. WHERE an owner marks a file as a cache that the pipeline fills itself, the run engine shall start a run without it
    when no version exists. *Check: a first run of such a pipeline; its record names the file as absent.*
11. WHEN a run succeeds, the store shall hold a version of every dataset that its nodes saved. *Check: a project that
    turns Kedro's own log messages off.*

### E02: Watch a run as it happens

*Release Watch.*

- **Capability:** Console. **Moves:** OKR-3, OKR-7, OKR-8, OKR-13. **Needs:** runs from `E01`.
- **Delivers:** everyone allowed to see a run watches its nodes change state on the pipeline graph beside its log,
  during the run and after it.
- **Done when:** at the reference load, a person who loses the connection and returns has missed no line.

Saved for this epic:

1. WHEN a node starts, saves, succeeds or fails, the console shall show the new state on the graph. *Check: a node
   whose save fails is never shown as done (django-kedro:AD-20).*
2. WHEN a browser reconnects, the console shall continue the log after the last line that browser received. *Check:
   cut the connection for a minute; compare the lines with the stored log.*
3. The console shall display a project's own text as text and never as page markup. *Check: a node and a log line that
   hold a script tag.*
4. IF a log passes 100 MB (*proposed*), THEN the run engine shall keep its beginning and its end and mark the cut.
   *Check: a sample that prints more.*
5. The console shall show node states for a run on Kedro's sequential, thread and parallel runners. *Check: one sample
   under all three. Kedro's documentation and source disagree on the parallel runner, so test that first.*
6. WHEN a person opens Kedro-Viz for a project, the run engine shall build it in a container, as it does a run.
   *Check: a hostile sample fails there as in `E01`.*
7. WHILE the connection is lost, the console shall show each state with the time at which it was last known. *Check:
   cut the connection; the page no longer says "running" alone.*
8. The console shall offer a list that holds every fact the graph shows. *Check: compare the two for one run, then
   follow the run with a screen reader and the list only.*
9. The console shall announce a change of state to a screen reader, at most once in 5 seconds (*proposed*). *Check: a
   listener names the node that failed.*
10. The service shall give Kedro-Viz a browser address that shares neither origin nor cookies with the console, under
    a policy that blocks every outside host (django-kedro:AD-52). *Check: its page fails to read the console's cookie and to load
    the fonts that it asks an outside host for.*
11. The console shall send at most 40 KB of compressed script with a page (*proposed*). *Check: the build measures
    each page.*

### E03: Start a run from a typed form

*Release Watch.*

- **Capability:** Console. **Moves:** OKR-3, OKR-7, OKR-12, OKR-13. **Needs:** runs from `E01`.
- **Delivers:** one page lists every project a person may see. A person who does not write YAML starts a run with
  changed parameters, and finds past runs by project, pipeline, person and state.
- **Done when:** a pipeline that gains a typed parameter shows a new field with no change to the product.

Saved for this epic:

1. The console shall build the form from the parameter types that the pipeline declares. Kedro's
   [inspection API](https://github.com/kedro-org/kedro/blob/main/docs/inspect/inspect-project.md) returns parameter
   names only, so the types need a second source (django-kedro:AD-14). *Check: a sample with one parameter of each type.*
2. WHERE a parameter declares no type, the console shall infer one from its default value and label it as inferred.
   *Check: the label stands on such a field and on no other.*
3. IF a value breaks the pipeline's own rule, THEN the console shall name the parameter and the rule before the run is
   queued. *Check: one value out of range; no run is made.*
4. WHEN a person starts from a past run, the console shall fill the form with that run's parameters. *Check: compare
   the form with the past run's record.*
5. WHERE a project has several Kedro configurations, the console shall ask which one to use. *Check: a sample with
   two.*
6. IF a value would change a dataset's class or its credentials, or lead to a path outside the run's workspace, THEN
   the service shall refuse the request (django-kedro:AD-16). *Check: one value for each of the three.*
7. WHEN a person adds tags to a request, the store shall put them on every version that the run writes. *Check: load a
   version by its tag.*
8. The console shall open the form at the newest commit that the service has already read, and make reading a newer
   one an act of the person. *Check: the form meets Page time (OKR-7) while a newer commit waits.*
9. The console shall give each run, list and log line an address that opens the same view for anyone who may see it.
   *Check: send three addresses to a second person.*

### E20: Use a project's secrets

*Release Watch. New: split from `E01`.*

- **Capability:** Run engine. **Moves:** OKR-10, OKR-12. **Needs:** `E01`.
- **Delivers:** a project owner saves the credential that fetches a private repository, and those that its pipelines
  need. A run gets them as Kedro credentials, with no file in the checkout. Nobody can read one back.
- **Done when:** a private repository registers with a key made for it alone, and a pipeline that needs a token runs
  while the token stands in no image, log or page.

Saved for this epic:

1. The service shall fetch each private repository with that project's own credential (django-kedro:AD-46). *Check: remove one
   credential; its project fails to fetch and the others do not.*
2. WHEN a project owner saves a secret, the service shall give it only to that project's runs. *Check: a run of
   another project that asks for it by name.*
3. The run engine shall give each secret to Kedro under the name that the project's catalog uses (django-kedro:AD-12). *Check: a
   catalog entry that needs one loads with no change.*
4. WHEN the catalog names a credential that nobody has set, the run engine shall name it in the run record. *Check: a
   sample with one unset credential.*
5. The service shall encrypt every stored secret with a key that the web process does not hold (django-kedro:AD-12). *Check: read
   the secret with the web process's own access; it stays closed.*
6. IF a secret is shorter than 8 characters, THEN the service shall refuse it, because masking goes by value. *Check:
   a secret of 7.*
7. The service shall give no secret to a container that only reads, builds or draws a project. *Check: a sample that
   puts its secrets into its own pipeline description.*

### E18: Start a pipeline on a timer

*Release Watch. New: ruling 18.*

- **Capability:** Run engine. **Moves:** OKR-12. **Needs:** `E03`.
- **Delivers:** a project owner gives a pipeline one schedule in words, such as every weekday at 07:00 in a named time
  zone. It asks for the same run each time, with fixed values, and its runs stand in the same list. It knows no other
  pipeline, fills in no past dates and retries nothing. From `E23` it hands over to an orchestrator.
- **Done when:** one pipeline of the reference project has started from a timer for four weeks, and the page names
  every time that did not start with its reason.

Saved for this epic:

1. The service shall allow one timer at most on a pipeline. *Check: a second is refused.*
2. WHEN a timer fires, the service shall request the run with the rights that the person who set it holds at that
   moment (django-kedro:AD-25). *Check: take the grant away; the next start is refused and listed.*
3. IF three starts in a row are refused, THEN the service shall pause the timer and name the reason. *Check: three
   refused starts, then none.*
4. IF the timer's last run is still going, THEN the service shall skip the start and list it. *Check: a run that is
   longer than its interval.*
5. WHEN the service returns after downtime, it shall start a timer once at most, and only for a time missed less than
   1 hour ago (*proposed*). *Check: stop it for 10 minutes, then for 3 hours; every other missed time is listed.*
6. IF an interval is shorter than 5 minutes (*proposed*), THEN the service shall refuse the timer. *Check: 4 minutes.*
7. WHEN the clocks change in the timer's time zone, the service shall keep the timer's time of day. *Check: a
   simulated change in both directions.*

### E21: Upgrade, back up and restore

*Release Watch. New: split from `E06`.*

- **Capability:** Install. **Moves:** OKR-12. **Needs:** `E22`.
- **Delivers:** an administrator upgrades the service, backs it up and restores it, and sees its health, its disk and
  its own figures on one page.
- **Done when:** an upgrade that fails leaves the old version running with its data, and a restore on a clean machine
  opens an old run.

Saved for this epic:

1. WHEN an administrator upgrades, the installer shall first back up the database, the kept files and the keys.
   *Check: break the upgrade; restore from that backup.*
2. The installer shall leave live runs going during an upgrade (django-kedro:AD-55). *Check: upgrade during a 30-minute run; it
   ends with a complete log.*
3. WHEN an administrator restores a backup, the service shall move each run that was live in it to `lost`. *Check:
   back up during a run, then restore.*
4. IF the database, a git host or the identity provider does not answer, THEN the console shall name the part that is
   down and what still works. *Check: stop each in turn.*
5. The console shall show an administrator the disk that environments, kept files, rows and logs use. *Check: compare
   it with the machine's own figures.*
6. The console shall show an administrator this install's own figures for the OKRs whose epics have shipped, with a
   button that saves them as a file. *Check: compare one release's page with the OKR table.*
7. The console shall show an administrator the time of the last backup and of the last tested restore. *Check: both
   change after each act.*

### E04: Keep every dataset version

*Release Repeat. Narrower than before: it keeps the rows, under the ledger that `E19` opened.*

- **Capability:** Store. **Moves:** OKR-4. **Needs:** the ledger from `E19`.
- **Delivers:** a dataset that a project sends to the store gets its rows kept in PostgreSQL as JSONB, one version for
  each run. The project adds one entry to its own Kedro catalog for it. A project loads any past version it kept. A
  run outside the product may load with a token, and may not save (ruling 12).
- **Done when:** a mixed-type table of 100,000 rows comes back with the same values, row order, column names and
  types; an empty table is a version with zero rows; and a laptop run that would save stops before its first node.

The storage specification has eight requirements. The spine says
[what becomes of each](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md#what-the-storage-specification-becomes);
the lines below carry seven and `E13` the sixth.

Saved for this epic:

1. The store shall accept a dataset whose columns changed since its last version, with no change to the database
   schema (storage requirement 1). *Check: two versions with different columns.*
2. WHEN a run saves a dataset, the store shall write the rows of each save in one transaction, in chunks of 50,000
   rows by default (storage requirement 2). *Check: break a save halfway; no row of it is left.*
3. IF a node fails after some of its saves, THEN the store shall keep no version from that node (storage requirement
   2). *Check: a generator node that fails at its third part.*
4. The store shall write into the ledger row the run or upload, the project, the dataset, the row count, the columns
   and types, the digest, the commit and the tags (storage requirement 3). *Check: read each for one version.*
5. WHEN a run saves an empty dataset, the store shall record a version with zero rows and its columns. *Check: save
   one and load it.*
6. Moved to `E19`, line 5.
7. WHEN a project loads a version, the store shall return the values, row order, column names, column order, types and
   missing values that were saved. *Check: a generated test over every type on the store's list, with "not a number"
   and "missing" kept apart.*
8. IF the store cannot return a column unchanged, THEN the store shall refuse the save and name the column. *Check: a
   column of a type that is not on the list.*
9. The store shall load the latest version, all versions, the versions that carry given tags, or one named version
   (storage requirement 4). *Check: one load of each kind.*
10. IF a run saves to a dataset that its request pins as an input, THEN the store shall refuse the save (storage
    requirement 4). *Check: a pipeline that does so.*
11. WHERE a project keeps the last N versions, the store shall count only versions with the same tags and leave
    replays out (storage requirement 5, django-kedro:AD-32). *Check: ten test runs and a replay remove no production version.*
12. The store shall serve every process of a run under Kedro's sequential, thread and parallel runners, with no
    database login in the run (storage requirement 7, django-kedro:AD-30). *Check: one sample under all three gives one digest.*
13. The store's command line shall list versions, and prune them by count or by age after a preview (storage
    requirement 8). *Check: the preview names what the prune then removes, and nothing else goes.*
14. WHEN a node saves one dataset in several parts, as a Kedro generator node does, the store shall record one version
    for the run. *Check: ten parts, one ledger row.*
15. The store shall warn above one dataset size and refuse above another; the store trial sets both, from 10,000,
    100,000 and 1,000,000 rows. *Check: one save on each side of each size.*
16. The store shall compute a version's digest from its columns, its values and their order, in the same way for every
    backend (django-kedro:AD-33). *Check: one table through two backends has one digest.*
17. IF a run outside the product has a store dataset among its outputs, THEN the client package shall stop the run
    before its first node (django-kedro:AD-29). *Check: a laptop run; the message names the dataset.*
18. WHEN a node loads a dataset that the same run wrote, the store shall return that run's own version. *Check: a
    first run with no older version, and a run with an older one present.*
19. The store shall take as latest the newest held version from a run here that succeeded and is not a replay, or from
    an upload (django-kedro:AD-32). *Check: a failed run, a replay and an upload in turn.*

### E05: Give each person the access they need

*Release Repeat. Local accounts moved to `E22`.*

- **Capability:** Access. **Moves:** OKR-2. **Needs:** projects from `E22`, datasets from `E04`.
- **Delivers:** an administrator connects the team's identity provider, and grants the right to register projects to
  named people or groups. A project owner decides who may see a project, run it, or manage it, and which other
  projects may read its datasets. Scripts and orchestrators use the API with a token.
- **Done when:** a person moved out of a group at the provider loses the matching access within the time in line 5,
  with no act in the product.

Saved for this epic:

1. WHERE an identity provider is configured, the service shall accept sign-in only through it, except for one recovery
   administrator. *Check: a local account is refused; the recovery account is not.*
2. Moved to `E22`, line 5.
3. Moved to `E22`, line 6.
4. The service shall offer three project roles, *proposed*. A viewer sees; a runner also starts runs and cancels their
   own; an owner also cancels any run, sets timers, saves secrets and gives grants. Whoever may see a dataset may
   export it. `E09` adds approver. *Check: each act is tried in each role.*
5. The service shall read a person's groups from the provider again on the first request after 5 minutes (*proposed*,
   django-kedro:AD-43). *Check: move a person out of a group and wait.*
6. The service shall limit an API token, held by a person or by a project, to its holder's grants and to an expiry
   date of one year at most. *Check: a token that asks for more, and one that has expired.*
7. IF the provider does not confirm a person, THEN the service shall refuse that person until it does. *Check: switch
   the provider off; runs go on and people are refused.*
8. WHEN a person loses a grant, the service shall close that person's open live pages within 60 seconds (*proposed*).
   *Check: take a grant away while its holder watches a run.*
9. The service shall give one and the same answer for a thing that does not exist and a thing that a person may not
   see. *Check: compare the two answers.*
10. The service shall let a person register a project only while an administrator grants that right to the person or
    to one of their groups (ruling 23). *Check: a new account has no such right; take it from a group and try again.*
11. IF a runner asks for a commit that is on none of the branches the project lists, THEN the service shall refuse the
    run (ruling 23). *Check: a commit on a branch of the runner's own, from the page, the API and a timer.*
12. The service shall limit each person and each token to 60 run requests an hour (*proposed*). *Check: the 61st is
    refused, and the answer says when to try again.*

### E07: Replay a run and see what changed

*Release Repeat.*

- **Capability:** Run engine. **Moves:** OKR-4, OKR-13. **Needs:** the ledger from `E19` and `E04`.
- **Delivers:** a person starts any finished run again with the same ingredients and sees whether the result matches.
  The same comparison works for any two runs. It is how a replay is judged, so the two are one epic.
- **Done when:** a replay of a deterministic pipeline reports every output as equal, although newer versions of its
  inputs exist, and a second run with one changed parameter names that parameter and the outputs that differ.

Saved for this epic:

1. WHEN a person replays a run, the run engine shall start a new run with the same commit, package lock, parameters
   and ledger versions as inputs. *Check: write a newer version of each input first (django-kedro:AD-19).*
2. IF a stored input has been pruned, THEN the service shall refuse the replay and name that input. *Check: prune
   one.*
3. IF an input was unpinned, THEN the service shall name that input before the replay starts. *Check: a run with one.*
4. The service shall report each output in the comparison as equal, as different with the changes in rows and columns,
   or as not comparable with the reason. *Check: one output of each kind.*
5. The store shall leave the versions of a replay out of "latest", out of the last N and out of published views
   (django-kedro:AD-32). *Check: replay an old run; the next ordinary run still reads the newest version.*
6. WHERE a pipeline writes outside the store, the console shall name each target and ask before the replay starts.
   *Check: a sample that writes to an outside address.*
7. WHERE an input was unpinned, the service shall say in the comparison whether its fingerprint differs from the
   original's. *Check: change an outside file between the two runs.*
8. IF the environment of the original was removed and built again, THEN the service shall say so in the comparison
   (django-kedro:AD-13). *Check: delete the environment and the package cache, then replay.*
9. The console shall say beside every replay that it repeats the ingredients and not necessarily the result. *Check:
   read the page before a replay and the page after one.*

### E17: See and switch the parts

*Release Repeat. New: ruling 15, at the pace that ruling 24 sets: seams first.*

- **Capability:** Parts. **Moves:** OKR-13. **Needs:** `E04`, `E18`.
- **Delivers:** each of the six [extension points](#extension-points) is one clear seam in the code, and each part
  behind it has a flag. An administrator opens one page, reads which parts are on and what each changes, and turns one
  on or off; this is where every flag is switched. Until this epic, an administrator switches flags on the command
  line.
- **Done when:** with each flag off in turn, the acts of that part are refused, the rest of the product passes its
  tests, and the console shows no sign of the part.

Saved for this epic:

1. The service shall reach each part only through its extension point. *Check: a build rule refuses code that goes
   round one.*
2. WHEN an administrator turns a part off, the service shall first name the projects that depend on it. *Check: two
   projects that keep rows in PostgreSQL.*
3. WHILE a part is off, the console shall show no sign of it to anyone but an administrator. *Check: compare every
   page with every flag off.*
4. The build shall run the tests of an extension point against every part that a release ships for it. *Check: one
   suite passes for files and for JSONB rows.*
5. WHEN an administrator changes a flag, the service shall record an audit event. *Check: one event for each change.*

### E08: Export a run as evidence

*Release Prove.*

- **Capability:** Evidence. **Moves:** OKR-6. **Needs:** `E05`, `E07`.
- **Delivers:** a reviewer exports one signed file that says who asked, what ran, what it read and wrote, in which
  environment, and what changed since the run before, in formats other tools read. An administrator exports the audit
  events of a period.
- **Done when:** a check on another machine passes for an untouched bundle, and fails for one that somebody edited and
  gave fresh digests.

Saved for this epic:

1. The service shall put into the bundle the run record, the comparison with its original or with the run before,
   OpenLineage events, a CycloneDX list of the environment's packages, and a manifest of SHA-256 digests. *Check: a
   list of the bundle's parts.*
2. The service shall put no dataset rows, files or log into the bundle unless the exporter may read them and asks for
   them. *Check: export as a person who may not.*
3. The service shall keep run records and audit events until an administrator sets a retention period. *Check: none
   has gone after a simulated year.*
4. WHEN an administrator shortens the period, the service shall apply the new period only to later events. *Check: an
   older event keeps its date.*
5. IF the period is under six months, THEN the service shall warn the administrator. Six months is the least that
   Articles 19 and 26 of the [EU AI Act](https://publications.europa.eu/resource/celex/32024R1689) ask for the logs of
   high-risk systems. *Check: set five months.*
6. WHERE a project uses MLflow, the run engine shall add the MLflow run id to the run record. *Check: a sample that
   logs to MLflow.*
7. The service shall name the approver in the bundle, or say there that the project asked for none. *Check: one bundle
   of each kind.*
8. The service shall sign each bundle with a key that the install made (django-kedro:AD-50). *Check: the check in "Done when".*
9. The service shall say on the bundle's first page what was only reported, what was unpinned, and what the bundle
   does not prove. *Check: a run with one of each.*
10. WHEN a run reads a file outside the store, the run engine shall add the file's fingerprint to the run record.
    *Check: change the file; the next record holds another fingerprint.*

### E06: Install on one machine, with or without the internet

*Release Prove. Narrower than before: `E22` brings the service up and `E21` keeps it up.*

- **Capability:** Install. **Moves:** OKR-1, OKR-2. **Needs:** `E08`, `E21`.
- **Delivers:** a release is one signed archive that a stranger can check, install and run, with the documentation
  that goes with it.
- **Done when:** a clean machine with its network blocked reaches a finished sample run from one archive, in the
  Passable band of Time to first run (OKR-1).

Saved for this epic:

1. Moved to `E22`, line 3.
2. Moved to `E22`, line 4.
3. WHEN an administrator loads a packed environment, the run engine shall use it for each run whose package lock it
   matches. *Check: a project's run on a machine without internet.*
4. Moved to `E21`, line 1.
5. Moved to `E21`, line 6.
6. IF a release's signature does not match its files, THEN the installer shall stop. *Check: change one byte.*
7. Each release shall carry a software bill of materials. *Check: compare it with the images.*
8. Each release shall publish a guide to install it, one to run it and one to use it, with a list of what isolation
   does not protect against. *Check: a person who did not build it installs it from the guide alone.*
9. Each release shall pass its tests with the oldest Kedro release it supports and with the newest 1.x (django-kedro:AD-57).
   *Check: the published table of tested versions.*
10. Each release shall carry in its archive everything that the service needs at run time, extensions of its database
    engines included. *Check: the full test suite with the network blocked.*

**After the first release.** The eighteen epics below are kept thin until someone takes one up. Each says what brings
it in.

### E09: Approve a run before it starts

*Release Ask. Brought in by: the first release in use, with agents that start runs.*

- **Capabilities:** Access, Evidence. **Moves:** OKR-6. **Needs:** `E05`, `E08`.
- **Delivers:** a project owner decides which runs wait for approval, and an approver sees what will run, and what
  differs from the last run, before saying yes.
- **Done when:** a run in such a project cannot start without an approval, and its bundle names the approver.

Saved for this epic:

1. IF anything in a request changes after an approval, THEN the service shall treat it as a new request with no
   approval (django-kedro:AD-15). *Check: change the commit, lock, parameters and an input version in turn.*
2. IF the requester is the approver, THEN the service shall refuse the approval, unless the project owner has allowed
   it. The requester includes the person that an agent or a timer acts for. *Check: a person approves a request of
   their own agent.*
3. WHERE a project asks for approval, the service shall hold each run that a timer starts for one too. *Check: a timer
   in such a project.*

### E10: Let an agent work through the same door

*Release Ask. Brought in by: `E09` done.*

- **Capability:** Agent door. **Moves:** OKR-9. **Needs:** `E07`, `E09`.
- **Delivers:** an agent that acts for a named person lists pipelines, reads what a parameter means, requests a run,
  comes back to it later and compares results. No agent tool of Kedro or Vizro does any of these today.
- **Done when:** two different agent clients finish the agent's journey in this document, and the record names both
  the agent and its person.

The ten tasks of OKR-9: list projects; list a project's pipelines; say what a parameter means; request a run with one
changed value; wait for an approval; come back to a finished run; say why a run failed; compare a run with the one
before; find the run behind a dataset version; cancel its own run.

Saved for this epic:

1. The agent door shall follow the Model Context Protocol revision
   [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog) and present each run as a task of
   its [tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview). *Check: the protocol's own test
   client.*
2. WHEN an agent requests a run, the service shall hold the run for approval, unless the project owner has turned that
   off for the pipeline. *Check: one pipeline of each kind.*
3. The agent door shall return project text, log text and dataset values as data, never inside a tool's description.
   *Check: a pipeline whose description holds an instruction.*
4. The agent door shall limit each person's agents to 60 requests a minute (*proposed*). *Check: the 61st.*
5. The service shall record each agent under a name of its own beside its person's. *Check: two agents of one person.*
6. The agent door shall answer nothing about a project until its owner has opened the project to agents. *Check: a
   project that is not opened.*
7. WHEN a person ends an agent's access, the service shall refuse that agent's next call. *Check: end it during a
   run.*
8. The agent door shall give the run's own state beside the task's state, because a run has more states than a task.
   *Check: one run in each end state.*

### E27: Take a run away as a workbook or a deck

*Release Show. New: ruling 16. Brought in by: someone who was not at the run needs its figures. The workbook comes
first.*

- **Capability:** Exports. **Moves:** OKR-14. **Needs:** `E08`, `E17`.
- **Delivers:** a person takes a run, a comparison or a dataset version away as a workbook, a slide deck or a Markdown
  deck. Each format is a plug-in and can ship by itself.
- **Done when:** each format opens in its usual program without a warning, and a person who holds only the file
  reaches the run that made a figure in it.

Saved for this epic:

1. The exporter shall write project text as text and never as a formula. *Check: a value that starts with an equals
   sign.*
2. The service shall put into an export only what the person who asked may read. *Check: the same export by two
   people.*
3. IF a dataset holds more rows than a format can, THEN the exporter shall say in the file how many it left out.
   *Check: a table longer than a worksheet.*
4. The run engine shall make each export in a container with no network and no project code (django-kedro:AD-49). *Check: an
   exporter that calls out.*
5. The exporter shall give each slide a title of its own and each picture a text alternative. *Check: the office
   program's own accessibility checker. The estate's slide library documents no property for the text alternative, so
   test that first.*

### E28: Read a project page that nobody wrote

*Release Show. New: ruling 16. Brought in by: the first release in use. Its facts are already in the record.*

- **Capability:** Meaning. **Moves:** OKR-7, OKR-9. **Needs:** `E03`, `E04`.
- **Delivers:** every project has a page with its pipelines, its parameters and what they mean, its datasets and their
  columns, and how each has changed. It is read from stored facts when someone opens it (django-kedro:AD-53).
- **Done when:** after a run that adds a column, the page shows the column and the run that added it, with no act by a
  person.

Saved for this epic:

1. The console shall name the origin of each text on the page: the commit, the run or the person. *Check: one text of
   each kind.*
2. The console shall take columns from the ledger, because Kedro's own description of a project holds none. *Check: a
   dataset that a run wrote and the code does not describe.*
3. WHEN the page is rebuilt from new facts, the service shall keep what a person wrote beside it. *Check: a person's
   text survives the next run.*

### E29: Walk from a figure back to its sources

*Release Show. New: ruling 16. Brought in by: a figure that crossed two projects, or a catalogue that a team already
has.*

- **Capability:** Meaning. **Moves:** OKR-6, OKR-14. **Needs:** `E04`, `E16`.
- **Delivers:** from a dataset version a person walks back to the first inputs and forward to what used it, across
  projects. The same path goes to a metadata catalogue as OpenLineage events.
- **Done when:** from one version of the reference project a person reaches its source; and in one named catalogue the
  same run stands with the same inputs and outputs under names that match, beside a published list of the fields that
  this catalogue dropped. Sending events is not enough: DataHub stores
  [26 of 38 standard fields](https://docs.datahub.com/docs/lineage/openlineage), and OpenMetadata reads only
  [`COMPLETE` events](https://docs.open-metadata.org/v2.1.x/api-reference/lineage/openlineage.md) by default.

Saved for this epic:

1. The service shall draw the path from the ledger alone (django-kedro:AD-37). *Check: a run that reports a false input; the step
   stands as reported.*
2. WHERE a step belongs to a project that the reader may not see, the console shall show that a step exists and not
   which. *Check: a path through such a project.*
3. The console shall end the path with a mark where the service cannot see further. *Check: a run with an unpinned
   input.*
4. The service shall name each dataset in its events by the [naming rules](https://openlineage.io/docs/spec/naming) of
   OpenLineage, and each run by the product's own id. *Check: two events for one dataset join in the catalogue.
   Kedro's run id has not the form that the standard asks for.*

### E25: Open a dashboard as a signed-in person

*Release Show. New: ruling 15. Brought in by: the reference project's own dashboard, which has 34 pages and no
sign-in.*

- **Capability:** Parts. **Moves:** OKR-14. **Needs:** `E05`, `E17`, `E19`.
- **Delivers:** a person opens a project's Vizro dashboard from a run or a version, already signed in, reads which
  versions it shows, and follows a link back. It runs in a container of its own. The core never depends on Vizro
  (django-kedro:AD-52).
- **Done when:** the reference project's dashboard opens for a person with a grant and for nobody else, and each page
  leads to the versions behind it.

Saved for this epic:

1. WHEN a person loses the grant on a project, the service shall close that person's dashboard within 60 seconds
   (*proposed*). *Check: take a grant away while the dashboard is open.*
2. The service shall give each dashboard a browser address that shares neither origin nor cookies with the console.
   *Check: a dashboard page that tries to read the console's cookie.*
3. The product shall pass its tests with Vizro absent. *Check: the build installs none.*
4. IF nobody has used a dashboard for 15 minutes (*proposed*), THEN the run engine shall end its container. *Check:
   leave one open.*

### E26: Let one agent write, run and show

*Release Show. New: ruling 15. Brought in by: `E10` in use, by agents that already write the estate's Kedro code.*

- **Capability:** Agent door. **Moves:** OKR-9. **Needs:** `E10`, `E25`.
- **Delivers:** a project carries the settings that put Kedro's and Vizro's own agent tools and skills beside the
  agent door. One agent then writes a pipeline as a pull request, asks for a run, waits for a person, and shows the
  result on a dashboard. Kedro's and Vizro's tools stay on the agent's side and hold no right in the product (django-kedro:AD-48).
- **Done when:** one agent completes that path on the reference project from a written request, and the only acts by a
  person are the merge and the approval. The research found no published path that joins the two halves.

Saved for this epic:

1. The product shall write no token and no person's own address into the settings. *Check: a scan of the project's
   files.*
2. Each release shall complete the path with the two agent clients of `E10`. *Check: the scripted trial.*

### E33: Learn the product from a public site

*Release Show. New: on 2026-12-24 the operator asked that documentation be part of the plan. Brought in by: the first
public code.*

- **Capability:** Install. **Moves:** OKR-2. **Needs:** `E06`, and two
  [decisions](#deferred-decisions-and-risks): the name, and the road to the public.
- **Delivers:** a person or an agent who has never seen the product reads, at one public address, what it does and does
  not do, how to install it and make a first run, what its main words mean, how to operate it, what isolation does not
  protect against, and what each release changed. The site is static pages, built from the product's own repository and
  published on GitHub Pages (*proposed*) or any other static host.
- **Done when:** a person who did not build the product starts at the landing page and finishes a sample run with the
  site alone; and an agent that gets only the address of `llms.txt` says what isolation does not protect against, and
  names the page that says so.
- **Why Show:** its readers were not there when the work was done, like those of the rest of this release, and the
  epics that an outside team brings in, such as `E24` and `E11`, come later.
- **Beside other epics:** `E28` is a page that an install makes about one project, for people with a grant; this site
  is about the product, for anyone, and holds nothing of any project. `E06` ships the guides inside each release, and
  the site publishes the same text. The estate's own pages, deck and poster are planned elsewhere.

Saved for this epic:

1. The build shall make the whole site from files in the product's repository, as static pages that need no service
   behind them. *Check: serve the built pages from a plain file server; every page opens.*
2. The site shall have a page for each of these: installation; the first run; the concepts (run, receipt, replay, the
   store, roles); the operations reference (commands, settings, limits, backup, upgrade); and what isolation does not
   protect against. *Check: the build finds every command and setting of the release in the reference.*
3. The landing page shall say in plain words what the product does and what it does not do, and promise no more than
   [the three words](#problem-and-users) do. *Check: a reader who is new to the product names two things that it does
   not do; the check of INV-18 reads the site too.*
4. The site shall say on every page that Kedro is a mark of LF Projects, and that the product is not affiliated with or
   endorsed by LF Projects or the Kedro project, as the
   [stress test](../prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md) words it. INV-21 already keeps the mark out of
   the product's name and domain. *Check: the build finds the sentence on every page.*
5. Each release shall publish its notes on the site: what is new, what an administrator must do, and which faults are
   known. *Check: leave the notes out; the release stops.*
6. The build shall write an `llms.txt` index and one file with the full text from the same pages, because the
   product's users include agents. *Check: every page of the site stands in both.*
7. IF a link on the site leads nowhere, THEN continuous integration shall refuse the change. *Check: one broken link to
   a page, and one to a heading.*
8. The site shall load nothing from another host, set no cookie and run no tracking script. INV-17 binds the product
   alone, so this line binds the site. *Check: open every page on a network that blocks and logs every other host.*
9. The site shall meet the guideline and the level that INV-19 sets for the console. *Check: a scan of every page in
   each build; a keyboard walk and a screen-reader walk from the landing page to the end of the first run, each
   release.*

### E31: Run a pipeline that keeps no data

*Release Leave nothing. New: rulings 17 and 21. Brought in by: `E27` with one format, and `E25` for a live dashboard.*

- **Capability:** Run engine. **Moves:** OKR-12. **Needs:** `E18`, `E25`, `E27`.
- **Delivers:** an owner marks a pipeline as one that keeps no data. A person sets its conditions and runs it, now or
  on a timer. It reads its sources, works in a private lake that lives as long as the session (django-kedro:AD-67), and ends in a
  dashboard, a deck or a workbook. Then the working data is gone. The product holds the code, the settings and a
  receipt.
- **Done when:** after each way in which a session can end, the host can list no container, volume, table or file of
  it, and the receipt says that no rows were kept.

Saved for this epic:

1. The run engine shall end a session at the first of these: its person ends it, 15 minutes pass without use, or 2
   hours pass after the run (both *proposed*). *Check: end one in each way.*
2. WHERE a timer started the run, the service shall hold its output in a tray for 72 hours at most, and then delete it
   (ruling 21). *Check: leave one output unfetched; the receipt says when it went.*
3. The service shall put output files into the tray, and no working data. *Check: list the tray while a session is
   open.*
4. IF the pipeline writes to a place outside the session that its owner has not allowed, THEN the service shall refuse
   the run before it starts. *Check: a pipeline that writes to a store dataset.*
5. The service shall open the receipt with what it cannot do: it cannot repeat the run against sources that have since
   changed, or compare its rows. *Check: read one receipt.*
6. The service shall offer "run again" for such a run and no replay, and take no version of it as latest. *Check: the
   page of one such run.*
7. The service shall delete the log of such a run with its session (django-kedro:AD-41). *Check: search the database for a line of
   it.*
8. The console shall say, before the first run, that "removed" does not cover disk blocks, a host's own snapshots or a
   file that somebody took. *Check: read the page.*

### E23: Run a pipeline in Dagster

*Release Hand over. New: ruling 15. Brought in by: the estate starts its Dagster daemon.*

- **Capability:** Parts. **Moves:** OKR-11, OKR-12. **Needs:** `E16`, `E17`, `E18`.
- **Delivers:** a project owner picks Dagster as the place where the project's runs execute. The product checks the
  permission and fixes the request as always. Dagster then executes the whole run, and the hook reports it (django-kedro:AD-26).
- **Done when:** a run asked for on a page executes in Dagster, its record names each guarantee that Dagster does not
  give, and a timer that was handed over starts its pipeline once each time and never twice.

Saved for this epic:

1. WHEN an owner hands a timer over, the service shall keep firing it until the orchestrator confirms its own schedule
   (django-kedro:AD-25). *Check: a hand-over that fails; no start is lost and none is doubled.*
2. WHEN an administrator turns the orchestrator off, the service shall leave its timers paused. *Check: turn it off; a
   person turns each timer on.*
3. WHEN a person replays such a run, the run engine shall run the replay in its own container and say that the
   original did not run there. *Check: one replay.*
4. WHEN an administrator enters Dagster's address, the console shall say that Dagster's open-source web server has
   [no sign-in](https://github.com/dagster-io/dagster/issues/2219). *Check: read the page.*

### E24: Run a pipeline in Airflow

*Release Hand over. New: ruling 15. Brought in by: an outside team that runs Airflow. The estate has none.*

- **Capability:** Parts. **Moves:** OKR-2. **Needs:** `E23`.
- **Delivers:** the same as `E23`, for a team on Airflow 3.
- **Done when:** the checks of `E23` pass against Airflow, on that team's own install.

Saved for this epic:

1. WHEN a person cancels such a run, the service shall show it as cancelled and say that Airflow lists it as failed,
   because Airflow has no cancelled state. *Check: cancel one.*

### E15: Keep large datasets in DuckLake

*Release Grow. Was "Keep large datasets as Parquet"; ruling 20 names the way. Brought in by: a dataset that passes the
size the JSONB store accepts.*

- **Capability:** Store. **Moves:** OKR-2. **Needs:** `E04`, `E17`.
- **Delivers:** a project owner moves a dataset that is too large for JSONB to DuckLake: the data in Parquet files,
  the catalog in PostgreSQL, and DuckDB to read and write it. This one backend is both the "duck db" and the "parquet"
  that ruling 15 names. The ledger, the grants and the load options stay the same.
- **Done when:** the `E04` checks for loading, tags, latest, grants and digests pass on both backends, and a version
  moved from one to the other has the same digest.
- **Known before the start:** the research found no Kedro integration for DuckLake, and
  [Ibis 12.0.0 breaks on DuckDB 2.0](https://github.com/ibis-project/ibis/issues/12196) while the reference project
  uses Ibis. A spike comes first: write, read and prune one dataset of the reference project.

Saved for this epic:

1. The service shall take from the ledger alone which version a run wrote or read, whatever snapshots DuckLake keeps.
   *Check: a snapshot without a ledger row; no page and no load shows it.*
2. The store shall be the only writer of the DuckLake catalog, because DuckLake's own
   [access guide](https://ducklake.select/docs/stable/duckdb/guides/access_control) says that every writer must be
   trusted. *Check: a run holds no login for it.*
3. IF the data is written and its ledger row is not, THEN the store shall remove the data. *Check: stop the store
   between the two.*
4. WHEN retention prunes a version, the store shall remove its Parquet files from disk, which DuckLake keeps until its
   snapshots expire. *Check: list the files after a prune.*

### E13: Read the ledger from reporting tools

*Release Grow. Brought in by: a reporting tool that must read what runs wrote.*

- **Capability:** Store. **Moves:** OKR-2, OKR-14. **Needs:** `E04`, `E05`.
- **Delivers:** an analyst's reporting tool reads a dataset as an ordinary typed view, without knowing how the store
  keeps it (storage requirement 6).
- **Done when:** a dashboard keeps answering while its dataset is written again, and a view that cannot be built
  leaves the data and the old view in place.

Saved for this epic:

1. IF a view fails to build, THEN the store shall keep the dataset version and the previous view. *Check: a version
   whose columns break the view.*
2. IF a view fails to build, THEN the console shall show the failure and its cause on the run page. *Check: the same
   version.*
3. WHEN a view is refreshed, the store shall swap in the finished view with its indexes and read rights in one step.
   *Check: read it without a pause during the swap.*
4. The store shall take a view's columns from the version that the view shows. *Check: a version with a new column.*
5. The service shall give each reader a database role that sees published views and nothing else (django-kedro:AD-36). *Check: that
   role tries to read the store's own tables.*
6. WHEN a grant ends, the store shall refuse that reader's next query. *Check: end one while the tool is connected.*

### E30: Say what the data means

*Release Grow. New: ruling 16. Brought in by: a second person or an agent asks what a column means, and `E28` has no
answer.*

- **Capability:** Meaning. **Moves:** OKR-9. **Needs:** `E05`, `E28`.
- **Delivers:** an owner, a description and a classification for a dataset and its columns, and a glossary of the
  team's terms with how they relate. An agent may propose any of them; a person accepts, and the record names both
  (django-kedro:AD-38). The description of a dataset leaves as an Open Data Contract Standard file, which DataHub and OpenMetadata
  read.
- **Done when:** an agent has proposed a description for each column of one dataset of the reference project, a person
  has accepted, changed or refused each, and `datacontract-cli` reads the exported file without an error.

Saved for this epic:

1. WHEN a person replaces a description, the service shall keep the former one with its author and its dates. *Check:
   replace one twice.*
2. The service shall widen no grant because of a classification. *Check: change each class; no person sees more.*
3. WHERE a column is classed as personal, the exporter shall leave it out unless the person asks for it. *Check: one
   export of each kind.*
4. The service shall show for each proposal which agent made it, for whom, and from what it was made. *Check: read one
   proposal.*

### E11: Install on a cluster

*Release Grow. Brought in by: a team that outgrows one machine.*

- **Capabilities:** Install, Run engine. **Moves:** OKR-1, OKR-2, OKR-5. **Needs:** `E06`, `E17`.
- **Delivers:** a platform engineer installs the service on Kubernetes from one chart, and runs spread over the
  cluster's machines.
- **Done when:** a machine is taken away during a run, the run reaches a true end state, and other runs go on.

Saved for this epic:

1. The chart shall accept an existing PostgreSQL server and an existing identity provider. *Check: install with both.*
2. WHERE the cluster has no internet, the chart shall install from a registry inside its network. *Check: install with
   the outside network blocked.*

### E32: Add a part that someone else wrote

*Release Grow. New: split from `E17` by ruling 24. Brought in by: a team that wants a part the product does not have.*

- **Capability:** Parts. **Moves:** OKR-2. **Needs:** `E17`, and two parts at one extension point that already ship.
- **Delivers:** a developer outside the product writes a part as an installable package, tests it with the suite that
  the product's own parts pass, and an administrator installs it (django-kedro:AD-71).
- **Done when:** a storage part that lives outside the product's code passes the suite, stands on the parts page with
  what it weakens, and leaves no sign when it is off.

Saved for this epic:

1. The service shall load a part only from a package that an administrator has listed. *Check: an installed and
   unlisted package stays unloaded.*
2. WHEN an administrator lists a package, the console shall say that the part runs as trusted code inside the service.
   *Check: read the page.*
3. IF a part was written for another version of its extension point, THEN the service shall refuse to load it. *Check:
   a package with an older version number.*

### E12: Start a project from a template

*Release Start. Brought in by: a team without a Kedro project.*

- **Capability:** Factory. **Moves:** OKR-2. **Needs:** `E05`.
- **Delivers:** a person picks a template, answers a few questions and gets a pull request with a project that runs.
- **Done when:** the merged pull request runs its first pipeline with no edit by hand.

Saved for this epic:

1. The factory shall deliver a new project as a pull request and never push to a shared branch. *Check: try with a
   branch that anyone may push to.*
2. The factory shall open the pull request with the requesting person's own rights. *Check: a person without them is
   refused by the host.*
3. The factory shall generate the project in the same isolation as a run, because a template can hold code. *Check: a
   hostile template.*
4. The factory shall record the template and its version in each project it generates. *Check: read them from the
   project.*

### E14: Keep projects current with their template

*Release Start. Brought in by: ten projects made by `E12`.*

- **Capability:** Factory. **Moves:** OKR-2. **Needs:** `E12`.
- **Delivers:** when a template changes, each project made from it gets a pull request with the difference.
- **Done when:** a template fix reaches ten projects as ten pull requests that keep each project's own edits.

Saved for this epic:

1. IF a template's change meets a project's own edit in one place, THEN the factory shall show both in the pull
   request. *Check: one such project among the ten.*

## Deferred decisions and risks

**Decisions someone must take.** They stand in the order they are needed. "Dream 3" means question 3 of the Dream's
[open questions](../../../../../../docs/dreams/django-kedro.md#open-questions-for-the-spec).

| Decision | Recommendation | What it costs | Who decides | Needed before |
|---|---|---|---|---|
| **OKR bands** | Agree or change the 42 values above, and the 8 weeks at Good | Without them no release can be graded | Operator | The Spec is ready |
| **What could wait** | Keep ruling 11 whole. If less is wanted, hold `E04` and the offline half of `E06` | Holding `E04` puts off the storage specification, and no replay of a dataset kept as rows | Operator | The Spec is ready |
| **Stop rules**, from the stress test, with one added | Stop after Repeat if Started here (OKR-12) stays under Passable for 8 weeks. Ship the record alone if a run cannot be isolated on one machine. Stop the console and keep the record if Kedro ships one with sign-in and history. Freeze, and say so, if no outside team uses the product six months after it is offered | Work may be thrown away | Operator | The Spec is ready |
| **Which project is "the estate's Kedro work"** (ruling 14) | `pyforge-atlas`, the only one found | Every trial and three OKRs rest on it | Operator | The trials |
| **Name** (Dream 2) | Choose from the [naming study](../naming-django-kedro-2026-12-23/naming-django-kedro.md), which picks one of five and drafts how to present the product, and clear the name with a trademark search | A late change renames packages, commands and tables | Operator | `E22`: the first line of code |
| **A lock of its own in the foundry** | Yes, as the spine asks (django-kedro:AD-56), so that the product can leave the private repository | A second lock beside the estate's one | Steward | `E22` |
| **Is this the look?** | Take the design's one direction, after the operator has seen the sketches | One direction was drawn, and nobody has reacted to it | Operator | `E22` |
| **What if a container costs too much?** | Accept ruling 10 up to 60 seconds before the first node. Over that, it goes back to the operator | Short runs feel slow | Operator, after the reference run | `E01` |
| **Address for pages that a project controls** | A host name of its own for Kedro-Viz and dashboards. The spine now requires one (django-kedro:AD-52), as the design asked, because cookies are scoped by host and not by port | One more name in the install | Architect | `E02` |
| **Who uses the rows first** | Move one small dataset of the reference project to the store, so that `E04` has a real user | One change in a catalog that works today | Keeper of the reference project | `E04` |
| **Personal data beside a lasting record** | Prune rows and files on request, and let an administrator blank a named value in a parameter, a name or a log, leaving an audit event that says so. Until counsel has answered, the guide says that this is not solved | A record with a gap that explains itself | Operator, with counsel | `E04`, and before any outside team |
| **Refresh tokens** | Ask the estate's provider to issue them (django-kedro:AD-43) | Without them, a sign-in ends after minutes | Steward | `E05` |
| **Tamper evidence** | A signed bundle and a chained audit log (django-kedro:AD-45, django-kedro:AD-50). An outside witness, or a rule such as the DORA logging standard, waits for a team that must meet one | Whoever holds the signing key or the database can still change the record | Operator, with counsel | An outside team in a regulated trade |
| **Outside evidence** | Ten interviews and three named teams before anyone is offered the product. Ruling 14 puts this off and does not answer it | About six weeks | Operator | The end of Repeat |
| **Second maintainer** | Two people who can merge and release, and a written support promise, before anyone is offered the product. Without them, publish it as a worked example | Someone's time | Operator | The first offer outside |
| **Road to the public** (Dream 3) | Build in the foundry, and publish that one folder to a public repository on every merge. Take outside changes there. Publish an address for security reports with it | An export to keep working, and each outside change carried back by hand | Operator | First public code |
| **What comes after the first release** | Ask, Show, Leave nothing, Hand over, Grow, Start | Dagster waits, though ruling 15 names it | Operator | The end of Prove |
| **How far to depend on Vizro** | As one plug-in that the core never imports, in the version that a project's own lock holds. Its maintainers said in October 2026 that they are [reducing public work](https://github.com/mckinsey/vizro/issues/1157#issuecomment-6341131313) | A saved picture and an export must do where a dashboard would (`E19`, line 7) | Operator | `E25` |
| **How much meaning to keep here** | Owner, description, classification and terms for what the ledger holds. Send them on where a team has a catalogue, and rebuild none | A company-wide glossary stays elsewhere | Operator | `E30` |
| **What a receipt may say about data that was not kept** (Dream 14) | Columns, types, row count and a fingerprint that only this install can check. An owner may choose the name alone (django-kedro:AD-41) | A count or a column name can itself be telling | Operator | `E31` |
| **Who may fetch from the tray** | Anyone who may see the project, until it is deleted, as the design has it. The spine now agrees (django-kedro:AD-42) | More people see the output | Operator | `E31` |
| **DuckDB and Ibis** | The reference project moves to an Ibis that works with DuckDB 2.0 first, or stays on DuckDB 1.5 inside its own runs | Two DuckDB versions side by side for a time | Keeper of the reference project | `E15` |
| **Agent protocols** (Dream 9) | The 2026-07-28 revision only. No agent-to-agent protocol | Clients on older revisions cannot connect | `E10` owner | `E10` |
| **Git hosts for pull requests** (Dream 6) | GitHub first, GitLab next. Registering and running work with any listed host from `E01` | Two levels of support to explain | `E12` owner | `E12` |
| **A tier for products** (rest of Dream 1) | Leave it until a second foundry product is proposed | This product's folder may move then | Operator | A second product |

**Settled since the first draft**

| Row that is gone | Settled by |
|---|---|
| Which first release; record first or run button first (Dream 11 and 12) | Rulings 11 and 14 |
| Trust in project code (Dream 4) | Ruling 10 |
| Runs outside the product | Ruling 12: load only |
| Licence | Ruling 13: Apache-2.0 |
| First install (Dream 5) | Ruling 11 names the one-machine install; ruling 22 settles root |
| Files beside rows in the first release | Ruling 19: yes |
| What "postgresql, duck db or parquet" means | Ruling 20: JSONB in PostgreSQL first, then DuckLake. The spine ships kept files and JSONB rows first, and DuckLake follows (django-kedro:AD-35, django-kedro:AD-66) |
| Where a timed output waits | Ruling 21: a tray, up to 72 hours |
| Who may register a project, and which branches a runner may run | Ruling 23 (`E05`, lines 10 and 11) |
| The order of the first release | Ruling 25: Run, Watch, Repeat, Prove, as ordered, and the Run stage is sliced first |
| The right to build on the concept (Dream 10) | Ruling 26: the operator holds it. Whether any other private repository is an input stays open; none has been read |
| Plug-ins in the first release | Ruling 24: seams and flags, with the product's own parts. So Dagster, Vizro and DuckLake wait, though the estate has the first two |
| The estate's platform host (Dream 7); Kedro's server (Dream 8); lock formats; how datasets reach the store; the meaning of "latest" | The spine: django-kedro:AD-1; django-kedro:AD-57; django-kedro:AD-13; django-kedro:AD-19 and django-kedro:AD-21; django-kedro:AD-32 |

**Where this document and the two beside it differ.** The spine's author has read version 1.5.0 of this document;
`E33` came after it. The spine lists
[its own differences](../arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md#where-this-document-differs-from-its-neighbours).
The design answers this document as it stood on 2026-12-23, so the rows below stand until the design's author has read
this version:

| Point | Here | There |
|---|---|---|
| A reported run that goes silent | Moves to `lost`, with the time it was last heard (`E16`, line 5) | The design never calls it lost. The spine agrees with this document |
| A timer's missed time | Starts once, late, if less than an hour has passed (`E18`, line 5) | The design never makes one up. The spine agrees with this document |
| Preparing an environment | Belongs to `requested`, before the queue | The design shows it under `running` |
| Roles | An owner sets timers and cancels other people's runs (`E05`, line 4) | The design lets a runner do both |
| The mark on a fact | Observed or reported, as in the spine | The design's pages say "Checked" for observed |
| The name of a replay | "Replay", with a sentence that it repeats the ingredients | The design has a button that promises more |

**Risks to the whole**

| Risk | What is being done |
|---|---|
| The estate's success is read as proof of demand | [Problem and users](#problem-and-users) says what it leaves untested, and OKR-2 waits. The rows on outside evidence and stop rules hold the line |
| Kedro builds a run console itself. A maintainer has said that a feature of that size needs user research and a steering committee vote ([comment](https://github.com/kedro-org/kedro-viz/issues/2483#issuecomment-3292094088)) | Stay in the part Kedro leaves to others: many projects, people, approval and the record. Keep Kedro behind one adapter, and the record apart from the run engine (django-kedro:AD-3, django-kedro:AD-57) |
| Kedro ships its own OpenLineage plugin. A [design for one](https://github.com/kedro-org/kedro/pull/5727) exists on a branch and is not released; the community's earlier attempt is archived | Keep the hook small, and take the official plugin's events in its place if it ships |
| One person carries it, and no paid tier pays for a second | The first release keeps to one machine and one database. No offer outside before a second maintainer |
| The plug-ins' makers change course: Vizro's public work is slowing, and the maker of Prefect [is buying the maker of Dagster](https://dagster.io/blog/prefect-is-acquiring-dagster), as announced in July 2026 | Each part stands behind one seam with a test suite, and the product is whole without it |
| Isolation makes short runs feel slow | The reference run measures it before `E01`. Containers that wait ready are the first remedy |
| A service that runs other people's code draws security reports | Publish what isolation does not protect against, an address for reports and a response time with the first public code |
| JSONB costs space and exact types. [One published test](https://dev.to/importstatic/jsonb-vs-columns-in-postgresql-measured-on-2-million-rows-39ee) of 2 million rows found the JSONB table 2.7 times the size of the typed one, and a plain JSON round trip run for this research changed integer, date and missing values | Types travel with the rows and are checked (`E04`, lines 7 and 8). The store trial sets the sizes. `E15` follows under the same ledger |
| Readers take "replay" as a promise that every result repeats | The page says otherwise beside every replay (`E07`, line 9), and unpinned data is marked (INV-3) |
| Kept environments and records fill the disk; one environment of the reference project takes 2.1 GB | The administrator page shows it (`E21`, line 5), and an administrator can remove one (`E01`, line 11) |
| The framework ages: Django 6.2, the next long-term release, is [planned for April 2027](https://www.djangoproject.com/download/6.2/roadmap/) | Move to it when the estate does, before 5.2 loses support in April 2028 |

## Assumptions

Nobody has confirmed these. Each one stands until the operator, or the person named in the decision table, changes it.

- **OKR-1 to OKR-14:** every band, the reference machine, the reference load, the 8 weeks and the counter-metric
  targets.
- **First customer:** `pyforge-atlas` is the estate's Kedro work. Its figures (12 pipelines, 34 dashboard pages, 485
  packages, 35 addresses) come from the tree and the spine as of 2026-12-24 and can change.
- **Releases:** what stands in each of the four stages, and the order of the six later ones. Ruling 11 settles what
  the first release holds, and ruling 25 the four stages and their order.
- **Scope:** "no code editor", "no compliance certificate" and "no catalogue of a company's data" are added to the
  Dream's list. "No run of part of a pipeline" is added too, as later and not as never.
- **Invariants:** INV-3, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16, 22 and 26 are drawn from the Dream's intent and not
  stated in it. In INV-7, that an administrator sees project names; in INV-10, the 10 minutes; in INV-19, the
  guideline, its level and the screen-reader walk.
- **The bar for the interface:** the seven lines are the design's proposals, taken over with few changes. That they
  add up to "modern" and "intuitive" is this document's reading of ruling 2.
- **Supported versions:** Kedro 1.6.0 as the oldest release, two lock formats, the Linux host and the browser list.
- **Shared nouns:** the run states `refused`, `stopped` and `lost`, and the two changed words.
- **Every value marked *proposed***, in all epics.
- **E05:** a provider replaces local accounts except for one recovery administrator, and the rights of each role.
- **E08:** the contents of the bundle and the six-month warning.
- **E09:** by default a person may not approve their own run, nor one that their agent or timer asked for.
- **E10:** by default a run that an agent requests waits for approval, and a project is closed to agents until its
  owner opens it.
- **E15:** a spike on one dataset of the reference project is enough to decide whether DuckLake can carry the store.
- **E27:** the workbook comes first. A content credential inside the file (C2PA) is left out, because no office
  program was found that shows one.
- **E30:** the Open Data Contract Standard as the form in which a dataset's description leaves.
- **E31:** 15 idle minutes and 2 hours for a session. The design has 1 hour with an extension; the epic's owner
  settles it.
- **E33:** that the operator's request for documentation includes a site for the product itself; its place in Show; and
  GitHub Pages as the first host. The pages are static, so a move to another host changes none of them.
- **Language:** the console speaks English first, with every text ready to translate.

---
title: "Kedro runs a team can watch, repeat and prove"
template: prd
label: "Initiative PRD"
version: 1.15.0
status: draft
created: "2026-12-23"
updated: "2026-12-25"
sources:
  - docs/dreams/pyforge-pipeline-workbench.md
  - docs/reference/library-llms-full.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/naming-pyforge-pipeline-workbench-2026-12-23/naming-pyforge-pipeline-workbench.md
  - "src/shared/packages/pyforge-atlas/ (the reference project, read only)"
  - "the operator's storage specification, kedro-pg-jsonb version 2.1, 2026-12-10 (not in this tree)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-prd-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-egm-staged-2026-12-24.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t4-kedro-ecosystem.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t5-django-python-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t6-market.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t7-agents-governance.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t9-storage-backends.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t11-vizro-integration.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t13-data-product-features.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t10-library-catalog.md
---

# Kedro runs a team can watch, repeat and prove

The product is PyForge Pipeline Workbench, and its package is `pyforge-pipeline-workbench` (rulings 65 and 68). This
document says "the product". `pyforge-pipeline-workbench` stays the working name of the Dream and of the Spec unit, and so of the
folder that holds this plan.

**What to read, and what to skip.**

| Who reads | Read | Skip |
|---|---|---|
| Anyone, first (about ten minutes) | [Problem and users](#problem-and-users), the four releases in [Scope](#scope-and-non-goals), [Never](#never), [Journeys](#journeys) | The rest |
| The operator | The same, then the decision table in [Deferred decisions and risks](#deferred-decisions-and-risks) | The numbered lines in the epic map |
| Whoever slices or builds an epic | [Invariants](#invariants), [Shared nouns and seams](#shared-nouns-and-seams), and that epic with its numbered lines, each of which its own document must carry, or say why it does not | Every other epic's numbered lines |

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
- [Alternatives considered](#alternatives-considered): what else was possible, and why it is not the plan
- [Deferred decisions and risks](#deferred-decisions-and-risks): what someone must still decide, what is settled
- [Assumptions](#assumptions): what the operator has not confirmed

## Problem and users

**For** the people who will design this, slice it into tickets and build it. It builds on five documents:

- the Dream, [Every Kedro run can be watched, repeated and proved](../../../../../../docs/dreams/pyforge-pipeline-workbench.md). Its
  121 [operator rulings](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#operator-rulings-2026-12-23) are settled, and
  "ruling 11" here means number 11 there. Rulings 27 to 38 were given on 2026-12-24, after the review of this document,
  rulings 39 to 42 on the same day, after the review of the spine, rulings 43 to 114 on 2026-12-25, and rulings 115 to 121 on 2026-12-26;
- the [architecture spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md), whose
  architecture decisions (AD) are cited as `pyforge-pipeline-workbench:AD-n`, because a bare `AD-n` in this initiative is steward's
  own;
- the [user-experience system](../ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md), called "the design";
- the [stress test](../prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md);
- the [library catalog](../../../../../../docs/reference/library-llms-full.md).

The **operator** is the person who commissioned the product. The **estate** is the operator's own set of repositories
and the machine that runs them. **Steward** is the estate's work area for provisioning and deployment. It carries this
plan (ruling 9), and a decision that a table below gives to Steward is taken there. The product is built in this
repository, in one folder that can be moved and installed by itself, and it gets no repository of its own (rulings 57
and 60). The folder later moves as it is to the **foundry** (ruling 64). The foundry is the estate's private repository,
and later its one monorepo. The **cutover** is the day on which the foundry takes over from this repository as the
estate's root of record: the one place where its plans and its capability ledger are written. **The Spec** is
the list of this product's requirements in [steward's initiative ticket](../../initiative-pyforge-steward.md), the lines
`PPLWKB-CAP-n`. It was a draft until 2026-12-25. On that day the operator accepted the stop rules (ruling 43), the last
decision that it waited for, and it is ready. No row of the [decision table](#deferred-decisions-and-risks) holds it
back. Linked facts come from research digests of 2026-12-23; the author read the digests, not the pages behind them.

**The problem.** A team writes its pipelines in Kedro and runs them from terminals. Nobody else can see what is
running. A run's code, settings and input data are known only to the person who started it, so a year later nobody can
repeat it from the same ingredients or explain it. The person who has it worst is the one who must answer "how was
this number made?" from memory. Kedro users have asked for run status and a way to start runs from a page since 2019
([issue 143](https://github.com/kedro-org/kedro/issues/143)).

**What this is.** One open-source service that a team installs itself. It lists the team's Kedro projects, starts a
run from a form, shows the run as it happens, keeps what the run wrote, and holds a receipt for it. A run started
somewhere else reports itself through a hook. The first release does this with the product's own parts. Later releases
let a team plug in the orchestrator, the dashboards and the agent tools that it already has.

**What the three words do not promise.** Every page of the product must keep to these limits.

| Word | It means | It does not mean |
|---|---|---|
| **Watched** | The state of each node and the log, while a run goes on. A run that only reports itself shows what its hook sent, without a log | That the product sees a run which nobody started here or reported here |
| **Repeated** | The same commit, packages, parameters and input versions, started again | The same result. A pipeline that calls an outside system, or draws a random number without a seed, can answer differently |
| **Proved** | A receipt of what the product fixed and what it saw, in a form that another person can check | That the result is right, or that an outside system told the truth |

**Why now.** Kedro's own server is marked experimental
([release notes](https://github.com/kedro-org/kedro/blob/main/RELEASE.md)) and leaves sign-in, queues and run history
to others ([serving guide](https://docs.kedro.org/en/stable/extend/serving/)). A request for a run console is open
([Kedro-Viz issue 2483](https://github.com/kedro-org/kedro-viz/issues/2483)). Dagster and Prefect sell single sign-on in
paid tiers ([Dagster](https://dagster.io/pricing), [Prefect](https://www.prefect.io/pricing)). Airflow and Argo Workflows
include sign-in and roles at no charge
([Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/auth-manager/index.html),
[Argo](https://argo-workflows.readthedocs.io/en/latest/argo-server-sso/)), so a team on one of those already has that
part. The Dream's [Why now](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#why-now) holds the rest.

**The first customer is the estate itself** (ruling 14). Its Kedro work is one project, `pyforge-atlas`, with 12
pipelines. People start them in a terminal, agents through the project's own tools, and a weekly job starts them too.
A Dagster translation with twelve schedules exists, and nothing found starts it. A 34-page Vizro dashboard exists,
without sign-in.

**What that leaves untested.** The stress test found no evidence that enough outside teams exist to keep an open-source
project alive: teams that run Kedro on their own machines, have someone who checks the figures, and have no platform
that already does the job. The estate builds the product, owns the project it runs, and has one maintainer. Its use can
show that the product works. It cannot show that anyone else wants it.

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

Every band below is the product manager's proposal, and stays one until its figure has been measured (ruling 35). The
product sends no usage data home (No silent calls, INV-17). Each figure therefore comes from a release rehearsal, from
watched sessions, from an install's own figures, or from another source that its row names.

The **reference machine** is Linux on x86-64 with 4 processors and 16 GB of memory. Its disk size is set after the
reference run (ruling 35). The **reference load** is 100 projects, 10,000 stored runs, 50 people watching, and 20 runs at
once that are each limited to 512 MB, because 20 runs at the default limit do not fit that machine (pyforge-pipeline-workbench:AD-22).
It stands for an outside team, so it applies from release Prove on, the first that anyone outside is offered (ruling 35).
In releases Run, Watch and Repeat the estate's own load stands in for it, wherever this document says "at the reference
load". The **reference project** is the estate's own, `pyforge-atlas`.

**Objective 1. The estate's own Kedro work runs here, and then an outside team installs the product and does real work
with it in a day.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |
| **OKR-11** Runs on record | Share of the reference project's runs in a week that have a record here, whoever started them; GitHub's own run of the weekly job is not counted | 0% | 90% | 98% | 100% | A count of its runs that the project keeps without the product's hook (see [who counts](#deferred-decisions-and-risks)), against the record, weekly from release Run | E16, E23 |
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |
| **OKR-3** Unaided run | Share of Kedro users new to the console who change a parameter, run, and find the result without help in 5 minutes, less the time the pipeline and its first install take | Not possible | 60% | 80% | 90% | Watched sessions with 10 people, before each release that changes the console | E02, E03 |
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

**Objective 2. A person can start from a figure, reach what made it, repeat it, and hand over the receipt.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-14** From a figure to its run | Time a person needs to get from a figure on a page, dashboard, slide or sheet to the run that made it | Not possible from the reference project's dashboard | 5 min | 3 min | 1 min | Watched sessions with five figures, before each release that adds a way out | E13, E19, E25, E27, E29 |
| **OKR-4** Matching replays | Share of replays whose output digests equal the original's, over a reference set: deterministic pipelines that `E07` chooses | Not measured | 95% | 99% | 100% | Nightly reference set; the administrator page counts real replays | E04, E07 |
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |
| **OKR-6** Reviewer's answers | Time for a reviewer who had no part in the run, with only the evidence bundle, to answer five questions: who asked, who approved, what code, what data, what changed | Not possible | 30 min | 15 min | 5 min | Watched sessions with 3 reviewers, before the release that ships the bundle and yearly | E08, E09, E29 |

**Objective 3. The console and the agent door keep up with the people and agents who use them.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-13** Design tasks passed | Of the design's [8 tasks](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md#testing-with-outside-people), those that 8 of 10 people pass with no help | None tested | 5 | 7 | 8 | The same watched sessions as OKR-3; a task counts once its epic has shipped, and the task of turning a part on counts once the parts page has (ruling 28) | E02, E03, E07, E16, E17, E19 |
| **OKR-7** Page time | 95th percentile time to a usable project, run or dataset page, at the reference load, for a commit the service has already read | No console exists | 1 s | 500 ms | 200 ms | Load test each release; the administrator page | E02, E03, E28 |
| **OKR-8** Log delay | 95th percentile time from a run writing a line to a watching browser showing it, at the reference load | No console exists | 3 s | 1 s | 300 ms | Load test each release; the administrator page | E02 |
| **OKR-9** Agent tasks | Tasks out of the 10 [listed under `E10`](#e10-let-an-agent-work-through-the-same-door) that a general agent finishes through the agent door alone, with a person giving the approvals | 0 | 6 | 8 | 10 | Scripted trial with two different agent clients, each release | E10, E26, E28, E30 |

**What the bands rest on.** OKR-10 counts the project's own pipelines. The bands of OKR-2 are a guess (ruling 35): nobody
has measured demand, and other Kedro add-ons are small ([kedro-boot](https://github.com/takikadiri/kedro-boot) had 44 GitHub
stars on 2026-12-23, [kedro-dagster](https://github.com/stateful-y/kedro-dagster) 24). In OKR-4, each replay that does
not match is listed with its cause, such as a file writer that stamps a date (pyforge-pipeline-workbench:AD-33); one miss without a
cause fails the release. In OKR-3 and OKR-13, ten people find problems and do not prove a share: the 95% confidence
interval of 8 in 10 runs from 49% to 94%.

### What counts while the estate is the only user

| Read as a grade | Read as findings, not a grade | Waits for outside teams |
|---|---|---|
| OKR-4, 5, 7, 8, 10, 11 and 12; OKR-1 on the estate's machine; OKR-9 once `E10` ships | OKR-3, 6, 13 and 14, because the estate has neither ten people who are new to the console nor a reviewer with no part in the build | OKR-2 |

The first release has succeeded on the estate when OKR-10, OKR-11 and OKR-12 reach Good and stay there for 8 weeks
(*proposed*). The same bar comes before anyone outside is offered the product.

### Counter-metrics

Each line counts a wrong way to reach the figure it stands beside. OKR-5, OKR-6 and OKR-9 have none yet.

| For | What is counted | Target |
|---|---|---|
| **OKR-10** | Lines of the reference project's nodes and catalog that changed so that it runs here. The hook in its lock and its settings is the one change expected | 0 |
| **OKR-11** | Runs that failed, or ended more than 5 seconds later, because of the hook | 0 |
| **OKR-12** | Runs started in a terminal because the product was down or refused, by reason | None; watched |
| **OKR-1** | Ways in which the trial install without root is weaker and does not say so | 0 |
| **OKR-2** | Teams that stop within 90 days | None; watched |
| **OKR-2** | Median days to a first answer on an issue | 7 or fewer |
| **OKR-3**, **OKR-7**, **OKR-13** | Open accessibility failures | 0 |
| **OKR-4** | Share of run requests refused because something could not be fixed, by reason | None; watched |
| **OKR-8** | Lines a run wrote that the stored log lacks and does not mark as cut | 0 |
| **OKR-14** | Figures whose printed source names a run that did not make them | 0 |

### The bar for the interface

Ruling 2 says "a modern UI / intuitive User Experience will be a selling point too". This document reads that as the
seven lines below, and nobody has confirmed the reading. The design says how each page looks and behaves; this table
says what makes a build fail. The first two lines need ten people from outside the estate. While the estate is the only
user, what its own people show is a finding and fails no build.

| What must be true | Who or what checks it | The build fails when |
|---|---|---|
| Most newcomers finish the main task alone | Watched sessions, Unaided run (OKR-3) | It falls below Passable, once ten people from outside have been watched |
| People read the pages correctly: which run made a figure, what changed, what was only reported | Watched sessions, Design tasks passed (OKR-13) | It falls below Passable, once ten people from outside have been watched |
| Every refusal says why and what to do next | A test for each refusal code (INV-30) | One code has no reason or no next act |
| No page claims more than the service knows | A test with a cut connection, and one with a reported run (INV-24; `E02`, line 7) | A page says "running" with no time or source |
| A keyboard or a screen reader is enough | A scan, a keyboard walk and a screen-reader walk (INV-19). Release Run has no screen-reader walk: it is waived until release Watch (ruling 109) | One step of a journey cannot be finished |
| Every page uses the design's tokens and matches its five moments | A build check on the design's tokens, and a visual comparison of its [five moments](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md#key-screens) in both themes at 1440, 820 and 375 pixels (INV-31) | One value comes from outside the tokens, or a difference that nobody accepted |
| With every optional part off, the pages are whole | The same comparison with every flag off (`E17`, line 3) | A page shows a gap, a greyed control or the name of a part |

## Scope and non-goals

This is a new product. It grows from **the concept**, an earlier private proof of this idea, and nothing of the concept
comes with it (INV-23).

**In now: the first release.** Ruling 11 sets what it holds: `E01` to `E08` and the reporting hook. Rulings 18 and 19
add the timer and the kept files, and rulings 15 and 24 a flag for each part (`E17`). Some of these were split, so the
table shows fifteen epics ([What was split](#epic-map)). That is too much to finish in one piece, so it comes as four
named releases. The estate installs each one as soon as it is done. Nobody outside is offered the product before the
fourth.

| Release | What the estate can do when it is done | Epics | What must be proved before it starts |
|---|---|---|---|
| **Run** | See on one page every run of its project that starts here or reports itself, whoever started it. Run one real pipeline, `seed_gaps`, from a page and keep what it wrote | E22, E01, E16, E19 | The [containment trial and the reference run](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-must-be-proved-first), for all but the thin path, and `E16` with the sign-in and registration it needs (ruling 30) |
| **Watch** | Leave the terminal for daily work: follow the graph and the log, change a parameter in a form, use credentials, put a pipeline on a timer, upgrade without losing the record | E02, E03, E20, E18, E21 | Which of Kedro's runners report their nodes (`E02`, line 5) |
| **Repeat** | Keep dataset rows, sign in through a provider with roles, replay a run and see what changed, switch a part on or off | E04, E05, E07, E17 | The [store trial](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-must-be-proved-first) |
| **Prove** | Hand a reviewer one signed file, and install from one signed archive on a clean machine without internet | E08, E06 | A restore on a clean machine (`E21`) |

**First, the trials.** They open release Run and are counted with it (*proposed*), because they decide whether the rest of Run can be built as planned. The first
code of the product is the **thin path** that they need: the root step (`E22`, line 1); the part of the run engine that
starts, limits and ends a container, the one connection out of that container, and the product's runner (`E01`); the
import of a file (`E19`, line 1, by command and without its page); and a command that signs in and calls the service,
with no console. The containment trial and the reference run go through it. `E16`, with the sign-in and registration
that it needs from `E22`, is built beside the thin path (ruling 30), because it needs no container and every result of
the trials keeps it. Nothing else is built before both trials have been read. That rule stands, although the thin path
and all four epics of Run are sliced into Stories before then (ruling 55). A trial's result may rewrite a Story. The
hook and the run button still ship together, in Run. The Spec holds the thin path as `PPLWKB-CAP-1`, with an epic of its
own.

**Why this order.** Run puts the page's run button and the hook side by side, because ruling 11 ships them together.
The hook gives the estate a use on the first day, since it needs no container. Kept files come before rows, because
the reference project reads and writes files. If Run runs late, `E19` moves to Watch; `E01` and `E16` stay together.

**Is this too much?** Fifteen epics before anyone outside sees the product is a lot for one maintainer, and nobody has
estimated any of them. The trials come first, then an estimate for Run alone, and with that estimate the operator sets
the size above which Run is cut (ruling 36). Until then the first cut is the one above: `E19` moves to Watch if Run runs
late. The operator has kept `E04` in Repeat (ruling 27). Its cost is known: the store trial, exact types and a row store,
while no dataset of the reference project needs rows in PostgreSQL today. The page of `E17`, and local accounts beyond the
first administrator's, wait (rulings 28 and 29). Ruling 11 holds the offline half of `E06`.

### What the estate's own project needs first

The spine reads the
[reference project](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#the-reference-project)
in detail. In order, it needs this:

| Need | Why | Carried by |
|---|---|---|
| A Linux machine with Podman, and root access at install and for the four later uses of `E22`, line 1 | Runs get an account of their own (rulings 22 and 52) | E22 |
| The hook and a token, in the project's lock and settings | Runs from terminals, agent tools and the weekly job reach the record with no other change | E16 |
| An environment image from the lock at the repository's root: 485 packages, 2.1 GB unpacked, and four packages of the estate's own | The project's lock is not in its own folder | E01 |
| The repository's tree at the commit, or listed folders of it | Pipelines read files outside the project's folder | E01 |
| Listed hosts: two for `seed_gaps`, up to 35 for all pipelines | A run reaches no host that nobody listed | E01 |
| First files for `seed_gaps`: four that other pipelines wrote, from a read-only folder of the host or by upload | `git` ignores the project's data folder | E01, then E19 |
| An empty entry for each credential the project names and nobody has set | Kedro 1.9.0 picks the pipeline first, and then resolves the credentials of every entry in the catalog, whichever pipeline runs | E20; for `seed_gaps`, E01 |
| Datasets that add to their own past, some 16 of them | A run in a fresh container has no past | E19 |
| A second environment, with a command of its own, to refresh the project's vulnerability store | A run has one environment. Until the keeper of the project decides, a run on the host refreshes the store and reports itself | Open. Estate pipelines (OKR-10) reaches 12 only if this is solved (ruling 35) |

**Later, each with what brings it in.** The order is the recommended one, and the operator's to change.

| Release | Epics | What brings it in |
|---|---|---|
| **Ask** | E09 Approval; E10 Agent door | The first release in use. The estate's agents already start runs, and nobody approves them |
| **Show** | E27 Exports; E28 Project page; E29 Lineage; E25 Vizro dashboards; E26 One agent, end to end; E33 Public site | Someone other than the runner needs the figures. `E27` starts with the workbook. `E33`: the first public release |
| **Leave nothing** | E31 Runs that keep no data | `E27` ships one file format; a live dashboard also needs `E25` |
| **Hand over** | E23 Dagster; E24 Airflow | `E23`: the estate starts its Dagster daemon. `E24`: an outside team that runs Airflow, since the estate has none. Until then the hook records what an orchestrator runs |
| **Grow** | E15 DuckLake; E13 Reporting tools; E30 Meaning; E11 Cluster; E32 Parts by others | A dataset passes the size JSONB accepts; a tool must read the ledger; a second person asks what a column means; a team outgrows one machine; a team wants a part the product lacks |
| **Start** | E12 New project; E14 Template updates | A team without a Kedro project; then ten projects made by `E12` |

No epic yet, and a named user must ask first: an agent-to-agent protocol; a run of part of a pipeline; a mail or a chat
message when a timed run fails or a timer pauses; invitations and further local accounts, for a team without an identity
provider (ruling 29). The console shows a failed timed run in the list of runs, and says on the project's page why a
timer paused (`E18`, line 3). The MLflow run id waits for a user too: its line is held until a registered project logs
to MLflow (`E08`, line 6).

### Never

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

### Beside what already exists

| Tool | What it does, and keeps | What the product does with it |
|---|---|---|
| Kedro's experimental server | One project behind one HTTP call, in one process | Does not depend on it while it is marked experimental (pyforge-pipeline-workbench:AD-57); adds many projects, people, history and isolation |
| Kedro-Viz | Exploring a pipeline's structure and its latest full run ([workflow view](https://docs.kedro.org/projects/kedro-viz/en/stable/workflow-view/)) | Shows live node states for every run, and opens Kedro-Viz for exploration |
| Vizro | Dashboards over a project's data; it has [no sign-in of its own](https://github.com/mckinsey/vizro/issues/1157) | Opens a project's dashboard for a signed-in person, and says which versions it shows (`E25`) |
| MLflow, with [kedro-mlflow](https://github.com/Galileo-Galilei/kedro-mlflow) | Metrics, models and model versions | Leaves it where it is. The MLflow run id joins the run record when a registered project logs to MLflow (`E08`, line 6) |
| Dagster and Airflow | Schedules, dependencies, retries across jobs | Records what they run (`E16`); later hands them a whole run (`E23`, `E24`) |
| `kedro-mcp`, `kedro-skills`, `vizro-mcp` | Guide an agent that writes a pipeline or a dashboard; none starts a run or reads a result. On 2026-12-24 the newest `kedro-mcp`, 0.1.2, did not import beside the newest `fastmcp` ([library catalog](../../../../../../docs/reference/library-llms-full.md)) | Adds a door through which an agent starts a run and reads its result, beside them (`E10`, `E26`) |
| DataHub, OpenMetadata and other catalogues | Search, glossaries and lineage over all of a company's data; no Kedro connector was found in either | Sends its lineage and descriptions to them (`E29`, `E30`) |

### Supported versions

| Part | First release | Why |
|---|---|---|
| The service | Python 3.14 and Django 5.2 | The versions the estate builds on, from the Dream's constraints. Django 5.2 has security support [until April 2028](https://www.djangoproject.com/download/) |
| The database | PostgreSQL 17, which the installer brings. A team's own server waits for `E11`, line 1 | The estate stays below 18 (pyforge-pipeline-workbench:AD-58). No line of the first release connects to another server |
| A team's projects | Kedro 1.9.0 and each later 1.x, on any Python those releases support | Ruling 33. An older floor comes only when an outside team names its version. A run uses its own environment, so its versions need not match the service's |
| Package lock | `pixi.lock` from release Run, and `uv.lock` before release Prove ends | Ruling 33. The estate uses `pixi.lock`. Others wait for a team that brings one (pyforge-pipeline-workbench:AD-13) |
| Server host | Linux on x86-64, with Podman | One host to prove first. A host with SELinux counts as supported only if the containment trial passes on it |
| Browser | The current and previous major versions of Chrome, Edge, Firefox and Safari | This document's proposal ([Assumptions](#assumptions)) |

## Invariants

Each rule passes or fails. The check after each rule is how a machine or a person decides.

**How far they reach.** INV-2, INV-4, INV-5, INV-6 and INV-9, and INV-17 where it speaks of runs, bind a run that the
product's own runner executes. A run that an orchestrator executes, or that a hook reports, was not started, isolated or
limited here, so it cannot keep them. Its record says so line by line instead (INV-24, INV-25; pyforge-pipeline-workbench:AD-18,
pyforge-pipeline-workbench:AD-26, pyforge-pipeline-workbench:AD-27).

**Runs**

- **INV-1 — No project code in the web process:** The web process, like every other process of the service, shall load
  neither Kedro nor any project's code. *Check: a sample project whose import writes a marker file leaves no marker
  from a service process, and Kedro is absent from their loaded modules.*
- **INV-2 — Fixed before start:** IF the full commit id, the package lock, the parameters or the version of an input
  that the store holds is not fixed, THEN the run engine shall refuse to start the run. A **pinned input**, one that the
  store holds and the pipeline does not itself produce, is fixed before the run waits or queues. A dataset that adds to
  its own past, and a cache (`E19`, lines 3 and 10), are fixed later, when the run leaves the queue and before its
  container exists, so that two waiting runs do not both build on one old version (pyforge-pipeline-workbench:AD-15). The record names
  that version, or says that there was none. *Check: one refused request for each missing item but the parameters, and the check of `E19`,
  line 3. For the parameters the proof is a comparison: the values that the job receives equal those in the stored
  request (ruling 101).*
- **INV-3 — Honest data:** IF a run reads or writes a dataset that is not held by the store or the commit, THEN the run
  engine shall mark that dataset as unpinned in the run record. *Check: a sample project that reads one file and writes
  another outside the store. A file that the commit holds is recorded under the commit and not marked (`E19`, line 9;
  ruling 97).*
- **INV-4 — Isolated runs:** The run engine shall execute each run in a container of its own that holds no credential
  of the service or of another project (ruling 10). *Check: a hostile sample project fails to read the service's
  secrets, files and database, and fails to reach another run.*
- **INV-5 — Limited runs:** The run engine shall enforce a time, processor, memory, disk and process-count limit on
  every run from outside the run's own processes. A disk limit other than the default and the ceiling holds only as
  `E01`, line 6 says. *Check: five sample projects, each of which exceeds one limit and tries to ignore it. The one that
  exceeds its processor limit is slowed down, and only its time limit ends it (ruling 83).*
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
  such as reversed, is not caught, and the install guide says so. A parameter is stored as it was given, unless the
  project names it as sensitive (`E03`, line 10; `E16`, line 13). *Check: a sample project that prints its own
  secret.*

**Data and record**

- **INV-13 — One row for each version:** The store shall write one ledger row, and no second one, for each dataset
  version that it keeps, with the run or the upload that made it. *Check: a run that writes five datasets, one of them
  empty, adds five rows that name that run.*
- **INV-14 — Projects stay apart:** IF a project asks to read another project's dataset without a grant, or to
  overwrite or prune it with or without one, THEN the store shall refuse. A process outside the run decides (pyforge-pipeline-workbench:AD-30).
  *Check: a project that writes another project's name into its own catalog is refused all three, against each
  backend.*
- **INV-15 — The record outlives the data:** IF retention removes the rows or files of a dataset version, THEN the
  store shall keep that version's ledger row, marked as pruned. *Check: prune, then open the run that wrote the
  version.*
- **INV-16 — Append-only audit:** The service shall give no role a way to change or delete an audit event before its
  retention period ends. Whoever runs the database as its superuser can still rewrite it, and the guide says so
  (pyforge-pipeline-workbench:AD-45). *Check: every role, the administrator included, fails to do so through every way in.*

**Delivery**

- **INV-17 — No silent calls:** The product and the runs that it starts shall open no network connection to a host
  that an administrator has not listed. A page that Kedro-Viz or a dashboard draws loads nothing from such a host, but
  it can still send what it shows elsewhere (`E02`, line 10 for Kedro-Viz, pyforge-pipeline-workbench:AD-70 for a dashboard). *Check:
  the full test suite passes on a network that blocks and logs every other host, with a browser on the same network that
  opens every page. For a page that Kedro-Viz or a dashboard draws, this check covers what the page loads.*
- **INV-18 — Everything is open:** The product shall ship every feature in one open-source edition under Apache-2.0
  (ruling 13). *Check: no licence key, account tier or paid tier appears in the source or the documentation: the build
  searches for them. A person signs a short review for each release that no feature is held back (ruling 100).*
- **INV-19 — Usable by keyboard and screen reader:** The console shall meet level AA of the Web Content Accessibility
  Guidelines 2.2 on every page of its own. A page that Kedro-Viz or a dashboard draws is not its own, and the console
  says so before it opens one. *Check: an automated scan of every page, a keyboard-only walk and a screen-reader walk
  through the console steps of the journeys, each release. Release Run makes no screen-reader walk: the operator waived
  both on 2026-12-25, for want, in the lead session's reading of that answer, of a Windows or Mac machine, and they are due at release Watch
  (ruling 109).*
- **INV-20 — Behind a flag:** WHILE the flag of a capability is off, the service shall refuse the acts of that
  capability, with every permission, approval and audit check still in force. A capability here is a part, or a group of
  acts, that has one flag ([Extension points](#extension-points)). *Check: turn each flag off in turn; its acts are
  refused through every way in, and no act that was refused before is now allowed.*
- **INV-21 — A clean name:** The product's name, package names and domain shall contain no mark of another party.
  *Check: the build searches for known marks, and a written name review stands before the first public package (ruling
  100). It looks at the whole name, and at the word `pyforge` in it: on 2026-12-25 another author's package held that
  bare name on PyPI. No trademark register has been searched yet: the search is due before release Run publishes anything
  (rulings 70 and 111).*

**Across parts, exports and pages**

- **INV-22 — The API can do what the console can:** The service shall offer every operation of the console through its
  HTTP API. *Check: a walk through the list of operations finds a route for each one.*
- **INV-23 — Nothing of the concept:** The product's folder, and any repository that holds it, shall contain no file,
  name, credential or commit of the concept, the earlier private proof of this idea. *Check: a script looks for the
  concept's known names. The operator runs it on the operator's own machine before each push, the first one included
  (ruling 73). The script and its list stay outside the public repository, and the list is a private file, so that the
  check does not publish the names. It takes the place of a scan on every merge. A session writes the script, and only
  the operator writes and holds the list (ruling 75). A person also reads the first commit and large additions (ruling
  100). The script is installed as a pre-push hook on that machine, so every push from it runs the check, an agent
  session's too, and a pull request that anyone else made waits for the operator's own run (ruling 108).*
- **INV-24 — Observed or reported:** The service shall mark each fact in a run record as observed by the service or as
  reported to it (pyforge-pipeline-workbench:AD-18). *Check: a hook that sends a false result; the record shows the result as reported, on every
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
- **INV-29 — Working data is removed:** WHEN the session of a run that keeps no data ends, the run engine shall remove
  every container, volume, table and file that held its working data. The **tray**, the list where the output files of
  timed runs wait to be fetched, holds no working data; `E31`, line 2 empties it. `E31`, line 8 says what "removed" does
  not cover. *Check: end a session in each possible way, then list what the host holds.*
- **INV-30 — Every refusal explains itself:** WHEN the service refuses or ends something, the service shall name the
  reason and one next act. *Check: a test for each refusal code, through the console and the API.*
- **INV-31 — One look:** The console shall take every colour, size and font from the design's
  [tokens](../ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md). *Check: the build rejects any other value of the properties
  that the design has tokens for: colour, type, corner, spacing, shadow and motion. Line widths, the page widths at
  which the layout changes, and the places and sizes in a drawn graph are left out (ruling 100).*

**Where each quality is held**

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

| Noun | What it is | Major states | Record held by |
|---|---|---|---|
| **Project** | A git repository, one directory in it that holds a Kedro project with its pipelines, and the list of branches whose commits may run: the default branch, until an owner adds more (pyforge-pipeline-workbench:AD-46) | registered; archived, and never deleted | Service |
| **Package lock** | The file at the commit that names every package version a run uses | present, missing | The project's repository; its digest is in the run record |
| **Fixed request** | What one run depends on, set before it starts: commit, package lock, parameters, Kedro configuration (which set of Kedro's settings applies) and the version of each pinned input. It has one digest, and nobody edits it: a change is a new request. A version that is fixed only when the run leaves the queue (INV-2) stands beside it, in the run record | none | Service |
| **Run** | One execution of one pipeline, here, in an orchestrator or elsewhere | see the diagram below | Service |
| **Run record** | Everything known about a run, each fact marked as observed or reported. A person reads it as the run's receipt | open; closed, once its log and its versions are complete | Service |
| **Dataset** | A named output or input of a project | none | Store |
| **Dataset version** | What one run wrote to one dataset, or one upload: rows or files, columns and types, digest, tags | pending, while its run may still fail; held, once its node or its run has ended well; pruned; unpinned; removed, after a run that keeps no data | Store |
| **Ledger** | The one list of all dataset versions, one row for each, whatever holds the data | none | Store |
| **Grant** | A right that a person, a group or another project holds: on a project, on a dataset, or to register projects | active, revoked | Service |
| **Approval** | A person's decision on one fixed request | waiting, approved, rejected | Service |
| **Audit event** | One recorded act: a sign-in, a grant change, a run request, an approval, a cancel, an export, a prune | none | Service |
| **Timer** | One schedule on one pipeline, with fixed values | on, paused, handed over | Service |
| **Plug-in** | A part that takes one of the six extension points, behind a flag. Until `E32`, every one is the product's own | off, on, not answering | Service |
| **Export** | A file made from one run, comparison or dataset version. The evidence bundle is the first kind | none | The person who took it |
| **Session** | The time that the working data of a run that keeps no data exists | open, ended | Service, as a receipt |

The project secret (`E20`), the template (`E12`) and the glossary term (`E30`) are left to their epics.

**The parts that the rules name.** The service is all that the installer brings up. The rules name three parts of it, and
a fourth that stands inside each run:

| Part | What it does |
|---|---|
| **Web process** | Serves the console and the API, signs people in, and starts what a timer is due to start |
| **Run engine** | Takes requests from the queue, builds environments, starts and ends containers, and decides the state of a run |
| **Store** | Keeps the ledger and the data under it. Nothing else writes either |
| **Runner** | The product's program inside a run's container, which starts Kedro there. It ships in the client package (`E01`) |

"Runner" has two other meanings, and the text says which it means: Kedro's own runners (sequential, thread and
parallel), and the project role (`E05`, line 4).

The store holds two kinds of dataset. A **kept file** is a file entry that the project's catalog already has, and the
catalog stays as it is (`E19`). A **store dataset** is one whose catalog entry uses the product's own dataset class, so
that its rows go to PostgreSQL (`E04`). Only a store dataset stops a run outside the product (`E04`, line 17). A run
outside that writes a kept file goes on, and the file is recorded as unpinned.

**Who there is before `E05`.** One account, the first administrator's (ruling 29), which is the owner of every project it
registers. In releases Run and Watch, "a person", "a project owner" and "everyone allowed" mean that account. A check that
needs a second person or a lost grant uses accounts and grants that the test suite makes in a database of its own.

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
    requested --> refused : something is not fixed, a fetch, build or check failed, or an owner blocked the commit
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

**What has a flag.** A **part** is whatever stands behind one of the six points. A **default** is a part that ships
turned on; a **plug-in** ships turned off. Each part has one flag, the defaults included, and so has each group of acts
that the service offers. A default can be turned off too: the acts that need it are then refused (INV-20), and nothing
takes its place in silence (INV-26). No flag turns off the seven things below, sign-in, masking, limits or the list of
hosts. The spine says so for grants, approval, audit, masking, limits and the list of hosts (pyforge-pipeline-workbench:AD-5). For
release Run the groups are five, all on at install: `run-here`, `kept-files`, `reported-runs`, `api-tokens` and
`project-setup`. A page or call that only reads, and an act that only ends, stops or removes, carries no flag, so a
token can always be ended (ruling 82; pyforge-pipeline-workbench:AD-5 has the table).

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
| PostgreSQL | Service data, the ledger, the JSONB rows, later the DuckLake catalog | The installer; from `E11` on, a team may bring its own server |
| Podman | One container for each run, build, view or export | The host |
| Dagster and Airflow | From `E16`, reports in; from `E23`, whole runs out | The team |
| Agent clients | Tools and long-running tasks, by the Model Context Protocol | The agent's vendor |
| Reporting tools | Read-only typed views, from `E13` | The team |
| Evidence readers and metadata catalogues | OpenLineage events, a CycloneDX list of packages, a signed manifest of digests; from `E30`, dataset descriptions | Each reader |

**Parts to build with.** The [library catalog](../../../../../../docs/reference/library-llms-full.md) lists a candidate for
most of the later epics: `dagster` and `kedro-dagster`, `vizro`, `duckdb`, `openpyxl`, `python-pptx`, `marp-cli`,
`openlineage-python`, `cyclonedx-bom`, `kedro-skills`, `kedro-mcp`, `vizro-mcp` and `boring-semantic-layer`. It also lists
`copier` and `cruft`, which already update a project when its template changes (`E12`, `E14`). It lists no Airflow package
and no DuckLake. The spine's
[Stack](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#stack) names what the first
release needs beyond the catalog.

## Journeys

**Mirela gets the estate's runs into one place, and then runs one there.** This is the first customer's path, through
releases Run and Watch.

1. Mirela installs the service on the estate's machine and signs in as its first administrator (`E22`). She lists the
   git host and the package hosts that it may reach (`E01`, line 16; INV-17).
2. She registers the project, whose repository is public (a private one waits for `E20`), and makes a reporting token for
   it (`E16`, line 10). She adds the hook to the project's lock and settings. That night's runs, from a terminal, an agent
   and the weekly job, stand in one list, each marked as reported (`E16`).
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

1. Jonas copies the archive to a clean machine, checks its signature against the fingerprint that the product publishes
   elsewhere (`E06`, line 11), and runs one command (`E22`).
2. The installer names a missing prerequisite and changes nothing. He adds it and runs the command again (`E22`).
3. He connects the team's identity provider and maps groups to project roles (`E05`).
4. He loads the environment of the team's first project, which a colleague packed on an install that has internet (`E06`,
   lines 3 and 12), and starts a sample run (`E01`).
5. He lowers the memory limit for one project and sees a run stop when it passes the limit (`E01`).

**Ruth reconstructs a run she never saw.** She starts with a figure in a report and ends with one file.

1. Ruth finds the dataset version that was the latest on the report's date and opens the run that wrote it (`E19`).
2. She sees who asked, the commit, the parameters and the versions it read. One input came from outside the store and
   is marked as unpinned (`E01`, `E04`).
3. She compares the run with the one before it and sees which parameter changed (`E07`).
4. She exports the evidence bundle. She gets the fingerprint of the install's key from Jonas, not from the bundle, and
   checks the signature and the digests on her own computer (`E08`, lines 8 and 11).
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
capabilities may move an OKR through only one of them. The Spec gives each capability its id; this document assigns
none.

| Capability | What it lets someone do | Owning epics | OKRs moved |
|---|---|---|---|
| **Console** | See projects, pipelines, runs and datasets, and start and watch a run | E01, E02, E03 | OKR-3, OKR-7, OKR-8, OKR-12, OKR-13 |
| **Run engine** | Run fixed code in isolation to a true end state, on demand or on a timer, again, or without a trace | E01, E07, E11, E18, E20, E31 | OKR-1, OKR-4, OKR-5, OKR-10, OKR-12, OKR-13 |
| **Store** | Keep, load, share and prune every dataset version | E04, E13, E15, E19 | OKR-2, OKR-4, OKR-10, OKR-13, OKR-14 |
| **Evidence** | Bring each run that starts here or reports itself into the record, and hand a reviewer one file that explains it | E08, E09, E16 | OKR-6, OKR-11, OKR-13 |
| **Parts** | Plug in the orchestrator and the dashboards a team already has, and later a part of its own | E17, E23, E24, E25, E32 | OKR-2, OKR-11, OKR-12, OKR-13, OKR-14 |
| **Exports** | Take a run, a comparison or a dataset away in the reader's own format | E27 | OKR-14 |
| **Meaning** | Read what a project does, where a figure came from and what a column means | E28, E29, E30 | OKR-6, OKR-7, OKR-9, OKR-14 |
| **Agent door** | Let an agent do what its person may do, and wait for approval | E10, E26 | OKR-9 |
| **Factory** | Start a project from a template and keep it current | E12, E14 | OKR-2 |
| **Install** | Bring the service up on one machine or a cluster, offline too, and keep it up, with public pages that say how | E06, E11, E21, E22, E33 | OKR-1, OKR-2, OKR-12 |
| **Access** | Decide who may see, run, approve and administer | E05, E09, E22 | OKR-1, OKR-2, OKR-6 |

## Epic map

**Take up the thin path first and `E16` beside it, then the rest of `E22`, then `E01`.** The thin path and its trials
([Scope](#scope-and-non-goals)) answer the riskiest question of the product: whether a run can be isolated on one machine,
and what that costs. Every later epic needs `E22`. `E16` can stand beside them with the sign-in and registration it needs
(ruling 30), because the record does not know the run engine (pyforge-pipeline-workbench:AD-3).

**Least certain:** `E15`. Ruling 20 chose DuckLake, no Kedro integration for it was found, and nobody has tried it
here. In the first release, `E04` is least certain: rows as JSONB may cost disk space and exact column types. The store
trial measures both before the epic promises a size, and the spine says
[which result of it changes the plan](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-must-be-proved-first).

**What was split.** An old id keeps the part that is still its own.

| Old epic | What left it, and where it went |
|---|---|
| E01 | Accounts, registration and the first administrator to `E22`; secrets and private repositories to `E20` |
| E04 | Files, the first ledger rows and the dataset pages to `E19`. `E04` keeps the rows |
| E05 | The first administrator's local account to `E22`. Invitations and further local accounts are held (ruling 29) |
| E06 | The first install to `E22`; upgrade, backup, restore and the administrator page to `E21`. `E06` keeps the signed, packed, offline release |

A numbered line is saved here for its epic's own document, which carries it or says why it does not. Where a line and a
decision of the spine differ, the two are brought together before the epic is sliced. The epics of Run are sliced before
the trials are read (ruling 55), and the [table of differences](#where-this-document-and-the-two-beside-it-differ) holds
no row on the spine. Values marked *proposed* are starting points, not agreements. "Storage requirement" means a
requirement of the operator's storage specification. A line that moved keeps its number, so that older references still
land. `E22` comes first below, because the order is the build order.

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
      E05 --> E07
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
- **Delivers:** an engineer runs one command on one Linux machine, signs in as the first administrator, and registers a
  project by its repository address and directory. Until `E05` this is the only account (ruling 29).
- **Done when:** a machine that holds only the prerequisites reaches a signed-in, empty list of projects, and shows
  the same page after a restart. The prerequisites are Linux on x86-64 with systemd, Podman and OpenSSH, and root access
  at install. The installer brings the rest, PostgreSQL included (pyforge-pipeline-workbench:AD-54).

Saved for this epic:

1. The installer shall use root access at install, to make six accounts without a login: one for runs, and one each for
   the web process, the run engine, the store, the database and the installer itself (rulings 22 and 34,
   pyforge-pipeline-workbench:AD-54, pyforge-pipeline-workbench:AD-59). After the install, root is used for four things (ruling 52): a higher
   ceiling of the disk limit (`E01`, line 6); another number of files in a workspace (pyforge-pipeline-workbench:AD-60); an upgrade to
   a release that changes a unit or an account; and a restore on a clean machine, as part of the root step there
   (pyforge-pipeline-workbench:AD-54). *Check: after the install, no process of the product runs as root, every container belongs to
   the account for runs, and none of the six can read a secret of another. From `E21` on: with no root access, a backup
   succeeds, and so does an upgrade to a release that changes neither a unit nor an account.*
2. WHERE an engineer installs without root, the service shall label itself a trial with weaker isolation, on every
   page and in every run record (ruling 22). *Check: install without root; look for the label on each page.*
3. IF a prerequisite is missing, THEN the installer shall name it before it changes the machine. Without root and
   without the option `--trial`, the missing one is root access: the installer names that option as the other way, the
   install of line 2 (ruling 85). *Check: remove each prerequisite in turn; the machine is the same before and after.*
4. The installer shall create every secret on the machine itself. *Check: two installs share no secret value.*
5. The installer shall make one local account, the first administrator's, which signs in with a second factor (ruling
   29). Its set-up code ends after 24 hours if nobody has used it (*proposed*), and a new code ends the one before it
   (ruling 87). *Check: a sign-in with a password alone is refused.*
6. The service shall create no other account before `E05`, and from `E05` on only by a sign-in through the provider.
   *Check: a sign-up is refused through every way in.* Invitations and further local accounts are held, and come back when
   a team without an identity provider asks (ruling 29).
7. The service shall give an administrator no grant on a project that somebody else registered. *Check: a second
   administrator, whom the test suite makes, opens one and is refused. `E05`, line 13 adds the audit event of a grant.*
8. IF no certificate and no trusted proxy is configured, THEN the service shall answer on the machine's own loopback
   address only. *Check: a request from another machine gets no answer.*
9. The service shall record each sign-in, refused sign-in and registration as an audit event. An invitation joins them
   when invitations do (line 6). *Check: one event for each act, with who and when.*
10. The service shall limit failed sign-ins and failed tokens to 10 a minute from one address (*proposed*). A wrong
    set-up code counts like a failed sign-in (ruling 87). *Check: the eleventh is refused.*
11. The service shall store each time in UTC and show it in the reader's own time zone, which the page names. *Check:
    open one run from two time zones.*
12. The service shall let nobody but an administrator register a project; `E05` widens this (ruling 23). *Check: any
    other account tries through every way in.*
13. WHERE an administrator has lost the second factor, the installer shall give a new set-up code on the machine itself.
    The lost factor stops working at the moment the new one is set, and every open sign-in of that account ends; its API
    tokens stay (ruling 88). *Check: get back in with the code, and once only.*
14. The service shall let a person make, list and end API tokens of their own. A token is shown once and reaches no
    further than its holder's grants (pyforge-pipeline-workbench:AD-44), and it expires after one year at most. *Check: a token that
    asks for more, one that has expired and one that was ended are each refused; making one and ending one each leave an
    audit event.*

### E01: Run a pipeline from a page

*Release Run. Narrower than before: see [What was split](#epic-map).*

- **Capabilities:** Console, Run engine. **Moves:** OKR-1, OKR-5, OKR-10. **Needs:** `E22`.
- **Delivers:** a person picks a pipeline and a commit of a registered project, and gets a run in a container of its
  own with a stored log, a run record and a true end state. The person can cancel it. The same acts work through the
  HTTP API, with a token that the person made (`E22`, line 14). The product's runner ships in the **client package**, one
  versioned package that also holds the hook and the store's dataset class (pyforge-pipeline-workbench:AD-28). Until `E05`, the first
  administrator's account is the only one (ruling 29), and it is the **owner** of each project that it registers.
- **Done when:** on a clean machine a sample project succeeds from the page and from the API, and a hostile sample
  project is contained while the service keeps answering.

Saved for this epic:

1. WHEN a person registers a project, the service shall fetch it once before it accepts the registration. A project that
   was registered before the service could fetch, and whose repository cannot be fetched, stays in the list, marked "Not
   read yet" with the reason. Its reported runs stay and go on arriving, and no run starts here until a fetch has worked. The
   service tries once when the release with `E01` first starts, and again when someone asks (ruling 92). *Check: an address that nobody can read is refused. `E20` adds private repositories.*
2. WHEN a person names a branch or a tag, the service shall resolve it to a full commit id before the run waits or
   queues (pyforge-pipeline-workbench:AD-15). A request that carries parameter values, which come with `E03`, names a commit that the
   service has already read, and no branch or tag. Only such a commit tells the service which parameters the project
   names as sensitive (`E03`, line 10). The service offers an operation that reads a branch or a tag first and answers
   with the commit. *Check: move the branch after the request; the run uses the old commit. From `E03` on: send a
   request with values that names a branch; the service refuses it and names that operation.*
3. The run engine shall read a project's pipelines and parameters in a container, in the project's own environment.
   *Check: a sample project whose import writes a marker leaves it in the container only.*
4. IF the project directory resolves to a place outside the checkout, THEN the service shall refuse the project.
   *Check: a repository with a link that points outside.*
5. IF the commit holds no supported package lock, THEN the service shall refuse the run and show the command that
   makes one. *Check: a commit without a lock; the shown command makes one that is accepted.*
6. The run engine shall apply these default limits, *proposed*, which an administrator can change for each project: 1
   hour, 2 processors, 4 GB of memory, 10 GB of disk, 256 processes. An administrator can raise the disk limit up to a
   ceiling that the root step of the install sets, 50 GB (*proposed*); a higher ceiling needs that step again (`E22`,
   line 1). The kernel holds the default and the ceiling, also while the run engine is down. Any other disk limit holds
   only if the containment trial finds a way to read what a run uses, and only while the run engine is up
   (pyforge-pipeline-workbench:AD-9). At the process limit the kernel refuses the new process, and the run engine then stops the run
   by the name of that limit. Nothing stops a run at its processor limit: the kernel slows it down, and the time limit
   ends it if it then takes too long (ruling 83). *Check: lower each of these limits for one project and see its run
   stop, the disk limit only if the trial found that way, and the processor limit not at all: that run is slowed down.
   Ask for a disk limit above the ceiling; the service refuses it and names the ceiling.*
7. WHEN a person cancels a run, the run engine shall stop every process of the run within 30 seconds (*proposed*).
   *Check: a run that ignores the stop signal.*
8. Moved to `E20`, line 2.
9. The run engine shall block every host that an administrator has not listed for the project, and name on the run
   page each host that the run could not reach (pyforge-pipeline-workbench:AD-10). *Check: a sample that calls one listed and one unlisted host.*
10. The run engine shall turn off Kedro's own usage reporting, which is [on by
    default](https://docs.kedro.org/en/stable/about/telemetry/), unless an administrator allows it for the project, on
    its settings page, where it is off by default. The project's own `.telemetry` file still decides inside it (ruling
    95). *Check: a run on a network that logs every call.*
11. WHILE a run record is kept, the run engine shall keep the code and the environment that the run used, until an
    administrator removes an environment (pyforge-pipeline-workbench:AD-13). *Check: remove one; the record says so and still opens.*
12. The run engine shall record for each run the time from the moment it leaves the queue to its first node. The
    reference run sets what is acceptable. *Check: the figure stands in the run record; from `E21` on, the administrator
    page shows it too.*
13. WHILE the memory limits of the live runs fill the machine's budget, the run engine shall hold further runs in the
    queue and show why they wait (pyforge-pipeline-workbench:AD-22). *Check: on the reference machine a fourth default run waits and says so.*
14. WHERE an administrator attaches a folder of the host to a project, the run engine shall give it to runs as
    read-only (pyforge-pipeline-workbench:AD-21). *Check: a sample that tries to write there.*
15. IF free disk cannot hold the disk quotas and the log limits (line 18) of all live jobs and of the next one, or the
    service's own disk has less than 10 GB free (*proposed*), THEN the run engine shall start no further run. In the
    second case the store takes no more data either, while logs, states and audit events go on (pyforge-pipeline-workbench:AD-60). A
    job here is each container of the run engine, such as a run, a fetch, a build or a check. A disk limit at or below
    the default counts as the default, and a raised one as the whole ceiling (line 6), so a run with a raised limit
    waits until all of that is free (pyforge-pipeline-workbench:AD-9). *Check: fill each disk in turn; the queued run waits and says
    why, and the log of a live run goes on. Leave room for the default disk limit and not for the ceiling; a run with a
    raised limit waits.*
16. The service shall fetch code only over HTTPS or SSH, from hosts that an administrator listed, and shall refuse to
    run a commit that is on none of the branches that the project lists (ruling 23, pyforge-pipeline-workbench:AD-46). At first the
    list holds the default branch alone. An owner of the project can add a branch and take one off. The rest of this
    rule is in `E05`, line 11, and holds from here on, but for the block of a commit. *Check: a file address, a private
    network address and an unlisted host are each refused. So are a commit on a branch that is not listed, and one whose
    branch an owner took off the list.*
17. From the first offer outside, no release shall change or remove a field of version 1 of the API while that version
    is supported. Before that, a release names each field that it changed. The build shows every change either way
    (pyforge-pipeline-workbench:AD-47). *Check: the build compares the API's description with that of the last release.*
18. IF a run sends the service more log, rows, files or events than its limits allow, THEN the service shall stop the
    run and name the limit. The spine lists the default of each (pyforge-pipeline-workbench:AD-60). *Check: one sample that floods each;
    the service and the other runs go on.*
19. WHERE the project's catalog names a credential that nobody has set, the run engine shall start the run with an
    empty entry for it (pyforge-pipeline-workbench:AD-12). *Check: `seed_gaps`, whose catalog names eight.*
20. The run engine shall name in the run record the version and digest of the client package that it added to the run,
    beside the package lock (pyforge-pipeline-workbench:AD-28). *Check: read both for one run.*
21. IF the memory limit of a requested run is above the whole memory budget of the machine (line 13), THEN the service
    shall refuse the request and name the budget (pyforge-pipeline-workbench:AD-22). *Check: raise one project's memory limit above
    the budget and request a run.*
22. IF the package lock names a package only as source, other than a local package that it names by a path inside the
    commit, THEN the service shall refuse the run and name the package, unless an owner of the project has allowed it
    (pyforge-pipeline-workbench:AD-13). *Check: a lock with one such package, before and after an owner allows it; and the reference
    project's lock, which names its own packages by path and is accepted.*
23. The service shall let an owner of the project change its repository address, and nobody else (ruling 44). Until
    `E05` that is the one account (ruling 29). Line 16 binds the new address too, and the service records the change as
    an audit event. The change needs a sign-in confirmed in the last 10 minutes, on the page and through the API (ruling
    93). A run that is queued then ends as `cancelled` before it starts, with the reason that the address changed, and
    one that is going on is not stopped (ruling 94). What follows stands in other lines: a commit runs again only if a
    listed branch at the new address holds it, from here on (`E05`, line 11); every secret that was entered for the old
    address counts as not set, from release Watch on (`E20`, line 8); and a replay can be refused for it, from release
    Repeat on (`E07`, line 2). *Check: the owner changes the address, and one audit event says who and when. An account
    that may only start runs, and an administrator without a grant on the project, both made by the test suite, try
    through every way in and are refused.*

### E16: Record a run started elsewhere

*Release Run. New: ruling 11's reporting hook.*

- **Capability:** Evidence. **Moves:** OKR-11, OKR-13. **Needs:** `E22`.
- **Delivers:** a run started from a terminal, an agent's tool, a scheduled job or an orchestrator reports itself:
  commit, package lock, parameters, node states, datasets and end. It stands in the same list as the others, marked as
  reported. A job that `kedro-dagster` made reports its end only if it holds a step for it. The reference project's
  Dagster jobs hold none, so each of their runs ends as `lost` (line 5; ruling 39). Even with that step, only a run that
  succeeds reports its end truly: a run that fails sends no end, or a good one. The spine's
  [comparison](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#the-estates-dagster-translation-behind-a-sign-in)
  says why.
- **Done when:** the reference project's runs from a terminal, an agent's tool and its weekly job all stand in one
  list, and a service that is switched off has not stopped or failed any of them. The weekly job is started once by its
  own command on the machine that holds the service. Its runs on GitHub's runner, which reaches no service on another
  machine, stand in no count of OKR-11.

Saved for this epic:

1. The hook shall send nothing until the project has set an address and a token. *Check: a run without them on a
   network that logs every call.*
2. The service shall limit a project's reporting token to reports on that one project. *Check: the token fails to
   read, to start a run and to report on another project.*
3. IF the service does not answer, THEN the hook shall let the pipeline go on, and hold up its end by 5 seconds at
   most (*proposed*). What it has not sent by then is missing: the run page shows the gap, and a run that began and ended
   while the service was down has no record. *Check: stop the service in the middle of a run; compare the exit code and
   the time, and read the gap on the page.*
4. The hook shall send no log text and no error message, because the service cannot know which secrets to mask. It sends
   the type of an error and the node that raised it (pyforge-pipeline-workbench:AD-27). *Check: a sample that prints its own secret and
   fails with it in the message; search the database for it.*
5. IF a reported run is silent for 3 minutes (*proposed*), counted while the service is up, THEN the service shall move
   it to `lost` and show when it was last heard (pyforge-pipeline-workbench:AD-27). *Check: kill the process on the laptop. Stop the
   service for longer than that while a run goes on; the run is not `lost` when the service returns.*
6. WHERE several processes report under one run key, a value that the scheduler sets for the whole run, the service
   shall show one run (pyforge-pipeline-workbench:AD-27). That run is over when every process that was heard has ended or gone silent
   and no new one has started for 3 minutes (line 5). It reads `failed` if any process failed, else `lost` if any went
   silent, else `succeeded`, and its end time is that of the last process. A process that comes later is kept beside the
   closed record (ruling 96). *Check: a pipeline that runs as several processes with a key; without one, each part says
   that it is a part.*
7. The console shall name what it cannot offer for a reported run: no cancel, no log, no isolation. *Check: read the
   page of one reported run.*
8. WHEN a reported commit is in the registered repository, the service shall mark that commit as observed (from `E01`
   on). *Check: report one commit that exists and one that does not.*
9. The service shall accept reports from the client package of its own version and of the version before. *Check: both
   versions report in the release's tests.*
10. The service shall let an owner of a project make, list and end reporting tokens for it. A token is shown once and
    expires after one year at most, and the project keeps it out of its repository. *Check: end a token; the next report
    with it is refused, and each act leaves an audit event.*
11. WHILE a run that reports itself goes on, the hook shall send a sign of life every 30 seconds (*proposed*,
    pyforge-pipeline-workbench:AD-27), whatever its nodes do. *Check: a node that sleeps for 10 minutes; the run stays `running`.*
12. IF a run that the service moved to `lost` reports again, THEN the service shall keep the state and show beside it what
    was reported later, with the times (*proposed*). *Check: cut the connection for 5 minutes and let the run succeed; the
    page says that it was lost and that it later reported success.*
13. WHERE a project names a parameter as sensitive, the hook shall send the parameter's name and not its value
    (*proposed*). *Check: one such parameter; search the database for its value.*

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
3. WHERE an owner marks a dataset as one that adds to its own past, the run engine shall give a run the newest version
   of it that exists when the run leaves the queue. Two runs that write one such dataset never go on at the same time
   (pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-22). *Check: request two runs before the first ends; the dataset then holds what
   both added.*
4. IF a run ends before a node has finished, THEN the store shall keep no version from that node. *Check: kill a run
   while it writes a file.*
5. WHEN a run writes a dataset outside the store, the store shall record its location without any user name, password
   or query part, and mark it as unpinned. *Check: a location that holds all three.*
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
12. WHEN an owner orders a prune of a dataset by count, by age or of one named version, the store shall show what will go,
    then remove the data and keep each ledger row (INV-15, pyforge-pipeline-workbench:AD-34). *Check: the preview names what the prune
    then removes, and nothing else goes.*

### E02: Watch a run as it happens

*Release Watch.*

- **Capability:** Console. **Moves:** OKR-3, OKR-7, OKR-8, OKR-13. **Needs:** runs from `E01`.
- **Delivers:** everyone allowed to see a run, which is one person until `E05`, watches its nodes change state on the
  pipeline graph beside its log, during the run and after it.
- **Done when:** at the reference load, a person who loses the connection and returns has missed no line.

Saved for this epic:

1. WHEN a node starts, saves, succeeds or fails, the console shall show the new state on the graph. *Check: a node
   whose save fails is never shown as done (pyforge-pipeline-workbench:AD-20).*
2. WHEN a browser reconnects, the console shall continue the log after the last line that browser received. *Check:
   cut the connection for a minute; compare the lines with the stored log.*
3. The console shall display a project's own text as text and never as page markup. *Check: a node and a log line that
   hold a script tag.*
4. IF a log passes 100 MB (*proposed*), THEN the run engine shall keep its beginning and its end and mark the cut. A run
   that goes on to print more than 1 GB (*proposed*) is stopped (`E01`, line 18). *Check: one sample that passes each.*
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
    a policy that lets the page load nothing from an outside host (pyforge-pipeline-workbench:AD-52). The policy does not stop the
    page from sending what it shows elsewhere, for example by leading the browser to another address, and the install
    guide says so. *Check: its page fails to read the console's cookie and to load the fonts that it asks an outside
    host for.*
11. The console shall send at most 40 KB of compressed script with a page (*proposed*). *Check: the build measures
    each page.*

### E03: Start a run from a typed form

*Release Watch.*

- **Capability:** Console. **Moves:** OKR-3, OKR-7, OKR-12, OKR-13. **Needs:** runs from `E01`.
- **Delivers:** one page lists every project a person may see. A person who does not write YAML starts a run with
  changed parameters, and finds past runs by project, pipeline, person and state.
- **Done when:** a pipeline that gains a typed parameter shows a new field with no change to the product.

Saved for this epic:

1. The console shall build the form from the parameter types that the pipeline declares: the type hints of its node
   functions, with any limits and description that they carry (pyforge-pipeline-workbench:AD-14). Kedro's
   [inspection API](https://github.com/kedro-org/kedro/blob/main/docs/inspect/inspect-project.md) returns parameter names
   only. What a parameter means is that description or, from `E28` on, a text that a person wrote. *Check: a sample with
   one parameter of each type.*
2. WHERE a parameter declares no type, the console shall infer one from its default value and label it as inferred.
   *Check: the label stands on such a field and on no other.*
3. IF a value breaks a limit that the pipeline declares with the type, such as a range or a list of choices, THEN the
   console shall name the parameter and the limit before the run is queued. *Check: one value out of range; no run is
   made.*
4. WHEN a person starts from a past run, the console shall fill the form with that run's parameters. *Check: compare
   the form with the past run's record.*
5. WHERE a project has several Kedro configurations, the console shall ask which one to use. *Check: a sample with
   two.*
6. IF a value would make the project's catalog differ from what the commit gives, THEN the service shall refuse the
   request. Two differences are allowed: the local path of an entry that has no credential, while it stays inside the
   run's workspace; and a field that an owner of the project has named for this use. An owner cannot name the type or
   the credentials of a dataset (pyforge-pipeline-workbench:AD-16). *Check: one value each for a class, a credential, a query, an
   address, a save option and a path outside the workspace; all are refused. Name a dataset's type, then its
   credentials, as an owner; both are refused.*
7. WHEN a person adds tags to a request, the store shall put them on every version that the run writes. *Check: the page
   of each version shows them; from `E04` on, load a version by its tag.*
8. The console shall open the form at the newest commit that the service has already read, name that commit, and make
   reading a newer one an act of the person. The request carries the commit that the form shows, and no branch name.
   *Check: the form meets Page time (OKR-7) while a newer commit waits; move the branch, and the run still uses the commit
   shown.*
9. The console shall give each run, list and log line an address that opens the same view for anyone who may see it.
   *Check: open three addresses in a second browser; from `E05` on, send three to a second person.*
10. IF a request sets a parameter that the project names as sensitive, THEN the service shall refuse the request and point
    to the project's secrets (`E20`) (*proposed*). *Check: one such parameter; its value is stored nowhere.*

### E20: Use a project's secrets

*Release Watch. New: split from `E01`.*

- **Capability:** Run engine. **Moves:** OKR-10, OKR-12. **Needs:** `E01`.
- **Delivers:** a project owner saves the credential that fetches a private repository, and those that its pipelines
  need. A run gets them as Kedro credentials, with no file in the checkout. Nobody can read one back.
- **Done when:** a private repository registers with a key made for it alone, and a pipeline that needs a token runs
  while the token stands in no image, log or page.
- **Until `E05`:** nobody can block a single commit. A commit that was fetched before a force-push took it off its
  branch can still run, and it gets the project's secrets, while that branch is listed. The one account (ruling 29) can
  only take the whole branch off the list (`E01`, line 16). That holds although secrets arrive here, in release Watch,
  and the block comes one release later (`E05`, line 14; ruling 42).

Saved for this epic:

1. The service shall fetch each private repository with that project's own credential (pyforge-pipeline-workbench:AD-46). *Check: remove one
   credential; its project fails to fetch and the others do not.*
2. WHEN a project owner saves a secret, the service shall give it only to that project's runs. *Check: a run of
   another project that asks for it by name.*
3. The run engine shall give each secret to Kedro under the name that the project's catalog uses (pyforge-pipeline-workbench:AD-12). *Check: a
   catalog entry that needs one loads with no change.*
4. WHEN the catalog names a credential that nobody has set, the run engine shall name it in the run record. *Check: a
   sample with one unset credential.*
5. The service shall encrypt every stored secret with a key that the web process does not hold (pyforge-pipeline-workbench:AD-12). *Check: read
   the secret with the web process's own access; it stays closed.*
6. IF a secret is shorter than 8 characters, THEN the service shall refuse it, because masking goes by value. *Check:
   a secret of 7.*
7. The service shall give no secret to a container that only reads, builds or draws a project. *Check: a sample that
   puts its secrets into its own pipeline description.*
8. WHEN the repository address of a project changes, the service shall treat every secret that was entered for the old
   address as not set, until an owner enters it again (pyforge-pipeline-workbench:AD-12). *Check: change the address. If the
   repository is private, enter the credential that fetches it. Start a run; its record names each other secret that is
   missing (line 4). Enter one of them; the next run gets it.*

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
   moment (pyforge-pipeline-workbench:AD-25). *Check: the test suite takes the grant away; the next start is refused and listed.*
3. IF three starts in a row are refused for a cause that only a person can remove, such as a grant that ended, THEN the
   service shall pause the timer and show the reason on the project's page. A cause that can pass, such as a git host or
   an identity provider that does not answer, makes a missed time and pauses nothing. *Check: three refused starts after a
   lost grant, then none; three while the git host is off, then one that starts; from `E05` on, the same with the provider.*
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
2. The installer shall leave live runs going during an upgrade (pyforge-pipeline-workbench:AD-55). *Check: upgrade during a 30-minute run; it
   ends with a complete log.*
3. WHEN an administrator restores a backup, the service shall move each run that was live in it to `lost`. *Check:
   back up during a run, then restore.*
4. IF the database, a git host or the identity provider does not answer, THEN the console shall name the part that is
   down and what still works. *Check: stop each in turn.*
5. The console shall show an administrator the disk that environments, kept files, rows and logs use, and the day on
   which each disk will be full at the rate of the last 30 days (pyforge-pipeline-workbench:AD-65). *Check: compare it with the
   machine's own figures.*
6. The console shall show an administrator what this install can measure about itself: page time, log delay, time to the
   first node, time to a true state, and replays that matched. *Check: compare the page with one load test.*
7. The console shall show an administrator the time of the last backup and of the last tested restore. *Check: both
   change after each act.*
8. The installer shall encrypt each backup to a recovery key, and show that key's private half once without keeping it
   (pyforge-pipeline-workbench:AD-55). *Check: open a backup without the key; nothing in it can be read.*
9. WHERE an administrator has named a place for backups, the product shall make one each day (*proposed*), so that a
   restore loses one day at most. The console warns while no place is named, or while it lies on the service's own disk.
   *Check: a simulated week; then lose the machine and restore.*
10. WHEN an administrator restores the last backup on a clean reference machine, the service shall answer again within 4
    hours (*proposed*). *Check: a timed rehearsal, each release.*

### E04: Keep every dataset version

*Release Repeat. Narrower than before: it keeps the rows, under the ledger that `E19` opened.*

- **Capability:** Store. **Moves:** OKR-4. **Needs:** the ledger from `E19`.
- **Delivers:** a dataset that a project sends to the store gets its rows kept in PostgreSQL as JSONB, one version for
  each run. The project adds one entry to its own Kedro catalog for it. A project loads any past version it kept. A
  run outside the product may load with a token, and may not save (ruling 12).
- **Done when:** a mixed-type table of 100,000 rows (*proposed*; the store trial sets the size) comes back with the same
  values, row order, column names and types; an empty table is a version with zero rows; and a laptop run that would save
  stops before its first node.

The storage specification has eight requirements. The spine says
[what becomes of each](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-the-storage-specification-becomes);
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
    replays out (storage requirement 5, pyforge-pipeline-workbench:AD-32). *Check: ten test runs and a replay remove no production version.*
12. The store shall serve every process of a run under Kedro's sequential, thread and parallel runners, with no
    database login in the run (storage requirement 7, pyforge-pipeline-workbench:AD-30). *Check: one sample under all three gives one digest.*
13. The store's command line shall list the versions of a dataset and order their prune (storage requirement 8). The prune
    itself, with its preview, moved to `E19`, line 12, and covers rows from this epic on. *Check: list and prune from the
    command line, on files and on rows.*
14. WHEN a node saves one dataset in several parts, as a Kedro generator node does, the store shall record one version
    for the run. *Check: ten parts, one ledger row.*
15. The store shall warn above one dataset size and refuse above another; the store trial sets both, from 10,000,
    100,000 and 1,000,000 rows. The refusal names one next act: keep the dataset as a file (`E19`). *Check: one save on
    each side of each size.*
16. The store shall compute a version's digest from its columns, its values and their order, in the same way for every
    backend (pyforge-pipeline-workbench:AD-33). *Check: one table saved whole and in ten parts has one digest; from `E15` on, so has one
    table in both backends.*
17. IF a run outside the product has a store dataset among its outputs, THEN the client package shall stop the run
    before its first node (pyforge-pipeline-workbench:AD-29). *Check: a laptop run; the message names the dataset.*
18. WHEN a node loads a dataset that the same run wrote, the store shall return that run's own version. *Check: a
    first run with no older version, and a run with an older one present.*
19. The store shall take as latest the newest held version from a run here that succeeded and is not a replay, or from
    an upload (pyforge-pipeline-workbench:AD-32). *Check: a failed run, a replay and an upload in turn.*

### E05: Give each person the access they need

*Release Repeat. The one local account is in `E22` (ruling 29).*

- **Capability:** Access. **Moves:** OKR-2. **Needs:** projects from `E22`, datasets from `E04`.
- **Delivers:** an administrator connects the team's identity provider, and grants the right to register projects to
  named people or groups. A project owner decides who may see a project, run it, or manage it, and which other
  projects may read its datasets. Scripts and orchestrators use the API with a token.
- **Done when:** a person moved out of a group at the provider loses the matching access within the time in line 5,
  with no act in the product.

Saved for this epic:

1. WHERE an identity provider is configured, the service shall accept sign-in only through it, except for one recovery
   administrator, whose account is the one that `E22` made. *Check: that account signs in, and no other does without the
   provider.*
2. Moved to `E22`, line 5.
3. Moved to `E22`, line 6.
4. The service shall offer three project roles, *proposed*. A viewer sees; a runner also starts runs and cancels their
   own; an owner also cancels any run, sets timers, saves secrets, gives grants, keeps the list of branches (`E01`, line
   16), changes the repository address (`E01`, line 23) and blocks a commit (line 14). Whoever may see a dataset may
   export it. `E09` adds approver. *Check: each act is tried in each role.*
5. The service shall read a person's groups from the provider again on the first request after 5 minutes (*proposed*,
   pyforge-pipeline-workbench:AD-43). *Check: move a person out of a group and wait.*
6. Moved to `E22`, line 14, for the tokens of a person. The same limits bind a token that a project holds. *Check: a
   project's token that asks for more, and one that has expired.*
7. IF the provider does not confirm a person, THEN the service shall refuse that person until it does. *Check: switch
   the provider off; runs go on and people are refused.*
8. WHEN a person loses a grant, the service shall close that person's open live pages within 60 seconds (*proposed*).
   *Check: take a grant away while its holder watches a run.*
9. The service shall give one and the same answer for a thing that does not exist and a thing that a person may not
   see. *Check: compare the two answers.*
10. The service shall let a person register a project only while an administrator grants that right to the person or
    to one of their groups (ruling 23). *Check: a new account has no such right; take it from a group and try again.*
11. IF a commit is on none of the branches that the project lists, THEN the service shall refuse to run it (ruling 23).
    This line holds from `E01` on (`E01`, line 16), but for the block of a commit, which comes with this epic. A commit
    that the service once fetched from a listed branch counts while that branch stays on the list and no owner has
    blocked the commit (line 14), so a replay still works after the branch has moved (pyforge-pipeline-workbench:AD-46).
    After a new repository address, a commit runs again, in a replay too, only if a listed branch at that address holds
    it (pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-61). *Check: a commit on a branch of the runner's own, from the page, the
    API and a timer; then a replay after a force-push, one after its branch has left the list, and one after a new
    address whose branches do not hold the commit.*
12. The service shall limit each person and each token to 60 run requests an hour (*proposed*). *Check: the 61st is
    refused, and the answer says when to try again.*
13. The service shall record each grant that is given or taken away as an audit event. *Check: one event for each act, with
    who and when.*
14. WHEN an owner of a project blocks one of its commits by the commit's id, the service shall refuse every new run of
    that commit, a replay and a timer's run included, until an owner lifts the block (ruling 42, pyforge-pipeline-workbench:AD-46). A
    run of the commit that is `queued` or `waiting` ends as `cancelled`, and one that is going on is not stopped. The
    block reaches neither the commits built on the blocked one nor the versions that it already wrote. A later run still
    loads such a version, so the owner prunes it (`E19`, line 12). The service records the block and its lifting as
    audit events. *Check: block a commit while one run of it goes on and another is `queued`; the first goes on and the
    second is cancelled. Ask for the commit from the page, the API, a timer and a replay; each is refused. Lift the
    block and ask again.*

### E07: Replay a run and see what changed

*Release Repeat.*

- **Capability:** Run engine. **Moves:** OKR-4, OKR-13. **Needs:** the ledger from `E19` and `E04`, and `E05`.
- **Delivers:** a person starts a finished run again with the same ingredients, where they are still kept, and sees
  whether the result matches. The same comparison works for any two runs. It is how a replay is judged, so the two are one
  epic.
- **Done when:** a replay of a deterministic pipeline reports every output as equal, although newer versions of its
  inputs exist, and a second run with one changed parameter names that parameter and the outputs that differ.

Saved for this epic:

1. WHEN a person replays a run, the run engine shall start a new run with the same commit, package lock, parameters
   and ledger versions as inputs, those that were fixed when the original left the queue included (INV-2). *Check: write a
   newer version of each input first (pyforge-pipeline-workbench:AD-19).*
2. IF a stored input has been pruned, the branch of the commit has left the project's list, no listed branch at a new
   repository address holds the commit (both `E05`, line 11), or an owner has blocked the commit (`E05`, line 14), THEN
   the service shall refuse the replay and name the cause. *Check: prune one input; take one branch off the list; give
   the project an address whose branches do not hold the commit; block one commit.*
3. IF an input was unpinned, THEN the service shall name that input before the replay starts. *Check: a run with one.*
4. The service shall report each output in the comparison as equal, as different with the changes in rows and columns,
   or as not comparable with the reason. *Check: one output of each kind.*
5. The store shall leave the versions of a replay out of "latest", out of the last N and, from `E13` on, out of the views
   that reporting tools read (pyforge-pipeline-workbench:AD-32). *Check: replay an old run; the next ordinary run still reads the newest
   version.*
6. WHERE a pipeline writes outside the store, the console shall name each target and ask before the replay starts.
   *Check: a sample that writes to an outside address.*
7. WHERE an input was unpinned, the service shall say in the comparison whether its fingerprint differs from the
   original's. *Check: change an outside file between the two runs.*
8. IF the environment of the original was removed and built again, THEN the service shall say so in the comparison
   (pyforge-pipeline-workbench:AD-13). *Check: delete the environment and the package cache, then replay.*
9. The console shall say beside every replay that it repeats the ingredients and not necessarily the result. *Check:
   read the page before a replay and the page after one.*
10. WHEN a run reads a file outside the store, the run engine shall add the file's **fingerprint** to the run record: a
    digest that the run itself reports, of a file that the store does not keep. *Check: change the file; the next record
    holds another fingerprint.*

### E17: See and switch the parts

*Release Repeat. New: ruling 15, at the pace that ruling 24 sets: seams first. Its page is held (ruling 28).*

- **Capability:** Parts. **Moves:** OKR-13, once the page ships. **Needs:** `E04`, `E18`.
- **Delivers:** each of the six [extension points](#extension-points) is one clear seam in the code. Four are interfaces
  with a test suite each, and two are acts that the core already has (pyforge-pipeline-workbench:AD-7). Each part behind one has a flag,
  and an administrator lists the parts and turns one on or off on the command line. The console page that does the same,
  and says what each part changes, is held until the first part that a team chooses (ruling 28), and is built with that
  part. In the recommended order that is the agent door (`E10`, release Ask).
- **Done when:** with each flag off in turn, the acts of that part are refused, the rest of the product passes its
  tests, and the console shows no sign of the part.

Saved for this epic:

1. The service shall reach each part only through its extension point. *Check: a build rule refuses code that goes
   round one.*
2. Held with the page (ruling 28), and back with the first part that a team chooses: WHEN an administrator turns a part
   off, the service shall first name the projects that depend on it. *Check: two projects that keep rows in PostgreSQL.*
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
  gave fresh digests, or signed with another key.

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
6. Held until a registered project logs to MLflow: WHERE a project uses MLflow, the run engine shall add the MLflow run id
   to the run record. *Check: a sample that logs to MLflow.*
7. The service shall say in the bundle whether the project asked for an approval. Until `E09` no project can, and the
   bundle says that; `E09` adds the approver's name. *Check: one bundle.*
8. The service shall sign each bundle with a key that the install made (pyforge-pipeline-workbench:AD-50). *Check: the check in "Done when".*
9. The service shall say on the bundle's first page what was only reported, what was unpinned, and what the bundle
   does not prove. *Check: a run with one of each.*
10. Moved to `E07`, line 10.
11. The service shall show the public half of its signing key, and the key's fingerprint, to every signed-in person. The
    bundle's first page tells the reader to get the fingerprint from the install or its administrator, and not from the
    bundle. *Check: a bundle signed with another key fails against that fingerprint.*
12. WHEN an administrator replaces the signing key, the service shall keep each former public key with the dates of its use
    and with the reason, retired or lost (*proposed*). *Check: a bundle signed before the change still passes, and one
    signed with a lost key is named as doubtful.*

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
9. Each release shall pass its tests with the oldest Kedro release it supports and with the newest 1.x (pyforge-pipeline-workbench:AD-57).
   *Check: the published table of tested versions.*
10. Each release shall carry in its archive everything that the service needs at run time, extensions of its database
    engines included. *Check: the full test suite with the network blocked.*
11. Each release shall be signed with one release key, whose fingerprint the product publishes apart from the archive.
    *Check: a person who follows the guide refuses an archive that is signed with another key.*
12. WHEN an administrator asks for it on an install that has internet, the service shall pack the environment of a
    registered project into one file, which line 3 then loads. *Check: pack on one machine; load and run on one without
    internet.*

### After the first release

The eighteen epics below are kept thin until someone takes one up. Each says what brings it in. Their numbered lines are
notes for whoever does: that epic's own document may change or drop any of them.

### E09: Approve a run before it starts

*Release Ask. Brought in by: the first release in use, with agents that start runs.*

- **Capabilities:** Access, Evidence. **Moves:** OKR-6. **Needs:** `E05`, `E08`.
- **Delivers:** a project owner decides which runs wait for approval, and an approver sees what will run, and what
  differs from the last run, before saying yes.
- **Done when:** a run in such a project cannot start without an approval, and its bundle names the approver.

Saved for this epic:

1. IF anything in a request changes after an approval, THEN the service shall treat it as a new request with no
   approval (pyforge-pipeline-workbench:AD-15). *Check: change the commit, lock, parameters and an input version in turn.*
2. IF the requester is the approver, THEN the service shall refuse the approval, unless the project owner has allowed
   it. The requester includes the person that an agent or a timer acts for. *Check: a person approves a request of
   their own agent.*
3. WHERE a project asks for approval, the service shall hold each run that a timer starts for one too. *Check: a timer
   in such a project.*
4. WHERE a run reads a dataset whose version is fixed only when the run leaves the queue (INV-2), the service shall name
   that dataset to the approver and say that the approval does not cover its version. *Check: a request for a pipeline that
   adds to its own past.*

### E10: Let an agent work through the same door

*Release Ask. Brought in by: `E09` done.*

- **Capability:** Agent door. **Moves:** OKR-9. **Needs:** `E07`, `E09`. It
  brings the held page of `E17`, if no other part has (ruling 28).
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
2. WHEN an agent requests a run, through the agent door or with its own credential at the API, the service shall hold the
   run for approval, unless the project owner has turned that off for the pipeline. *Check: one pipeline of each kind, by
   each way in.*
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
9. The service shall give each agent a credential of its own. An agent that holds its person's API token counts as that
   person, so the hold of line 2 does not reach it, and the guide says so. *Check: a run asked for with the agent's own
   credential waits; read the guide.*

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
4. The run engine shall make each export in a container with no network and no project code (pyforge-pipeline-workbench:AD-49). *Check: an
   exporter that calls out.*
5. The exporter shall give each slide a title of its own and each picture a text alternative. *Check: the office
   program's own accessibility checker. The estate's slide library documents no property for the text alternative, so
   test that first.*

### E28: Read a project page that nobody wrote

*Release Show. New: ruling 16. Brought in by: the first release in use. Its facts are already in the record.*

- **Capability:** Meaning. **Moves:** OKR-7, OKR-9. **Needs:** `E03`, `E04`.
- **Delivers:** every project has a page with its pipelines, its parameters and what they mean, its datasets and their
  columns, and how each has changed. It is read from stored facts when someone opens it (pyforge-pipeline-workbench:AD-53).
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

1. The service shall draw the path from the ledger alone (pyforge-pipeline-workbench:AD-37). *Check: a run that reports a false input; the step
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
  (pyforge-pipeline-workbench:AD-70).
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
  result on a dashboard. Kedro's and Vizro's tools stay on the agent's side and hold no right in the product (pyforge-pipeline-workbench:AD-48).
- **Done when:** one agent completes that path on the reference project from a written request, and the only acts by a
  person are the merge and the approval. The research found no published path that joins an agent's writing of a pipeline
  to a governed run of it.
- **Known before the start:** on 2026-12-24 the newest `kedro-mcp` did not import beside the newest `fastmcp`
  ([library catalog](../../../../../../docs/reference/library-llms-full.md)).

Saved for this epic:

1. The product shall write no token and no person's own address into the settings. *Check: a scan of the project's
   files.*
2. Each release shall complete the path with the two agent clients of `E10`. *Check: the scripted trial.*

### E33: Learn the product from a public site

*Release Show. New: on 2026-12-24 the operator asked that documentation be part of the plan. Brought in by: the first
public release.*

- **Capability:** Install. **Moves:** OKR-2. **Needs:** `E06`, and two
  [decisions](#deferred-decisions-and-risks): the name, and the road to the public.
- **Delivers:** a person or an agent who has never seen the product reads, at one public address, what it does and does
  not do, how to install it and make a first run, what its main words mean, how to operate it, what isolation does not
  protect against, and what each release changed. The site is static pages, built from the product's folder and
  published on GitHub Pages (*proposed*) or any other static host.
- **Done when:** a person who did not build the product starts at the landing page and finishes a sample run with the
  site alone; and an agent that gets only the address of `llms.txt` says what isolation does not protect against, and
  names the page that says so.
- **Why Show:** its readers were not there when the work was done, like those of the rest of this release. It also has to
  stand before the epics that an outside team brings in, such as `E24` and `E11`.
- **Beside other epics:** `E28` is a page that an install makes about one project, for people with a grant; this site
  is about the product, for anyone, and holds nothing of any project. `E06` ships the guides inside each release, and
  the site publishes the same text. The estate's own pages, deck and poster belong to herald, its work area
  for documents and decks.

Saved for this epic:

1. The build shall make the whole site from files in the product's folder, as static pages that need no service behind
   them. *Check: serve the built pages from a plain file server; every page opens.*
2. The site shall have a page for each of these: installation; the first run; the concepts (run, receipt, replay, the
   store, roles); the operations reference (commands, settings, limits, backup, upgrade); and what isolation does not
   protect against. *Check: the build finds every command and setting of the release in the reference.*
3. The landing page shall say in plain words what the product does and what it does not do, and promise no more than
   [the three words](#problem-and-users) do. *Check: a reader who is new to the product names two things that it does
   not do; the check of INV-18 reads the site too.*
4. The site shall say on every page that Kedro is a mark of LF Projects, and that the product is not affiliated with or
   endorsed by LF Projects or the Kedro project, as the
   [stress test](../prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md) words it. INV-21 already keeps the mark out of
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

*Release Leave nothing. New: rulings 17 and 21. Brought in by: `E27` with one file format; a live dashboard also needs
`E25`.*

- **Capability:** Run engine. **Moves:** OKR-12. **Needs:** `E18`, `E25`, `E27`, and the DuckLake spike of `E15`.
- **Delivers:** an owner marks a pipeline as one that keeps no data. A person sets its conditions and runs it, now or
  on a timer. It reads its sources and works in a **private lake**: DuckLake in one folder, with Parquet files and a DuckDB
  file that lists them, which only the store opens and which lives as long as the session (pyforge-pipeline-workbench:AD-67). It ends in
  a dashboard, a deck or a workbook. Then the working data is gone. The product holds the code, the settings and a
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
7. The service shall delete the log of such a run with its session (pyforge-pipeline-workbench:AD-41). *Check: search the database for a line of
   it.*
8. The console shall say, before the first run, that "removed" does not cover disk blocks, a host's own snapshots or a
   file that somebody took. *Check: read the page.*

### E23: Run a pipeline in Dagster

*Release Hand over. New: ruling 15. Brought in by: the estate starts its Dagster daemon.*

- **Capability:** Parts. **Moves:** OKR-11, OKR-12. **Needs:** `E16`, `E17`, `E18`.
- **Delivers:** a project owner picks Dagster as the place where the project's runs execute. The product checks the
  permission and fixes the request as always. Dagster then executes the whole run, and the hook reports it (pyforge-pipeline-workbench:AD-26).
- **Done when:** a run asked for on a page executes in Dagster, its record names each guarantee that Dagster does not
  give, and a timer that was handed over starts its pipeline once each time and never twice.

Saved for this epic:

1. WHEN an owner hands a timer over, the service shall keep firing it until the orchestrator confirms its own schedule
   (pyforge-pipeline-workbench:AD-26). *Check: a hand-over that fails; no start is lost and none is doubled.*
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
5. The service shall give each reader a database role that sees published views and nothing else (pyforge-pipeline-workbench:AD-36). *Check: that
   role tries to read the store's own tables.*
6. WHEN a grant ends, the store shall refuse that reader's next query. *Check: end one while the tool is connected.*

### E30: Say what the data means

*Release Grow. New: ruling 16. Brought in by: a second person or an agent asks what a column means, and `E28` has no
answer.*

- **Capability:** Meaning. **Moves:** OKR-9. **Needs:** `E05`, `E28`.
- **Delivers:** an owner, a description and a classification for a dataset and its columns, and a glossary of the
  team's terms with how they relate. An agent may propose any of them; a person accepts, and the record names both
  (pyforge-pipeline-workbench:AD-38). The description of a dataset leaves as an Open Data Contract Standard file, which DataHub and OpenMetadata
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
  the product's own parts pass, and an administrator installs it (pyforge-pipeline-workbench:AD-71).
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

## Alternatives considered

What else was possible, and why it is not the plan. "Ruled" means that the operator chose, with the number of the ruling
in the Dream; the trade-off beside it is the one that the Dream, the
[stress test](../prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md) or the spine states. "Rejected by author" is a call
of this document or of the draft spine, and the operator can overturn it. Two options were weighed again (ruling 37),
and rulings 39 and 40 settle them. Choices between single components, such as the
queue or the live page's stream, stand in the spine's own
[Alternatives considered](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#alternatives-considered),
each with what it beat and what it costs.

### The shape of the product

| Option | What speaks for it | Why it is not the plan |
|---|---|---|
| **Record first**: ship the hook and the receipt, then the run button | It reaches teams whose jobs run in Databricks or Airflow, and it puts no code execution in the first release | Ruled (11): both ship together. Record first gives up the approval before a run, which the stress test calls half of the promise; in this plan the approval itself comes later, with `E09`. It stays the way back: if a run cannot be isolated on one machine, the record ships alone ([stop rules](#settled-since-the-first-draft)) |
| **A console over Airflow, Argo or Dagster**, with Kedro's translators | They already schedule, retry and execute. Airflow and Argo include sign-in and roles at no charge | Rejected by author: the translators for Dagster and Airflow carry no commit, no package lock and no input versions. In Dagster a launch can change the parameter values of a step, but a catalog entry that a parameter fills does not follow. A run there cannot keep this document's isolation, limits or fixed environment, so its record can only repeat what it was told (pyforge-pipeline-workbench:AD-26). A team whose orchestrator already gives it enough does not need this product. The orchestrators come later, as places where a run executes (`E23`, `E24`) |
| **The estate's own Dagster translation, put behind a sign-in** | It exists, with twelve schedules | Ruled (39, after 37): the plan stays. In the place of the run engine, the translation gives a run no isolation, no limit that works, no fixed commit or package lock and no older version to replay. Access could not be limited to one project, and another team would need Dagster and a translation of its own. Put before the run engine, it brings a page sooner and two more services to keep up, and the run engine is built all the same. The estate may start its Dagster for its own use meanwhile, and the hook records those runs (`E16`). The spine holds the [comparison](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#the-estates-dagster-translation-behind-a-sign-in) |
| **The console inside Kedro's server or Kedro-Viz** | That is where Kedro's users are | Ruled (32), for the server: not while Kedro calls it experimental. It serves one project for each process and leaves sign-in, queues and run history to others ([serving guide](https://docs.kedro.org/en/stable/extend/serving/)). Rejected by author, for Kedro-Viz: a maintainer wrote in 2024 that running pipelines there was [not the product vision](https://github.com/kedro-org/kedro-viz/issues/1753). Findings and fixes still go upstream, and the console stops if Kedro ships one with sign-in and history (stop rules) |
| **An extension of the estate's platform host** | It already has sign-in, supervised runs with a ceiling for each caller, and an agent endpoint | Ruled (31): the product stands alone, so that an outside team can install it without the estate's platform (pyforge-pipeline-workbench:AD-1). What the host already has is built a second time |

### How a run is isolated

| Option | What speaks for it | Why it is not the plan |
|---|---|---|
| **A process of its own for each run**, without a container | A start without the time that a container costs, which nobody has measured yet | Ruled (10): project code is untrusted, and each run gets a container. Processes of one account can read each other's keys and files (pyforge-pipeline-workbench:AD-59) |
| **Docker** | Kedro teams already deploy to it | Rejected by author: its daemon runs as root, and Podman needs none (pyforge-pipeline-workbench:AD-8) |
| **A virtual machine for each run** | By general knowledge, a flaw in the kernel that a run sees would not be enough to get out | Ruled (40, after 37): a container for each run, as ruling 10 has it. Nobody has measured how long a virtual machine takes to start, how many fit in memory, or whether they can share one copy of a 2.1 GB environment. Also by general knowledge, the host must support virtual machines, and the one connection out of a run needs another channel. No tool for it has been chosen or tried here. Project code could still send data to a listed host. A virtual machine stays the last fallback for one row of the containment trial, a run that can reach another run. The spine holds the [comparison](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#a-virtual-machine-for-each-run) |

### Where data is kept

| Option | What speaks for it | Why it is not the plan |
|---|---|---|
| **Files only** | The reference project reads and writes files, and none of its datasets needs rows | Ruled (27, after 6, 11 and 19): rows as JSONB stay in the first release, with the cost known |
| **One typed table for each dataset** | Less space and exact types: in one published test the JSONB table was 2.7 times the size of the typed one | Ruled (6): the operator's storage specification asks that no table changes when a dataset changes shape (storage requirement 1). The store trial measures what that costs |
| **DuckLake first** | Its column files suit large tables, and a dataset that outgrows JSONB goes there in the end | Ruled (6, 20): JSONB first, so that a team needs no second storage system to start. No Kedro integration for DuckLake was found, and nobody has tried it here (`E15`) |
| **Plain Parquet files under the ledger, in place of DuckLake** | No catalog beside the ledger | Ruled (20). DuckDB reads such files, but no catalog ties them together as the tables of the ledger |

What the hook sends was a choice too, and it is ruled (50): small events of the product's own, which the service turns
into OpenLineage for others (pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-37). OpenLineage events were the other option. The
reference project already has a hook that can send them, but they would need extra fields for commit, package lock,
parameters and the sign of life. The price is a second event format to keep.

### Improvements put off until a measurement asks for them

| Improvement | What it costs | What brings it in |
|---|---|---|
| The hook keeps unsent reports on disk and sends them later | Parameter values on a laptop's disk, a second way for a record to change after it closed, and nothing gained on a job machine that is thrown away | Runs on record (OKR-11) stays under Good because the service was down |
| The service reads each new commit of a listed branch before anyone opens the form | Project code builds with nobody asking, and builds compete with runs for memory and disk | Watched sessions show people who wait for a commit to be read |
| A built environment is a cache: the least used goes first and is built again for a replay | A replay waits for a build, and gets an image with another digest | The disk forecast (`E21`, line 5) says that environments will fill the disk within a year (*proposed*) |

## Deferred decisions and risks

### Decisions someone must take

The last column says when each one is needed. "Dream 3" means question 3 of the Dream's
[open questions](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#open-questions-for-the-spec).

| Decision | Recommendation | What it costs | Who decides | Needed before |
|---|---|---|---|---|
| **OKR bands, and the disk of the reference machine** (ruling 35) | Agree or change each of the 42 values above, and the 8 weeks at Good, once its figure has been measured. Set the disk size from what the reference run used | Until then every release is graded against a proposal | Operator | A band: the first release that is graded by it (*proposed*). The disk: the end of the reference run |
| **The size above which Run is cut** (ruling 36) | The operator sets it together with the estimate for Run, in Story 174.30 (ruling 107). Until then `E19` moves to Watch if Run runs late | No size is written, so until then nobody can say that Run has grown too large | Operator | The rest of Run, once both trials have been read |
| **Can the run engine read how much disk a run uses?** (`E01`, line 6; pyforge-pipeline-workbench:AD-9) | None: the containment trial answers it, and Story 174.30 writes the answer here (ruling 84). Until then only the default and the ceiling hold | If it cannot, only the default and the ceiling limit the disk, and a project's limit below the default, or between the two, does not hold. A run that fills its disk then gets a write error, and ends as `failed`, not as `stopped` as the [run states](#shared-nouns-and-seams) say, unless its code catches the error | The containment trial. The product manager then writes its answer into `E01`, line 6 and the run states | The rest of Run, once both trials have been read |
| **Name** (rest of Dream 2) | The names are chosen: `pyforge-pipeline-workbench`, and `pyforge-pipeline-workbench-client` for the client's package (rulings 65 to 68 and 71; a row [below](#settled-since-the-first-draft)). One thing is left. Clear the name with a trademark search; no register has been searched | A late change renames packages, commands and tables | Operator | Before release Run publishes anything (rulings 70 and 111). It holds Story 178.16 alone |
| **The look, a second time** (ruling 47) | Build the first pages in the design's one direction, as ruled, and look again at the first real page of `E16`, that of Story 177.5, as that Story's closing act (ruling 91) | More pages wait for that look | Operator, a second time | The pages that follow the first real page of `E16` |
| **What if a container costs too much?** | Accept ruling 10 up to 60 seconds before the first node. Over that, it goes back to the operator | Short runs feel slow | Operator, after the reference run | `E01` |
| **Licences of what the archive brings** | Decided by the operator: libraries that the product's code imports have a permissive licence, the LGPL or the MPL; separate programs beside it, such as PostgreSQL and the tools of a base image, have any open-source licence; all of them are listed, each with its licence's text, as those licences ask (ruling 116; the texts are the lead session's reading). Counsel has not read this | A library under another licence is replaced, or waits | Operator; counsel, before an outside team is offered the product | Story 175.14 builds the check |
| **Address for pages that a project controls** | A host name of its own for Kedro-Viz and dashboards. The spine now requires one (pyforge-pipeline-workbench:AD-52), as the design asked, because cookies are scoped by host and not by port | One more name in the install | Architect | `E02` |
| **Who uses the rows first** | Move one small dataset of the reference project to the store, so that `E04` has a real user | One change in a catalog that works today | Keeper of the reference project | `E04` |
| **Personal data beside a lasting record** (ruling 38) | The operator takes this for the estate's own use, and counsel reads the rule (ruling 99). Prune rows and files on request, which `E19`, line 12 carries, and let an administrator blank a named value in a parameter, a name or a log, leaving an audit event that says so. The blanking becomes a Story of its own, built before anyone outside the estate is offered the product. No epic carries it yet, here or in the spine. The spine leaves room for it in each record from release Run on (pyforge-pipeline-workbench:AD-50). Until counsel has answered, release Run ships kept files and says that no personal data may be put in (ruling 112): beside the upload, in the guide and in the notes of the release | A record with a gap that explains itself | Operator, with counsel | Before any outside team. It stops no Story of release Run (ruling 112) |
| **Refresh tokens** | Ask the estate's provider to issue them (pyforge-pipeline-workbench:AD-43) | Without them, a sign-in ends after minutes | Steward | `E05` |
| **Tamper evidence** | A signed bundle and a chained audit log (pyforge-pipeline-workbench:AD-45, pyforge-pipeline-workbench:AD-50). An outside witness, or a rule such as the DORA logging standard, waits for a team that must meet one | Whoever holds the signing key or the database can still change the record | Operator, with counsel | An outside team in a regulated trade |
| **Outside evidence** | Ten interviews and three named teams before anyone is offered the product. Ruling 14 puts this off and does not answer it | About six weeks | Operator | The end of Repeat |
| **Second maintainer** | Two people who can merge and release, and a written support promise, before anyone is offered the product. Without them, publish it as a worked example | Someone's time | Operator | The first offer outside |
| **A design against a part of the service that somebody has taken over** (ruling 41) | None yet. The first release has no such design, and the spine lists [what it does not protect against](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-this-design-does-not-protect-against) | Without one, assume that whoever takes over the web process, the store, the account for runs or the database gets the secrets of every project that runs afterwards, and can falsify a record. With one, a design that nobody has yet: two drafts failed their [review](../reviews/review-egm-staged-2026-12-24.md) | Operator, a second time | The first offer outside |
| **Road to the public** (Dream 3) | The public source is this repository until the cutover, and the product gets no repository of its own (rulings 60 and 63). The code is public from its first commit here (ruling 57). Two points stay open. No ruling says where outside changes are taken. After the cutover the public source needs a place, because the foundry is private: the operator decides on it before the root of record moves (ruling 63). Where people report a security problem is ruled (72; a row [below](#settled-since-the-first-draft)) | Someone must read the security reports and answer within 14 days (ruling 72) | Operator | The place after the cutover: before the root of record moves to the foundry. Outside changes: before the first one is taken |
| **What comes after the first release** | Ask, Show, Leave nothing, Hand over, Grow, Start | Dagster waits, though ruling 15 names it | Operator | The end of Prove |
| **How far to depend on Vizro** | As one plug-in that the core never imports, in the version that a project's own lock holds. Its maintainers said in October 2026 that they are [reducing public work](https://github.com/mckinsey/vizro/issues/1157#issuecomment-6341131313) | A saved picture and an export must do where a dashboard would (`E19`, line 7) | Operator | `E25` |
| **How much meaning to keep here** | Owner, description, classification and terms for what the ledger holds. Send them on where a team has a catalogue, and rebuild none | A company-wide glossary stays elsewhere | Operator | `E30` |
| **What a receipt may say about data that was not kept** (Dream 14) | Columns, types, row count and a fingerprint that only this install can check. An owner may choose the name alone (pyforge-pipeline-workbench:AD-41) | A count or a column name can itself be telling | Operator | `E31` |
| **Who may fetch from the tray** | Anyone who may see the project, until it is deleted, as the design has it. The spine now agrees (pyforge-pipeline-workbench:AD-42) | More people see the output | Operator | `E31` |
| **DuckDB and Ibis** | For the trials the project keeps DuckDB 2.0.1 with Ibis 12.0.0, as its lock has them (ruling 104). For DuckLake it moves to an Ibis that works with DuckDB 2.0 first, or stays on DuckDB 1.5 inside its own runs | Two DuckDB versions side by side for a time | Keeper of the reference project | `E15` |
| **Agent protocols** (Dream 9) | The 2026-07-28 revision only. No agent-to-agent protocol | Clients on older revisions cannot connect | `E10` owner | `E10` |
| **Git hosts for pull requests** (Dream 6) | GitHub first, GitLab next. Registering and running work with any listed host from `E01` | Two levels of support to explain | `E12` owner | `E12` |

### Settled since the first draft

| Row or question | Settled by |
|---|---|
| Which first release; record first or run button first (Dream 11 and 12) | Rulings 11 and 14; the trade-off stands in [Alternatives considered](#alternatives-considered) |
| Trust in project code (Dream 4) | Ruling 10 |
| Runs outside the product | Ruling 12: load only |
| Licence | Ruling 13: Apache-2.0 |
| First install (Dream 5) | Ruling 11 names the one-machine install; ruling 22 settles root at install, and ruling 52 the four uses of root after it (`E22`, line 1) |
| Files beside rows in the first release | Ruling 19: yes |
| What "postgresql, duck db or parquet" means | Ruling 20: JSONB in PostgreSQL first, then DuckLake. The spine ships kept files and JSONB rows first, and DuckLake follows (pyforge-pipeline-workbench:AD-35, pyforge-pipeline-workbench:AD-66) |
| Where a timed output waits | Ruling 21: a tray, up to 72 hours |
| Who may register a project, and which branches a runner may run | Ruling 23 (`E05`, lines 10 and 11) |
| The order of the first release | Ruling 25: Run, Watch, Repeat, Prove, as ordered, and the Run stage is sliced first. Ruling 39 leaves the order as it is |
| The right to build on the concept (Dream 10) | Ruling 26: the operator holds it. Whether any other private repository is an input stays open; none has been read |
| Plug-ins in the first release | Ruling 24: seams and flags, with the product's own parts. So Dagster, Vizro and DuckLake wait, though the estate has the first two |
| What could wait | Ruling 27: `E04` stays in Repeat, at the cost that [Scope](#scope-and-non-goals) names. The offline half of `E06` was not put to the operator, so ruling 11 keeps it |
| The page that switches the parts (`E17`) | Ruling 28: held until the first part that a team chooses. The seams, the flags, their tests and the audit event stay in Repeat, and an administrator switches a flag on the command line |
| Local accounts beside an identity provider | Ruling 29: one, the first administrator's. Invitations and further local accounts come when a team without a provider asks |
| Whether the hook waits for the trials | Ruling 30: no. `E16`, with the sign-in and registration it needs, is built beside the thin path. The hook and the run button still ship together, in Run |
| The estate's platform host (Dream 7) | Ruling 31: the product stands alone (pyforge-pipeline-workbench:AD-1). It builds a second time what the host already has: bounded starts, a ceiling for each caller and a sweep for lost runs |
| Kedro's own server (Dream 8) | Ruling 32: not used while Kedro calls it experimental (pyforge-pipeline-workbench:AD-57) |
| The oldest Kedro, and when each lock format comes | Ruling 33: Kedro 1.9.0 and each later 1.x; `pixi.lock` from Run, `uv.lock` before Prove ends |
| Accounts at install | Ruling 34: six, made in the one root step of ruling 22 (pyforge-pipeline-workbench:AD-59) |
| When the reference load applies | Ruling 35: from release Prove on. Earlier releases are measured on the estate's own load. The bands themselves stay in the table above |
| Two alternatives, weighed again (ruling 37) | Rulings 39 and 40, after the architect's [comparison](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#two-options-that-were-weighed-again-and-what-was-ruled). The estate's own Dagster translation comes neither before the product's run engine nor in its place. The estate may start its Dagster for its own use, and each such run reads `lost` here until the project's jobs gain a step that reports the end (`E16`). Each run gets a container, and a virtual machine stays the last fallback for one row of the containment trial |
| A part of the service that somebody has taken over | Ruling 41: the first release has no design that protects secrets and records from it. The walls between projects, between roles and around project code stay. The operator decides again before the product is offered to an outside team (a row of the [table above](#decisions-someone-must-take)) |
| Whether an owner may block one commit | Ruling 42: from `E05` on (`E05`, line 14). Until then the one account can only take the whole branch off the list (`E01`, line 16) |
| The stop rules; the first is this document's own, the others come from the stress test | Ruling 43: accepted, with their numbers. Stop after Repeat if Started here (OKR-12) stays under Passable for 8 weeks. Ship the record alone if a run cannot be isolated on one machine. Stop the console and keep the record if Kedro ships one with sign-in and history. Freeze, and say so, if no outside team uses the product six months after it is offered. The cost is that work may be thrown away |
| Who may change a project's repository address | Ruling 44: an owner of the project (`E01`, line 23, in release Run). Until `E05` that is the one account. What follows from a change is in `E05`, line 11, `E20`, line 8, and `E07`, line 2 |
| Is this the look? | Ruling 47: yes for now. The first pages are built in the design's one direction, and the operator looks again when the first real page of `E16` exists, before more pages follow (a row of the [table above](#decisions-someone-must-take)) |
| A lock of its own | Ruling 49: yes, beside the estate's one (pyforge-pipeline-workbench:AD-56). It stands in the product's folder, in this repository, until the folder moves to the foundry (ruling 57) |
| What the hook sends (the stress test left "by hook or by OpenLineage" to this document) | Ruling 50: small events of the product's own, which the service turns into OpenLineage for others (pyforge-pipeline-workbench:AD-27, pyforge-pipeline-workbench:AD-37). [Alternatives considered](#alternatives-considered) has the other option |
| Which project is "the estate's Kedro work" (ruling 14) | Ruling 51: `pyforge-atlas`. Every trial and three OKRs rest on it |
| How far to slice before the trials are read | Ruling 55: the thin path and all four epics of Run, which are steward's five Run epics. What may be built before then does not change (ruling 30), and a trial's result may rewrite a Story |
| Whether Stories are cut before the product has a name | Ruling 56: yes, with `[NAME]` in its place. The name came later the same day (ruling 65) |
| Name (Dream 2) | Rulings 65 to 68 and 71: the package is `pyforge-pipeline-workbench`, with the estate's brand as a prefix, as every product's package has it. The folder, the command that a person types and the start of a release's tag are the same. The client's package is `pyforge-pipeline-workbench-client`, and the command comes with it (71). The two packages are imported as `pyforge_pipeline_workbench` and `pyforge_pipeline_workbench_client` (71). In a title and on a page the name is PyForge Pipeline Workbench. The lead session reads ruling 65 as changing ruling 5, which asked for a new brand. None of the names of the [naming study](../naming-pyforge-pipeline-workbench-2026-12-23/naming-pyforge-pipeline-workbench.md) was taken. What is still to do is a row of the [table above](#decisions-someone-must-take) |
| Where people report a security problem, and in what time it is answered | Ruling 72: through GitHub's private vulnerability reporting on this repository, with no e-mail address needed, and within 14 days. The setting was not turned on when the ruling was given. The operator has turned it on since: the GitHub API answered that it is enabled on 2026-12-25. Story 174.1 checks it |
| Where the product is built | Ruling 57, which changes ruling 4, and ruling 60: in this repository, in one folder with its own manifest, lock and tests, and in no repository of its own. The folder imports nothing of the estate and reads nothing outside itself, and every test lane runs from the installed packages (pyforge-pipeline-workbench:AD-56). The lanes that a hosted runner can do start in a CI job of their own, only when the folder changes, and the lock carries test environments for Python 3.11 to 3.13 and pandas 2 and 3 (ruling 74). It later moves to the foundry as it is (ruling 64). Its releases carry tags of their own (ruling 62). What every product of the estate shares is in [steward's record](../../../../../../docs/dreams/pyforge-steward.md#2026-12-25--a-product-is-built-here-stands-alone-and-moves-as-it-is) |
| A tier for products (rest of Dream 1) | Ruling 61: none. This plan stays a Spec unit under steward |
| Who counts the runs for Runs on record (OKR-11) | Ruling 105: the reference project's station, atlas, builds the counter, as a small hook of its own that adds one line to a file at the start of each run and uses nothing of the product. A count by the product's hook would read 100% whatever the hook missed. Ruling 106: atlas gets one epic with two Stories for it, the reporting hook and the counter |
| The load test of release Run, which no numbered line holds | Ruling 76: one Story at the end of the release builds the load seeder and runs the load test |
| 31 questions that release Run still had | Rulings 77 to 107, one for each. The lines, invariants and rows that an answer changes name its ruling |
| What release Run publishes, and when the name is searched | Ruling 110: a release on GitHub alone, with the tag `pyforge-pipeline-workbench-YYYY.M.D`, notes and the built files. Package indexes come with a later release. Ruling 111: release Run is the first release of ruling 70, so the trademark search is due before it publishes anything |
| Kept files before counsel has answered | Ruling 112: they ship in release Run, and the product says that no personal data may be put in until its removal is decided. The question for counsel stays a row of the [table above](#decisions-someone-must-take) |
| What a signed record is | Ruling 113: a dated file that the operator commits, and a command checks the author of that commit. An agent session on the operator's machine commits under the operator's name, so the check cannot tell the two apart |
| Which lock formats there are (ruling 33 says when each comes); how datasets reach the store; the meaning of "latest" | The draft spine: pyforge-pipeline-workbench:AD-13; pyforge-pipeline-workbench:AD-19 and pyforge-pipeline-workbench:AD-21; pyforge-pipeline-workbench:AD-32 |

### Where this document and the two beside it differ

This table holds the differences that are known. Both are with the design, version 1.5.0. In both, the design says the
same thing in a way of its own, so nobody has to settle them. No row on the spine, version 1.7.0, is left since the
operator ruled on the uses of root (ruling 52). A rule that the spine has and this document does not name is no row
here; the record of the staged review [lists those that the review
found](../reviews/review-egm-staged-2026-12-24.md#the-prd-catch-up-2026-12-25). The spine's [own
table](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#where-this-document-differs-from-its-neighbours)
holds the second row.

| Point | Here | In the design |
|---|---|---|
| The mark on a fact | Observed or reported, as in the spine | The receipt of a reported run says "Checked" for observed, and the design [says why](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md#voice-and-tone) |
| Where parts plug in | Six points ([Extension points](#extension-points)) | Five [slots](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md#optional-parts). "Asked by" holds two of the points, what a person looks at has two slots, and what leaves the product is the Export button, which is no slot |

### Risks to the whole

The last six rows are the security and failure risks that a reader of this document must know. The spine's
[threat model](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#threat-model) says who might try what, what stops them, and what the design does not protect against.

| Risk | What is being done |
|---|---|
| The estate's success is read as proof of demand | [Problem and users](#problem-and-users) says what it leaves untested, and OKR-2 waits. The rows on outside evidence and stop rules hold the line |
| Kedro builds a run console itself. A maintainer has said that a feature of that size needs user research and a steering committee vote ([comment](https://github.com/kedro-org/kedro-viz/issues/2483#issuecomment-3292094088)) | Stay in the part Kedro leaves to others: many projects, people, approval and the record. Keep Kedro behind one adapter, and the record apart from the run engine (pyforge-pipeline-workbench:AD-3, pyforge-pipeline-workbench:AD-57) |
| Kedro ships its own OpenLineage plugin. A [design for one](https://github.com/kedro-org/kedro/pull/5727) exists on a branch and is not released; the community's earlier attempt is archived | Keep the hook small. The hook sends the product's own events (ruling 50), so to take the official plugin's events in their place, if it ships, would be a new decision |
| One person carries it, and no paid tier pays for a second | The first release keeps to one machine and one database. No offer outside before a second maintainer |
| The plug-ins' makers change course: Vizro's public work is slowing, and the maker of Prefect [is buying the maker of Dagster](https://dagster.io/blog/prefect-is-acquiring-dagster), as announced in July 2026 | Each part stands behind one seam with a test suite, and the product is whole without it |
| Isolation makes short runs feel slow | The reference run measures it before `E01`. Containers that wait ready are the first remedy |
| A service that runs other people's code draws security reports | Publish what isolation does not protect against with the first public code, which since ruling 57 is the first code. From that code on, people are to report through GitHub's private vulnerability reporting on this repository, which the operator has turned on, and a report is to be answered within 14 days (ruling 72, a row [above](#settled-since-the-first-draft)) |
| JSONB costs space and exact types. [One published test](https://dev.to/importstatic/jsonb-vs-columns-in-postgresql-measured-on-2-million-rows-39ee) of 2 million rows found the JSONB table 2.7 times the size of the typed one, and a plain JSON round trip run for this research changed integer, date and missing values | Types travel with the rows and are checked (`E04`, lines 7 and 8). The store trial sets the sizes. `E15` follows under the same ledger |
| Readers take "replay" as a promise that every result repeats | The page says otherwise beside every replay (`E07`, line 9), and unpinned data is marked (INV-3) |
| Kept environments, files and records fill the disk. One environment of the reference project takes 2.1 GB, and one new lock a week would add about 110 GB a year | With less than 10 GB free no run starts and nothing more is saved, so the database keeps its space (`E01`, line 15). The administrator page shows the use and the day on which each disk fills (`E21`, line 5). An administrator can remove an environment (`E01`, line 11), and an owner can prune versions (`E19`, line 12) |
| The framework ages: Django 6.2, the next long-term release, is [planned for April 2027](https://www.djangoproject.com/download/6.2/roadmap/) | Move to it when the estate does, before 5.2 loses support in April 2028 |
| Hostile project code escapes its container through a flaw in the Linux kernel or in Podman | Runs belong to an account of their own, and the containment trial comes before Run (INV-4, INV-5; `E22`, line 1). If the trial fails and no fallback that the spine names holds, the record ships alone. What is left is accepted: a container is not a virtual machine, and the first release does not protect secrets and records from whoever has taken over the web process, the store, the account for runs or the database (ruling 41). The install guide says both |
| Project code sends data out through a host that an administrator listed | Every other host is blocked for a run (INV-17; `E01`, line 9). What a listed host receives is accepted, and so is what a page that project code made sends from a person's browser (`E02`, line 10) |
| Whoever may push to a listed branch gets the project's secrets | Only listed branches run (`E01`, line 16; `E05`, line 11), and an owner decides which. A person who may push to one is trusted with the secrets, and the guide says so. From `E05` on an owner can block a single commit (`E05`, line 14). That reaches neither the commits built on it nor the versions that it already wrote, which a later run still loads until the owner prunes them. Until `E05` nobody can block one, and the one account can only take the whole branch off the list (rulings 29 and 42), although secrets arrive with `E20` in release Watch |
| A hostile package or repository attacks the build of an environment | Fetch, build and check run in containers, as runs do, and get none of the project's secrets but the one that fetches its code (`E20`, line 7; pyforge-pipeline-workbench:AD-12). No built environment is shared between projects (pyforge-pipeline-workbench:AD-61) |
| An environment kept for replay holds packages with known vulnerabilities | Accepted, because a replay needs the old packages. It runs as isolated as any other run, and the bundle lists every package (`E08`, line 1). No epic scans environments |
| The one machine, or its database, is lost | An encrypted backup each day to a place that the administrator names, and a timed restore (`E21`, lines 8 to 10). What happened after the last backup is lost |

## Assumptions

Nobody has confirmed these. Each one stands until the operator, or the person named in the decision table, changes it.

- **OKR-1 to OKR-14:** every band until it has been measured (ruling 35), the reference machine, the numbers of the
  reference load, the 8 weeks and the counter-metric targets.
- **The figures of the first customer,** `pyforge-atlas` (ruling 51): 12 pipelines, 34 dashboard pages, 485 packages and
  up to 35 hosts come from the tree and the spine as of 2026-12-24 and can change.
- **Releases:** what stands in each of the four stages, and the order of the six later ones. Ruling 11 settles what
  the first release holds, and ruling 25 the four stages and their order. Ruling 39 leaves that order as it is.
- **Scope:** "no code editor", "no compliance certificate" and "no catalogue of a company's data" are added to the
  Dream's list. "No run of part of a pipeline" is added too, as later and not as never.
- **Invariants:** INV-3, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16, 22 and 26 are drawn from the Dream's intent and not
  stated in it. In INV-7, that an administrator sees project names; in INV-10, the 10 minutes; in INV-19, the
  guideline, its level and the screen-reader walk.
- **The bar for the interface:** the seven lines are the design's proposals, taken over with few changes. That they
  add up to "modern" and "intuitive" is this document's reading of ruling 2.
- **Supported versions:** the Linux host and the browser list. Ruling 33 settles Kedro and the lock formats.
- **Shared nouns:** the run states `refused`, `stopped` and `lost`, and the words "package lock" and "held".
- **Every value marked *proposed***, in all epics.
- **E05:** that a provider, once connected, is the only way in for everyone but the recovery administrator, and the
  rights of each role.
- **E08:** the contents of the bundle and the six-month warning.
- **E09:** by default a person may not approve their own run, nor one that their agent or timer asked for.
- **E10:** by default a run that an agent requests waits for approval, and a project is closed to agents until its
  owner opens it.
- **E15:** a spike on one dataset of the reference project is enough to decide whether DuckLake can carry the store.
- **E27:** the workbook comes first. A content credential inside the file (C2PA) is left out, because no office
  program was found that shows one.
- **E30:** the Open Data Contract Standard as the form in which a dataset's description leaves.
- **E31:** 15 idle minutes and 2 hours for a session. The epic's owner settles them.
- **E33:** that the operator's request for documentation includes a site for the product itself; its place in Show; and
  GitHub Pages as the first host. The pages are static, so a move to another host changes none of them.
- **Language:** the console speaks English first, with every text ready to translate.

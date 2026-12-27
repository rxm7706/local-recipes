---
title: "[NAME]: working backwards from the first public release"
template: prfaq
label: "PRFAQ (Working Backwards)"
version: 1.3.4
status: draft
created: "2026-12-23"
updated: "2026-12-25"
sources:
  - "../../../../../../docs/dreams/pyforge-pipeline-workbench.md"
  - ../research/t4-kedro-ecosystem.md
  - ../research/t6-market.md
  - ../research/t7-agents-governance.md
  - ../research/t5-django-python-stack.md
---

# [NAME]: working backwards from the first public release

> This tests a product idea, as of 2026-12-23. Nothing here is built. `[NAME]` stands for a name that was not
> chosen then. Both quotes in the press release are invented for the test; nobody said them. Kedro is a mark of LF
> Projects, and this product is not affiliated with or endorsed by LF Projects or the Kedro project. Facts come
> from four research digests of 2026-12-23, which name the public pages linked here; those pages were not
> re-opened for this document. The seed is [the Dream](../../../../../../docs/dreams/pyforge-pipeline-workbench.md).
>
> **Read on 2026-12-24.** The Dream's rulings 10 to 26 came after this test, and its text stands as written.
> They settle five of its open points: project code is untrusted and each run has a container (ruling 10); the
> run button and the reporting hook ship together (11); a run started elsewhere reports through a hook and only
> loads from the store (11 and 12); the licence is Apache-2.0 (13); and the operator holds the right to build on
> the concept (26). Ruling 14 names the first customer: the estate's own Kedro work.
>
> **Read on 2026-12-25.** The name is chosen: the package is `pyforge-pipeline-workbench` (ruling 65), and in a
> title and on a page the product is PyForge Pipeline Workbench (ruling 68). This text stands as written and
> keeps `[NAME]`. No trademark register has been searched.
>
> **Read on 2026-12-25, for builders.** Rulings 27 to 114 also came after this test. Do not build from this
> text: where it differs from a ruling, the PRD, the spine or a Story, they govern. For release Run: there is one
> local account, and no provider sign-in until `E05` (ruling 29); the installer brings PostgreSQL (PRD `E22`);
> Kedro is 1.9.0 or a later 1.x (ruling 33); a project's address may be on any host that an administrator listed
> (`pyforge-pipeline-workbench:AD-46`); kept files come in release Run and kept rows in Repeat (PRD `E19` and `E04`); approval
> and the agent door come after the first release (ruling 11); Kedro's usage reporting is off unless an
> administrator allows it for a project (ruling 95); the audit events are chained (`pyforge-pipeline-workbench:AD-45`); no
> interview holds the run engine (ruling 14); and the release goes to GitHub alone (ruling 110), after the search for
> its name (ruling 111), with a warning to put no personal data in (ruling 112).
>
> A rendered copy stands beside this file: [prfaq-pyforge-pipeline-workbench.html](prfaq-pyforge-pipeline-workbench.html).

## Press release

### [NAME] for Kedro lets a whole team run a pipeline, and keeps the receipt

**Teams that build data pipelines with Kedro can now start a run from a web page, watch it happen, and show a
colleague afterwards what went into it and what came out.**

*First public release, 2027; day not yet set.* The [NAME] project today released [NAME] for Kedro, open-source
software for teams whose data pipelines are written in Kedro, a Python framework. Sign-in, roles and the run
records are all free. There is no paid edition.

Today a Kedro run usually happens in one person's terminal. Nobody else can see whether it finished. Weeks
later someone asks why a figure changed, and an engineer digs through log files and chat messages to learn
which code, settings and data produced it. A colleague who needs fresh numbers has to ask that engineer.

With [NAME], that colleague picks a pipeline, fills in a short form and presses run. The steps light up as they
finish, with the log beside them. Afterwards the run has one page, its receipt: who asked, who approved, which
code, which packages, which settings, what was read and what was written. "Run again" reuses the same code,
packages and settings, uses the saved data where [NAME] holds it, says where it does not, and puts the two
results side by side.

AI assistants use the same door. An assistant can look up your pipelines and ask for a run. Where a project
requires approval, nothing starts until a person says yes.

"Keep your scheduler and your model tracker," said a [NAME] maintainer. "We want 'what ran, and who said it
could?' to have an answer that someone who does not read Python can open. Passing on a figure without its
receipt should come to look as odd as passing on code without its history."

You set it up on one Linux machine, sign in with your organisation's account, and give [NAME] the git address
of a project. It reads the pipelines and builds the run forms. Tables your pipelines save through [NAME] stay
in your own PostgreSQL database. [NAME] runs inside your network and reports nothing to its authors.

"I used to lose an afternoon rebuilding what had run," said a data engineering lead on a small analytics team.
"Now I send our finance partner a link. She reads the receipt herself, and when she wants last month's settings
on this month's data, she asks for it on the same page."

**To start,** get [NAME] from its public repository. You need a Kedro 1.x project in git with a lock file, a
PostgreSQL database, an OpenID Connect sign-in provider and one Linux machine. Add one project, run one
pipeline, open its receipt.

## Customer FAQ

**Why not just use Dagster, Airflow or Prefect with Kedro's translators?**

Often you should. [NAME] schedules nothing. If you need timetables, retries and links to other systems, or
someone already runs an orchestrator for you, translate your pipelines into it with
kedro-airflow or
[kedro-dagster](https://github.com/stateful-y/kedro-dagster). What you get free differs:

| Tool | Sign-in and roles in the open-source edition |
|---|---|
| [Dagster](https://dagster.io/pricing) | No sign-in. Single sign-on and audit logs are paid |
| [Prefect](https://www.prefect.io/pricing) | One shared password. Single sign-on and roles are paid |
| [Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/auth-manager/index.html) | Yes, through its auth managers |
| [Argo Workflows](https://argo-workflows.readthedocs.io/en/latest/argo-server-sso/) | Yes, single sign-on with roles |

So price favours [NAME] only against a Dagster or Prefect tier bought for sign-in and roles, and never against
Airflow or Argo. The other reason is that [NAME] speaks Kedro: run forms built from your typed parameters, your own nodes
as the graph, and your dataset versions on each receipt. If your orchestrator already gives you enough of that,
a second service is not worth running.

**We already track runs in MLflow. What does this add?**

Keep MLflow. If your question is which commit and settings made a model,
[MLflow 3](https://mlflow.org/docs/latest/genai/mlflow-3/) can link them today, kedro-mlflow connects it to
Kedro, and MLflow can record a dataset's
[digest, schema and source](https://mlflow.org/docs/latest/ml/dataset/). [NAME] is about the run around the
model: who may start it, who approved it, code, packages and settings fixed before it starts, the tables it
wrote, and one export. If you need none of that, you do not need [NAME]. The overlap is real, and nobody has
tried the two together.

**Is every run in the record, including the ones from my laptop or my scheduler?**

No. This is the question we would rather not be asked. In the first release only runs started through [NAME]
get a receipt. A run from a terminal, Airflow or Databricks is invisible to it, so "what produced this number?"
has an answer only if the number came through [NAME]. One fix is a small Kedro hook that reports any run into
the same record, marked "reported" because [NAME] did not fix its ingredients. Another is to accept
OpenLineage, an open event format that Kedro has
[proposed to emit](https://github.com/kedro-org/kedro/pull/5727). Neither is in the first release. Proposed:
a fast follow, and until then the product says that its record covers runs started here.

**Why would I trust it to run my code?**

Today you should not: it does not exist, and nothing has been tested or audited. Running your project means
running whatever is in it. The intent is that each run gets its own isolated process or container and its own
identity, outside the web server, without the service's database password, seeing only the data and secrets its
project was granted, under a time limit and a cancel that works. Form values are checked against your parameter
types before they reach Kedro, which has
[had path-traversal and code-execution fixes](https://github.com/kedro-org/kedro/blob/main/RELEASE.md) and is
still hardening how values sent over HTTP can choose which classes get loaded. The first release will not
safely run code from strangers, or keep apart teams who distrust each other on one machine. Treat anyone who
can push to a registered repository as able to run code on the run host.

**What does "provable" mean, and what does it not mean if I face a regulator?**

It means you can see what was asked, approved, fixed and produced, and check it against what is stored.
"Receipt" is the honest word; "proof" is not.

| The receipt shows | The receipt does not show |
|---|---|
| Who asked, who approved, when, and how it ended | That the figure is right, or the model fair |
| The commit and locked packages, fixed before the start | That running again gives the same number. Random seeds, hardware, the clock and outside systems can differ |
| The settings as submitted | That nobody changed the record since. A database administrator can edit rows, and tamper evidence is not designed |
| The versions of tables saved through [NAME] | A copy of what was read from files, APIs or other databases. Those are named, not kept |
| One export in open formats | That you comply with any law |

The research found no standard that says what it takes to reproduce a result. Under the EU AI Act, high-risk
obligations now apply from
[2027-12-02 or 2028-08-02](https://publications.europa.eu/resource/celex/32026R1744), depending on the kind of
system, and logs must be [kept at least six months](https://publications.europa.eu/resource/celex/32024R1689).
Our reading, which is not legal advice: the Act's Article 12 log is a high-risk system recording its own
operation, and a history of pipeline runs is not automatically that log. Ask your counsel.

**What do I give up by keeping run outputs as JSONB rows in PostgreSQL?**

You get a lot: no second storage system, no schema change when a table changes shape, a save that happens
wholly or not at all, a history of every save, and typed views for reporting tools. You give up the following.
This is how the format works; nobody has measured it here.

- **Space.** Each row is likely to carry its column names.
- **Speed on large tables.** Columnar formats are built for scanning columns; rows of JSON are not.
- **Exact types.** JSON has no date type and no NaN or infinity, so a table may not reload exactly as saved
  unless each case is handled.
- **Anything that is not a table.** Models, images and other objects stay where you put them.
- **A small database.** Every version you keep is in your database and its backups.

Delete old rows and the receipt survives, but that run can no longer be replayed with its data. We do not know
the table size where JSONB stops being sensible, and will not claim one before measuring. A Parquet backend
under the same record comes later.

**Why should an AI agent be allowed to launch a run at all?**

It should be allowed to ask. A run writes data, spends compute and may call paid services, and an agent can be
misled by text it reads, even a log line or a value in a table. So agent access is off until a project turns it
on. The agent has its own name and no more rights than the person behind it. Its request waits for a person by
default, it cannot approve itself, and [NAME] enforces the wait rather than trusting the agent's software. The
Model Context Protocol, the common way agents call tools, says a person
[should be able to deny](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) a call, and
leaves confirmation largely to that software. Dagster's hosted service, in beta, lets an agent
[launch runs with the user's rights](https://dagster.io/docs/getting-started/ai-tools/dagster-mcp) and lists no
approval step. Kestra [will not let an agent resume](https://kestra.io/blogs/mcp-server-infrastructure-sandbox)
a run that waits for approval. If you see no use for this, leave it off.

**What does it take to try it?**

No money. The likely snag is the lock file: Kedro's templates declare packages in `pyproject.toml`, the research
did not establish that they ship a lock, and [NAME] will not start a run without one. Which lock formats, and
which git hosts beyond GitHub, are not decided. We do not know how long a first run takes; under an hour is the
target to test. A cluster chart, an offline install, project templates and Parquet storage are not in the first
release.

**What happens to me if the authors walk away?**

Your code stays in your git, and your rows and receipts stay in your PostgreSQL. Receipts export in open
formats. The licence lets you fork, though taking over a service that runs code is real work. What would hurt
is losing security fixes. Do not put [NAME] in a critical path until it has more than one maintainer.

## Internal FAQ

**Is a control plane for one framework too small a market?**

We do not know, and it may be.

| Points to demand | Points to little demand |
|---|---|
| Kedro: 1.55 million [downloads a month](https://pypistats.org/packages/kedro), automated installs included | [kedro-dagster](https://github.com/stateful-y/kedro-dagster), which puts Kedro in Dagster's screens: 858 downloads a month |
| Kedro-Viz, which shows pipelines but is not built to launch them: [1.22 million](https://pypistats.org/packages/kedro) | [kedro-boot](https://github.com/takikadiri/kedro-boot), a Kedro server: 232 a month |
| Run status asked for [since 2019](https://github.com/kedro-org/kedro/issues/143); maintainers counted [51 signs of demand for a service](https://github.com/kedro-org/kedro/issues/5262) | kedro-graphql, with run history, workers and roles but still on Kedro 0.19: 6 stars |
| No vendor found selling a Kedro control plane | [django-flow-forge](https://github.com/eddyojb88/django-flow-forge), a user's own Django server for Kedro: 5 stars |

In a [2024 survey](https://github.com/kedro-org/kedro/issues/4325) with 40 replies, 17 deployed to Databricks,
which has its own job service, and 14 to Docker. The likely customer runs Kedro on their own machines, has
someone who checks the results, and has no orchestrator doing the job. Nobody has counted that group. Before
the run engine is built: interview ten Kedro teams, post the idea on the
[open run-console request](https://github.com/kedro-org/kedro-viz/issues/2483), and ask three teams to commit
to trying an early build. Allow six weeks. That post is also where the first users would come from.

**What happens to this product when Kedro's own server gains sign-in, queues and run history?**

Today it has [none of them](https://docs.kedro.org/en/stable/extend/serving/), serves one project per process,
and has been [marked experimental](https://github.com/kedro-org/kedro/blob/main/RELEASE.md) since 1.8.0. The
[stated direction](https://lfaidata.foundation/blog/2026/09/17/kedro-evolves-pipelines-as-reusable-and-callable-services-data-validation-and-ai-assisted-development/)
is callable services, data validation, AI skills and a lighter Kedro-Viz; we found no 2027 roadmap. A
maintainer wrote in 2024 that running pipelines from Kedro-Viz was
[not the product vision](https://github.com/kedro-org/kedro-viz/issues/1753). None of that is a promise. Seven
of the nine maintainers work at QuantumBlack, and notes from a January 2026 design meeting mention
[current internal products](https://github.com/kedro-org/kedro/issues/5262#issuecomment-3755044250) that we
know nothing about.

So build for that day. Proposed to the architect: run each job with the stable one-run `KedroSession` in its
own process, and keep anything experimental behind an adapter. If upstream adds sign-in and history to a server
that holds one project, [NAME] still holds many projects, approvals, the data record and the export. If
upstream ships a multi-project console with roles and history, stop building ours and keep the record as a
plugin to theirs.

**Who maintains an open-source product with no paid tier, and what keeps it alive?**

We do not know yet. No second maintainer and no funding are named. Small Kedro add-ons often stop releasing:
[kedro-serving](https://github.com/Galileo-Galilei/kedro-serving) last released in 2021, kedro-grpc-server in 2020,
kedro-airflow-k8s and kedro-snowflake in 2023. Commercial open source is
[reported](https://www.linuxfoundation.org/research/2026-state-of-commercial-open-source) to earn mostly from
support, managed cloud and open core, and this product rules out the last two. That leaves paid support,
sponsored work, grants or a foundation. Needed before the first release: two people who can merge and release,
a written support promise, and a scope small enough to keep up with Kedro and Django. Django is a live example.
The 5.2 line this repository pins [left mainstream support](https://www.djangoproject.com/download/) on
2025-12-03 and ends extended support in April 2028; 6.2 LTS is planned for 2027-04-06. The architect should
decide whether to move.

**What would make the authors stop?**

Proposed on 2026-12-23 for the operator to rule on (see [Open questions](#open-questions)):

- After ten interviews, fewer than three outside teams commit to an early build: stop before the run engine.
- Kedro announces a multi-project console with sign-in and history: stop the console and keep the record.
- A run cannot be isolated honestly on one machine: ship the record only, with no running from the web.
- No second maintainer by the first release: publish it as a worked example and do not market it.
- Six months after release, no outside team uses it for real work: say so on the front page and freeze it.

**You chose all four product ideas. Which one is the product?**

This is the question to stop avoiding. A governed control plane, a run console, a surface for agents and a
project factory could each be a product. Proposed: the product is the receipt and the run button, which covers
the first two. The agent door is a thin layer over it: read, and ask. The factory waits.
[Copier already updates projects](https://copier.readthedocs.io/en/stable/updating/) from their templates and
[Backstage already opens pull requests](https://backstage.io/docs/reference/plugin-scaffolder-backend-module-github.createpublishgithubpullrequestaction)
from them. All four stay in the Dream; the factory does not ship first.

**What is the hardest technical problem?**

Making the receipt true.

- **Capture.** Kedro offers hooks and no event stream. Its
  [docs](https://docs.kedro.org/en/stable/build/run_a_pipeline/) and its code disagree on whether hooks run
  under the parallel runner, and Kedro-Viz's own run view
  [covers only full sequential runs](https://docs.kedro.org/projects/kedro-viz/en/stable/workflow-view/).
- **Replay.** The environment must still be buildable a year later, so it has to be kept, and a
  [packed environment](https://github.com/Quantco/pixi-pack) unpacks only on the same platform.
- **Control.** A run needs its own boundary, live status, and a cancel that still works after the service
  restarts.

None of these looks like research, and none is proven here. Spike all three before the PRD is final: kill the
service in mid-run, use the parallel runner, and replay with the package cache deleted.

**What does it take to build, and what gets said no to?**

No estimate exists, so no date should be given. The platform host in this repository has sign-in, supervised
runs, an agent endpoint and an event stream, but they were read, not run, and whether the product needs that
host or stands alone is open. So is how code built in a private repository reaches the public. To find out: an
architecture pass and the three spikes, inside the same six weeks as the interviews, then an estimate. Said no
to for the first release: scheduling, experiment tracking, a second framework, the factory, Parquet, the
cluster chart, the offline bundle, agent-to-agent protocols and more than one git host.

**What legal exposure sits underneath?**

- **Name.** LF Projects' policy says a mark
  [should not be part of a product name](https://lfprojects.org/policies/trademark-policy/). "[NAME] for
  Kedro" is a form it lists as correct. No name is chosen.
- **Source.** An earlier private proof of the idea exists. No file is carried over, and the operator holds the
  right to build on it (the Dream's ruling 26, given after this test).
- **Licence.** "Fully open source" is ruled. Which licence is not.
- **Personal data.** If saved rows hold it, a deletion request and a lasting record pull against each other.
  Nothing is designed.
- **Telemetry.** Kedro's is [on by default](https://docs.kedro.org/en/stable/about/telemetry/). [NAME] should
  switch it off in the runs it starts, and say that it does.

## Verdict

The concept survives, but narrower than the Dream, and it is not ready to have people or money committed to the
whole of it. Go deeper first.

**The weakest point is the customer.** The idea needs a team that runs Kedro on its own machines, has someone
who checks its figures, and has no platform that already does the job. Nothing in the research shows that
enough such teams exist to keep an open-source project alive.

The three facts that matter most:

1. Kedro's [own serving guide](https://docs.kedro.org/en/stable/extend/serving/) says its server has no
   sign-in, queue or run history. The gap is real, and the people who could fill it say so.
2. In the [40-reply survey](https://github.com/kedro-org/kedro/issues/4325), 17 deployed to Databricks and 14
   to Docker. The likeliest users are some part of the second group, and the survey is small and from 2024.
3. The add-ons that offer a server or an orchestrator's screens for Kedro are little used: kedro-boot has 232
   downloads a month and kedro-dagster 858, while Kedro has 1.55 million. Either they fall short or few teams
   want this. Only asking will tell.

One alternative deserves a test before the order is fixed: **record first.** Ship the reporting hook and the
receipt, then the run button. A hook asks little of a Databricks or Airflow team whose jobs can reach the
service, so it reaches people a new launcher would not, and it puts no code execution in the first release. It gives up approval
before a run, which is half of the promise. Put both versions to the ten teams.

### What is solid

The gap is documented and has been asked about since 2019. The receipt is a clear thing to want: commit,
packages, settings, data versions and approver in one place, and no one was found selling it for Kedro. An
approval enforced by the service is stricter than what the Dagster, Astronomer and dbt pages describe for their
agent tools. Leaving is cheap for the user: their code, their database, open formats. The non-goals are
disciplined and keep the product off ground that schedulers and trackers already hold.

### What needs more work before a PRD

- **The customer is a guess** (blocks committing a build). Fix: ten interviews and three committed teams.
- **The trust boundary is undecided** (blocks launch). Fix: rule on whether project code is trusted before any
  architecture.
- **"Every run" is not true** (fast follow). Fix: the reporting hook, and until then say "runs started here".
- **"Proved" promises more than the record holds** (blocks launch wording). Fix: say "receipt", fingerprint
  outside inputs so that a change in them shows, and decide on tamper evidence.
- **Four products are in one** (blocks the PRD's scope). Fix: the record and the run button first.
- **JSONB has unknown limits** (accepted trade-off once measured). Fix: benchmark it and publish the limit.
- **Three lines in the Dream say more than the research supports.** Airflow and Argo give sign-in and roles
  away, so "the orchestrators charge for the governed part" holds for Dagster and Prefect, not for all. Replay
  gives the same ingredients, not necessarily the same result. A run record is not complete while runs can
  happen outside it. Fix: correct them before a PRD quotes them.

### What could sink it

- **Nobody comes.** Fix: apply the first stop rule honestly.
- **One person carries it.** Fix: a second maintainer before release, or do not call it a product.
- **One bad day running someone's code.** Fix: real isolation, a published statement of what it does not
  protect against, and a way to report security flaws.
- **Kedro fills the gap.** Fix: keep the engine thin and the record separable, so the record can live on under
  theirs.

## Open questions

| Question | Who | By when |
|---|---|---|
| What is the product called? | Operator | Answered after this test: rulings 65 and 68 |
| Which licence? | Operator | Answered after this test: ruling 13 |
| Is project code trusted, and what isolates a run? | Architect proposes, operator rules | Answered after this test: rulings 10 and 40 |
| Who is the first customer, and will three teams commit? The first customer is the estate's own Kedro work (ruling 14). The interviews and the three teams do not hold the run engine: the PRD's table [Decisions someone must take](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#decisions-someone-must-take) puts them before anyone is offered the product | Analyst | Answered in part after this test: ruling 14 |
| Record first, or run button first? | Operator, after the interviews | Answered after this test: rulings 11 and 14 |
| Do runs started elsewhere belong in the record, by hook or by OpenLineage? They belong (the PRD's epic `E16`). The hook sends small events of the product's own: see the PRD's table [Settled since the first draft](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#settled-since-the-first-draft) | PM | Answered after this test: rulings 11 and 50 |
| Does the record need tamper evidence? Some rules, such as the [DORA logging standard](https://publications.europa.eu/resource/celex/32024R1774) for financial firms, ask for it. The audit events are chained from release Run on (`pyforge-pipeline-workbench:AD-45`); an outside witness is in the PRD's table [Decisions someone must take](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#decisions-someone-must-take) | PM with counsel | Answered in part after this test: the PRD and the spine |
| At what table size does JSONB stop being sensible? | Architect | Before the PRD is final |
| How is personal data deleted beside a lasting record? | PM with counsel | Answered in part after this test: rulings 38, 99 and 112. Counsel still reads the rule, and release Run ships with a warning |
| Who is the second maintainer, and what pays for the work? | Operator | Before anyone outside the estate is offered the product (the PRD's decision table) |
| Are the stop rules accepted, with these numbers? Three of the five are, in the PRD's words: isolation, a console from Kedro, and six months without an outside team. The PRD's table [Settled since the first draft](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#settled-since-the-first-draft) holds them, beside one rule of its own. The ten interviews and the second maintainer are rows of its table [Decisions someone must take](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#decisions-someone-must-take) | Operator | Answered in part after this test: ruling 43 |
| Django 5.2 or 6.2 LTS? | Architect | Answered after this test for the first release: 5.2 (the PRD's table Supported versions) |
| Is the right to build on the earlier proof confirmed? | Operator | Answered after this test: ruling 26 |
| Does the product stand alone, and how does its code reach the public? It stands alone, and its code is public in this repository until the root of record moves to the foundry. Where the public source stands after that is open | Architect and operator | Answered in part after this test: rulings 31, 57, 60 and 63 |
| Which lock formats and git hosts are supported? `pixi.lock` from release Run and `uv.lock` before release Prove ends; an `https` or `ssh` address on any host that an administrator listed (`pyforge-pipeline-workbench:AD-46`) | PM and architect | Answered after this test: ruling 33 and the spine |
| How does this compare with open-source lineage and metadata catalogues? The research did not look | Analyst | Before the PRD |

## Assumptions

No person was present. These are the analyst's, and none is confirmed.

- [ASSUMPTION: an open-source project, at public-launch stakes.] Whole document.
- [ASSUMPTION: the first customer leads a small team with several Kedro projects, no platform team, and someone
  outside the team who checks its figures.] Press release, both FAQs, verdict.
- [ASSUMPTION: the first release holds the run console, receipt, JSONB storage, roles, approval, agent
  read-and-request and a one-machine install, in 2027; no factory, cluster chart, offline bundle, Parquet or
  scheduling.] Press release, both FAQs.
- [ASSUMPTION: the prerequisites are Kedro 1.x, a lock file, PostgreSQL, an OpenID Connect provider and Linux.]
  Press release.
- [ASSUMPTION: the licence is permissive and allows a fork.] Customer FAQ.
- [ASSUMPTION: each run is isolated with its own identity, and project code comes from the team's own
  repositories.] Customer FAQ, trust.
- [ASSUMPTION: an agent's run request needs approval by default.] Customer FAQ, agents.
- [ASSUMPTION: the product sends nothing to its authors and turns Kedro's telemetry off in the runs it starts.]
  Press release, internal FAQ.
- [ASSUMPTION: receipts export in open formats, with OpenLineage events and a CycloneDX package list as
  candidates.] Customer FAQ.
- [ASSUMPTION: the JSONB costs follow from general knowledge of PostgreSQL and JSON; they are not in the
  research and not measured.] Customer FAQ, storage.
- [ASSUMPTION: the reading of Article 12 is the analyst's and is not legal advice.] Customer FAQ.
- [ASSUMPTION: ten interviews, three teams, six weeks, one hour and six months are proposed figures.] Both
  FAQs, verdict.
- [ASSUMPTION: the stable `KedroSession`, one run per process, can carry the run engine.] Internal FAQ.

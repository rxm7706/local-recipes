---
title: Every Kedro run can be watched, repeated and proved, by a person or by an agent
type: dream
owner: steward
# owner: ruled by the operator on 2026-12-23 (ruling 9 below). Steward owns the platform host and the
# foundry cutover. The product is built in this repository, moves to the foundry later (rulings 57, 60 and
# 64) and stands alone from the platform host (ruling 31).
status: specified
fold-exemption: different-lifecycle   # the lead session's reading, not a ruling: a product with a name,
                                      # users and releases of its own, which no station's chain can carry
                                      # as a dated entry. It gets no repository of its own (ruling 60).
---

# Every Kedro run can be watched, repeated and proved

> **Seed Dream.** Captured on 2026-12-23 from the operator's words in one working session, with ten research
> tracks run the same day. It grows from an earlier private proof of the idea. The product is PyForge Pipeline
> Workbench; its package, its Spec unit and this Dream are named `pyforge-pipeline-workbench` (rulings 65 and 68).

**Words used here.** The *operator* is the person who commissions this product. The *estate* is the operator's
own repositories. This one holds the plans, and this product's code is built here (ruling 57). A *station* is one
of the estate's work areas, each with a chain of Dream, Spec and Stories; *steward* is the station that
provisions and deploys, and it carries this product's chain. A *Spec unit* is one product's or one topic's
requirement lines inside a station's Spec. The *foundry* is the private repository that becomes the estate's one
monorepo later. The estate's code is rebuilt there from these plans, and this product's folder moves there as it
is (rulings 60 and 64). The *lead session* is the AI session that wrote this page with the operator.

## The Dream

A team that writes its pipelines in Kedro opens one page and sees every project it owns. Someone picks a
pipeline, fills in a form built from that pipeline's own typed parameters, and presses run. The graph lights up
node by node, and the log scrolls beside it. When the run ends, its page says exactly what ran: the commit, the
locked environment, the parameters, and the version of every dataset it read and wrote, with a mark on any it
could not pin. A year later, anyone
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
not the sources.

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

**The concept.** An earlier private proof of this idea exists, and the operator holds the right to build on it
(ruling 26). Nothing of it is carried into the product, and what it holds stays out of this public tree.

**The estate already carries most of the parts.** *Listed* in `docs/reference/library-llms-full.md` §§ 4, 5,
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
endpoint for each mounted portal (only marshal's serves real tools as deployed today; the others answer with a
stub), an event stream, server-rendered pages with htmx, and a Helm chart with an
identity realm kept as code.

**The foundry names a slot for products.** The target tree in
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
5. **Name.** A new brand of its own. Ruling 65 gives the name.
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
    as ordered — Run, Watch, Repeat, Prove; Sofia slices Run first". Sofia is the product-owner persona that
    turns the plan into tickets.
26. **The right to build on the concept.** Asked whether the operator holds it: "Yes, mine".

Rulings 27 to 38 were given on 2026-12-24, after a staged review of the PRD. Each answers one question that
the review left to the operator, and the words in quotation marks are the answer as chosen.

27. **Rows in the first release.** Asked whether `E04`, dataset rows kept in PostgreSQL as JSONB, stays in the
    first release, of three offered: "Keep E04 in Repeat". Rulings 6, 11 and 19 stand, and the PRD names what
    that costs.
28. **The parts page.** Asked whether the page that shows and switches the product's parts comes in release
    Repeat, of two offered: "Hold the page". The seams, the flags, their tests and the audit event stay in
    Repeat, and a flag is switched on the command line. The page waits for the first part that a team chooses.
29. **Local accounts.** Asked whether local accounts for people other than the first administrator are built
    in release Run, of two offered: "One local account only". Invitations and further local accounts come when
    a team without an identity provider asks.
30. **The hook and the trials.** Asked whether the reporting hook, with the sign-in and registration it needs,
    may be built while the containment trial and the reference run are under way, of two offered: "Yes, beside
    the trials". The hook and the run button still ship together, in release Run.
31. **Standing alone.** Open question 7, of three offered: "Stand alone". The product imports no `pyforge` or
    `django_pyforge` code and needs only PostgreSQL and Podman. It copies ideas, not code.
32. **Kedro's own server.** Open question 8, of three offered: "No, not while experimental". The product does
    not depend on Kedro's server or service session while Kedro calls them experimental.
33. **The oldest Kedro.** Of three offered: "1.9.0 and later". Kedro 1.9.0 and each later 1.x, and an older
    release only when an outside team names its version. `pixi.lock` comes with release Run, and `uv.lock`
    before release Prove ends.
34. **Accounts at install.** Asked whether six system accounts are acceptable where ruling 22 speaks of one
    separate account for runs, of three offered: "Yes, six accounts". One is for runs, and one for each part of
    the service.
35. **OKR bands, machine and load.** Of four offered: "Load from Prove, disk later". The reference load applies
    from release Prove on, and earlier releases are measured on the estate's real load. The disk size of the
    reference machine is set after the reference run. Every band stays a proposal until its figure has been
    measured; the team counts of OKR-2 are a guess, and OKR-10 reaches its top band only if the reference
    project's second environment is solved.
36. **The size at which release Run is cut.** Of three offered: "Set it with the estimate". The operator sets
    the size together with the estimate for Run, after the trials. No number is written before that, and until
    then the PRD's own first cut stands: `E19` moves to Watch if Run runs late.
37. **Two alternatives.** Asked how to settle two alternatives that had no recorded reason, the estate's own
    Dagster translation behind a sign-in and a virtual machine for each run, of three offered: "Weigh both
    again". The architect compares each with the plan, and the operator chooses after reading that. The order
    of the first release may change with the choice.
38. **Personal data.** Asked how and by when personal data is removed from kept data beside a record that
    lasts, of three offered: "Earlier date, before Run ships". The decision is due before release Run ships
    kept files. The remedy itself stays the operator's to decide, with counsel.

Rulings 39 to 42 were given on 2026-12-24, after a staged review of the spine. Each answers one question that
the review left to the operator, and the words in quotation marks are the answer as chosen.

39. **The estate's Dagster translation.** The first question of ruling 37, whether the estate puts its own
    Dagster translation behind a sign-in before this design or in its place, of three offered: "Keep this
    design". The estate may start its Dagster for its own use meanwhile. The reporting hook records those runs,
    and each reads `lost` until the project's jobs gain a step that reports the end.
40. **A container for each run.** The second question of ruling 37, of three offered: "Container". Ruling 10
    stands, and a virtual machine stays the last fallback for one row of the containment trial.
41. **A component that somebody has taken over.** Asked whether the product needs a design that protects
    secrets and records from such a component, of two offered: "Not for first release". The spine and the
    install guide say what a takeover is assumed to reach. The walls between projects, between roles and around
    project code stay. The operator decides again before the product is offered to an outside team.
42. **Blocking one commit.** Asked whether a project owner may block one commit that a force-push took off its
    branch, of four offered: "No until E05, then yes". Until `E05` the one account can take the whole branch off
    the list. From `E05` on an owner blocks one commit by its id, and every run of it is refused.

Rulings 43 to 46 were given on 2026-12-25, after the design, the test design and steward's ticket had caught up.
Each answers one point that was still open for the operator, and the words in quotation marks are the answer as
chosen. Each chosen answer was the one that the lead session had marked as its recommendation.

43. **The stop rules.** Asked whether the four stop rules of the PRD are accepted, of four offered: "Accept,
    unit becomes ready". Stop after release Repeat if Started here (OKR-12) stays under Passable for 8 weeks.
    Ship the record alone if a run cannot be isolated on one machine. Stop the console and keep the record if
    Kedro ships one with sign-in and history. Freeze, and say so, if no outside team uses the product six
    months after it is offered. This was the last decision that kept the Spec unit a draft. Its capability
    lines read ready from this date, and this Dream reads `specified`.
44. **A project's repository address.** Asked who may change it, of three offered: "An owner of the project".
    Until `E05` that is the one account. The change leaves an audit event, and what follows from a change is
    what the PRD already says.
45. **The cutover ledger.** Asked which mode the unit's rows take in the estate's capability ledger, of three
    offered: "B-only". The product is built in the foundry alone and never existed in this repository. The
    mode's rule asks for a live Story. The unit has epics and no Story yet, so the mode stands on this ruling
    until the first Story is cut.
46. **Sketches and rendered pages.** Asked what to do about sketches that show earlier text and two rendered
    pages that hold older versions, of three offered: "Re-render pages, sketches per epic". The design as one
    page and the stress test are rendered again from the current text. Each sketch is redrawn when its epic is
    taken up.

Rulings 47 to 56 were given on 2026-12-25, when the operator asked for everything that must be settled before
the first code. The words in quotation marks are the answer as chosen. Rulings 49 to 52 are four points on which
the documents already recommended an answer; the operator could take or leave each, and took all four.

47. **The look.** Asked whether the design's one direction is the look, of three offered: "Yes for now, look
    again". The first pages are built in it. The operator looks again when the first real page of `E16` exists,
    before more pages follow.
48. **The hosts of the trials.** Asked who runs the virtual machine of the two trials, and whether the estate's
    continuous integration may use it, of three offered: "Workstation plus own CI runner". The trials run on the
    estate's workstation and on a local virtual machine of 4 processors and 16 GB. That machine is also a runner
    of the estate's own, so that the rows of a trial repeat on each change. Who runs the second machine that
    release Run needs at its end stays open. The lead session adds, and the operator did not say: such a runner
    serves a private repository only, because a runner that a public repository can reach runs a stranger's code
    on the machine.
49. **A lock of its own.** "Own lock in the foundry". The product's folder in the foundry has a lock of its own
    beside the estate's (`pyforge-pipeline-workbench:AD-56`).
50. **What the hook sends.** "Hook sends own events". The hook sends small events of the product's own, and the
    service turns them into OpenLineage for others (`pyforge-pipeline-workbench:AD-27`).
51. **The reference project.** "Reference project: pyforge-atlas". The estate's Kedro work of ruling 14 is
    `pyforge-atlas`.
52. **Root after the install.** "Root: the spine's four uses". After the install, root is used for a higher
    ceiling of the disk limit, for another number of files in a workspace, for an upgrade to a release that
    changes a unit or an account, and for a restore on a clean machine. This widens ruling 22, which spoke of
    root once, at install.
53. **The road to the public.** Open question 3, of three offered: "Decide later". It stays open until the first
    public code is near; nothing before the first code depends on it.
54. **Flag tests.** Asked how the product tests its flags on and off when it may import no code of the estate,
    of two offered: "Own flag fixture". The product carries a fixture of its own and tests every capability with
    its flag on and off.
55. **How far to slice.** Asked how far the Run stage is cut into Stories now, of three offered: "All five Run
    epics". The Spec had kept `E01`, `E19` and five lines of `E22` unsliced until both trials are read. Their
    Stories are now cut too, and a trial's result may rewrite them. The rule on what may be built before the
    trials are read stands.
56. **Stories before the name.** Told that the epics let no Story be cut before the product has a name, and
    cite ruling 5 for it, the operator answered: "cut them with [NAME] placeholder. i am still working with
    this session and other sources to pick a NAME". Stories are cut with `[NAME]` in the place of the name.
    By the PRD the name is still due before the first code.

Rulings 57 to 59 were given on 2026-12-25, after the operator had asked why the product could not be built in
this repository and moved to the foundry later. The operator said of that way: "this is pattern we have not
tried -- but force us to build reusable / movable / installable products", and named Django's guide to reusable
apps as the model. The words in quotation marks are the answer as chosen; each was the lead session's
recommendation.

57. **Where the code is built.** Of three offered: "Here, as movable package". The product's code is built in
    this repository, in one folder with its own manifest, lock and tests, which imports nothing of the estate
    and reads nothing outside itself. Every test lane builds the package, installs it into a clean environment
    and runs from there. The folder later moves to the foundry as it is. This changes ruling 4, which made the
    product a foundry product from its first code, ruling 45, whose ledger mode said that the product is built
    in the foundry alone, and ruling 49, whose lock now stands here. The rows of the unit in the cutover ledger
    stay in this repository until the root of record moves to the foundry.
58. **Stories and the flag rule.** The estate's flag rule asks each new Story for a flag of the estate's own
    tree or for one of six exemptions, and a product that stands alone carries flags of its own (rulings 31 and
    54). Of three offered: "New value 'standalone-product'". The list of exemptions gains a seventh value: the
    Story builds a product that stands alone and is switched by a flag of its own.
59. **How the trials run.** This repository is public, and a runner that a public repository can reach runs a
    stranger's code on the machine. Asked how the trials run if the product is built here, of three offered:
    "By hand until private home". The two trials run by hand on the workstation and on the local virtual
    machine, and their results are kept as files. The runner of ruling 48 comes when the product's folder has a
    private repository.

Ruling 60 was given on 2026-12-25 in the operator's own words, not chosen from offered answers.

60. **One monorepo.** One monorepo, in the operator's words, paraphrased: this product is built here in local-recipes as a
    standalone, installable package, python-foundry becomes the target-state monorepo later, and the product gets no repository of its own.
    The operator named what stays: "ruling 31 (stands alone, imports no pyforge), Apache-2.0, a name of its own,
    installable by another repository". The operator added that a second product exists, the knowledge-pack
    tooling, and asked for one pattern that both follow: the slot in the tree, the chain home, the id prefix,
    and how a product is released from the monorepo. The sessions are to agree it before either mints an id, and
    then bring the operator one question. The lead session reads this ruling as changing ruling 53, which left a
    public repository of the product's own open, and the condition of ruling 59 that the runner waits for a
    private repository of the product's folder. It may also change the sentence of ruling 57 that has the folder
    move to the foundry as it is. When this note was written, the header of this file, the PRD, the spine and
    steward's ticket did not carry the ruling. They have carried it since the change that recorded rulings 61 to 64.

Rulings 61 to 64 were given on 2026-12-25. The session that plans the estate's second product put four
questions to the operator on one card. The two planning sessions had agreed the questions, and the operator
confirmed the four answers to the lead session ("Yes, all four"). They hold for every product. The entry of
that date on `docs/dreams/pyforge-steward.md`, *A product is built here, stands alone and moves as it is*,
records the card and what the two sessions had agreed before it. The items below say what each answer means
for this product.

61. **Where the plan lives.** "Spec unit under a station (Recommended)". This product stays a Spec unit under
    steward, and there is no tier for products. Open question 1 below is answered.
62. **The tag of a release.** "<slug>-YYYY.M.D (Recommended)". Where the product's packages are published stays
    open until the first release.
63. **Public source.** "Here until cutover, decide then (Recommended)". So the product's code is public here until
    the root of record moves to the foundry. Where the public source stands after that is open. The operator
    decides it before the root of record moves, because the foundry is private.
64. **How the folder reaches the foundry.** "Moves as it is (Recommended)". The foundry rebuilds code and does not
    copy it across: the estate's rule reads "No package fold and no tree copy". A product's folder is the named
    exception. So ruling 57 still holds: the folder later moves to the foundry as it is.

Ruling 65 was given later on 2026-12-25. Its first quotation is the operator's own sentence, and its second is the
operator's choice between two names.

65. **The name.** On 2026-12-25 the operator first gave a rule for every product: "i want to label products with
    the prefix of the brand pyforge - so I am leaning towards - pyforge-knowledge-packs for the other product -
    so here it would be pyforge-pipeline-workbench or pyforge-data-pipeline-workbench". Asked which package name
    this product takes, of those two, the operator answered: "pyforge-pipeline-workbench". The lead session
    reads this as changing ruling 5, which asked for a new brand: the product carries the estate's brand as a
    prefix, and the words after it are its own. The PRD's decision *Name* also asks for a trademark search, and
    none has been made. The lead session looked the name up on PyPI, conda-forge and npm that day and found it
    free on each. On PyPI the bare name `pyforge` is another author's package.

Rulings 66 to 68 were given the same day, on one card of three questions. Each answer is the operator's choice
among the options offered. They left three things about the name open: the name of the client's package, the
names under which the packages are imported, and a shorter form of the name for a sentence on a page. Ruling 71
gives the first two, and the third is still not ruled.

66. **Folder and release tag.** Asked for every product whether its folder and its release tag carry the prefix
    like the package: "With prefix (Recommended)". This product's folder is
    `src/domains/pyforge-pipeline-workbench/`, and a release's tag is `pyforge-pipeline-workbench-YYYY.M.D`. The
    rule is for every product, so it stands on steward's Dream, in the entry *Every product's package, folder and
    release tag carry the brand's prefix*.
67. **The command.** "Package name (Recommended)". A person types `pyforge-pipeline-workbench`. The line of that
    option added that a short alias can be added later without renaming anything. None is chosen.
68. **The name in a title and on a page.** "PyForge Pipeline Workbench (Recommended)". The package stays
    lowercase with hyphens.

69. **Every release is planned now.** On 2026-12-25 the operator was asked how far "all planning complete"
    should reach, of three offered: "Run ready", "Whole first release" and "Every PRD epic". The operator
    answered in words of their own, beside them: "All of it - I want to reach a point where the entire product
    and all releases and planning complete - we can always edit and enhance as we progress and check / refine
    with every release - e.g revisit at run ready". So every epic of the PRD is cut into Stories now, and, in
    the lead session's reading, each release after Run is revisited before any of it is built. The lead session
    reads this as changing ruling 25's "Sofia slices Run first", and the rule drawn from it that a stage is
    sliced when the one before it is in use. The order of the stages stands. What "planning complete" holds is
    the lead session's reading: for every epic its requirement lines, its Stories with their checks, and its
    open questions, each with who answers and when. The sketches are still redrawn epic by epic (ruling 46), and
    the test design is looked at again with each release.

70. **The trademark search no longer holds the first code.** Asked by the session that plans the estate's second
    product how the trademark block on the first Story should be lifted, the operator answered "Lift the block -
    dont worry about trademark blocks, we can rename later if needed". Asked in this session to confirm, the
    operator chose "Yes, lift it (Recommended)", whose line read "Building may start; the trademark search moves
    to before the first release. I record your words as a ruling." So the search is due before the first
    release. Story 174.1 is no longer blocked for it. The question was about the first code Story of this
    product: herald's blocks for the same search were not asked about and stay.

Rulings 71 to 74 were given on 2026-12-25 on one card of four questions, asked so that the first code Story can
be built. Each answer is the operator's choice among the options offered, and each line quoted is that option's
line.

71. **The client package and the command.** "-client, command in it (Recommended)", line: "Client is
    pyforge-pipeline-workbench-client, imports pyforge_pipeline_workbench(_client). The command ships with the
    client, as the spine already says." So the service's package is `pyforge-pipeline-workbench`, imported as
    `pyforge_pipeline_workbench`, and the client's is `pyforge-pipeline-workbench-client`, imported as
    `pyforge_pipeline_workbench_client`. The command `pyforge-pipeline-workbench` comes with the client's
    package.
72. **Security reports.** "GitHub private reports (Recommended)", line: "Turn on this repository's private
    vulnerability reporting; no email address needed. Answer within 14 days." The setting is not yet turned on.
73. **The check for the earlier private proof.** "On your machine (Recommended)", line: "A script you run before
    each push; the list stays in a private file outside the repository. Nothing private reaches GitHub."
74. **The product's test lanes.** "Own CI job, yes (Recommended)", line: "A new workflow job that runs only when
    the product folder changes, and the lock carries those test environments." The environments are those of the
    question: Python 3.11 to 3.13, and pandas 2 and 3.

Rulings 75 to 107 were given on 2026-12-25 on one card of three questions. Rulings 75 and 76 are each the
operator's choice among the options offered, and each line quoted is that option's line. For rulings 77 to 107
the operator approved a list of 31 proposed answers to the questions that release Run still had, one ruling for
each: "Approve all 31 (Recommended)", line: "I record them as a ruling each and carry them into the documents
and Stories; change any later." The card named rulings 82 and 83 as the two that need the operator's eye. The
words of these 31 are the list's and not the operator's.

75. **Who writes the check's script.** "A session, you keep the list (Recommended)", line: "A session writes the
    script outside this repository; only you write and hold the list of names." The script is that of ruling 73.
76. **The load test.** "Add one Story (Recommended)", line: "One Story at the end of release Run builds the load
    seeder and runs the load test."
77. **Tests that fill, flood or fork.** May the trial tests that fill a disk, flood the service or start
    processes without end run on the operator's workstation? No. They run on the virtual machine that is marked
    disposable, and nowhere else.
78. **Tests that read the host or reach out.** May the trial tests that try to read the host's files, or to
    reach other hosts, run on the workstation? No, the same as ruling 77. In the trial's result these rows read
    "not run there" for the workstation. The workstation keeps the rows that do none of this, such as the start of
    the 2.1 GB environment in the 20th slot.
79. **The second machine.** Who runs the second machine that the tests need at the end of release Run? The
    operator, by hand, as a second virtual machine on the same workstation. It gets processors of its own and an
    isolated network between the two.
80. **Windows and a Mac.** Who lends a Windows computer and a Mac for the tests with a screen reader? The
    operator sets up Windows in a virtual machine on the workstation for the walk with NVDA and Firefox, and
    borrows a Mac for a day for the walk with VoiceOver and Safari. If there is none, that one walk gets a
    written waiver that ends before anyone outside the estate is offered the product.
81. **Six aids for the tests.** Does the architecture take the six aids that make the service testable: one
    clock, named failure points, a replaceable name resolver, a scripted stand-in for containers, a load
    generator, and stored times for each phase of a run? Yes, all six, as one new decision of the spine. Failure
    points, the test certificate and the load generator stay out of a release archive.
82. **Which actions have a flag.** Which groups of actions can be switched off, which action belongs to which
    group, and can a token still be ended while its group is off? Five flags, all on at install. `run-here`:
    request a run, and read a branch or a tag for the form. `kept-files`: import or upload a file.
    `reported-runs`: take a report, and make a reporting token. `api-tokens`: make a token of one's own.
    `project-setup`: register a project, change its address, add a branch, allow a source-only package, attach a
    folder of the host, and mark a dataset. No flag switches off sign-in, set-up and recovery, a page or API call
    that only reads, limits and lists of hosts, the switch itself, a person's time zone, or an action that only
    ends, stops or removes: end a token, cancel a run, take a branch off, prune, remove an environment. Yes, a
    token can always be listed and ended.
83. **Too much processor time, too many processes.** What happens to a run that uses too much processor time or
    starts too many processes? Too many processes: the kernel refuses the new process and counts the refusal;
    the supervisor reads that count every 5 seconds and ends the run as `stopped`, with the limit's name. Too
    much processor time: nothing ends the run; the kernel slows it down, and the time limit ends it if it then
    takes too long. This departs from the check of PRD `E01` line 6, which had a run stop at its processor limit
    too.
84. **Reading how much disk a run uses.** Can the service read how much disk a run uses while it runs? Nothing
    to decide now: the trial's row says yes or no, and Story 174.30 writes the answer into the PRD. Until then
    only two disk limits hold, the default and the ceiling.
85. **The trial install.** How does an engineer choose the trial install, the one without root access? With the
    option `--trial` on the same install command. Without root and without that option, the installer names root
    access as missing, changes nothing, and names the option as the other way.
86. **An install over an install.** If someone runs the installer again on a machine that already has the
    service, may it start the database afresh? Never. The installer finds the existing database, changes
    nothing, says so, and names the next step.
87. **Set-up codes.** Does a wrong set-up code count against the limit on failed attempts, and does a code that
    nobody has used stop working? Yes to both. A wrong code counts like a failed sign-in, 10 a minute from one
    address; an unused code ends after 24 hours (*proposed*), and a new code ends the one before it.
88. **The lost second factor.** When an administrator has got back in with a new code, does the lost second
    factor still work? No. It stops at the moment the new one is set, and every open sign-in of that account
    ends. API tokens stay, because each can be ended on its own.
89. **The top bar and the list of projects.** What do the bar at the top and the list of projects show in the
    first release? Only what works: the bar has the product's name, Projects and the person's page, Runs joins
    with Story 177.5, and the find box and Help are absent until they lead somewhere. The list shows each
    project's name, repository address, directory and the day it was registered; "Last run", "Going now" and
    "Your role" come later.
90. **The space for the name.** How does the space for the brand hold the long product name, and may a sentence
    use a shorter one? The full name stands in one line from 760 pixels up, and below that it has a row of its
    own, with the places in the row under it. No shorter form for now: every sentence uses PyForge Pipeline
    Workbench.
91. **The second look.** After the first real page exists, is the look right for the pages that follow? Nothing
    to decide now: the look is an appointment and no question. The operator looks at the page of Story 177.5, in
    both themes, as that Story's closing act, and the other pages wait by their order. Stories 175.10, 175.12 and
    175.13 do not come after 177.5 by their order, so they get it in their `after`.
92. **A project registered before the service could fetch.** What happens to such a project if its repository
    later turns out to be unreachable? It stays in the list, marked "Not read yet" with the reason, and its
    reported runs stay and go on arriving; no run starts here until a fetch has worked. The service tries once
    when the release with `E01` first starts, and again when someone asks.
93. **A new address needs a fresh sign-in.** Must a person confirm their sign-in again before they change a
    project's repository address? Yes, a sign-in confirmed in the last 10 minutes, on the page and through the
    API.
94. **A queued run and a new address.** What happens to a run that is waiting in the queue when its project gets
    a new repository address? It ends as `cancelled` before it starts, with the reason that the address changed,
    and the person asks again. A run that is already going on is not stopped.
95. **Kedro's usage reporting.** When an administrator allows Kedro to report its own usage, is it for one
    project or for the whole install? For one project, on its settings page, off by default. The project's own
    `.telemetry` file still decides inside it.
96. **The end of a run of several processes.** When several processes report as one run, when is that run over,
    and which end does it show if they disagree? It is over when every process that was heard has ended or gone
    silent, and no new one has started for 3 minutes. It reads `failed` if any process failed, else `lost` if
    any went silent, else `succeeded`; its end time is that of the last process, and a process that comes later
    is kept beside the closed record. A run of one process without a shared key still ends at its own end event.
97. **A file in the commit.** A run can read a file that is part of the commit. Is that file marked "unpinned",
    or just recorded as part of the commit? Recorded under the commit, and not marked unpinned.
98. **The path of a dataset.** Which setting in a project's catalog counts as a dataset's file path, and what if
    two entries name the same file? Until the reference run answers it: the fields `filepath`, `path` and
    `filename`, in that order, at any depth of an entry. Entries that lead to the same path are one dataset with
    one line of versions, and the page shows all their names.
99. **Personal data beside a lasting record.** How is personal data removed, when the record of a run is meant
    to last? For the estate's own use, by the PRD's recommendation: an owner prunes the versions that hold such
    data, now, with Story 178.8, and an administrator can later blank a named value in a parameter, a name or a
    log, which leaves an audit event. The blanking becomes a Story of its own, built before anyone outside the estate is offered the product. Counsel
    reads the rule, and until counsel has answered, the guide says that this is not solved.
100. **Four rules that no program can check fully.** How are INV-18, INV-21, INV-23 and INV-31 checked? INV-18:
     the build searches for licence keys and paid tiers, and a person signs a short review for each release that
     no feature is held back. INV-21: the build searches for known marks, and a written name review stands
     before the first public package. INV-23: ruling 73, and a person also reads the first commit and large
     additions. INV-31: the build checks the properties that `DESIGN.md` has tokens for, which are colour, type,
     corner, spacing, shadow and motion; line widths, the page widths at which the layout changes, and the
     places and sizes in a drawn graph are left out.
101. **Parameters that are not fixed.** What proves that a run is refused when its parameters are not fixed? The
     comparison that the Stories already make: the values that the job receives equal those in the stored
     request. No separate test of a refusal is asked for.
102. **The accessibility scanner.** Which program checks the pages for accessibility faults? `axe-core`, one
     file of a fixed version with its digest and its licence text, in the product's test folder, driven by the
     Playwright that the estate already has. It never goes into a release archive, and the library catalog gets
     an entry.
103. **The list of numbered lines and the signed reviews.** Where does the report on the numbered requirements
     get its list, and where do the signed reviews stand? The list is a small file in the product's folder,
     `contracts/numbered-lines.toml`, with each id, its release, and whether it moved or is held, and with the
     PRD version it was copied from. Signed reviews stand in `evidence/<commit>/reviews/` in the same folder.
104. **DuckDB beside Ibis.** Which version of the DuckDB database does the reference project use beside its Ibis
     library? DuckDB 2.0.1 with Ibis 12.0.0, as the project's floors and the lock have it today. No change for
     the trials.
105. **The independent count of runs.** Who builds the independent count of the reference project's runs,
     against which the product's own record is measured? Atlas builds it, as a small hook of its own in its
     settings. At the start of each run it adds one line to a file: the time, the pipeline and how the run was
     started. It uses nothing of the product.
106. **Atlas's two Stories.** Which piece of work adds the reporting hook to the reference project, and when?
     One new epic in atlas with two Stories: the reporting hook in its lock and settings, and the counter of
     ruling 105. They are written now through atlas's product owner, built after Story 177.3, and landed before
     the measured week of 177.10 begins.
107. **The size of release Run.** Above which size is the first release cut? Nothing to decide now. The operator
     sets the number in Story 174.30, with the estimate beside it.

Rulings 108 and 109 were given on 2026-12-25 in answer to two questions. Each is the operator's choice among the
options offered, and each line quoted is that option's line.

108. **The check before an agent's push.** "The private-proof scan runs before each push you make. Should it also run
     before a push that an agent session makes from your machine?" "Yes, a git hook (Recommended)", line: "Installed
     as a pre-push hook on this machine, so every push from it runs the scan, agents included. Anyone else's pull
     request waits for your own run." The scan is the script of rulings 73 and 75.
109. **The screen-reader walks of release Run.** "The screen-reader walks need Windows (NVDA) and a Mac (VoiceOver).
     Which is true?" "Waive both walks", line: "No screen-reader walk in release Run; dated waiver, due at the next
     release." The walks are those of Stories 175.15, 176.22, 177.11 and 178.10. The waiver is dated 2026-12-25, its
     owner is the operator and it expires at the next release, Watch. Its reason, in the lead session's reading of the
     answer: the operator has no Windows or Mac machine to walk on in release Run. Keyboard walks, scans and every
     other check stay. For release Run this takes the place of ruling 80, which stands from release Watch on.

Rulings 110 to 113 were given on 2026-12-25, after five reviews of release Run, in answer to four questions. Each is
the operator's choice among the options offered, and each line quoted is that option's line.

110. **What release Run publishes.** "The bar also wants a publication Story, and none exists. What does release Run
     publish?" "GitHub release only (Recommended)", line: "A tag pyforge-pipeline-workbench-YYYY.M.D with notes and
     built files on GitHub. Package indexes come with a later release, after the name search."
111. **The first release of ruling 70.** "Ruling 70 puts the trademark search \"before the first release\". Which
     release is that?" "Release Run (Recommended)", line: "The search is due before Run publishes anything."
112. **Kept files before counsel answers.** "Release Run keeps files that may hold personal data, and how data is
     removed still needs counsel. What does Run do?" "Ship, with a warning (Recommended)", line: "Kept files ship in
     Run; the product says no personal data may be put in until removal is decided." The question for counsel stays
     open and stops no Story of release Run.
113. **What counts as a signed record.** "Several gates are passed by a \"signed record\" a command checks. What counts
     as signed?" "Your own commit (Recommended)", line: "A dated file committed by you; the gate command checks the
     author of that commit." The lead session states one limit, and told the operator on 2026-12-25: an agent session
     on the operator's machine commits under the operator's name, so this check cannot tell the operator's record from
     one an agent wrote. It is one of the ways to green without judging that the test design lists.

Ruling 114 was given on 2026-12-25 in answer to a question that another session of the operator's asked. That session
passed the question, the option and its line on; this one did not see it asked.

114. **Who starts a Story.** "How may the fresh session start Story builds?" "Per release go-ahead", line: "One yes per
     release; it dispatches that release's Stories itself." The lead session reads it so: the approval of a release's
     Stories at one commit and this yes are two acts, and a Story that waits for a person still waits.

Rulings 115 to 121 were given on 2026-12-26 about release Run, in answer to seven questions. Each is the operator's
choice among the options offered, and each line quoted is that option's line.

115. **The reference project's weekly job.** "Workbench release Run must record the reference project's (atlas) weekly
     job for one measured week. That job runs on GitHub's machines, which cannot reach the service on your machine. How
     do its runs get in?" "Run it on your machine (Recommended)", line: "You start the weekly command once that week
     where the service runs. GitHub's own weekly run goes on and is not counted."
116. **The licences of what the release brings.** "The release file of workbench release Run brings other people's
     software with it. Which licences do you accept there?" "Strict libs, open programs (Recommended)", line:
     "Libraries our code imports: permissive, LGPL or MPL. Separate programs beside it, like PostgreSQL: any
     open-source licence. All listed." Counsel has not read it.
117. **The release tags.** "Should GitHub refuse to move or delete the workbench's release tags
     (pyforge-pipeline-workbench-*)? You would add the rule yourself before the first release." "Yes, add the rule
     (Recommended)", line: "A published version then always means the same code." Adding the rule on GitHub is the
     operator's act, due before Story 178.16.
118. **How the first Story is built.** "The first code Story (174.1) pushes to the public repository. You read the whole
     first commit (ruling 100). When, and how is it built?" "Read before push (Recommended)", line: "One interactive
     session builds 174.1, shows you the commit, and pushes only after your yes. Later Stories go through marshal."
119. **Root on the throwaway machine.** "The page's new section asks who runs a Story that needs a machine. Four
     workbench Stories install as root on the throwaway virtual machine (175.9, 176.20, 176.21, 178.13). May a build
     session use root without a password on that machine only?" "Yes, on that VM (Recommended)", line: "Story 174.32
     sets the account up. The four Stories run unattended. Your workstation gets no such account."
120. **The one way to green with no test.** "The page lists ways a check can turn green without judging. One has no
     test: a test that still passes when its change is taken out. Name it as a known limit for release Run?" "Name it
     as a limit (Recommended)", line: "Each Story still shows its tests failing first; no program checks that
     afterwards."
121. **Stale records.** "Walks and trials leave signed records. The page says a record speaks only for the released code:
     any later change to product source or lock voids it. Release Run follows that?" "Follow the page (Recommended)",
     line: "Old records are redone, or you sign a dated waiver with a reason. Honest, but more of your time near
     release."

Rulings 122 to 125 were given on 2026-12-26, in answer to four questions. Each is the operator's choice among the
options offered, and each line quoted is that option's line.

122. **The comparison of release Run.** Told that on 2026-12-25 another session had compared release Run of this product
     with the shared page and with pyforge-knowledge-packs (9 misses, 11 worth adding before building, 6 that can wait), and
     that everything in the first two lists is fixed on what the session was told is the operator's choice, and asked whether
     to record that choice: "Yes, record it (Recommended)", line: "I write a ruling in the product's Dream that names what was
     compared and what you chose. The shared page asks for it before building." What was compared, and each item's
     outcome, stand in the review file `review-release-run-against-the-bar-2026-12-25.md` of the planning folder. A check
     made after the answer found all nine misses fixed. Of the eleven, eight are fixed, two wait for an act that cannot
     come yet (B2, the product's test task after Story 174.1; B11, the tag ruleset before 178.16), and one is the
     estate's own file and not this product's (B3).
123. **The approval of release Run's Stories.** "Do you approve the 98 Stories of release Run at commit e39dc15a
     (local, not pushed yet)? Exceptions you accept with it: no screen-reader walks; one kind of weak test has no
     failing check; sandbox and two-machine checks have no CI job yet; no package index; the E19 part may move to the
     next release; Epic 177 may be built beside the trials; later releases open with a revisit Story; plan lines sit in
     steward's ticket." "Approve at e39dc15a (Recommended)", line: "I record the approval and mark the Stories ready.
     Building still needs your separate go-ahead." The go-ahead of ruling 114 is not given by this answer.
124. **Merging pull request 51.** "Pull request 51 carries release Run's planning. Earlier you said 'Let me look
     first'. When the full local gate and CI are green on the new commits, may I merge it?" "Merge when green
     (Recommended)", line: "I push, wait for the gate and CI, then merge with a merge commit."
125. **The risk of Epic 177.** "Epic 177 (record a run started elsewhere) is marked medium risk, but the test design
     scores one of its risks, a secret reaching a reader, at 9. Raise the epic to high?" "Raise to high (Recommended)",
     line: "The epic's mark then matches the test design. No Story's wording changes."

Before ruling 65 the operator had turned down two rounds of the naming study. Offered the study's five, the
operator answered: "something that goes with the Pyforge / Foundary theme is what id prefer". Offered four of
the study's words from the casting floor and the workshop, the operator answered: "why so much focus on cert and
mark ? doesnt gel with me at all - maybe look at purpose of kedro - kedro docs for better product names".

## What it looks like when real

**The console.** One page lists projects, and each project lists its pipelines, runs and datasets. A run form
is generated from the pipeline's typed parameters, so nobody types YAML to change a threshold. The graph shows
each node's state as it changes. Everything a mouse can reach, a keyboard can reach.

**The run engine.** A run is a commit, a locked environment, a set of parameters and the versions of its
inputs, fixed before it starts. It executes in isolation, with a time limit and a cancel that works, and it
ends in a state the service moved it to. After a restart of the service, no run goes on
claiming to be running past a stated limit.

**The store.** One ledger records every version of every dataset a run wrote: which run, which commit, how many
rows, what schema, where it lives. The first backend keeps the rows in PostgreSQL as JSONB, as the operator's
specification sets out, so a team needs no second storage system to start. A DuckLake backend, with its data in Parquet (ruling 20), follows under the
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
Airflow when a team has one. Where dataset rows live: PostgreSQL first, then DuckLake (ruling 20), under the one ledger. What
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
- The product's name holds no other party's mark. Kedro's marks belong to LF Projects, whose trademark policy
  says "A trademark should not be used as part of your product name" and allows "<your product name> for
  <mark>".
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

1. Answered by rulings 9 and 61: steward carries the chain, in a Spec folder under steward's initiative, and
   there is no tier for products.
2. Answered by rulings 65 to 68: the package, the folder and the command are `pyforge-pipeline-workbench`, a
   release's tag starts with that name, and in a title and on a page the product is PyForge Pipeline Workbench.
   The client's package is `pyforge-pipeline-workbench-client`, the two are imported as
   `pyforge_pipeline_workbench` and `pyforge_pipeline_workbench_client`, and the command comes with the client's
   package (ruling 71). No shorter form for a sentence on a page for now (ruling 90). No trademark register has been
   searched.
3. Answered in part by rulings 57, 60 and 63: this repository is public and holds the code until the root of
   record moves to the foundry, and the product gets no repository of its own. Where the public source stands
   after that is open. The operator decides it before the root of record moves, because the foundry is private.
4. Answered by ruling 10: project code is untrusted, and each run has a container. What a container costs
   on every start is still to be measured.
5. Answered by rulings 11, 22 and 52: one machine first, with root used at install and again for four things.
   When a cluster install with an identity provider follows stays open.
6. Which git hosts, beyond GitHub?
7. Answered by ruling 31: the run engine stands alone, so that the product installs without the platform host
   (`pyforge-pipeline-workbench:AD-1`).
8. Answered by ruling 32: the product uses neither Kedro's server nor its service session while Kedro calls
   them experimental (`pyforge-pipeline-workbench:AD-57`).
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
- [[foundry-regenerate-not-fold]] and [[foundry-capability-ledger]]: what the foundry takes over is rebuilt from
  its seed, and each capability gets a row. A product's folder is the exception: it moves as it is (ruling 64).
- [[pyforge-unifying-strategy]]: the lanes, and the rule that keeps Kedro out of Django views.
- [[pyforge-atlas]]: the estate's Kedro home, with a session-backed MCP face to learn from.
- [[pyforge-warden]]: the dependency and vulnerability gate a run's environment should pass.
- [[pyforge-mason]]: packing a locked environment for a host with no internet.
- [[pyforge-herald]]: the docs, the decks and the public face.
- [[feature-flag-governance]]: every capability ships off, behind a flag.

## Realization log

- **2026-12-23.** Seeded. Nothing is built and no Spec is minted. Ten research tracks ran; their digests are
  not in this tree yet, and the three that describe the concept's private source stay out of it.
- **2026-12-23, the stress test.** A press release and its hard questions, written the same day, judged that the concept survives but narrower than this Dream, named the
  customer as its weakest point, and proposed shipping the record before the run button. It found three lines
  here that said more than the research supports: that the orchestrators charge for sign-in (true of two, not
  of Airflow or Argo), that replay returns the same run, and that the record is complete. All three are
  corrected above, and open questions 11 and 12 carry what it left unsettled.
- **2026-12-24, the Spec unit.** The planning set moved into steward's initiative as the Spec unit
  `pyforge-pipeline-workbench`, at `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/`: a PRD, an
  architecture spine, a design, a test design, the stress test, a naming study, three independent reviews and
  nine research digests from public sources. Steward's ticket carries 38 capability lines, `PPLWKB-CAP-1` to
  `PPLWKB-CAP-38`, and five epics with no Story yet: one for the trials that come before anything is built,
  then the Run stage's four. Thirteen research tracks ran in all; four of their digests draw on private
  sources and stay out of this repository. Every document is a draft:
  the name, the OKR bands and the stop rules are open, so no capability line is marked ready, this Dream stays
  `dreamt`, and nothing is built.
- **2026-12-24, newest versions.** The operator ruled: "we want to make sure we are always using the most
  current version of libraries ... we need to make sure we start with the latest versions we can get from
  conda-forge -- for all libraries". The newest set solved together on Python 3.14 in a scratch environment:
  Kedro 1.9.0, Kedro-Viz 12.6.0, kedro-datasets 9.6.0, kedro-dagster 0.8.1, Vizro 1.0.1, Dagster 1.13.35, DuckDB
  2.0.1, Ibis 12.0.0. Four knowledge bases under `.claude/docs/` describe those versions and no others; a fifth
  describes the EGM review plugin as installed. Three parts of the newest set do not work as shipped (`kedro-mcp`
  fails to import beside `fastmcp` 4.2.11; `kedro-mlflow` and `kedro-docker` as conda-forge has them do not fit
  Kedro 1.9.0), and a fourth fault, Ibis 12 with DuckDB 2 in `ibis.TableDataset`, is read from the code and not
  run. The spine still starts from Kedro 1.6.0 and is to move. The estate's atlas environments moved to
  the newest Kedro and Vizro versions the same day, in a change of their own; they hold Dagster 1.13.28.
- **2026-12-24, documentation and the public face.** The operator asked that the herald work be part of the
  plan. The PRD gained `E33`, the product's own public site, and steward's ticket a thirty-ninth line,
  `PPLWKB-CAP-39`, parked like the other later lines. The estate's own deck, poster and docs pages for this
  product are herald's: `HERALD-CAP-68` and herald's Epic 76, from the entry of the same date on
  `docs/dreams/pyforge-herald.md`.
- **2026-12-24, the staged review and rulings 27 to 38.** The PRD and the spine each went through the staged
  review of the EGM plugin, version 0.2.0, with a checkpoint for the operator after every stage: 106 findings on
  the PRD and 98 on the spine. The operator then took twelve decisions, rulings 27 to 38 above, and ruled one by
  one on every finding of the PRD that had a proposed fix or a contest. PRD version 1.7.0 carries the result.
  The spine's findings are open. The spine, the design, the test design and steward's ticket do not carry
  rulings 27 to 38 yet, and the record of the review lists what each of them owes:
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-egm-staged-2026-12-24.md`.
- **2026-12-24, the spine's findings and rulings 39 to 42.** All 98 findings of the staged review on the spine
  were classed for a fix. The proposed text failed six independent reviews at first and passed at the fourth
  round. Its claim that a taken-over web process reaches no project secret was withdrawn, not defended. The
  operator took four decisions, rulings 39 to 42 above, and accepted all 182 edits together. Spine version
  1.1.0 carries rulings 27 to 42, starts from Kedro 1.9.0, and departs from PRD 1.7.0 in six places, each a row
  in its table of differences. The PRD, the design, the test design and steward's ticket do not carry these
  changes yet, and the record of the review lists what each of them owes.
- **2026-12-25, the PRD catches up.** PRD version 1.8.0 takes over the six places where the spine departed from
  it, corrects four sentences of fact, and marks what rulings 39 to 42 settle. `E05` gains a line for the block of
  a commit, and the branch list now holds from release Run on. The operator accepted the 47 edits together. The
  design, the test design and steward's ticket are still behind, and nobody has said who may change a project's
  repository address.
- **2026-12-25, the design, the test design and steward's ticket catch up.** The three now carry rulings 27 to
  42, PRD 1.8.0 and spine 1.1.0. The design is version 1.1.0: it holds back the parts page (ruling 28), shows
  one account until `E05` (ruling 29), and gives the block of a commit a place (ruling 42). The test design has
  76 scenarios where it had 66. Steward's ticket gains `PPLWKB-CAP-40` for the block of a commit, and
  `PPLWKB-CAP-8` now says that each fact is marked observed or reported. `E16` is built beside the trials, so
  its epic stands before the epic of the run button (ruling 30). The operator accepted the three drafts
  together, with their authors' choices where a question was open; none of those choices is a ruling. By the
  PRD's reading the four stop rules are now the one decision that keeps the unit from `ready`. Nobody has said
  who may change a project's repository address, and the record of the review lists what each file still owes.
- **2026-12-25, the contract is ready and the product is to be built here.** The operator gave rulings 43 to 60
  in one day. The stop rules are accepted, so the Spec unit reads ready: its 40 capability lines carry a ready
  marker, and this Dream reads `specified`. An owner may change a project's repository address (PRD `E01`, line
  23). The product's code is to be built in this repository, in one folder that is installed as a package in
  every test lane (ruling 57), and the trials run by hand (ruling 59). The estate's list of flag exemptions
  gains `standalone-product` for the Stories that build such a product (ruling 58; doctor Story 89.8). PRD
  1.9.0, spine 1.2.0, design 1.2.0, the test design, the stress test 1.3.2 and steward's ticket carry rulings 43
  to 59. Two things are not done. Ruling 60, one monorepo with no repository of the product's own, is recorded
  above and carried by no other text yet. The Stories of the five Run epics (ruling 55) are mapped in a draft
  and not cut. Both wait for the pattern that this product shares with the knowledge-pack tooling, which another
  session defines first. Before the first code the operator still owes the name, the place of the check for the
  earlier private proof, and an address and a response time for security reports. The record of the review lists
  what each file still owes.
- **2026-12-25, rulings 60 to 64 and the Stories of the Run epics.** The estate gets one monorepo and the
  product no repository of its own (ruling 60), and the pattern for products is ruled: the plan stays a Spec
  unit under steward (61), a release carries the tag `<slug>-YYYY.M.D` (62), the code is public here until the
  cutover (63), and the folder moves to the foundry as it is (64). This file, PRD 1.10.0, spine 1.3.0, the test
  design and steward's ticket are in line with these rulings, and the stress test 1.3.3 marks the question that
  they answer. What the runner of ruling 48 waits for is open again, and the operator decides it. The five Run
  epics have their Stories, 90 in all (rulings 55 and 56). They were read by independent reviewers in up to four
  rounds. Nothing is built. The first Story writes the first code, and it is blocked until the product has a
  name. Before that code the operator also owes an address and a response time for security reports and, with
  the architect, the place of the check for the earlier private proof. Steward owes what starts the product's
  test lanes here, and its word on whether the product's lock may carry the test environments. The record of the
  review says how all this was checked, and lists what each file still owes.
- **2026-12-25, the name, rulings 65 to 68.** The product is PyForge Pipeline Workbench. Its package, its
  folder, the command that a person types and the start of a release's tag are `pyforge-pipeline-workbench`. The
  prefix `pyforge-` is a rule for every product, so steward's Dream holds it. PRD 1.11.0, spine 1.4.0, the
  design 1.3.0 and the test design carry the name. The stress test 1.3.4 says at its head that the name is
  chosen; its text and the design's sketches keep `[NAME]`. The naming study records that the operator took none
  of its names. Not ruled are the name of the client's package and the names under which the packages are
  imported, which the architect answers before the first code Story, and a shorter form of the name for a
  sentence on a page. No trademark register and no domain has been searched. Before the first code the operator
  still owes that search, an address and a response time for security reports and, with the architect, the place
  of the check for the earlier private proof. Steward owes what starts the product's test lanes here, and its
  word on whether the product's lock may carry the test environments. The record of the review lists what each
  file still owes.
- **2026-12-25, rulings 71 to 74, for the first code.** The client's package is
  `pyforge-pipeline-workbench-client`, and the command comes with it. The two packages are imported as
  `pyforge_pipeline_workbench` and `pyforge_pipeline_workbench_client`. People report a security problem through
  GitHub's private vulnerability reporting on this repository, and a report is answered within 14 days; the
  setting is not turned on yet. The check for the earlier private proof is a script that the operator runs
  before each push, with its list in a private file outside the repository. The product's tests run in a CI job
  of their own, which starts only when the product's folder changes, and the product's lock carries test
  environments for Python 3.11 to 3.13 and pandas 2 and 3. PRD 1.13.0, spine 1.5.0, the test design, steward's
  ticket, Epic 174 and the Stories that waited for these answers carry the rulings. Story 174.1, the first code,
  keeps one open question: who writes the script, and whether it also runs before a push that an agent or another
  person makes. Before its code is pushed the operator answers it, turns that setting on and runs the check.
  Nothing is built. The record of the review lists what each file still owes.
- **2026-12-25, rulings 75 to 107, for release Run.** The operator approved a list of 31 answers to the
  questions that release Run still had, and gave two more: a session writes the script of ruling 73, whose list
  of names only the operator holds, and one Story at the end of release Run builds the load seeder and runs the
  load test. PRD 1.14.0, spine 1.6.0, the design 1.4.0, the test design, steward's ticket, the five Run epics
  and their Stories carry the rulings. The spine gains one decision, `pyforge-pipeline-workbench:AD-72`, for the six aids that
  make the service testable. A run that wants more processor time than its limit is slowed down and not stopped,
  where the PRD had it stop. Release Run has 91 Stories now. Eight of them keep a question: whether the script
  also runs before a push that an agent or another person makes (174.1); the second look at the first real page,
  which three pages of the install cannot wait for by their order alone (175.10, 175.12 and 175.13), and whose
  approved `after` line was not written, because the ticket check refuses it; and the
  Windows machine and the Mac for the four screen-reader walks. Counsel still reads the rule on personal data
  before kept files ship. Atlas owes an epic with two Stories. Nothing is built. The record of the review lists
  what each file still owes.
- **2026-12-25, rulings 108 and 109.** The check for the earlier private proof is to be installed as a pre-push hook on
  the operator's machine, so every push from it runs the scan, an agent session's too, and anyone else's pull
  request waits for the operator's own run. Release Run makes no screen-reader walk: both walks are waived until
  release Watch. PRD `INV-19` and `INV-23`, the spine, the design, the test design, steward's ticket, the Run epics
  and their Stories carry the two rulings. Three Stories of release Run keep a question, the second look at the
  first real page (175.10, 175.12 and 175.13). Nothing is built.
- **2026-12-25, private vulnerability reporting is on.** The operator turned the setting of ruling 72 on. The lead
  session read it from the GitHub API that day: enabled for this repository. Story 174.1 still checks it.
- **2026-12-25, rulings 110 to 113, after five reviews of release Run.** The press release, the naming study, the
  design system, the test design and release Run's Stories were each reviewed by a session that wrote none of them.
  The operator then ruled that release Run publishes a GitHub release only, that release Run is the first release of
  ruling 70, that kept files ship with a warning against personal data, and that a signed record is a dated file the
  operator commits. The fixes and the review files follow this entry.
- **2026-12-26, ruling 114, and a reading of release Run against the shared page.** The operator gives one yes for each
  release, and the building session then dispatches its Stories itself (ruling 114). One reader held release Run against
  the bar of `docs/how-to/plan-and-build-a-pyforge-product.md`, and the operator had every point of parts A and B fixed
  before any building. PRD 1.15.0, spine 1.7.0, the design 1.5.0, the test design, steward's ticket, the five Run epics
  and their Stories carry that and rulings 110 to 113. Release Run has 98 Stories. Three questions for the operator are
  open: how the runs of the reference project's weekly job get on record, which licences the release archive may bring,
  and whether a ruleset protects the release tags. The first holds Story 177.10 and the three that close the release.
  The entry above on the name says that the trademark search is owed before the first code. Rulings 70 and 111 moved it:
  it is due before release Run publishes anything. Nothing is built.
- **2026-12-26, rulings 115 to 121, and release Run brought to the shared page's bar.** After rulings 110 to 113 one
  session turned five reviews and a reading against the bar into changes, and three others that wrote none of them
  reviewed the result, one against the page's section *What every first release carries*. Release Run has 98 Stories.
  Atlas has its Epic 60 with two Stories. The operator ruled the weekly job, the licences, the release tags, how Story
  174.1 is built, root on the throwaway machine, the one way to green with no test, and stale records. The operator has
  not yet approved the Stories.
- **2026-12-26, rulings 122 to 125: the Stories of release Run are approved.** The operator recorded their choice from
  the comparison of release Run with the shared page, approved the 98 Stories at commit `e39dc15a` with the named
  exceptions, said pull request 51 is merged once the full local gate and CI are green, and raised Epic 177 to high risk.
  Nothing is built. The go-ahead to build release Run is still to be given.

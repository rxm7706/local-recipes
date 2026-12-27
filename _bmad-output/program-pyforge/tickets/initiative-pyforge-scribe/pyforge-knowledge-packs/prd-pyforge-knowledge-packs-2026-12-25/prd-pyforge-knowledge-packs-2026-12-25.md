---
title: "Knowledge packs a repository can make, keep current and prove"
template: prd
label: "Initiative PRD"
version: 1.7.1
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - docs/dreams/pyforge-knowledge-packs.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25, A product is built here, stands alone and moves as it is)"
  - "docs/dreams/pyforge-scribe.md (the two entries of 2026-12-25 on knowledge packs)"
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md (decision AD-10)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t1-field.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t3-publishing-channels.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t4-harness-loading.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t5-estate-prior-art.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/reviews/review-prd-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/naming-pyforge-knowledge-packs-2026-12-25/naming-pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prfaq-pyforge-knowledge-packs-2026-12-25/prfaq-pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md
  - docs/how-to/configure-your-coding-agent.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md (the first product's PRD, read for form only)"
---

# Knowledge packs a repository can make, keep current and prove

The operator named the product's package and its command on 2026-12-25: `pyforge-knowledge-packs` (ruling 22). This
document keeps saying "the product" in its prose. `pyforge-knowledge-packs` stays the name of the Spec unit and of its
planning folder. The verbs after the command, such as `check`, are placeholders that the design system names.

**What to read, and what to skip.**

| Who reads | Read | Skip |
|---|---|---|
| Anyone, first (about ten minutes) | [Problem and users](#problem-and-users), the four releases in [Scope](#scope-and-non-goals), [Never](#never), [Journeys](#journeys) | The rest |
| The operator | The same, then [What the first plan becomes](#what-the-first-plan-becomes) and the tables in [Deferred decisions and risks](#deferred-decisions-and-risks) | The numbered lines in the epic map |
| Whoever designs, slices or builds | [Invariants](#invariants), [The pack contract](#the-pack-contract), and the epic in hand with its numbered lines | Every other epic's numbered lines |

## Table of Contents

- [Problem and users](#problem-and-users): who this is for, what it is, what it does not promise
- [OKRs](#okrs): how a release is graded, and what counts while the estate is the only user
- [Scope and non-goals](#scope-and-non-goals): four named releases, what comes never, what already exists beside it
- [Invariants](#invariants): rules that every epic keeps
- [The pack contract](#the-pack-contract): the shared nouns, and where the contract leaves AD-10
- [Journeys](#journeys): three people and an agent
- [Capabilities Matrix](#capabilities-matrix): parts, epics and OKRs on one page
- [Epic map](#epic-map): `E01` to `E13`, in build order
- [What the first plan becomes](#what-the-first-plan-becomes): the ten held entries, the five capabilities, the seed
- [Alternatives considered](#alternatives-considered): what else was possible, and why it is not the plan
- [Deferred decisions and risks](#deferred-decisions-and-risks): the Dream's open questions, what someone must decide
- [Assumptions](#assumptions): what the operator has not confirmed

## Problem and users

**For** the people who will design this, slice it into tickets and build it. It builds on four things:

- the Dream, [Any repository gives its agents current knowledge of the tools it uses](../../../../../../docs/dreams/pyforge-knowledge-packs.md).
  Its [operator rulings](../../../../../../docs/dreams/pyforge-knowledge-packs.md#operator-rulings-2026-12-25)
  are settled, and "ruling 9" here means number 9 there. Rulings 17 to 21 answer the five questions that version
  1.2.0 of this document carried to the operator, rulings 22 to 25 came after the naming study and the press
  release, rulings 26 to 29 while the design system, the test design and the tickets were written, and rulings 30 to 35
  when the plan was approved and made ready to build;
- the pattern for products, in [steward's Dream](../../../../../../docs/dreams/pyforge-steward.md), entry of 2026-12-25,
  *A product is built here, stands alone and moves as it is*. It binds this product, and
  [What the pattern fixes](#what-the-pattern-fixes) lists what it settles;
- decision AD-10 of
  [scribe's architecture spine](../../architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md),
  the pack contract of the estate's own plan, where the product's contract starts;
- five research digests of 2026-12-25, cited as T1 to T5: [the field](../research/t1-field.md),
  [version files](../research/t2-version-files.md), [publishing and channels](../research/t3-publishing-channels.md),
  [harness loading](../research/t4-harness-loading.md) and [estate prior art](../research/t5-estate-prior-art.md). The
  author read the digests, not the pages behind T1 to T4.

One independent session read version 1.0.0 against the Dream, the pattern and the tree, and a second one checked
version 1.1.0. [Their findings](../reviews/review-prd-2026-12-25.md), and what became of each, are beside this
document. A later session read the planning set as a whole, and [its review](../reviews/review-planning-2026-12-25.md)
says what became of each finding. The [architecture spine](../arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md)
fixes what the epics share; its decisions are cited `pyforge-knowledge-packs:AD-n`.

The **operator** is the person who commissioned the product. The **estate** is the operator's own repositories; this
one holds the estate's plans. **Scribe** is the estate's work area for its knowledge, and it carries this plan (ruling
16). A **harness** is a coding agent's host program, such as Claude Code, Copilot, Cursor or Devin. A **tool** is a
library, a framework or a method that a team works with. **The first plan** is the estate's plan of 2026-12-25 for its
own knowledge bases, which is on `main` and of which nothing is built. **The Spec** is the list of this product's
requirements in [scribe's initiative ticket](../../initiative-pyforge-scribe.md). It holds the unit
`pyforge-knowledge-packs` with two Constraints lines and thirteen capability lines, `KNWPCK-CAP-1` to `-13`, registered after this document was first written. This document assigns no capability id,
no id prefix, no epic ticket and no Story: the ids `OKR-n`, `INV-n` and `E01` to `E13` are this document's own.

**What is ruled and what is proposed.** A sentence is ruled where it names a ruling or the Dream's Constraints,
and only as far as the ruling's own words go. The pattern holds four rulings, and three lines that the sessions of
the two products agreed and the operator did not object to; this document keeps all seven as binding. A sentence that names AD-10 follows the lead session's design, which the operator has not ruled line by
line; AD-10's own numbers, such as ten questions and 150 lines, are of that kind. Everything else is the product
manager's proposal: every OKR band, every line added to the non-goals, every invariant and every numbered line of the
epic map that names no such source. The word *proposed* marks the ones a reader might take for settled.

**The problem.** A team's agents write code against tools that change faster than a model's memory. The team writes
down what is true of a tool at the version it uses. Then the repository moves to a newer version, and the note still
reads as true. Nothing goes red. The next agent follows it. Scribe's Dream records one case study in which drift was
the largest class of an agent's failures, 48 of 118.

The estate has this problem seven times. Seven knowledge bases, 9,233 lines, sit in a folder one harness names. One
has a currency check; the other six carry no record a program can read of what they were verified against (T5). The
operator asked: "why is the nowledge bases sit under .claude/docs/ - what if i only have github copilot or devin"
(ruling 1).

**What this is.** One open-source command-line tool that a repository installs. With it a team lays a **knowledge
pack** for a tool in the form every harness loads as a skill, records which versions the pack was verified against,
and says where the repository holds those versions. A check that needs no network then fails a pull request when the
repository has moved past a pack, and names the next step. The tool also turns the packs into pages a person can read,
lists the tools that have no pack, names upstream releases no pack has read, and, on a person's ask, measures whether
a pack helps. A skill that ships with it teaches a harness to use all of this.

**What the three words do not promise.** Every page of the product must keep to these limits.

| Word | It means | It does not mean |
|---|---|---|
| **Current** | For each pin that a pack's record names, the version the repository holds agrees with the version the pack was verified against | That what the pack says is right, or that it covers everything that changed between two versions |
| **Loaded** | The pack is a valid skill in a folder that the harness's own documentation names, and, where a person has looked, the harness lists it | That a model opens the pack, or follows it |
| **Proved** | On the pack's own questions, on one harness on one date, more answers held the expected text with the pack than without it | That the pack makes real tasks succeed. The questions are chosen because a model answers them wrong from memory, so the result shows that the pack carries the answers and that the harness finds them |

**Why now.** The parts exist apart, and nobody was found to join them (T1, 27 pages read on 2026-12-25).

- The Skills CLI installs, locks and updates skills across 78 agents. It validates no skill and checks no dependency
  version.
- Two tools follow the version a repository has installed, `vlt skills` and `library-skills`. They link the skills
  that a library ships inside its own package, and no check was found in either.
- Two tools were found that compare a skill's recorded version with another, TanStack Intent and `skills-check`.
  Intent's `stale --check` compares with the installed package, or else with npm's newest, and exits 1 on drift; it
  is listed among the commands for a library's maintainers, and its pages do not settle whether it can run in a repository that only uses the library.
  `skills-check` compares with the newest version on npm; its README does not say that it reads a lock, and the exit
  code of its check for a stale skill was not confirmed.
- Tessl matched its packages to a project's dependencies from November 2025 and removed that in April 2026.
- No published tool was found whose main job is to tie a skill to the versions in a repository's own lock and to fail
  when the repository moves past them (medium confidence: twenty searches, not a search of every registry; one project
  that a search summary describes as doing part of it could not be opened). Every version-staleness check found uses
  npm package versions; none was found for PyPI, conda, pixi, Cargo or Go.
- The Agent Skills specification has no field for the version of a tool that a skill describes. Two tools each
  invent one.

The Dream's [Why now](../../../../../../docs/dreams/pyforge-knowledge-packs.md#why-now) holds the estate's own reasons.

**The first user is the estate itself.** Its plan of 2026-12-25 turns the seven knowledge bases into five packs. Ten
entries of that plan describe tooling, and the operator held them: "Hold until product Spec (Recommended)" (ruling
15). The product is built first, and the estate then moves its packs with the installed product.

**The next users,** in the order they are likely to come (*proposed*):

1. The operator's other repositories, `python-foundry` first, which is to be rebuilt from this one's plans.
2. A team outside the estate that holds its versions in another file than `pixi.lock`, most likely `uv.lock`, and
   runs agents on more than one harness.
3. A team that takes a pack another team wrote, as the Dream's fourth paragraph describes.

**What that leaves untested.** The estate builds the product, writes the packs and has one maintainer. Its use can
show that the product works. It cannot show that anyone else wants it, and it cannot show that packs help: scribe's
Dream records one study in which instruction files gave no reliable gain and cost about a fifth more. The proof of
release Prove exists to answer that for each pack, and it may answer no.

Four invented characters stand for the users:

| Who | Their job | What they cannot do today |
|---|---|---|
| **Imre**, keeper of the estate's knowledge | Writes what is true of Kedro, Vizro and the rest at the versions the estate runs | Know, on the day a lock refresh lands, which of 9,233 lines it made false |
| **Dana**, lead of a team in another repository | Moves the team to new versions of a fast library, with agents on Copilot and Claude Code | Give every agent the same notes, or learn that the notes are behind before an agent acts on them |
| **Dana's agent**, an AI assistant on any harness | Writes code against the library | Tell a note verified last week from one verified a year ago |
| **Noor**, a sceptic who pays for the context | Asks whether twelve more skills in the list earn their room | Get an answer that is a measurement and not an opinion |

**Not for** a team whose tools change slowly enough for a model's memory, or one that wants its library's documents
fetched at run time by a service; several such services exist (T1).

## OKRs

Every band below is the product manager's proposal, and stays one until its figure has been measured. The product
sends no usage data home (INV-4), so each figure comes from a release rehearsal, from the product's own check on a
tree, or from another source that its row names.

**Objective 1. The estate makes, checks and refreshes its own packs with the installed product, and keeps no copy of
the tooling.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Estate packs held | Of the estate's five planned packs, those that pass the standard, are no draft, and have every pin judged by the check | 0 | 1 | 5 | 5, and no known gap older than 30 days | The product's check on the estate's tree, at each release of the product | E02, E05, E06 |
| **OKR-2** Held entries built | Of the ten entries of the first plan that wait for this product, those rewritten against it and built | 0 | 6 | 8 | 10 | The estate's ticket tree, at each release | E01, E02, E03, E04, E05, E06, E08, E09, E10, E11 |
| **OKR-3** Reds that needed a change | Share of the check's red results on the estate's pull requests after which the text of a snapshot changed. A red cleared by moving a record alone, by loosening a rule or by writing a gap counts against | Not measured | 50% | 70% | 90% | A tally kept by hand for the first three months of use | E04, E05 |
| **OKR-9** Wanted tools covered | Of the tools on the estate's wanted list on the day release Show ships, those that have a pack that is no draft six months later | No list exists | 25% | 50% | 75% | The catalog, six months after Show | E08, E09 |

**Objective 2. Another repository goes from nothing to a checked pack in minutes, whatever file holds its versions.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-4** Time to a first checked draft | Minutes from the install command, on a clean repository, to a check that exits 0 and names a first pack as a draft, with what it still lacks | No install exists | 15 | 5 | 2 | A timed script on fixture repositories, each release | E01, E02, E03 |
| **OKR-5** Version files read | Kinds of version file for which a fixture repository shows the check right both ways: 0 when the versions agree, 1 after one moves | 0 | The estate's six kinds (T5) | Those and `uv.lock`, `pylock.toml`, `poetry.lock`, pinned requirements, `package-lock.json` | Every reader the release names | The fixture suite, each release | E04 |
| **OKR-6** Outside repositories | Repositories outside the estate that kept a pack under the check for 30 days and said so in public | 0 | 1 | 3 | 10 | An adopters file and the issue tracker, six months after the product is first offered outside | E01, E12, E13 |

**Objective 3. A pack earns the room it takes.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-7** Gain | For each pack with a proof run: share of its questions answered as expected with the pack, less the share without it | Not measured | 20 points | 40 points | 60 points | The proof's rows, at each proof run | E10 |
| **OKR-8** Harnesses with evidence | Of the seven harnesses the estate serves (Claude Code, Cursor, Antigravity, Codex, GitHub Copilot, Devin and Gemini CLI), those on which a person saw a pack in the harness's own skill list | 0 | 3 | 5, Copilot and Devin among them | 7 | The harness table (`E12`), each release | E07, E12 |

**What the bands rest on.** OKR-6 and OKR-9 are guesses: nobody has measured demand, or how fast one maintainer
writes a pack. OKR-7 is a guess too, and its questions are chosen to be hard without the pack, so it flatters; read it
beside its counter-metric. OKR-8's Passable and Good follow ruling 18: the three installed harnesses, then Copilot and Devin, which ruling 1
names. Ruling 24 sets no day for those two. On 2026-12-19 three of the seven had a
binary on the operator's machine, Claude Code, Cursor and Antigravity, and no live run of any was on record
(`docs/how-to/configure-your-coding-agent.md`).

### What counts while the estate is the only user

| Read as a grade | Read as findings, not a grade | Waits for outside repositories |
|---|---|---|
| OKR-1, OKR-2, OKR-4, OKR-5, OKR-9 | OKR-3, OKR-7 and OKR-8, because the estate has one maintainer and has run no harness for a record | OKR-6 |

### Counter-metrics

Each line counts a wrong way to reach the figure it stands beside.

| For | What is counted | Target |
|---|---|---|
| **OKR-1** | Known gaps, and the age of the oldest: a green check reached by writing a gap down | None older than 30 days |
| **OKR-1** | Pins taken out of a record, or marked in the registry as not held, in the period: a green check reached by verifying against less | None; watched |
| **OKR-2** | Files of the estate that do what the product does. Today one: the conda-forge currency test (T5) | 0 |
| **OKR-3** | Pins whose rule was loosened from `equal` to `floor` in the period | None; watched |
| **OKR-4** | Steps of the timed script that a person must type beyond the install, `init` and `check` | 0 |
| **OKR-6** | Repositories that stop within 90 days | None; watched |
| **OKR-7** | Packs marked as giving no gain that stay unreviewed for 30 days | 0 |
| **OKR-8** | Rows of the harness table that claim more than their evidence | 0 |
| **OKR-9** | Characters that the descriptions of a repository's packs add to a harness's skill list | The cap of `E02`, line 8, times the number of packs |

## Scope and non-goals

The product is new code. It grows from AD-10, which is a design and not code, and nothing of the estate's tree comes
with it (INV-1).

**What is inside** is ruled (ruling 12, "All tooling (Recommended)"): the pack format and the registry, the scaffold,
the standard and currency check, the refresh procedure, the page generator, the coverage list, the growth rule, the
upstream watch, the proof, and a skill that teaches a harness to use them; none of the estate's own packs.

### What the pattern fixes

The pattern is steward's to state and this document's to keep. For this product it settles:

- the code sits in one folder, `src/domains/<slug>/`, with its own manifest, lock, tests and licence, and imports
  nothing of the estate (INV-1);
- the unit has one id prefix of six capitals, registered in the capability id map before its first line;
- a release carries the tag `<slug>-YYYY.M.D` and builds that folder's own packages (INV-6), and another repository
  installs the built package, never the path (INV-2);
- the public source is this repository until the cutover, and the folder moves to `python-foundry` as it is;
- the folder and the tag carry the `pyforge-` prefix, as the package does (the operator's ruling for every product, in
  steward's record of the pattern). So the folder is `src/domains/pyforge-knowledge-packs/` and the tag
  `pyforge-knowledge-packs-YYYY.M.D`, and the Spec unit keeps its slug;
- a Story that builds the product carries `flag-exempt: standalone-product`, and the unit's rows in the capability
  ledger get their paragraph in the mode rules when they are minted.

**The whole product is planned, all four releases** (rulings 26 and 29). The operator's words: "I want to reach a point
where the entire product and all releases are planning complete - we can always edit and enhance as we progress and
check / refine with every release - e.g revisit at run ready". So every release has its decisions, its messages, its
tests and its Stories now, and **before the first Story of a release is built, its plan is revisited** against what the
earlier releases taught. This document reads "revisit at run ready" as that step; the reading is this document's.
**Release Keep is what must be ready before building starts** (ruling 35): a later release's Stories and detail are
finished at its revisit.

**Four releases.** What release Keep holds is ruled (ruling 19, "Keep: E01 to E07 (Recommended)"). The names, what
the three later releases hold, and their order are *proposed*.

| Release | A repository can | Epics |
|---|---|---|
| **Keep** | Install the product, lay a pack, say where its versions are held, be told on a pull request that a pack is behind, and refresh it by one procedure | E01 to E07 |
| **Show** | Read the catalog, each card and each snapshot as pages, and see which of its tools have no pack | E08, E09 |
| **Prove** | Measure, on a person's ask, whether a pack helps; hear of upstream releases no pack has read; read on which harnesses a pack was seen to load | E10, E11, E12 |
| **Share** | Take a pack that another repository wrote and hold it to its own versions | E13 |

The product is offered to repositories outside the estate with release Keep (ruling 23, "With the first release").
Release Keep is the first because six of the estate's ten held entries wait for it, and because a pack without the
check is a file that other tools already install.

### What the estate needs first

The estate moves its five packs with release Keep. That needs readers for the six places where the estate holds a
version (T5): `pixi.lock`, and five that are a key in a TOML, JSON or YAML file. The estate's own pages and coverage
list wait for Show, and its proof and upstream watch for Prove. The section
[What the first plan becomes](#what-the-first-plan-becomes) says which held entry waits for which release.

### Never

The Dream's four non-goals, in its words:

- **Not the knowledge.** The product gives a pack its shape, its checks and its refresh. What a pack says about a tool
  is written by the people and agents who use the tool.
- **Not a memory for agents.** It keeps what is true of a tool's versions. What a team decided, and what a session
  learned, stay where the estate keeps them.
- **Not a harness.** It does not load skills. It writes what harnesses already load.
- **Not a repository of its own** (ruling 10).

Ruled since:

- **No index of the packs** (ruling 20, "No index (Recommended)"). Packs stay easy to search with each harness's own
  file tools, and the estate's recall stays scribe's.

Added by this document (*proposed*):

- **No model writes a pack inside the product.** This is how this document reads the first non-goal: no command of
  the product writes a pack's content with a model.
- **The second non-goal holds for every repository:** what another team decided stays where that team keeps it.
- **Not an installer of skills.** Bringing a skill's folder from one repository to another is the Skills CLI's work
  (T1). The product starts where the folder has arrived (`E13`). Ruling 5 named the Skills CLI as a route of the
  first plan; that it stays the route here is this document's reading.
- **Not a registry or a marketplace of packs.**
- **Not a documentation site.** It writes Markdown pages; a repository's own site carries them.
- **No service.** Nothing of the product runs between commands, and nothing of it is hosted.

### Beside what already exists

| Neighbour (T1) | What the product does with it |
|---|---|
| The Skills CLI: install, lock, update across harnesses | Uses it for moving a pack between repositories. Rebuilds none of it |
| `skills-ref`, the specification's reference validator, which calls itself a demonstration | The product's standard holds the same rules of the specification, and a test compares the two on the product's fixtures |
| Skill Forge, installed in the estate: a model session compiles a skill from source code and audits it against that source (T5) | A way to draft a pack's content, which stays outside the product. Its audit compares a skill with its source; the product's check compares a pack's record with the repository's versions |
| `vlt skills`, `library-skills`: link the skill a library ships in its own package, at the installed version | Where a library ships its own skill, a repository may need no pack for it. Later than Share: the coverage list could say so |
| TanStack Intent `stale --check`, `skills-check`: a skill's recorded version against the installed or the newest one, for npm | The nearest relatives of the check. Neither was found to read the lock of a repository that only uses a library |
| The skill-creator's evaluations and Tessl's `eval run --context`: with and without | The same idea as the proof. The proof stays the product's own so that it needs no account and writes its result where the catalog reads it; the spine may reuse a grader |

### Supported

*Proposed*; the spine fixes each.

- **Python:** every version that upstream still supports on the day of a release. The product reads TOML and JSON
  with the standard library and needs a YAML parser for `pixi.lock` and some other formats (T2).
- **Systems:** Linux, macOS and Windows.
- **Harnesses:** a pack is a skill as the specification has it, so every harness that loads skills can load one.
  Which harnesses the product claims, and at which level of evidence, is `E12`.
- **A repository with no Python project** is supported: the product is installed as a tool, not as a dependency.

## Invariants

Each rule passes or fails. The check after each rule is how a machine or a person decides. The name in brackets after
each title is where the rule comes from; "proposed" means this document.

**The product**

- **INV-1 — Stands alone** (the pattern): The product's folder shall import nothing of the estate and read nothing
  outside itself: it builds, and its tests run, with no other file of this repository present. *Check: copy the folder
  alone to an empty place, build the package, install it into a clean environment and run every test lane from there;
  a scan of the built package finds no import of the estate's `pyforge` namespace.* The package is called
  `pyforge-knowledge-packs` (ruling 22), and the estate's own code is imported as `pyforge`, so the product's import
  name must sit outside that namespace; the [decision table](#decisions-someone-must-take) has the row.
- **INV-2 — Installed, never copied** (the pattern): Another repository shall use the product as a built package of a
  release, never as files copied from this repository or as a path into it. *Check: the release's install
  instructions name a built package only; the estate's own use is an entry in its lock.*
- **INV-3 — A person's ask, each time** (the Dream's last Constraint): IF a command would start a model session or
  send anything outside the repository, THEN it shall refuse unless the person's ask is given on that call. The
  proof's sessions and the upstream watch are such steps. Grading transcripts that already exist starts no session and
  needs no ask. *Check: each of the two, called without the ask, starts no process, opens no connection and exits 2.*
- **INV-4 — No usage data** (proposed): The product shall send no usage data. *Check: the test of INV-9, run over
  every command without an ask.*
- **INV-5 — Licence** (ruling 14): Every file of the package shall be under Apache-2.0. *Check: a licence scan of the
  built package.*
- **INV-6 — Released from its folder** (the pattern): A release shall carry the tag `<slug>-YYYY.M.D` and build the
  folder's own package and nothing else of the repository. A second release on one day takes a fourth part, as the
  estate's date rule has it. *Check: the release workflow publishes on that tag form only
  and on no bare version tag, and a run for a pull request publishes nothing; the built package holds no file from
  outside the folder.*

**The checks**

- **INV-7 — Three answers** (AD-10): Every checking command shall exit 0 when it judged and found nothing, 1 when it
  judged and found something, and 2 when it could not judge. It shall never exit 0 for something it could not read.
  *Check: for each command, one fixture for each answer, an unreadable registry and an unknown format version among
  them.*
- **INV-8 — The message is the next step** (the Dream's third paragraph, made exact here): WHEN the currency check
  fails on a pin, its message shall name the pack, the snapshot, the pin, the version the pack was verified against,
  the version the repository holds, where it holds it, and the page that says how to refresh. That page is the
  product's own unless the repository's settings name another. *Check: a fixture for each kind of reader; the message
  holds all seven.*
- **INV-9 — Offline** (the Dream, *Keeping it true*; the rest proposed): The standard, the currency check, the page
  generator and the scaffold shall open no network connection and start no other program. *Check: each runs to its
  normal end in a sandbox with no network and with process creation denied.*
- **INV-10 — Writes are named** (proposed): A command shall write only what the repository's settings name: the
  skills root, the link folders, the pages folder, the registry, the file of proof rows and the settings file itself.
  The proof alone also writes outside the repository: its scratch copies and its results file, in a place the person
  names. A `--check` mode shall write nothing. This binds the product's own commands and the sessions the product
  starts, which is why it starts a session only where it can limit the session's tools (`E10`, line 3). A session
  that a person runs by hand is that person's. *Check: a file system watch around each command on a fixture
  repository.*
- **INV-11 — The same pages from the same input** (proposed): The page generator shall write the same bytes from the
  same registry, packs, proof rows and list of tools (`E09`, line 1). A page shall hold nothing that changes when only
  a version in a version file moves: whether a pack is behind is the check's to say. *Check: two runs, on two machines
  of the release rehearsal, compare equal; a fixture lock refresh changes no page.*

**The packs**

- **INV-12 — Where, never what** (AD-10): A pack's rows in the registry shall hold where each version is read, and no
  version. The versions a pack was verified against are in the pack's own records. A known-gap row is the one
  exception: it names the two versions whose difference a person accepted, so that it stops matching when either
  moves. *Check: the registry's schema has no field for a version outside a gap row; a pack moved to a fixture
  repository keeps its records unchanged.*
- **INV-13 — A pack is a skill** (rulings 1 and 4): Every pack the product lays or accepts shall be valid under the
  Agent Skills specification. *Check: the specification's reference validator accepts every fixture pack that the
  product's standard accepts.*
- **INV-14 — A gap is a person's, and a closed gap leaves** (this document's reading of the Dream's "only shrinks"):
  No command shall add or widen a known gap: a person writes one, at any time, with its reason and its date (ruling 27). The check shall fail
  on a gap for a pin when the record or the repository no longer holds the version the gap names. A gap that names a
  statement is listed and never judged (AD-10). *Check: no code path writes a gap row; a fixture whose gap has closed
  exits 1. A person may add a gap after first adoption too (ruling 27).*
- **INV-15 — A draft is called a draft** (AD-10; the last sentence proposed): The check shall list a pack marked as a
  draft, as a draft, and shall judge none of its pins. The page generator shall skip it. It shall count as no
  coverage and no proof. *Check: a draft fixture through every command.*
- **INV-16 — Knowledge only** (proposed): A pack's card shall hold no field but those the Agent Skills specification
  defines, and of those not `allowed-tools`. A pack shall hold no `scripts/` folder. *Check: three fixtures, each
  refused: a card with a field of one harness's own, a card with `allowed-tools`, a pack with scripts.* This narrows
  what a pack can ask of a harness. It does not promise that no harness acts on text inside a card: one harness
  documents card fields named `hooks` and `shell` (T4; what they do was not read), and the standard can refuse only
  the forms it knows.
- **INV-17 — A pack travels** (proposed): Every relative Markdown link in a card or a snapshot shall resolve inside
  the pack's folder. A path written in prose or in code is not judged: the estate's own cards name files of the
  estate, and whoever takes such a pack edits them. *Check: the standard refuses a fixture card whose link leaves the
  folder, and accepts a snapshot whose prose names a file of its repository.*
- **INV-18 — The contract has a number** (proposed): Every pack and every registry shall name the version of the
  contract it follows. The key that carries it in a card's `metadata` is also what marks a skill as a pack. A release
  shall read each version it lists, and shall refuse any other with exit 2 and the page that says how to move.
  *Check: a fixture of an unlisted version; a fixture skill without the key is no pack to any command.*

## The pack contract

**The nouns.** A **pack** is one tool's knowledge, or one family's, in one folder that a harness loads as a skill. Its
**card** is the skill's `SKILL.md`: when to open the pack, how its sources rank, and where each version is
read. A **snapshot** is one dated file of knowledge behind the card. A snapshot's **record** is the
frontmatter at its head: when it was captured, how it is refreshed, and the versions it was **verified against**, one
for each **pin**. A **question** is one thing a model answers wrong from memory, with its answer, the heading of a
snapshot that answers it, and the text an answer is expected to hold. The **registry** is the one file of a repository
that lists its packs and says where the repository holds the version of each pin. A **reader** is the part of the
product that reads one kind of version file. A **known gap** is a difference between a record and the repository that
a person has written down with a reason. A **draft** is a pack laid and not yet filled. A **link folder** is a folder
where a harness looks for skills and where the repository keeps a link to each pack. The **catalog** is the generated
page that lists every pack, every tool and the last proof.

**What travels and what stays.** What is true of the tool must arrive with a pack that another repository takes: its
records, its questions, its upstream sources and the packages and tools it covers. What is true of the repository
stays in its registry: where each pin is held, the owner, the known gaps and the wanted tools. The spine puts the
upstream sources and the covered packages in the pack, in a file named `pack.toml` (pyforge-knowledge-packs:AD-5).

**Where the contract starts, and where it leaves AD-10.** AD-10 was written for this estate; the Dream's Constraints
say the Spec may change it. The product keeps AD-10's own split between the record, in the pack, and the registry, in
the repository (INV-12). It changes what names a place, a station or a file of the estate, and some things besides,
each with its reason in the last column. The middle column gives the first plan as AD-10, the companions of its
capabilities and its Stories have it.

| Part | The first plan, for the estate | The product | Why it changes |
|---|---|---|---|
| Where a pack lives | `.agents/skills/<pack>/`; a link in each link folder | A skills root that the repository names, `.agents/skills/` unless it says otherwise; link folders that it names | Most harnesses document `.agents/skills/`. Claude Code documents `.claude/skills/` only, and follows a link. VS Code's Copilot harness and Cursor's terminal product list other folders (T4). The layout is the repository's to choose |
| What marks a pack | A name that ends in `-knowledge`, and a group of the estate's skill list | A key in the card's `metadata` that names the contract version (INV-18) | Neither of AD-10's marks exists in another repository, and without a mark the check cannot tell a pack that the registry lacks from any other skill |
| A pack's name | Ends in `-knowledge` | The scaffold forms `<tool>-knowledge` from the tool's name. The standard holds the specification's rules for a name and none of its own | A suffix is a convention another repository may not share. The product's pages advise the tool's name in the skill's name, because Codex CLI shows a model the names of skills and no descriptions by default since 0.176.0 (T4) |
| The card | At most 150 lines; `name` equal to the folder; `description`; `compatibility` only where a pack serves one harness; `metadata` with `draft: true`; it says where each version is read (the companion of SCRIBE-CAP-46) | The same limits. `compatibility` is allowed, and which packs carry it stays a test of the repository's own. Every value of `metadata` is a string, so the mark is `draft: "true"`. A cap on the length of `description` (`E02`, line 8). The card may say where each version is read by pointing at the registry | The specification defines `metadata` as a map of strings to strings (T4). Which pack serves one harness is a fact of the repository that the product cannot judge. Where a version is held differs from one repository to the next, so a card that points at the registry stays true when the pack is taken |
| What a pack may hold | A card and `references/`; nothing is said of other fields or folders | Only the card fields that the specification defines, and of those not `allowed-tools`; no `scripts/` folder (INV-16) | A pack of knowledge needs to ask a harness for nothing |
| Snapshots | Under the file name each had in `.claude/docs/`, body unchanged but for the lines that name a sibling snapshot's file | Any file name, directly under `references/` | The old names belong to the estate's move. The specification asks for references one level deep (T4) |
| The record | `captured`, `refresh`, `verified-against` | Unchanged, and a pack that is no draft names at least one pin in each record and has at least one pin that the repository holds (`E02`, line 4). How a snapshot is refreshed stands in the record alone, not in the registry as well (pyforge-knowledge-packs:AD-4) | A pack with no pin to judge is never judged and reads as current for ever |
| Questions | `Answer:`, `Source:`, `Expect:`; at least ten; a draft is exempt | Unchanged | |
| What a pack says of its tool | Upstream sources, and the packages and tools a pack covers, are rows of the registry. A package that the estate's library catalog lacks is a finding | They arrive with a pack that is taken (`E13`): the spine puts them in the pack, in `pack.toml` (pyforge-knowledge-packs:AD-5). A package that a pack names and the repository does not use is listed, and is no finding (`E09`, line 2) | They are true of the tool, not of the repository, and a taken pack must not arrive without them. A family pack names packages that not every repository uses |
| The registry | `docs/governance/pyforge-knowledge-packs.toml`; six kinds of source, each a file of the estate | A path the repository names, with a default the spine sets. Sources are readers: named ones for lock formats, and general ones that follow a key in a TOML, JSON or YAML file, or a pattern in a text file, and that can choose one row of a list by the value of a field | The product cannot know an estate's files. Five of the estate's six kinds are in no package lock (T5); a general reader covers them without naming them |
| A pin and its places | A lock pin speaks only for the environments and platforms it names | The same rule for every reader: a pin speaks for the places it names. A pin that names none is judged when the reader finds one version, and cannot be judged when it finds several | In most of the lock formats read, one package can stand at several versions by environment, platform, marker, group or path (T2). The rule for one version spares a repository that has one environment |
| Known gaps | `[[known-gap]]` rows, in "a list that only shrinks" (the companion of SCRIBE-CAP-47) | Unchanged in shape (INV-12). The check fails on a gap that has closed, and no command adds one (INV-14) | The first plan names no mechanism for the shrinking |
| The check | A script and a pixi task; exits 0, 1, 2; its message names the runbook (the companion of SCRIBE-CAP-47) | A command of the installed product, same exits (INV-7). Its message names the product's page, or the page the repository's settings name (INV-8) | The pattern: another repository installs it. The setting lets a repository keep one runbook of its own |
| Marks | Eight marks; a rule for what counts as a mark; a snapshot refreshed by addendum keeps the marks of its body; rules that turn the estate's two old marks into new ones | The eight marks and both rules. A repository lists the marks it has retired, and the standard refuses those in a snapshot refreshed by rewrite | The two old marks are of the estate's seven files. A list keeps the estate's test without the product knowing its history |
| Tests of the standard | A meta-test in scribe's package for the standard, and one that holds the old folder empty | A checking command for the standard. The guard on the old folder stays the estate's test | A test inside a station's package cannot be installed |
| Pages | A script; `docs/reference/knowledge/`; a draft is skipped | A command; a pages folder the repository names; plain Markdown; a draft is skipped | No docs site can be assumed |
| Growth | Twelve names, counted in the estate's skill list; "A snapshot under 300 lines joins a family pack" | Counted in the registry. The two numbers are the product's defaults, and a repository may set its own (ruling 21). The 300 lines are read as: a pack that is no draft and whose only snapshot is shorter fails (`E02`, line 6) | The estate's list is the estate's. A short snapshot inside a family pack has already joined one |
| Scaffold | A script and a template folder; it also adds the name to the estate's group | A command; the template is inside the package; it adds the registry row and the links | The estate's group is the estate's (see [What the first plan becomes](#what-the-first-plan-becomes)) |
| Coverage | `packages`, judged against the estate's library catalog | Judged against the names the readers find declared in the repository's manifests, or against a list file the repository names | The library catalog is a page of the estate |
| Proof | A script that refuses without `--operator-ask`; one harness for each run; sessions with the tools that read and search files and no other; one copy holds the pack; grading runs again on recorded transcripts | A command, with the same rules (INV-3), and three additions. Neither copy holds the pack's questions file. The product starts no session whose tools it cannot limit; a person may run such a harness by hand, and the row says so. A question on which a transcript shows a read outside the scratch copy counts for neither side | The questions file holds each answer and the text expected, so a session that can read it is handed the key, and so is one that reads the repository itself by its path. Not every harness has a flag for its tools: the estate's live probe notes two (T5) |
| Names other stations use | A doctor source, four seed artifacts, two flags and the runbook's path; the task names of the check and the scaffold | None | The product has no stations. The estate may keep its names for what wraps the product |

**Seams.** The outside things the product touches, and how.

| Outside thing | The product | It never |
|---|---|---|
| A harness | Writes folders the harness's documentation names. In the proof, starts one on a person's ask, or grades what a person captured | Edits a harness's settings or profile |
| A repository's version files | Reads them | Writes them, or runs a package manager |
| The Skills CLI | Leaves the moving of folders to it; reads no file of it unless a pin names one | Installs or updates a skill |
| Upstream release lists | Reads them in the watch, on a person's ask | Reads them in a check |
| A docs site | Writes Markdown into a folder | Builds or serves a site |
| A package index | Is published to PyPI first, and to conda-forge later on the operator's ask (ruling 17) | Reads one in a check |

## Journeys

**Imre moves Kedro's knowledge under the product.** Imre installs the product in the estate's environment and runs
`pyforge-knowledge-packs init`. He lays `kedro-knowledge` with `pyforge-knowledge-packs new`, moves three snapshots into it, and writes in each record
the versions of `kedro`, `kedro-datasets` and `kedro-viz` that he verified against. He writes ten questions, names in
the registry where `pixi.lock` holds each of the three for the environments that run them, and removes the draft
mark. `pyforge-knowledge-packs check` exits 0. A week later a lock refresh moves `kedro-datasets`. The pull request goes red: the
message names the pack, the snapshot, the pin, both versions, the environment and the refresh page. Imre reads what
changed upstream, corrects the snapshot, moves the record, and the check goes green.

**Dana starts from nothing.** Dana's repository holds a `uv.lock` and no folder for agents. She installs the product
with one command of her package manager and runs `init` with the name of the library that bites her team. That one
command leaves a registry, a first pack in draft, and a check that exits 0 and says what the draft still lacks. She
fills it. Her agents on Claude Code and on Copilot's command line both list it, because `init` proposed a link folder
for the first and the real folder serves the second (T4).

**Dana's agent meets a pack.** The agent is asked to change a pipeline. Its harness lists `kedro-knowledge` among its
skills. The card says when to open the pack and where the answer to each kind of question sits, and the agent opens
one section of one snapshot before it writes. The product is not running: it wrote what the harness loads.

**Noor asks for proof.** Noor asks whether the Kedro pack earns its room. Imre runs `pyforge-knowledge-packs prove kedro-knowledge` and
gives his ask on the call. The product makes two scratch copies outside the repository, one with the pack and one
without, asks the pack's ten questions in each, and writes one row: ten questions, nine as expected with the pack,
three without. The catalog shows the row. Another pack scores four and four; the catalog marks it as giving no gain,
and Imre folds it into a family pack.

## Capabilities Matrix

The rows are the parts that ruling 12 names, and three that the Dream's text adds: the first command, the evidence
for each harness, and taking a pack. The Spec gives each capability its id; this document assigns none.

| Capability | What it lets someone do | Owning epics | OKRs moved |
|---|---|---|---|
| **Install** | Bring the product into a repository and prepare it with one command | E01 | OKR-2, OKR-4, OKR-6 |
| **Pack format and standard** | Know that every pack has one shape, and stay within the limits of growth | E02 | OKR-1, OKR-2, OKR-4 |
| **Scaffold** | Lay a new pack from one command | E03 | OKR-2, OKR-4 |
| **Registry** | Say where the repository holds each version | E04 | OKR-2, OKR-3, OKR-5 |
| **Currency check** | Be told on a pull request that a pack is behind | E05 | OKR-1, OKR-2, OKR-3 |
| **Refresh procedure** | Bring a pack up to date by one set of steps | E06 | OKR-1, OKR-2 |
| **Skill** | Have any harness learn to use the product | E07 | OKR-8 |
| **Page generator** | Read the catalog, the cards and the snapshots on a site | E08 | OKR-2, OKR-9 |
| **Coverage list** | See which tools have no pack | E09 | OKR-2, OKR-9 |
| **Proof** | Measure whether a pack helps | E10 | OKR-2, OKR-7 |
| **Upstream watch** | Hear of an upstream release no pack has read | E11 | OKR-2 |
| **Harness evidence** | Know on which harnesses a pack was seen to load | E12 | OKR-6, OKR-8 |
| **Taking a pack** | Hold a pack another repository wrote to one's own versions | E13 | OKR-6 |

## Epic map

**Try the riskiest part first, as a thin path on fixtures:** one reader (`E04`, lines 1 to 4) and the join (`E05`,
line 1), against fixture packs made by hand. It answers whether one check can be right about versions in files it has
never seen (T2). The spine widens the thin path to four trials, on fixtures and on a copy of this repository (its
section *What must be proved first*). The epics then build in the order of the diagram, and each epic's "Done when"
needs nothing of a later one.

**Least certain:** `E10`. Three of the seven harnesses had a binary on the operator's machine on 2026-12-19, Claude
Code, Cursor and Antigravity, and none has a live run on record (`docs/how-to/configure-your-coding-agent.md`). A
harness's command line changes without notice, and one harness now hides skill descriptions from the model by default
(T4). In release Keep, `E04` is least
certain, for the reason above.

A numbered line is saved here for its epic's own document, which carries it or says why it does not.

```mermaid
flowchart LR
    subgraph Keep
      E01 --> E02
      E02 --> E03
      E01 --> E04
      E04 --> E05
      E02 --> E05
      E05 --> E06
      E03 --> E07
      E06 --> E07
    end
    subgraph Show
      E08 --> E09
    end
    subgraph Prove
      E10
      E11
      E12
    end
    subgraph Share
      E13
    end
    E05 --> E08
    E08 --> E10
    E02 --> E11
    E04 --> E11
    E07 --> E12
    E10 --> E12
    E05 --> E13
```

### E01: Install the product and prepare a repository

*Release Keep.*

- **Capabilities:** Install. **Moves:** OKR-2, OKR-4, OKR-6. **Needs:** the channel of ruling 17, PyPI first.
- **Delivers:** a person installs a built package of a release and runs `pyforge-knowledge-packs init`. The repository then holds a
  registry and the settings that name the skills root, the link folders and the pages folder; the spine keeps both in
  one file (pyforge-knowledge-packs:AD-4). From `E03` on, `init`
  with a tool's name also lays that tool's pack in draft, which is the Dream's "One command".
- **Done when:** on a clean fixture repository the installed product answers `--version`, `init` leaves a registry and
  settings, and a second `init` changes nothing.

Saved for this epic:

1. `init` shall write the registry and the settings, and a first pack where a tool is named (`E03`, line 4), and
   nothing else (INV-10). It shall print each path it wrote. *Check: a file system watch on a fixture repository.*
2. IF the repository already holds a registry, THEN `init` shall write nothing and exit 2. *Check: a second run.*
3. The product shall run in a repository that holds no Python project. *Check: a fixture repository of JavaScript
   alone, with the product installed as a tool.*
4. `init` shall propose a link folder for each harness the person names, from a table that ships with the release:
   for each harness, the folder its vendor's documentation lists, and the date that page was read (T4). *Check: for
   Claude Code it proposes `.claude/skills/`.*
5. IF a link cannot be made on the machine, THEN the product shall say so and name the setting that keeps a copy in
   its place. *Check: a Windows fixture without the right to make links.*
6. Every command shall answer `--version` with the release and the contract versions it reads (INV-18).

### E02: Hold every pack to one standard

*Release Keep.*

- **Capabilities:** Pack format and standard, with the growth rule. **Moves:** OKR-1, OKR-2, OKR-4. **Needs:** `E01`;
  line 4 also needs the `held` key of the config that `E01` writes (pyforge-knowledge-packs:AD-4).
- **Delivers:** `pyforge-knowledge-packs check` judges the form of every pack: the card, the snapshots, the records, the questions, the
  marks and the limits of growth.
- **Done when:** a fixture pack made by hand fails for each rule, with a message that names the rule, and a fixture
  draft passes with a list of what it lacks.

Saved for this epic:

1. The standard shall refuse a card that the Agent Skills specification refuses (INV-13). *Check: one fixture for each
   rule of the specification that T4 lists.*
2. Each `Expect:` string of a question shall be in the text under the heading that its `Source:` names, so that a
   refresh which removes an answer fails (AD-10). *Check: a fixture whose snapshot lost the answer.*
3. A pack that is no draft shall hold at least ten questions (AD-10). *Check: fixtures with nine and with ten.*
4. A pack that is no draft shall name at least one pin in each record, and at least one of its pins shall be one that
   the repository holds (`E05`, line 1). *Check: a fixture with an empty record; a fixture whose every pin is marked as
   not held.*
5. WHEN the registry lists more packs than the limit, the standard shall fail and say that a full list is answered by
   a family pack (ruling 8, twelve packs). The limit and the line limit of line 6 are the product's defaults; a
   repository may set its own in its registry, and the check shall print the numbers in force (ruling 21). *Check:
   fixtures at the limit and one over, with the default and with a number the fixture sets.*
6. IF a pack that is no draft holds one snapshot, and that snapshot is shorter than the line limit, THEN the standard
   shall fail and say that it joins a family pack. *Ruling 8 gives the 300 lines; that it is a lone short snapshot
   which fails is this document's reading, proposed. Check: fixtures of 299 and 300 lines.*
7. The standard shall know the eight marks, shall count a bracket as a mark only as AD-10's rule says, and shall
   refuse, in a snapshot refreshed by rewrite, a mark that the repository's settings list as retired. A snapshot
   refreshed by addendum keeps the marks of its body (AD-10). *Check: a rewrite fixture with a retired mark fails; the
   same body marked as an addendum passes.*
8. A card's `description` shall hold at most 400 characters. *Proposed: the specification allows 1,024, and one
   harness gives all skills together 8,000 characters when it does not know the size of its context (T4).*
9. A draft is exempt from lines 3, 4 and 6, and from no other rule. For those three the standard shall list what the
   draft still lacks and shall not fail for it (the Dream, *Making one*; AD-10 for the count of questions).
10. The standard shall hold INV-15, INV-16, INV-17 and INV-18.

### E03: Lay a new pack from one command

*Release Keep.*

- **Capabilities:** Scaffold. **Moves:** OKR-2, OKR-4. **Needs:** `E02`.
- **Delivers:** `pyforge-knowledge-packs new <tool>` lays a draft: the card, one snapshot whose record holds `captured`, `refresh` and
  an empty `verified-against`, the questions file with placeholders, the registry row and the links (AD-10).
- **Done when:** on a fixture repository the command lays a pack on which the standard passes as a draft.

Saved for this epic:

1. IF a pack of that name exists, THEN the command shall write nothing and exit 2 (the first plan's Story 54.1).
   *Check: a second run.*
2. The command shall form the pack's name from the tool's name, `<tool>-knowledge`, in the letters that the
   specification allows for a name. It shall take another name, the owner, the refresh mode and the snapshot's file
   name where the person gives them (AD-10, but for the name).
3. The template shall be inside the installed package. A repository may name a template folder of its own.
   *Check: a fixture with its own template.*
4. WHEN `init` is given a tool's name, it shall lay that tool's pack by the same code (`E01`). *Check: the two ways
   lay the same files.*

### E04: Say where the repository holds each version

*Release Keep. Its first four lines are the thin path.*

- **Capabilities:** Registry. **Moves:** OKR-2, OKR-3, OKR-5. **Needs:** `E01`.
- **Delivers:** the registry, and the readers that turn one of its rows into the versions a repository holds.
- **Done when:** for each named reader, a fixture file gives the reader's whole answer, every version with its place;
  and a fixture of each of the estate's six kinds of source is read by a reader that does not know the estate.

Saved for this epic:

1. A reader shall answer with every version it finds for a name, each with its file and its environment, platform,
   marker, group or path (T2). *Check: a fixture lock that holds one package at two versions.*
2. A pin shall speak for the places it names (AD-10). IF a pin names none and the reader finds one version, THEN that
   version is judged. IF it names none and the reader finds several, THEN the check shall exit 2 and list them.
   *Check: the fixture of line 1, with a pin that names one environment and a pin that names none.*
3. IF a reader meets a format version it does not know, THEN the check shall exit 2 and name the file and the version
   (INV-7; T2). *Check: a fixture lock one format version ahead.*
4. IF a package is present with no version, THEN the reader shall say so, and the check shall exit 2 for a pin on it
   (T2). *Check: a fixture entry without a version.*
5. A reader of a manifest shall call what it finds declared, not held. A pin with the rule `equal` on a declared range
   cannot be judged; a pin with the rule `floor` can. *Check: a fixture manifest with a range.*
6. The first release shall name readers for `pixi.lock`, `uv.lock`, `pylock.toml`, `poetry.lock`, a requirements file
   of exact pins and `package-lock.json`, and general readers for a key in a TOML, a JSON or a YAML file and for a
   pattern in a text file. A general reader shall be able to choose one row of a list by the value of a field.
   *Proposed; the spine fixes the list. T2 found no library that reads the set.*
7. No reader shall run a program or open the network (INV-9).

### E05: Fail when the repository has moved past a pack

*Release Keep.*

- **Capabilities:** Currency check. **Moves:** OKR-1, OKR-2, OKR-3. **Needs:** `E02`, `E04`.
- **Delivers:** `pyforge-knowledge-packs check` joins each record with the registry and the repository's versions, and answers as INV-7
  and INV-8 say.
- **Done when:** on a fixture for each reader the check exits 0, then 1 after one version moves, with the message of
  INV-8; and it exits 2 on an unreadable registry.

Saved for this epic:

1. A record and its registry row shall join on the pin's name, both ways: a pin in one and not in the other is a
   finding, and so is a pack or a snapshot that only one of them has (AD-10, *The join*). A registry row may say that
   the repository does not hold a pin; the join then asks nothing of it, and the check lists every pin so marked.
   *The second sentence is proposed, for `E13`.*
2. The check shall hold the rules `equal` and `floor` (AD-10). Whether a third rule joins, such as the same minor
   version, is the spine's, and OKR-3 measures the need.
3. The check shall hold INV-14 for known gaps, and shall list every known gap in its output, green or red.
4. The check shall offer its findings in a form a program reads, so that a tool of the repository can show them
   without importing the product. *Check: the output parses, and holds what the message holds.*
5. The product's `README.md` shall say how to run the check on a pull request: as a step of a workflow, and as a local hook
   of pre-commit. pre-commit reads a hook's manifest from the root of the repository it clones (T3). Of the three ways
   T3 found, a manifest at this repository's root would serve one product of several, a mirror repository is a
   repository of the product's own, which ruling 10 refuses, and a local hook is the one left.

### E06: Refresh a pack by one procedure

*Release Keep.*

- **Capabilities:** Refresh procedure. **Moves:** OKR-1, OKR-2. **Needs:** `E05`.
- **Delivers:** one page, shipped with the package, that says step by step how a pack is refreshed in each of the two
  modes, addendum and rewrite, and how a pack is added. The check's message names it, or the page that the
  repository's settings name in its place (INV-8).
- **Done when:** a person who has not seen the product refreshes a fixture pack from a red check to a green one with
  the page alone.

Saved for this epic:

1. `pyforge-knowledge-packs refresh <pack>` shall print what moved since each record: the pin, both versions, and the upstream page of
   changes where the pack names one. It shall change no file. *Check: a fixture with two moved pins.*
2. The page shall say that the record moves last, after the snapshot was read against the new version, and never
   alone. The message of the estate's one currency test ends: "Do not move the record alone."
   (`.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py`).
3. The page shall hold the eight marks and what each means (AD-10).
4. The last step of adding a pack shall remove the draft mark (AD-10).
5. The page shall say when a tool gets a pack of its own and when it joins a family pack (ruling 8).

### E07: Teach a harness to use the product

*Release Keep.*

- **Capabilities:** Skill. **Moves:** OKR-8. **Needs:** `E03`, `E06`.
- **Delivers:** one skill, in the Agent Skills form, that ships inside the package and that a command lays into the
  skills root. It tells an agent when to lay a pack, how to fill one, how to read a red check and how to refresh.
- **Done when:** the laid skill passes the specification's validator and the product's own rules for a card; and in
  a watched session on each of Claude Code, Cursor and Antigravity, each on the operator's ask, the harness lists the
  skill and a fixture pack (ruling 18).

Saved for this epic:

1. The skill shall name the product's commands and no harness. *Check: a scan for the names of the seven harnesses
   that OKR-8 lists.*
2. The skill is no pack: it carries no key of INV-18 and no record, and it does not count against the limit of `E02`,
   line 5.
3. WHEN the laid skill is older than the installed product, the check shall say so and name the command that lays it
   again. *Check: a fixture with an older skill.*

### E08: Publish the catalog, each card and each snapshot as pages

*Release Show.*

- **Capabilities:** Page generator. **Moves:** OKR-2, OKR-9. **Needs:** `E05`.
- **Delivers:** `pyforge-knowledge-packs pages` writes, into the pages folder, a catalog, a page for each card and a page for each
  snapshot (ruling 6, "Full snapshots too"), as plain Markdown.
- **Done when:** `--check` exits 0 on a fixture tree, and 1 after the registry or a pack changes, and writes nothing.

Saved for this epic:

1. The generator shall hold INV-10 and INV-11.
2. The catalog shall show for each pack its tools, its snapshots, the versions in each record and its known gaps, and
   from `E10` on its last proof. It shall not say whether a pack is behind (INV-11).
3. The generator shall skip a draft (AD-10; INV-15).
4. A repository may publish cards and the catalog without the snapshots. *Proposed: a snapshot can hold another
   project's text, and its licence is the repository's to weigh. The estate publishes all three, by ruling 6.*

### E09: Say which tools have no pack

*Release Show.*

- **Capabilities:** Coverage list. **Moves:** OKR-2, OKR-9. **Needs:** `E08`.
- **Delivers:** the catalog lists each tool the repository uses beside the pack that covers it, or none, and each tool
  its owner wants covered next.
- **Done when:** on a fixture repository the catalog lists every direct dependency of its manifest, each with a pack
  or none.

Saved for this epic:

1. "Uses" shall mean the names that a reader finds declared in the manifests the registry names, or the names in a
   list file that the repository names in their place: one name to a line, with a group where the repository wants
   one. *The second route is the estate's, whose own code writes the file from its library catalog.*
2. A package that a pack names and no such source holds shall be listed as not used here, and shall be no finding. A
   pack's `tools` are not judged (AD-10). *The first sentence changes AD-10, which fails on such a package: a family
   pack that another repository takes names packages that repository may not use.*
3. Rows of wanted tools are the owner's. No command shall write one (AD-10).
4. This epic adds readers for the names a repository declares, in `pixi.toml`, `pyproject.toml` and `package.json`.
   *Proposed; the spine fixes the list.*

### E10: Show that a pack helps, or that it does not

*Release Prove. Least certain.*

- **Capabilities:** Proof. **Moves:** OKR-2, OKR-7. **Needs:** `E08`.
- **Delivers:** on a person's ask, `pyforge-knowledge-packs prove <pack>` asks each of the pack's questions in a session that has the
  pack and in one that does not, and writes one row. The catalog shows the last row for each pack.
- **Done when:** on recorded transcripts the grading scores a run and marks a pack with no gain; one real run on one
  harness, on the operator's ask, writes a row; and the catalog's `--check` exits 1 after a proof row changes.

Saved for this epic:

1. The command shall hold INV-3. One run asks one harness (AD-10).
2. The two sessions shall run on scratch copies outside the repository. Neither copy shall hold the pack's questions
   file. The copy for the second session shall hold no file of the pack: not its folder, its links or its pages.
   *Check: a listing of both copies.*
3. Each session that the product starts shall have the tools that read and search files and no other (AD-10). IF a
   harness gives a caller no way to limit a session's tools, THEN the product shall not start it. A person may run it
   by hand (line 5).
4. An answer agrees when it holds every `Expect:` string of its question, letter case set aside (AD-10).
5. The grading shall run again on recorded transcripts with no session and no ask (AD-10). A person may capture
   transcripts by hand from a harness the product cannot or shall not start; the row then says so, and says that the
   tools were not limited.
6. The row shall hold the pack, the date, the harness and its version, the model where the harness names it, the count
   of questions, the count that agreed with the pack and without it, and how the run was made. The answers stay
   outside the tree (AD-10, but for the version, the model and how the run was made).
7. A result shall never be averaged over harnesses or over packs.
8. WHERE a transcript shows that a session read a file outside its scratch copy, that question shall count for
   neither side, and the row shall say how many were set aside.

### E11: Name each upstream release no pack has read

*Release Prove.*

- **Capabilities:** Upstream watch. **Moves:** OKR-2. Its own worth has no measure yet; the
  [decision table](#decisions-someone-must-take) asks for one. **Needs:** `E02`, `E04`.
- **Delivers:** on a person's ask, `pyforge-knowledge-packs watch` reads the upstream sources that each pack names and lists each
  pack whose upstream holds a release newer than its record.
- **Done when:** on a recorded upstream answer the command names the pack, its recorded version and the newer release;
  with the network cut it exits 2 and names what it could not read.

Saved for this epic:

1. The command shall hold INV-3. It is a report and no check, so INV-7's exit 1 is not its own: it warns and never
   fails a build. It exits 0 when it could read, findings or none, and 2 when it could not. *This is the first plan's
   rule for doctor Story 90.1.*
2. It shall send nothing of the repository: only the request for a public list of releases.
3. WHERE a pin is a commit, the comparison shall be with the commit that the newest matching tag points to (AD-10).

### E12: Say on which harnesses a pack was seen to load

*Release Prove.*

- **Capabilities:** Harness evidence. **Moves:** OKR-6, OKR-8. **Needs:** `E07`, `E10`.
- **Delivers:** the table of `E01`, line 4, grown into one page of the product with a level for each harness.
  **Documented:** the vendor's page lists the folder, with the date the page was read. **Seen:** a person listed the
  skills in that harness and a pack was there, with the harness's version and the date. **Measured:** a proof run was
  made on that harness, whatever it found; the row names the proof rows.
- **Done when:** the table's rows for Claude Code, Cursor and Antigravity hold the evidence of "seen" (ruling 18);
  Copilot and Devin stand as documented until someone runs them (ruling 24); and no page of the product claims more
  than the table.

Saved for this epic:

1. No row shall stand above its evidence. *Check: each row names its evidence; for the product's own table, a file of
   the product's folder.*
2. A row whose vendor page was read more than 90 days ago shall be marked as old. *Proposed: on 2026-12-25 one
   vendor's pages had moved to another host, and one harness had stopped showing skill descriptions to the model by
   default (T4).*
3. The table shall stay the one source of the folder that `init` proposes for a harness (`E01`, line 4).

### E13: Take a pack from another repository

*Release Share.*

- **Capabilities:** Taking a pack. **Moves:** OKR-6. **Needs:** `E05`.
- **Delivers:** `pyforge-knowledge-packs adopt <pack>` takes a pack whose folder is already in the skills root, brought by the Skills
  CLI or by a copy, and writes its registry row. It lists each pin that the pack's records name and asks where this
  repository holds it. The pack brings its own upstream sources and covered tools (the contract, *What travels*).
- **Done when:** a fixture pack made in one fixture repository with a `pixi.lock` is held to the versions of another
  with a `uv.lock`, and the check is right both ways.

Saved for this epic:

1. The command shall download nothing ([Never](#never)).
2. A pin that the repository does not hold shall be a finding until a person maps it, or marks it in the registry as
   not held here (`E05`, line 1).
3. The registry row shall record where the pack came from, as the person gives it. Pinning the folder's bytes is the
   work of the Skills CLI's own lock (T1); the product keeps no digest of its own.

### After the last release

Not planned, and listed so that nobody takes their absence for a decision: more readers (T2 lists more than a dozen formats that the first release does not name); an action for GitHub's
workflows, which can be served from a folder of this repository (T3); a mark in the coverage list for a tool whose
package ships its own skill.

## What the first plan becomes

This is the Dream's question 7, and its question 8 for the seed. Every row is *proposed*. A requirement or capability
line of a station's ticket changes only through the product owner, with the decision on that initiative's memlog
first; this document changes none. Each held entry stays held until its own rewrite, and none is built before.

**The rule this document follows.** A capability line that states an outcome for the estate stays, and its companion
names the installed product as the means. A Story whose whole work is to build a tool that the product now holds
shrinks to the estate's wiring of the product. None retires: each still covers a capability or requirement line, which
stays or changes with it. No script of this repository holds pack tooling; two thin callers of the product take the names that the estate's
detector and docs checks look for.

**The five capabilities, each with its requirement line.**

| Lines | What they become |
|---|---|
| SCRIBE-CAP-47 and SCRIBE-REQ-31, one registry, one offline check and one runbook | Stay. The registry is in the product's form at the estate's own path. The check is the installed product's. The one runbook is the estate's page: the estate's settings name it, the check's message names it (INV-8), and it points to the product's page for the general steps. The companion's clause that puts upstream sources in the registry changes: the spine puts them in the pack (pyforge-knowledge-packs:AD-5) |
| SCRIBE-CAP-49 and SCRIBE-REQ-35, one command lays a new pack | Stay. The one command is a task of the estate that calls the product's scaffold and then writes the pack's name into the estate's skill list. The other way is that the estate's skill check learns to read the product's registry; the rewrite of Story 54.1 chooses. Three clauses of the companion change: the script, the template folder, and the refusal of a name that does not end in `-knowledge`, which the estate may keep as a rule of its own task |
| SCRIBE-CAP-50 and SCRIBE-REQ-37, a pack's questions with and without the pack | Stay. The estate runs the product's proof on the operator's ask and keeps the rows. The companion's rule for a session's tools stands (`E10`, line 3) |
| DOCTOR-CAP-116 and DOCTOR-REQ-45, name each upstream release no pack has read | Stay. Doctor's source calls the installed product's watch and reports what it says, as advice. The companion's clause that scribe's registry names the upstream sources changes: the spine puts them in the pack (pyforge-knowledge-packs:AD-5) |
| MARSHL-CAP-315 and MARSHL-REQ-271, `marshal seed` lays the knowledge-pack pattern | Both texts change, because both name four files the seed no longer lays. The seed names the product as a dependency that it verifies and never installs, and tells an adopter the product's first command |

**Two more capabilities, whose companions name a tool the product now holds.** The brief of this document named
five; the second check found these.

| Lines | What they become |
|---|---|
| SCRIBE-CAP-46 with SCRIBE-REQ-30 and SCRIBE-REQ-38, each knowledge base is a pack | Stay. The companion's clause that scribe's meta-test of the pack standard passes becomes: the installed product's check passes. Its clause on what a card says stands |
| SCRIBE-CAP-48 with SCRIBE-REQ-32 and SCRIBE-REQ-36, recall and published pages | Stay. The companion names `scripts/docs_knowledge_pages.py`; that clause becomes the product's generator. Recall is untouched |

**The ten held entries.**

| Entry | As written | What it becomes | Waits for |
|---|---|---|---|
| scribe 50.1 | Kedro's three snapshots become a pack; a meta-test in scribe's package holds the standard | Rewritten: the pack is laid and checked with the installed product, which this Story adds to the estate's `pyforge-guild` environment. The meta-test is not written; the estate's gate runs the product's check. The registry comes with this first pack, because a record's pin without a registry row is a finding (`E05`, line 1) | Keep |
| scribe 51.1 | The registry and a check script; the conda-forge test hands over | Shrinks: the registry is already there, so what is left is a task named `knowledge-currency-check` that calls the installed check and joins the estate's detectors, and the conda-forge test handed over as planned. `scripts/knowledge_currency_check.py` only runs the installed check, because the detector list finds a script of that name form | Keep |
| scribe 51.2 | The runbook, one set of marks, and the pages found behind | Rewritten: the runbook keeps its path and shrinks to the estate's own steps and a pointer to the product's page; the marks are the product's, with the estate's two old marks listed as retired; correcting the pages that are behind stays whole | Keep |
| scribe 52.2 | A generator script writes the catalog, cards and snapshots | Rewritten as wiring: the product's generator writes into the estate's docs folder, and the docs map lists the pages. `scripts/docs_knowledge_pages.py` only runs the installed generator, because the docs check runs no other form of generator | Show |
| scribe 52.3 | The catalog lists each library of the estate with its pack or none, by section | Rewritten: estate code writes the list file of `E09`, line 1 from the library catalog, with its sections as groups, and the estate keeps its wanted rows | Show |
| scribe 54.1 | A scaffold script, a pixi task and a template folder | Shrinks to wiring: a task of the estate calls the product's scaffold and sees to the estate's skill list, as the row for SCRIBE-CAP-49 says. The script and the template folder are not written | Keep |
| scribe 54.2 | The standard caps the names and says when a tool joins a family pack | Shrinks to configuration: the limits are the product's standard, and the estate's numbers stand in its registry, which ruling 21 lets a repository set. The rule for when a tool joins a family pack is on the product's page (`E06`, line 5). It still covers SCRIBE-REQ-38 | Keep |
| scribe 55.1 | A proof script | Rewritten: the estate runs the product's proof on the operator's ask. `scripts/knowledge_proof.py` is not written. It still needs a person | Prove |
| doctor 90.1 | A doctor source reads the registry's upstream rows | Rewritten: a thin source that calls the product's watch | Prove |
| marshal 143.1 | The seed lays a registry, a template pack, the check and the runbook | Rewritten: one entry of the seed's manifest in its class of dependencies that are verified and never installed, and the product's command added to the commands the seed already probes on the path, as it does for four tools today (T5). The seed's page tells an adopter the product's first command. Its open question, how the seed lays a folder of several files, falls away | Keep, and the channel |

**The order changes.** In the first plan the registry arrives with 51.1, after both pack Stories. With the product
the registry arrives with the first pack, so 50.1 carries Kedro's rows and 50.2 the other four packs' rows.

**Entries that are not held and that this touches.** The first three need their text changed before they are built.
None needs a hold of its own: 50.2 and 52.1 wait behind 50.1, and steward 181.2 behind 51.1, and both of those are
held.

- Scribe 50.2 proves its four packs with "the pack-standard test", the meta-test that is no longer written. Most of
  that proof moves to the product's check. Two clauses do not: that `egm-knowledge` alone carries `compatibility`, and
  that no card names a harness as its only reader. They stay a test of the estate's. 50.2 also writes its four packs'
  rows of the registry. Its content move and its guard on the old folder do not change.
- Scribe 52.1, recall from the packs, stays scribe's. It reads a card's `draft: true`, which the contract writes as
  `draft: "true"`, and it reads the pack's layout as the contract fixes it.
- Steward 181.2 has the estate's refresh page name `knowledge-currency-check`, which stays the name of the estate's
  task. Its lane clause rests on two things: the job that runs scribe's meta tests, which no longer hold the pack
  standard, and the detectors workflow, which runs every repo-scope detector and so carries the check. Its probe
  reads the pack names from the estate's skill list.
- Steward 181.1 makes the group of the estate's skill list that the row for SCRIBE-CAP-49 leans on. It needs no
  change.

Not read for this document: mason 53.1, scribe 53.1 to 53.3, the two bug entries and the spike of the first plan.
Nothing in the product names them.

**AD-10** stays the contract of the estate's own packs. After the product's spine exists, AD-10 should shrink to what
is the estate's: which packs, which paths, which stations use them and under which names, and a pointer to the
product's contract for the rest. That change is scribe's architect's, not this document's.

## Alternatives considered

"Ruled" means that the operator chose, with the number of the ruling in the Dream. "Rejected by author" is a call of
this document, and the operator can overturn it.

| Option | What speaks for it | Why it is not the plan |
|---|---|---|
| **Keep the tooling as scripts of the estate, and let the seed copy four files** (the first plan) | It was planned, reviewed twice and approved | Ruled (9): the operator asked for a product that another repository installs. A copied check has no release and no fix that reaches its copies |
| **A repository of the product's own** | The usual home of an open-source tool; its tags and its "latest release" are its own | Ruled (10). The cost here: tags carry the slug, and nothing may lean on the repository-wide latest release (T3) |
| **Add the check to a tool that exists**, the Skills CLI, Skill Forge or TanStack Intent | An existing community; no new name to learn | Rejected by author: the first two are not the estate's to steer, and a change to an upstream project needs the operator's explicit ask. Intent is for npm. Nothing here prevents offering the check upstream later |
| **Serve knowledge at run time** from a documentation service over MCP | Always the newest text; nothing to refresh | Rejected by author, on ruling 4, which chose Agent Skills as the form of a pack. Such a service answers for the version it is asked about, not the one the repository holds, and needs the network at the moment of use (T1) |
| **Let a model write each pack** from a library's documents | Fast; several tools do it, Skill Seekers and Skill Forge among them (T1) | Rejected by author as part of the product: this document's reading of the Dream's first non-goal. A team may draft a pack with any of them; the product holds the result to the standard and the check |
| **Lean on skills that libraries ship in their own packages** | No pack to write; the version always matches | It covers only libraries that ship one, and no check comes with it. It stays a neighbour ([Beside what already exists](#beside-what-already-exists)) |
| **Ask each repository for an export in one neutral form**, such as an SBOM or `pylock.toml`, and read only that | One reader | Rejected by author: an export must first be made, support differs by tool, and five of the estate's six sources are in no package lock (T2, T5) |

## Deferred decisions and risks

### The Dream's open questions

"Question 4" means question 4 of the Dream's
[open questions](../../../../../../docs/dreams/pyforge-knowledge-packs.md#open-questions-for-the-spec). Questions 2, 3, 5, 6,
11, 13, 15, 18 and 19 were answered in the Dream before this document; the table has the others. Question 1, the name, is answered by ruling 22.

| Question | Where this document stands |
|---|---|
| 4, the channel | Answered by ruling 17: PyPI first, conda-forge later on the operator's ask. Fixed here besides: only a built package of a release (INV-2), so an install from a path of this repository's source is no channel |
| 7, the capabilities of the first plan | Answered as a proposal in [What the first plan becomes](#what-the-first-plan-becomes): of the five, four capability lines stay and one changes its text with its requirement line; two more keep their lines and change a clause of their companions; none retires |
| 8, the seed | Answered as a proposal in the same section: the seed verifies the product as a dependency and lays no copy of it |
| 9, other version files | Answered in `E04`: named readers for lock formats, general readers for a key in a file, every answer a list with its place. The spine fixes the list of readers |
| 10, the harnesses and who proves | Answered by ruling 18 for which harnesses and who runs the sessions. `E12` says what a claim is, at three levels |
| 12, the first release | Answered by ruling 19: Keep is `E01` to `E07`. The later releases and their order stay this document's proposal |
| 14, the public source | Answered for now by ruling 11: this repository, until the cutover. It is due again before the root of record moves, and stands in the decision table |
| 16, search | Answered by ruling 20: no index in the product |
| 17, the two numbers | Answered by ruling 21: the product's defaults, and a repository may set its own |

### Questions the operator answered

Version 1.2.0 carried five questions to the operator. Each row gives the options as they were offered on 2026-12-25,
the recommendation first, and the operator's answer word for word. The Dream holds the answers as rulings 17 to 21.

| Question | Options offered | The operator's answer |
|---|---|---|
| **4. From which channel does another repository install the product?** | (a) PyPI first, conda-forge later on the operator's ask. (b) conda-forge only. (c) The files attached to each release on GitHub, and no index. (d) Decide with the name | "PyPI, then conda-forge (Recommended)" (ruling 17) |
| **10. On which harnesses must a pack have been seen before the product is offered outside the estate, and who runs those sessions?** | (a) The three installed ones in the first release, and Copilot and Devin before the first offer outside; the operator, or someone the operator names, runs each by hand. (b) The three installed ones only. (c) All seven. (d) Claude Code only | "Installed 3, then Copilot, Devin (Recommended)" (ruling 18). Ruling 24 later moved Copilot and Devin: see the next table |
| **12. What does the first release hold?** | (a) Keep: `E01` to `E07`. (b) Thinner: the registry, the readers and the check first, then the standard, the scaffold and the skill. (c) Keep and Show together | "Keep: E01 to E07 (Recommended)" (ruling 19) |
| **16. Does the product search its packs?** | (a) No index in the product. (b) A plain find command over the packs, with no index. (c) An index, built on a library such as those ruling 2 names, as an optional part of a later release | "No index (Recommended)" (ruling 20) |
| **17. Are twelve packs and 300 lines the product's or the estate's?** | (a) The product's defaults; a repository may set its own in its registry, and the check prints the numbers in force. (b) Fixed for every repository. (c) The estate's alone: the product ships no numbers | "Defaults, changeable (Recommended)" (ruling 21) |

**What the answers cost,** as the research has it. PyPI needs an account and a project name that follows the product's
name. This plan gives the product's publisher entry an environment of its own, because a pending publisher must be
unique on owner, repository, workflow and environment; creating the projects one at a time is the other way (T3). conda-forge needs a pull request to its staged recipes, which the estate's policy
allows only on an explicit ask, and a recipe that takes its source from PyPI, so that its version is not read from
another product's tag (T3). Ruling 17 is given for this product; the pattern leaves the channel open for each product,
so the first product's stays its own to ask. Copilot and Devin each need an account and a person's time.

**Answered after the naming study and the press release** (rulings 22 to 25).

| Question | Options offered | The operator's answer |
|---|---|---|
| **What is the product called?** | Four names of the study's shortlist: Driftpin, Toolcrib, Trueup, Gaugeblock. Then, for the form of the name: (a) `pyforge-knowledge-packs`, (b) Knowledge, as `pyforge-knowledge`, (c) Knowledge Forge, (d) a new round | "Knowledge", then "Knowledge, as pyforge-knowledge", then in the operator's own words "pyforge-knowledge-packs" (ruling 22) |
| **When is the product first offered to repositories outside the estate?** | (a) After the third release. (b) With the first release. (c) After the second release | "With the first release" (ruling 23) |
| **What holds for Copilot and Devin at that first offer?** | (a) Seen later: they stand as documented until someone runs them. (b) Run before the first release | "Seen later (Recommended)" (ruling 24) |
| **Are the three stop rules of the press release accepted?** | (a) Accept all three. (b) Rules yes, numbers later. (c) No stop rules | "Accept all three (Recommended)" (ruling 25) |

**Answered while the design and test plans were written** (rulings 26 to 28).

| Question | Options offered | The operator's answer |
|---|---|---|
| **Which releases get Stories now?** | (a) The first only; later releases get epics. (b) All four | "All four releases" (ruling 26) |
| **May a person add a known gap after a repository's first adoption?** | (a) Yes, with a reason and a date. (b) Only at adoption | "Yes, with reason (Recommended)" (ruling 27) |
| **What do stop rules 1 and 2 lead to, now that the offer comes first?** | (a) Accept both rewritten consequences. (b) Note only | "Accept both (Recommended)" (ruling 28) |

**Answered after the reviews of release Keep** (rulings 36 to 41). The session that keeps the Dream received the chosen
labels and the lines they carried.

| Subject | The operator's choice | The line it carried |
|---|---|---|
| Security reports | "GitHub reports, 14 days (Recommended)" (ruling 36) | "Private reports on this repository, answered within 14 days. You turn the setting on." |
| Harness evidence | "Leave in release 3 (Recommended)" (ruling 37) | "Until then, claim outside only what release 1's three watched sessions show." |
| A time budget for `check` | "Yes, under 5 s (Recommended)" (ruling 38) | "Adds a timed test; slow code fails it." |
| The rehearsal | "Agent runs, I sign (Recommended)" (ruling 39) | "An agent session writes and runs it; you read six comparisons and sign." |
| A second maintainer | "Say one person (Recommended)" (ruling 40) | "The product's first page states that one person carries it." |
| Five interviews | "Release 1 counts first (Recommended)" (ruling 41) | "Publishing release 1 is the first of the five asks." |

### Decisions someone must take

| Decision | Recommendation | What it costs | Who decides | Needed before |
|---|---|---|---|---|
| **Clearing the name** (ruling 22) | Search trademark registers, domains and the web for `pyforge-knowledge-packs` before the first release. The name is free in the four package registries that were asked. A project named `pyforge` stands on PyPI, and whose it is was not looked up | A name that must change after a release renames a package, a command and every install line | Operator | The first release |
| **The import name** | Fixed by the spine (pyforge-knowledge-packs:AD-2): `pyforge_knowledge_packs`, a top-level package outside the estate's `pyforge` namespace. The estate's own command is `pyforge`, with a station after it; the product's command is the one word `pyforge-knowledge-packs` | Closed: the estate's checks that count its `pyforge-<station>` packages read `src/shared/packages/` alone, so none reads the product's folder (read in the tree on 2026-12-25) | Nobody | Blocks nothing |
| **The PyPI project and its publisher** (ruling 17) | Register `pyforge-knowledge-packs`, with a publisher entry and an environment for this product alone (T3) | A name that PyPI refuses, or that someone takes first, changes the package's name | Operator | The first release |
| **Watched harness sessions** (rulings 18 and 24) | The operator asks for each, on Claude Code, Cursor and Antigravity (Story 62.3) | Without the three records release Keep is not published | Operator | Release Keep |
| **The test lanes and the estate's local gate** | A workflow of the product's own, with a path filter on the folder, starts them; steward says how the estate's local gate learns of them | Until then the local gate runs none of them | Steward | Blocks no release |
| **Where the public source stands after the cutover** (question 14) | Nothing now; it is due before `pyforge.cutover_root` flips | An open-source product whose root of record is private needs a public home | Operator | The cutover |
| **A measure for the upstream watch** | None yet. A candidate: days between an upstream release of a pinned tool and the day a record or a known gap accounts for it | Ruling 12 puts the watch in the product, and only OKR-2 moves when it ships | Product manager, with the operator | Release Prove |
| **Supported Python versions and systems** | Fixed by the spine (pyforge-knowledge-packs:AD-2), as [Supported](#supported) proposed | Closed: a wide range costs test lanes | Nobody | Blocks nothing |
| **The readers of the first release** | Fixed by the spine (pyforge-knowledge-packs:AD-6), as `E04`, line 6 proposed | Closed: each reader is code and a fixture to keep, and one that fails its trial leaves only on the operator's word | Nobody | Blocks nothing |
| **A third rule for a pin** | None until OKR-3 has been measured | An exact pin goes red every time the repository takes a patch release. A floor looks only at the lowest version the repository's manifest allows, so it says nothing when the lock takes a version that breaks what the pack says (pyforge-knowledge-packs:AD-7) | Architect, after three months of the estate's use | Release Show |
| **Whether adopters publish snapshots** | Let each repository choose (`E08`, line 4) | A published snapshot can hold another project's text | Each repository; the operator for the estate, who ruled (6) | `E08` |

### Risks to the whole

| Risk | What follows | What this document does about it |
|---|---|---|
| Nobody outside the estate wants it | An open-source project with one user and one maintainer | OKR-6 waits for outside repositories and is never graded on the estate. Release Keep is cut to what the estate needs anyway |
| Packs do not help | The product keeps current something of no use | The proof can say so for each pack, the catalog marks it, and the counter-metric of OKR-7 counts packs left unreviewed. The second of three stop rules, which the operator accepted (ruling 25), says what follows; the press release holds them |
| A vendor ships the check | The product's main part is in a tool with far more users | The contract stays close to the specification, so a pack remains a plain skill that any such tool can read. The field moves: one tool had dependency matching and removed it within five months (T1) |
| Harnesses change how they load skills | A pack that loaded last month does not load today | `E12` dates every row and marks old ones; the product writes only folders that a vendor's page names |
| A lock format changes | The check reads a file wrongly | A reader refuses a format version it does not know (`E04`, line 3). `pixi.lock` has had seven format versions (T2) |
| The check is too loud | People loosen pins, take pins out or write gaps until it is quiet | OKR-3 and three counter-metrics measure it; a third rule is held ready |
| A pack carries text that steers an agent wrongly, by mistake or by intent | Every agent in the repository follows it | INV-16 narrows what a pack can ask of a harness, and says what it cannot promise. A pack brought by the Skills CLI is pinned by that tool's lock; one brought by a copy is pinned by nothing but the repository's own history. Reading what a snapshot says stays a person's review |
| One maintainer | Fixes wait | The product is small by design: a command-line tool with no service |

## Assumptions

Nobody has confirmed these. Each one stands until the operator, or the person named in the decision table, changes it.

- **OKR-1 to OKR-9:** every band, the three months of OKR-3, the 30 days and 90 days of the counter-metrics.
- **The next users,** and their order.
- **Releases:** the four names, what stands in the three later ones, and their order. What Keep holds is ruled.
- **Never:** the six lines this document adds to the Dream's non-goals.
- **Epics:** `E01`, `E12` and `E13` are drawn from the Dream's text and not from ruling 12, whose list holds neither
  an install command, a table of harness evidence nor a command to take a pack. The Dream's first paragraph speaks of
  "One command"; its fourth of a pack that another team takes; its question 10 of proof on harnesses.
- **Invariants:** INV-4, INV-10, INV-11, INV-16, INV-17 and INV-18 are this document's own. INV-8, INV-9, INV-14 and
  INV-15 say more than their source does, and the part that is added is marked at each.
- **The contract's changes** from AD-10: every row of the table whose last column is filled.
- **What the first plan becomes:** every row. In particular, that four capability lines stay and one changes is this
  document's reading of the Dream's question 7, which itself records a reading of the lead session.
- **Every numbered line of the epic map** that names no ruling, no line of the pattern and no part of AD-10.
- **Facts of the research:** T1 to T4 are digests by one researcher each, read on one day. Three pages were fetched a
  second time (T4). No harness was started, no package was published, and no command of a table in T3 was run.
- **Facts of the estate:** counts and versions come from the tree at `main` commit `b1a21b80` and can change.

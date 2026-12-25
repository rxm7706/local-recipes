---
title: "Knowledge packs a repository can make, keep current and prove"
template: prd
label: "Initiative PRD"
version: 1.0.0
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - docs/dreams/knowledge-packs.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25, A product is built here, stands alone and moves as it is)"
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md (decision AD-10)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t1-field.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t3-publishing-channels.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t4-harness-loading.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t5-estate-prior-art.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md (the first product's PRD, read for form only)"
---

# Knowledge packs a repository can make, keep current and prove

`knowledge-packs` is a working name. This document says "the product" until the product has a name of its own, and
writes its command as `[NAME]`. The verbs after it, such as `check`, are placeholders that the design system names.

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

- the Dream, [Any repository gives its agents current knowledge of the tools it uses](../../../../../../docs/dreams/knowledge-packs.md).
  Its sixteen [operator rulings](../../../../../../docs/dreams/knowledge-packs.md#operator-rulings-2026-12-25) are
  settled, and "ruling 9" here means number 9 there;
- the pattern for products, in [steward's Dream](../../../../../../docs/dreams/pyforge-steward.md), entry of 2026-12-25,
  *A product is built here, stands alone and moves as it is*. This document copies none of it and keeps to all of it;
- decision AD-10 of
  [scribe's architecture spine](../../architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md),
  the pack contract of the estate's own plan, where the product's contract starts;
- five research digests of 2026-12-25, cited as T1 to T5: [the field](../research/t1-field.md),
  [version files](../research/t2-version-files.md), [publishing and channels](../research/t3-publishing-channels.md),
  [harness loading](../research/t4-harness-loading.md) and [estate prior art](../research/t5-estate-prior-art.md). The
  author read the digests, not the pages behind T1 to T4.

The **operator** is the person who commissioned the product. The **estate** is the operator's own repositories; this
one holds the estate's plans. **Scribe** is the estate's work area for its knowledge, and it carries this plan (ruling
16). A **harness** is a coding agent's host program, such as Claude Code, Copilot, Cursor or Devin. A **tool** is a
library, a framework or a method that a team works with. **The first plan** is the estate's plan of 2026-12-25 for its
own knowledge bases, which is on `main` and of which nothing is built. **The Spec** is the list of this product's
requirements in [scribe's initiative ticket](../../initiative-pyforge-scribe.md). Today it holds the unit
`knowledge-packs` with one Constraints line and no capability line. This document assigns no capability id, no id
prefix, no epic ticket and no Story: the ids `OKR-n`, `INV-n` and `E01` to `E13` are this document's own.

A statement marked *proposed* is the product manager's and nobody has ruled it.

**The problem.** A team's agents write code against tools that change faster than a model's memory. The team writes
down what is true of a tool at the version it uses. Then the repository moves to a newer version, and the note still
reads as true. Nothing goes red. The next agent follows it. In one six-week case study, drift was the largest class
of failure, 48 of 118 (the planning session's record, section 2, citing arXiv 2610.32578).

The estate has this problem seven times. Seven knowledge bases, 9,233 lines, sit in a folder one harness names; six
of them have no record of the versions they were verified against, and one has a check (T5). The operator asked: "why
is the nowledge bases sit under .claude/docs/ - what if i only have github copilot or devin" (ruling 1).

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
  that a library ships inside its own package, and they check nothing.
- Two tools fail a build on version drift, TanStack Intent and `skills-check`. The first serves the maintainers of a
  library, not a repository that uses it. Both read npm versions only.
- Tessl matched its packages to a project's dependencies from November 2025 and removed that in April 2026.
- No published tool was found whose main job is to tie a skill to the versions in a repository's own lock and to fail
  when the repository moves past them (medium confidence: twenty searches, not a search of every registry). Every
  version check found was for npm; none for PyPI, conda, pixi, Cargo or Go.
- The Agent Skills specification has no field for the version of a tool that a skill describes. Two tools each
  invent one.

The Dream's [Why now](../../../../../../docs/dreams/knowledge-packs.md#why-now) holds the estate's own reasons.

**The first user is the estate itself.** Its plan of 2026-12-25 turns the seven knowledge bases into five packs. Ten
entries of that plan describe tooling, and the operator held them: "Hold until product Spec (Recommended)" (ruling
15). The product is built first, and the estate then moves its packs with the installed product.

**The next users,** in the order they are likely to come (*proposed*):

1. The operator's other repositories, `python-foundry` first, which is to be rebuilt from this one's plans.
2. A team outside the estate that holds its versions in another file than `pixi.lock`, most likely `uv.lock`, and
   runs agents on more than one harness.
3. A team that takes a pack another team wrote, as the Dream's fourth paragraph describes.

**What that leaves untested.** The estate builds the product, writes the packs and has one maintainer. Its use can
show that the product works. It cannot show that anyone else wants it, and it cannot show that packs help: one study
found that context files gave no reliable gain in task success and cost about 20% more (the planning session's record,
section 2, citing arXiv 2602.11988). The proof of release Prove exists to answer that for each pack, and it may answer
no.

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
| **OKR-2** Private tooling left | Files of the estate that do what the product does | 1, the conda-forge currency test (T5) | 1 | 0 | 0, and the ten held entries rewritten | A list in the estate's adoption Story, at each release | E05 |
| **OKR-3** Reds that were right | Share of the check's red results on the estate's pull requests after which a pack changed or a gap was recorded for a stated reason | Not measured | 80% | 90% | 100% | A tally kept by hand for the first three months of use | E04, E05 |
| **OKR-9** Wanted tools covered | Of the tools on the estate's wanted list on the day release Show ships, those that have a pack that is no draft six months later | No list exists | 25% | 50% | 75% | The catalog, six months after Show | E08, E09 |

**Objective 2. Another repository goes from nothing to a checked pack in minutes, whatever file holds its versions.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-4** Time to a first checked pack | Minutes from the install command, on a clean repository, to a check that exits 0 on a draft pack and 1 after a version in a fixture moves | No install exists | 15 | 5 | 2 | A timed script on fixture repositories, each release | E01, E03, E05 |
| **OKR-5** Version files read | Kinds of version file for which a fixture repository shows the check right both ways | 0 | The estate's six kinds (T5) | Those and `uv.lock`, `pylock.toml`, `poetry.lock`, pinned requirements, `package-lock.json` | Every reader the release names | The fixture suite, each release | E04 |
| **OKR-6** Outside repositories | Repositories outside the estate that kept a pack under the check for 30 days and said so in public | 0 | 1 | 3 | 10 | An adopters file and the issue tracker, six months after the product is first offered outside | E01, E12, E13 |

**Objective 3. A pack earns the room it takes.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-7** Gain | For each proved pack: share of its questions answered as expected with the pack, less the share without it | Not measured | 20 points | 40 points | 60 points | The proof's rows, at each proof run | E10 |
| **OKR-8** Harnesses with evidence | Of the seven harnesses the estate serves, those on which a person saw a pack in the harness's own skill list | 0 | 1 | 3, Copilot and Devin among them | 7 | The harness table (`E12`), each release | E07, E12 |

**What the bands rest on.** OKR-6 and OKR-9 are guesses: nobody has measured demand, or how fast one maintainer
writes a pack. OKR-7 is a guess too, and its questions
are chosen to be hard without the pack, so it flatters; read it beside the counter-metric. OKR-8 names Copilot and
Devin because ruling 1 does, and neither is installed on the operator's machine (T5).

### What counts while the estate is the only user

| Read as a grade | Read as findings, not a grade | Waits for outside repositories |
|---|---|---|
| OKR-1, OKR-2, OKR-4, OKR-5, OKR-9 | OKR-3, OKR-7 and OKR-8, because the estate has one maintainer and one installed harness | OKR-6 |

### Counter-metrics

Each line counts a wrong way to reach the figure it stands beside.

| For | What is counted | Target |
|---|---|---|
| **OKR-1** | Known gaps, and the age of the oldest: a green check reached by writing a gap down | None older than 30 days (*proposed*) |
| **OKR-3** | Pins whose rule was loosened from `equal` to `floor` in the period | None; watched |
| **OKR-4** | Steps of the timed script that a person must type beyond install, `init`, `new` and `check` | 0 |
| **OKR-6** | Repositories that stop within 90 days | None; watched |
| **OKR-7** | Packs marked as giving no gain that stay unreviewed for 30 days | 0 |
| **OKR-8** | Rows of the harness table that claim more than their evidence | 0 |
| **OKR-1**, **OKR-5** | Characters that a repository's pack names and descriptions add to a harness's skill list | Under the tightest documented budget of a supported harness (T4); the standard sets the cap |

## Scope and non-goals

The product is new code. It grows from AD-10, which is a design and not code, and nothing of the estate's tree comes
with it (INV-1).

**What is inside** is ruled (ruling 12, "All tooling (Recommended)"): the pack format and the registry, the scaffold,
the standard and currency check, the refresh procedure, the page generator, the coverage list, the growth rule, the
upstream watch, the proof, and a skill that teaches a harness to use them; none of the estate's own packs.

**Four releases.** What stands in each, and their order, is *proposed* (the Dream's question 12; see the
[decision table](#decisions-someone-must-take)).

| Release | A repository can | Epics |
|---|---|---|
| **Keep** | Install the product, lay a pack, say where its versions are held, be told on a pull request that a pack is behind, and refresh it by one procedure | E01 to E07 |
| **Show** | Read the catalog, each card and each snapshot as pages, and see which of its tools have no pack | E08, E09 |
| **Prove** | Measure, on a person's ask, whether a pack helps; hear of upstream releases no pack has read; read on which harnesses a pack was seen to load | E10, E11, E12 |
| **Share** | Take a pack that another repository wrote and hold it to its own versions | E13 |

Release Keep is the first because it is what the estate's held entries wait for, and because a pack without the check
is a file that other tools already install.

### What the estate needs first

The estate moves its five packs with release Keep. That needs readers for the six places where the estate holds a
version (T5): `pixi.lock`, and five that are a key in a TOML, JSON or YAML file or a commit. The estate's own pages
and coverage list wait for Show, and its proof and upstream watch for Prove. The section
[What the first plan becomes](#what-the-first-plan-becomes) says which held entry waits for which release.

### Never

From the Dream's non-goals:

- **Not the knowledge.** The product gives a pack its shape, its checks and its refresh. People and agents who use a
  tool write what the pack says. No command of the product writes a pack's content with a model.
- **Not a memory for agents.** It keeps what is true of a tool's versions. What a team decided, and what a session
  learned, stay where the team keeps them.
- **Not a harness.** It does not load skills. It writes what harnesses already load.
- **Not a repository of its own** (ruling 10).

Added by this document (*proposed*):

- **Not an installer of skills.** Bringing a skill's folder from one repository to another is the Skills CLI's job
  (ruling 5; T1). The product starts where the folder has arrived (`E13`).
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
| TanStack Intent `stale --check`, `skills-check`: version drift for npm | The nearest relatives of the check. Neither reads a repository's own lock, and neither reads anything but npm |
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

Each rule passes or fails. The check after each rule is how a machine or a person decides. INV-1, INV-2 and INV-6
restate the pattern for products; INV-5 and INV-13 restate rulings 14, 1 and 4; INV-3 restates the Dream's last
Constraint; INV-7, INV-8, INV-12 and INV-14 restate AD-10 and the Dream's *Keeping it true*; the others are
*proposed*.

**The product**

- **INV-1 — Stands alone:** The product shall import nothing of the estate and read nothing outside the repository it
  is run in and its own installed files. *Check: every test lane builds the package, installs it into a clean
  environment and runs from there; a scan of the built package finds no import of `pyforge`.*
- **INV-2 — Installed, never copied:** Another repository shall use the product as a built package of a release, never
  as files copied from this repository or as a path into it. *Check: the release's install instructions name a built
  package only; the estate's own use is an entry in its lock.*
- **INV-3 — A person's ask, each time:** IF a command would start a model session or send anything outside the
  repository, THEN it shall refuse unless the person's ask is given on that call. The proof and the upstream watch are
  such commands. *Check: each of them, called without the ask, starts no process, opens no connection and exits 2.*
- **INV-4 — No usage data:** The product shall send no usage data. *Check: the test of INV-9, run over every command
  without an ask.*
- **INV-5 — Licence:** Every file of the package shall be under Apache-2.0 (ruling 14). *Check: a licence scan of the
  built package.*
- **INV-6 — Released from its folder:** A release shall carry the tag `<slug>-YYYY.M.D` and build the folder's own
  package and nothing else of the repository. *Check: the release workflow starts on that tag form only and on no bare
  version tag; the built package holds no file from outside the folder.*

**The checks**

- **INV-7 — Three answers:** Every checking command shall exit 0 when it judged and found nothing, 1 when it judged
  and found something, and 2 when it could not judge. It shall never exit 0 for something it could not read. *Check:
  for each command, one fixture for each answer, an unreadable registry and an unknown format version among them.*
- **INV-8 — The message is the next step:** WHEN the currency check fails on a pin, its message shall name the pack,
  the snapshot, the pin, the version the pack was verified against, the version the repository holds and where it
  holds it, and the page that says how to refresh. *Check: a fixture for each kind of reader; the message holds all
  seven.*
- **INV-9 — Offline:** The standard, the currency check, the page generator and the scaffold shall open no network
  connection and start no other program. *Check: each runs to its normal end in a sandbox with no network and with
  process creation denied.*
- **INV-10 — Writes are named:** A command shall write only under the skills root, the link folders, the pages folder
  and the registry, as the repository's settings name them. A `--check` mode shall write nothing. *Check: a file
  system watch around each command on a fixture repository.*
- **INV-11 — The same pages from the same input:** The page generator shall write the same bytes from the same
  registry and packs. *Check: two runs, on two machines of the release rehearsal, compare equal.*

**The packs**

- **INV-12 — Where, never what:** The registry shall hold where each version is read, and no version. The versions a
  pack was verified against are in the pack's own records. *Check: the registry's schema has no field for a version;
  a pack moved to a fixture repository keeps its records unchanged.*
- **INV-13 — A pack is a skill:** Every pack the product lays or accepts shall be valid under the Agent Skills
  specification (rulings 1 and 4). *Check: the specification's reference validator accepts every fixture pack that
  the product's standard accepts.*
- **INV-14 — Tools remove gaps, people add them:** No command shall add a known gap. A person writes one, with its
  reason and its date. The check shall fail on a known gap that the tree no longer needs. *Check: no code path writes
  a gap row; a fixture whose gap has closed exits 1.*
- **INV-15 — A draft is called a draft:** A pack marked as a draft shall be named as one in every output, shall have
  none of its pins judged, and shall count as no coverage and no proof. *Check: a draft fixture through every command.*
- **INV-16 — Knowledge only:** A pack shall hold a card and files to read. It shall hold no `scripts/` folder and
  shall ask for no tool in its card. *Check: two fixtures, each refused by the standard.*
- **INV-17 — A pack travels:** A pack's folder shall name no path outside itself. *Check: the standard refuses a
  fixture card or record that names one.*
- **INV-18 — The contract has a number:** Every pack and every registry shall name the version of the contract it
  follows. A release shall read each version it lists, and shall refuse any other with exit 2 and the page that says
  how to move. *Check: a fixture of an unlisted version.*

## The pack contract

**The nouns.** A **pack** is one tool's knowledge, or one family's, in one folder that a harness loads as a skill. Its
**card** is the skill's `SKILL.md`: when to open the pack, how its sources rank, where each version is read. A
**snapshot** is one dated file of knowledge behind the card. A snapshot's **record** is the frontmatter at its head:
when it was captured, how it is refreshed, and the versions it was **verified against**, one for each **pin**. A
**question** is one thing a model answers wrong from memory, with its answer, the heading of a snapshot that answers
it, and the text an answer is expected to hold. The **registry** is the one file of a repository that lists its packs
and says where the repository holds the version of each pin. A **reader** is the part of the product that reads one
kind of version file. A **known gap** is a difference between a record and the repository that a person has written
down with a reason. A **draft** is a pack laid and not yet filled. A **link folder** is a folder where a harness looks
for skills and where the repository keeps a link to each pack. The **catalog** is the generated page that lists every
pack, every tool and the last proof.

**Where the contract starts, and where it leaves AD-10.** AD-10 was written for this estate; the Dream's Constraints
say the Spec may change it. The product keeps its split, which is what lets a pack travel: the record is in the pack
and the registry is in the repository (INV-12). It changes what names a place, a station or a file of the estate.

| Part | AD-10, for the estate | The product | Why it changes |
|---|---|---|---|
| Where a pack lives | `.agents/skills/<pack>/`; the name ends in `-knowledge`; a group of the estate's skill list; a link in each link folder | A skills root that the repository names, `.agents/skills/` unless it says otherwise; link folders that it names; no skill list of the estate | Most harnesses document `.agents/skills/`. Claude Code documents `.claude/skills/` only, and follows a link. VS Code's Copilot harness and Cursor's terminal product list other folders (T4). The layout is the repository's to choose |
| A pack's name | Ends in `-knowledge` | The scaffold proposes `<tool>-knowledge`; the standard asks that the name hold the tool's or the family's name | Codex CLI shows a model the names of skills and no descriptions by default since 0.176.0 (T4), so the name alone must say what the pack covers |
| The card | At most 150 lines; `name` equal to the folder; `description`; `metadata` with `draft: true` | The same, and `metadata` names the contract version. Every value of `metadata` is a string, so the mark is `draft: "true"` | The specification defines `metadata` as a map of strings to strings (T4) |
| Snapshots | Under the file name each had in `.claude/docs/`, body unchanged | Any file name, directly under `references/` | The old names belong to the estate's move. The specification asks for references one level deep (T4) |
| The record | `captured`, `refresh`, `verified-against` | Unchanged | |
| Questions | `Answer:`, `Source:`, `Expect:`; at least ten; a draft is exempt | Unchanged | |
| The registry | `docs/governance/knowledge-packs.toml`; six kinds of source, each a file of the estate | A path the repository names, with a default the spine sets; sources are readers: named ones for lock formats, and general ones that follow a key in a TOML, JSON or YAML file or a pattern in a text file | The product cannot know an estate's files. Five of the estate's six kinds are not a package lock (T5); a general reader covers them without naming them |
| A pin in a lock | `environments` and `platforms` for `pixi.lock` | Every reader answers with each version it finds and where; a pin says which of them it speaks for | In most of the lock formats read, one package can stand at several versions by environment, platform, marker, group or path (T2) |
| Known gaps | `[[known-gap]]` rows | Unchanged (INV-14) | |
| The check | A script and a pixi task; exits 0, 1, 2 | A command of the installed product, same exits (INV-7) | The pattern: another repository installs it |
| Marks | Eight marks, and rules that turn the estate's old marks into them | The eight marks. The rules for old marks stay with the estate | They describe the estate's seven files |
| Tests of the standard | Two meta-tests in scribe's package | A checking command. The estate's gate calls it | A test inside a station's package cannot be installed |
| Pages | A script; `docs/reference/knowledge/` | A command; a pages folder the repository names; plain Markdown | No docs site can be assumed |
| Growth | Twelve names, counted in the estate's skill list; a snapshot under 300 lines joins a family pack | Counted in the registry. Whether the two numbers are fixed is the Dream's question 17 | The estate's list is the estate's |
| Scaffold | A script and a template folder; it also adds the name to the estate's group | A command; the template is inside the package; it adds the registry row and the links | |
| Coverage | `packages`, judged against the estate's library catalog | Judged against the names the readers find in the repository's own manifests, or against a list the repository names | The library catalog is a page of the estate |
| Proof | A script that refuses without `--operator-ask`; one harness for each run | A command that refuses without the person's ask (INV-3); one harness for each run; it also grades transcripts that a person captured by hand | Not every harness can be started by a script without an account. The estate's live probe already grades such transcripts (T5) |
| Upstream | `repo`, `pin`, `tags`, `docs` | Unchanged in shape. Which release lists the watch can read is the spine's | |
| Names other stations use | A doctor source, four seed artifacts, two flags | None | The product has no stations |

**Seams.** The outside things the product touches, and how.

| Outside thing | The product | It never |
|---|---|---|
| A harness | Writes folders the harness's documentation names. In the proof, starts one on a person's ask, or grades what a person captured | Edits a harness's settings or profile |
| A repository's version files | Reads them | Writes them, or runs a package manager |
| The Skills CLI | Leaves the moving of folders to it; reads no file of it unless a pin names one | Installs or updates a skill |
| Upstream release lists | Reads them in the watch, on a person's ask | Reads them in a check |
| A docs site | Writes Markdown into a folder | Builds or serves a site |
| A package index | Is published to one (the Dream's question 4) | Reads one in a check |

## Journeys

**Imre moves Kedro's knowledge under the product.** Imre installs the product in the estate's environment and runs
`[NAME] init`. He lays `kedro-knowledge` with `[NAME] new`, moves three snapshots into it, writes each record and ten
questions, and names in the registry where `pixi.lock` holds `kedro` for the environments that run it. `[NAME] check`
exits 0. A week later a lock refresh moves `kedro-datasets`. The pull request goes red: the message names the pack,
the snapshot, the pin, both versions, the environment and the refresh page. Imre reads what changed upstream, corrects
the snapshot, moves the record, and the check goes green.

**Dana starts from nothing.** Dana's repository holds a `uv.lock` and no folder for agents. She runs the product with
one command of her package manager, then `init`, then `new` for the library that bites her team. The scaffold lays a
draft; `check` exits 0 and says the pack is a draft and what it still lacks. She fills it. Her agents on Claude Code
and on Copilot's command line both list it, because `init` proposed a link folder for the first and the real folder
serves the second (T4).

**Dana's agent meets a pack.** The agent is asked to change a pipeline. Its harness lists `kedro-knowledge` among its
skills. The card says when to open the pack and where the answer to each kind of question sits, and the agent opens
one section of one snapshot before it writes. The product is not running: it wrote what the harness loads.

**Noor asks for proof.** Noor asks whether the Kedro pack earns its room. Imre runs `[NAME] prove kedro-knowledge` and
gives his ask on the call. The product makes two scratch copies outside the repository, one with the pack and one
without, asks the pack's ten questions in each, and writes one row: ten questions, nine as expected with the pack,
three without. The catalog shows the row. Another pack scores four and four; the catalog marks it as giving no gain,
and Imre folds it into a family pack.

## Capabilities Matrix

The rows are the parts that ruling 12 names, and three that the Dream's text adds: the first command, the evidence
for each harness, and taking a pack. The Spec gives each capability its id; this document assigns none.

| Capability | What it lets someone do | Owning epics | OKRs moved |
|---|---|---|---|
| **Install** | Bring the product into a repository and prepare it with one command | E01 | OKR-4, OKR-6 |
| **Pack format and standard** | Know that every pack has one shape, and stay within the limits of growth | E02 | OKR-1 |
| **Scaffold** | Lay a new pack from one command | E03 | OKR-4 |
| **Registry** | Say where the repository holds each version | E04 | OKR-3, OKR-5 |
| **Currency check** | Be told on a pull request that a pack is behind | E05 | OKR-1, OKR-2, OKR-3, OKR-4 |
| **Refresh procedure** | Bring a pack up to date by one set of steps | E06 | OKR-1 |
| **Skill** | Have any harness learn to use the product | E07 | OKR-8 |
| **Page generator** | Read the catalog, the cards and the snapshots on a site | E08 | OKR-9 |
| **Coverage list** | See which tools have no pack | E09 | OKR-9 |
| **Proof** | Measure whether a pack helps | E10 | OKR-7 |
| **Upstream watch** | Hear of an upstream release no pack has read | E11 | None yet |
| **Harness evidence** | Know on which harnesses a pack was seen to load | E12 | OKR-6, OKR-8 |
| **Taking a pack** | Hold a pack another repository wrote to one's own versions | E13 | OKR-6 |

## Epic map

**Take up `E04` and `E05` first, on fixtures, before the rest of Keep.** They hold the riskiest question of the
product: whether one check can be right about versions in files it has never seen (T2). The scaffold and the standard
rest on AD-10, which two reviews have read.

**Least certain:** `E10`. Only Claude Code is installed on the operator's machine, a harness's command line changes
without notice, and one harness now hides skill descriptions from the model by default (T4). In release Keep, `E04` is
least certain, for the reason above.

A numbered line is saved here for its epic's own document, which carries it or says why it does not. Values marked
*proposed* are starting points, not agreements.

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
    E04 --> E11
    E07 --> E12
    E10 --> E12
    E05 --> E13
```

### E01: Install the product and prepare a repository

*Release Keep.*

- **Capabilities:** Install. **Moves:** OKR-4, OKR-6. **Needs:** a channel (the Dream's question 4).
- **Delivers:** a person installs a built package of a release and runs `[NAME] init`. The repository then holds a
  registry and the settings that name the skills root, the link folders and the pages folder.
- **Done when:** on a clean fixture repository for each named reader, install, `init`, `new` and `check` end inside
  the Passable band of OKR-4.

Saved for this epic:

1. `init` shall write the registry and the settings and nothing else, and shall print each path it wrote. *Check: a
   file system watch on a fixture repository.*
2. IF the repository already holds a registry, THEN `init` shall write nothing and exit 2. *Check: a second run.*
3. The product shall run in a repository that holds no Python project. *Check: a fixture repository of JavaScript
   alone, with the product installed as a tool.*
4. `init` shall propose a link folder for each harness the person names, from the folder that harness's documentation
   lists (`E12`, line 3). *Check: for Claude Code it proposes `.claude/skills/`.*
5. IF a link cannot be made on the machine, THEN the product shall say so and name the setting that keeps a copy in
   its place. *Check: a Windows fixture without the right to make links. Proposed.*
6. Every command shall answer `--version` with the release and the contract versions it reads (INV-18).

### E02: Hold every pack to one standard

*Release Keep.*

- **Capabilities:** Pack format and standard, with the growth rule. **Moves:** OKR-1. **Needs:** `E01`.
- **Delivers:** `[NAME] check` judges the form of every pack: the card, the snapshots, the records, the questions, the
  marks and the limits of growth.
- **Done when:** a fixture pack for each rule fails with a message that names the rule, and the scaffold's own output
  passes as a draft.

Saved for this epic:

1. The standard shall refuse a card that the Agent Skills specification refuses (INV-13). *Check: one fixture for each
   rule of the specification that T4 lists.*
2. Each `Expect:` string of a question shall be in the text under the heading that its `Source:` names, so that a
   refresh which removes an answer fails. *Check: a fixture whose snapshot lost the answer.*
3. A pack that is no draft shall hold at least ten questions. *Check: fixtures with nine and with ten.*
4. WHEN the registry lists more packs than the limit, the standard shall fail and name the rule: a full list is
   answered by a family pack, never by a higher limit (ruling 8). *Check: fixtures at the limit and one over. The
   limit is twelve; whether a repository may set another is the Dream's question 17.*
5. WHEN a pack's only snapshot is shorter than the line limit, the standard shall report that it joins a family pack
   (ruling 8, 300 lines). *Check: fixtures of 299 and 300 lines.*
6. A snapshot refreshed by rewrite shall use the product's eight marks and no other. *Check: a fixture with a ninth.*
7. The standard shall hold INV-15, INV-16, INV-17 and INV-18.

### E03: Lay a new pack from one command

*Release Keep.*

- **Capabilities:** Scaffold. **Moves:** OKR-4. **Needs:** `E02`.
- **Delivers:** `[NAME] new <pack>` lays a draft: the card, one snapshot whose record holds `captured`, `refresh` and
  an empty `verified-against`, the questions file with placeholders, the registry row and the links.
- **Done when:** on a fixture repository the command lays a pack on which the standard passes as a draft and the
  currency check exits 0.

Saved for this epic:

1. IF a pack of that name exists, THEN the command shall write nothing and exit 2. *Check: a second run.*
2. The command shall take the owner, the refresh mode and the snapshot's file name, as AD-10's scaffold does.
3. The template shall be inside the installed package. A repository may name a template folder of its own.
   *Check: a fixture with its own template. Proposed.*
4. The command shall refuse a name that holds no name of a tool or family (the contract's table, *A pack's name*).
   *Check: a fixture call with the name `knowledge`. Proposed.*

### E04: Say where the repository holds each version

*Release Keep. The first epic to try, on fixtures.*

- **Capabilities:** Registry. **Moves:** OKR-3, OKR-5. **Needs:** `E01`.
- **Delivers:** the registry, and the readers that turn one of its rows into the versions a repository holds.
- **Done when:** for each named reader, a fixture repository gives the check a right answer both ways (OKR-5), and the
  estate's six kinds of source are each read by a reader that does not know the estate.

Saved for this epic:

1. A reader shall answer with every version it finds for a name, each with its file and its environment, platform,
   marker, group or path (T2). *Check: a fixture lock that holds one package at two versions.*
2. A pin shall say which of those it speaks for. A pin that leaves this open is judged against every one. *Check: the
   same fixture, with a pin that names one environment and a pin that names none.*
3. IF a reader meets a format version it does not know, THEN the check shall exit 2 and name the file and the version
   (INV-7; T2). *Check: a fixture lock one format version ahead.*
4. IF a package is present with no version, THEN the reader shall say so, and the check shall exit 2 for a pin on it
   (T2). *Check: a fixture entry without a version.*
5. A reader of a manifest shall call what it finds declared, not held. A pin with the rule `equal` on a declared range
   cannot be judged; a pin with the rule `floor` can. *Check: a fixture manifest with a range.*
6. The first release shall name readers for `pixi.lock`, `uv.lock`, `pylock.toml`, `poetry.lock`, a requirements file
   of exact pins and `package-lock.json`, and general readers for a key in a TOML, a JSON or a YAML file and for a
   pattern in a text file. *Proposed; the spine fixes the list. T2 found no library that reads the set.*
7. No reader shall run a program or open the network (INV-9).

### E05: Fail when the repository has moved past a pack

*Release Keep.*

- **Capabilities:** Currency check. **Moves:** OKR-1, OKR-2, OKR-3, OKR-4. **Needs:** `E02`, `E04`.
- **Delivers:** `[NAME] check` joins each record with the registry and the repository's versions, and answers as INV-7
  and INV-8 say.
- **Done when:** on a fixture for each reader the check exits 0, then 1 after one version moves, with the message of
  INV-8; and it exits 2 on an unreadable registry.

Saved for this epic:

1. A record and its registry row shall join on the pin's name, both ways: a pin in one and not in the other is a
   finding, and so is a pack or a snapshot that only one of them has (AD-10, *The join*).
2. The check shall hold the rules `equal` and `floor` (AD-10). Whether a third rule joins, such as the same minor
   version, is the spine's, and OKR-3 measures the need.
3. The check shall hold INV-14 for known gaps, and shall list every known gap in its output, green or red.
4. The check shall offer its findings in a form a program reads, so that a tool of the repository can show them
   without importing the product. *Check: the output parses, and holds what the message holds. Proposed.*
5. The product's pages shall say how to run the check on a pull request: as a step of a workflow, and as a local hook
   of pre-commit. A hook served from this repository is not possible, because pre-commit reads its manifest from the
   root of the repository it clones (T3).

### E06: Refresh a pack by one procedure

*Release Keep.*

- **Capabilities:** Refresh procedure. **Moves:** OKR-1. **Needs:** `E05`.
- **Delivers:** one page, shipped with the package, that says step by step how a pack is refreshed in each of the two
  modes, addendum and rewrite, and how a pack is added. The check's message names it (INV-8).
- **Done when:** a person who has not seen the product refreshes a fixture pack from a red check to a green one with
  the page alone.

Saved for this epic:

1. `[NAME] refresh <pack>` shall print what moved since each record: the pin, both versions, and the upstream page of
   changes where the registry names one. It shall change no file. *Check: a fixture with two moved pins. Proposed.*
2. The page shall say that the record moves last, after the snapshot was read against the new version, and never
   alone. The estate's one currency test says the same today (T5).
3. The page shall hold the eight marks and what each means.
4. The last step of adding a pack shall remove the draft mark.

### E07: Teach a harness to use the product

*Release Keep.*

- **Capabilities:** Skill. **Moves:** OKR-8. **Needs:** `E03`, `E06`.
- **Delivers:** one skill, in the Agent Skills form, that ships inside the package and that a command lays into the
  skills root. It tells an agent when to lay a pack, how to fill one, how to read a red check and how to refresh.
- **Done when:** the laid skill passes the specification's validator, and an agent on Claude Code that is asked to add
  a pack for a named tool runs the scaffold and no other way of making one (one watched session, on a person's ask).

Saved for this epic:

1. The skill shall name the product's commands and no harness. *Check: a scan for the seven harness names.*
2. The skill is no pack: it holds no record, and it does not count against the limit of `E02`, line 4.
3. WHEN the laid skill is older than the installed product, the check shall say so and name the command that lays it
   again. *Check: a fixture with an older skill. Proposed.*

### E08: Publish the catalog, each card and each snapshot as pages

*Release Show.*

- **Capabilities:** Page generator. **Moves:** OKR-9. **Needs:** `E05`.
- **Delivers:** `[NAME] pages` writes, into the pages folder, a catalog, a page for each card and a page for each
  snapshot (ruling 6, "Full snapshots too"), as plain Markdown.
- **Done when:** `--check` exits 0 on a fixture tree and 1 after the registry or a pack changes, and writes nothing.

Saved for this epic:

1. The generator shall hold INV-10 and INV-11.
2. The catalog shall show for each pack its tools, its snapshots, the versions in each record, its state (draft,
   current, behind, or behind with a known gap) and its last proof.
3. A draft shall have a row in the catalog and no page.
4. A repository may publish cards and the catalog without the snapshots. *Proposed: a snapshot can hold another
   project's text, and its licence is the repository's to weigh. The estate publishes all three, by ruling 6.*

### E09: Say which tools have no pack

*Release Show.*

- **Capabilities:** Coverage list. **Moves:** OKR-9. **Needs:** `E08`.
- **Delivers:** the catalog lists each tool the repository uses beside the pack that covers it, or none, and each tool
  its owner wants covered next.
- **Done when:** on a fixture repository the catalog lists every direct dependency of its manifest, each with a pack
  or none.

Saved for this epic:

1. "Uses" shall mean the names that a reader finds declared in the manifests the registry names, or the names in a
   list file that the repository names in their place. *The second route is the estate's: its library catalog.*
2. A registry row's `packages` that names a package no such source holds shall be a finding. Its `tools` are not
   judged (AD-10, *Coverage*).
3. Rows of wanted tools are the owner's. No command shall write one.

### E10: Show that a pack helps, or that it does not

*Release Prove. Least certain.*

- **Capabilities:** Proof. **Moves:** OKR-7. **Needs:** `E08`.
- **Delivers:** on a person's ask, `[NAME] prove <pack>` asks each of the pack's questions in a session that has the
  pack and in one that does not, and writes one row. The catalog shows the last row for each pack.
- **Done when:** on recorded transcripts the grading scores a run and marks a pack with no gain; and one real run on
  one harness, on the operator's ask, writes a row.

Saved for this epic:

1. The command shall hold INV-3. One run asks one harness.
2. The two sessions shall run on scratch copies outside the repository. The copy for the second shall hold no file of
   the pack: not its folder, its links or its pages. *Check: a listing of the second copy.*
3. WHERE a harness lets a caller name the tools of a session, each session shall have the tools that read and search
   files and no other. Where it does not, the row shall say so.
4. An answer agrees when it holds every `Expect:` string of its question, letter case set aside (AD-10, *Proof*).
5. The grading shall run again on recorded transcripts with no session. A person may capture transcripts by hand from
   a harness the product cannot start; the row then says so.
6. The row shall hold the pack, the date, the harness and its version, the model where the harness names it, the count
   of questions, the count that agreed with the pack and without it, and how the run was made. The answers stay
   outside the tree.
7. A result shall never be averaged over harnesses or over packs.

### E11: Name each upstream release no pack has read

*Release Prove.*

- **Capabilities:** Upstream watch. **Moves:** no OKR yet; the [decision table](#decisions-someone-must-take) asks for
  its measure. **Needs:** `E04`.
- **Delivers:** on a person's ask, `[NAME] watch` reads the upstream sources that the registry names and lists each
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
- **Delivers:** one table in the product's pages, a row for each harness, at one of three levels. **Documented:** the
  vendor's page lists the folder, with the date the page was read. **Seen:** a person listed the skills in that
  harness and a pack was there, with the harness's version and the date. **Proved:** a proof row exists.
- **Done when:** the table's rows for the harnesses that the operator rules (the Dream's question 10) each hold the
  evidence of their level, and no page of the product claims more than the table.

Saved for this epic:

1. No row shall stand above its evidence. *Check: each row's evidence is a file of the product's folder.*
2. A row whose vendor page was read more than 90 days ago shall be marked as old. *Proposed: on 2026-12-25 one
   vendor's pages had moved to another host, and one harness had stopped showing skill descriptions to the model by
   default (T4).*
3. The table shall be the one source of the folder that `init` proposes for a harness (`E01`, line 4).

### E13: Take a pack from another repository

*Release Share.*

- **Capabilities:** Taking a pack. **Moves:** OKR-6. **Needs:** `E05`.
- **Delivers:** `[NAME] adopt <pack>` takes a pack whose folder is already in the skills root, brought by the Skills
  CLI or by a copy, and writes its registry row. It lists each pin that the pack's records name and asks where this
  repository holds it.
- **Done when:** a fixture pack made in one fixture repository with a `pixi.lock` is held to the versions of another
  with a `uv.lock`, and the check is right both ways.

Saved for this epic:

1. The command shall download nothing (ruling 5; [Never](#never)).
2. A pin that the repository does not hold shall be a finding until a person maps it or records that the pin does not
   apply here.
3. The registry row shall record where the pack came from and a digest of its files. A later change of those files
   that the digest does not match shall be a finding until a person accepts it. *Proposed: the planning session's
   record, section 2, cites OWASP's advice to pin skills by hash.*

### After the last release

Not planned, and listed so that nobody takes their absence for a decision: a search of the packs (the Dream's question
16); more readers (T2 lists more than a dozen formats that the first release does not name); an action for GitHub's workflows,
which can be served from a folder of this repository (T3); a mark in the coverage list for a tool whose package ships
its own skill.

## What the first plan becomes

This is the Dream's question 7, and its question 8 for the seed. Every row is *proposed*. A requirement or capability
line of a station's ticket changes only through the product owner, with the decision on that initiative's memlog
first; this document changes none. Each held entry stays held until its own rewrite, and none is built before.

**The rule this document follows.** A capability line that states an outcome for the estate stays, and its companion
names the installed product as the means. A Story whose whole work is to build a tool that the product now holds
shrinks to the estate's wiring of the product. None retires, because each still covers a requirement line that stays.
No file that AD-10 names as a script of this repository is written.

**The five capabilities.**

| Capability | What it becomes |
|---|---|
| SCRIBE-CAP-47, one registry, one offline check and one runbook | Stays. The registry is in the product's form at the estate's own path; the check is the installed product's; the runbook is the product's refresh page with a short page of the estate's own beside it |
| SCRIBE-CAP-49, one command lays a new pack | Stays. The command is the product's scaffold. What the estate adds is whatever its own skill list needs to accept the pack |
| SCRIBE-CAP-50, a pack's questions with and without the pack | Stays. The estate runs the product's proof on the operator's ask and keeps the rows |
| DOCTOR-CAP-116, name each upstream release no pack has read | Stays. Doctor's source calls the installed product's watch and reports what it says, as advice |
| MARSHL-CAP-315, `marshal seed` lays the knowledge-pack pattern | Its text changes, because it names four files the seed no longer lays. The seed names the product as a dependency that it verifies and never installs, and tells an adopter the product's first command |

**The ten held entries.**

| Entry | As written | What it becomes | Waits for |
|---|---|---|---|
| scribe 50.1 | Kedro's three snapshots become a pack; a meta-test in scribe's package holds the standard | Rewritten: the pack is laid and checked with the installed product. The meta-test is not written; the estate's gate runs the product's check | Keep |
| scribe 51.1 | The registry and a check script; the conda-forge test hands over | Rewritten as the estate's adoption: the registry in the product's form, a detector that calls the installed check, the conda-forge test handed over as planned. `scripts/knowledge_currency_check.py` is not written | Keep |
| scribe 51.2 | The runbook, one set of marks, and the pages found behind | Rewritten: the runbook shrinks to the estate's own steps beside the product's page; the marks are the product's; correcting the pages that are behind stays whole | Keep |
| scribe 52.2 | A generator script writes the catalog, cards and snapshots | Rewritten as wiring: the product's generator writes into the estate's docs folder, and the docs map lists the pages. `scripts/docs_knowledge_pages.py` is not written | Show |
| scribe 52.3 | The catalog lists each library of the estate with its pack or none | Rewritten: the estate gives the product its library catalog's names as the list of `E09`, line 1, and keeps its wanted rows | Show |
| scribe 54.1 | A scaffold script, a pixi task and a template folder | Shrinks to wiring: the estate calls the product's scaffold, and its own skill list accepts the new pack. The script and the template folder are not written | Keep |
| scribe 54.2 | The standard caps the names and says when a tool joins a family pack | Shrinks to configuration: the limits are the product's standard, and the estate's numbers stand in its registry if the Dream's question 17 lets a repository set them. It still covers SCRIBE-REQ-38 | Keep |
| scribe 55.1 | A proof script | Rewritten: the estate runs the product's proof on the operator's ask. `scripts/knowledge_proof.py` is not written. It still needs a person | Prove |
| doctor 90.1 | A doctor source reads the registry's upstream rows | Rewritten: a thin source that calls the product's watch | Prove |
| marshal 143.1 | The seed lays a registry, a template pack, the check and the runbook | Rewritten: one entry of the seed's manifest in its class of dependencies that are verified and never installed (T5). Its open question, how the seed lays a folder of several files, falls away | Keep, and the channel |

**What does not change.** Scribe 50.2 moves content and keeps its guard on the old folder; it waits behind 50.1 as
before. Scribe 52.1, recall from the packs, stays scribe's and reads the pack's layout as the contract fixes it.
Steward 181.1 and 181.2, mason 53.1, scribe 53.1 to 53.3, the two bug entries and the spike are untouched by this
document, except that the lane of steward 181.2 calls the installed check.

**AD-10** stays the contract of the estate's own packs. After the product's spine exists, AD-10 should shrink to what
is the estate's: which packs, which paths, which stations use them, and a pointer to the product's contract for the
rest. That change is scribe's architect's, not this document's.

## Alternatives considered

"Ruled" means that the operator chose, with the number of the ruling in the Dream. "Rejected by author" is a call of
this document, and the operator can overturn it.

| Option | What speaks for it | Why it is not the plan |
|---|---|---|
| **Keep the tooling as scripts of the estate, and let the seed copy four files** (the first plan) | It was planned, reviewed twice and approved | Ruled (9): the operator asked for a product that another repository installs. A copied check has no release and no fix that reaches its copies |
| **A repository of the product's own** | The usual home of an open-source tool; its tags and its "latest release" are its own | Ruled (10). The cost here: tags carry the slug, and nothing may lean on the repository-wide latest release (T3) |
| **Add the check to a tool that exists**, the Skills CLI, Skill Forge or TanStack Intent | An existing community; no new name to learn | Rejected by author: the first two are not the estate's to steer, and a change to an upstream project needs the operator's explicit ask. Intent is for npm and for a library's maintainers. Nothing here prevents offering the check upstream later |
| **Serve knowledge at run time** from a documentation service over MCP | Always the newest text; nothing to refresh | Ruled (4): a pack is an Agent Skill. Also, such a service answers for the version it is asked about, not the one the repository holds, and needs the network at the moment of use (T1) |
| **Let a model write each pack** from a library's documents | Fast; three tools do it (T1) | Rejected by author as part of the product: the Dream's first non-goal. A team may draft a pack with any of them; the product holds the result to the standard and the check |
| **Lean on skills that libraries ship in their own packages** | No pack to write; the version always matches | It covers only libraries that ship one, which today is few, and it checks nothing. It stays a neighbour ([Beside what already exists](#beside-what-already-exists)) |
| **Ask each repository for an export in one neutral form**, such as an SBOM or `pylock.toml`, and read only that | One reader | Rejected by author: an export must first be made, support differs by tool, and five of the estate's six sources are in no lock at all (T2, T5) |

## Deferred decisions and risks

### The Dream's open questions

"Question 4" means question 4 of the Dream's
[open questions](../../../../../../docs/dreams/knowledge-packs.md#open-questions-for-the-spec). Questions 2, 3, 5, 6,
11, 13, 14, 15, 18 and 19 are answered in the Dream. Question 1, the name, waits for the naming study.

| Question | Where this document stands |
|---|---|
| 4, the channel | Carried to the operator. Fixed here: only a built package of a release (INV-2), so an install from a path of this repository's source is no channel. The options and their costs are in the next table |
| 7, the capabilities of the first plan | Answered as a proposal in [What the first plan becomes](#what-the-first-plan-becomes): four lines stay, one changes its text, none retires |
| 8, the seed | Answered as a proposal in the same section: the seed verifies the product as a dependency and lays no copy of it |
| 9, other version files | Answered in `E04`: named readers for lock formats, general readers for a key in a file, every answer a list with its place. The spine fixes the list of readers |
| 10, the harnesses and who proves | Half answered: `E12` says what a claim is, at three levels. Which harnesses the first releases must reach, and who runs the sessions, is carried to the operator |
| 12, the first release | Proposed in [Scope](#scope-and-non-goals): Keep is `E01` to `E07`. Carried to the operator |
| 16, search | Carried to the operator, with the recommendation of no index inside the product |
| 17, the two numbers | Carried to the operator, with the recommendation that they are the product's defaults and a repository may set its own |

### Decisions someone must take

| Decision | Recommendation | What it costs | Who decides | Needed before |
|---|---|---|---|---|
| **The channel** (question 4) | Publish the built package to PyPI first, attach the same files to the release on GitHub, and add conda-forge after the first release, on the operator's ask | PyPI: an account, a project name that follows the product's name, and a publisher entry with an environment of its own, because one workflow and environment cannot register two new projects (T3). conda-forge: a pull request to its staged recipes, which the estate's policy allows only on an explicit ask, and a recipe that takes the source from PyPI so that the version is not read from another product's tag (T3). Until conda-forge has it, the estate installs it another way than its other tools | Operator | `E01`. The answer may bind the first product too: the pattern leaves the channel open for both |
| **Which harnesses, and who runs the sessions** (question 10) | Release Keep reaches "seen" on Claude Code, which is installed. Release Prove reaches "proved" on Claude Code and "seen" on Copilot and Devin, with the sessions run by the operator or by someone the operator names, by hand | Copilot and Devin need accounts and a person's time. Without them, ruling 1 is met by vendor documentation alone | Operator | Release Prove, and the first offer outside the estate |
| **What the first release holds** (question 12) | Keep, `E01` to `E07` | A smaller first release reaches the estate sooner and leaves some held entries waiting longer | Operator | The tickets of the first release |
| **Search** (question 16) | No index in the product. Packs stay easy to search with a harness's own file tools: stable headings, one topic to a section. The estate's recall stays scribe's (Story 52.1) | An index is a second road to the same text, with a dependency and a freshness of its own. Without one, the product leans on each harness's search. Ruling 2 names libraries the estate holds that could build one | Operator | The spine |
| **The two numbers** (question 17) | Twelve packs and 300 lines are the product's defaults. A repository may set its own in its registry, and the check prints the numbers in force | A fixed number is simpler and may not fit a repository with few other skills, or with many: the estate's skills folder held 118 entries on 2026-12-25 (T5) | Operator | `E02` |
| **The name** (question 1) | Choose from the naming study, which is not written yet | A late change renames a package, a command, a PyPI project and the registry's default path | Operator | The first code |
| **The id prefix** | Six capitals, registered in the capability id map and in steward's test of the prefix table before the first capability line | None, if it comes first | Product owner | The first capability line |
| **Supported Python versions and systems** | As [Supported](#supported) proposes | A wide range costs test lanes | Architect | The spine |
| **The readers of the first release** | As `E04`, line 6 proposes | Each reader is code and a fixture to keep; each one left out is a repository that cannot start | Architect | `E04` |
| **A measure for the upstream watch** | None yet. A candidate: days between an upstream release of a pinned tool and the day a record or a known gap accounts for it | Ruling 12 puts the watch in the product, and no OKR of this document moves when it ships | Product manager, with the operator | Release Prove |
| **A third rule for a pin** | None until OKR-3 has been measured | An exact pin goes red on every patch release; a floor never goes red on a breaking change | Architect, after three months of the estate's use | Release Show |
| **Whether adopters publish snapshots** | Let each repository choose (`E08`, line 4) | A published snapshot can hold another project's text | Each repository; the operator for the estate, who ruled (6) | `E08` |

### Risks to the whole

| Risk | What follows | What this document does about it |
|---|---|---|
| Nobody outside the estate wants it | An open-source project with one user and one maintainer | OKR-6 waits for outside repositories and is never graded on the estate. Release Keep is cut to what the estate needs anyway |
| Packs do not help | The product keeps current something of no use | The proof can say so for each pack, the catalog marks it, and the first counter-metric of OKR-7 counts packs left unreviewed |
| A vendor ships the check | The product's main part is in a tool with far more users | The contract stays close to the specification, so a pack remains a plain skill that any such tool can read. The field moves: one tool had dependency matching and removed it within five months (T1) |
| Harnesses change how they load skills | A pack that loaded last month does not load today | `E12` dates every row and marks old ones; the product writes only folders that a vendor's page names |
| A lock format changes | The check reads a file wrongly | A reader refuses a format version it does not know (`E04`, line 3). `pixi.lock` has had seven format versions (T2) |
| The check is too loud | People loosen pins or write gaps until it is quiet | OKR-3 and two counter-metrics measure it; a third rule is held ready |
| A pack carries text that steers an agent wrongly, by mistake or by intent | Every agent in the repository follows it | INV-16: a pack can run nothing and ask for no tool. `E13`, line 3: a taken pack is pinned by a digest. Reading what a snapshot says stays a person's review |
| One maintainer | Fixes wait | The product is small by design: a command-line tool with no service |

## Assumptions

Nobody has confirmed these. Each one stands until the operator, or the person named in the decision table, changes it.

- **OKR-1 to OKR-9:** every band, the three months of OKR-3, the 30 days and 90 days of the counter-metrics.
- **The next users,** and their order.
- **Releases:** the four names, what stands in each, and their order.
- **Never:** the four lines this document adds to the Dream's non-goals.
- **Epics:** `E01`, `E12` and `E13` are drawn from the Dream's text and not from ruling 12, whose list holds neither
  an install command, a table of harness evidence nor a command to take a pack. The Dream's first paragraph speaks of
  "One command"; its fourth of a pack that another team takes; its question 10 of proof on harnesses.
- **Invariants:** INV-4, INV-9, INV-10, INV-11 and INV-15 to INV-18 are drawn from the Dream's intent and from AD-10,
  and not from a ruling.
- **The contract's changes** from AD-10: every row of the table whose last column is filled.
- **What the first plan becomes:** every row. In particular, that four capability lines stay and one changes is this
  document's reading of the Dream's question 7, which itself records a reading of the lead session.
- **Every line marked *proposed*** in the epic map.
- **Facts of the research:** T1 to T4 are digests by one researcher each, read on one day. Three pages were fetched a
  second time (T4). No harness was started, no package was published, and no command of a table in T3 was run.
- **Facts of the estate:** counts and versions come from the tree at `main` commit `b1a21b80` and can change.

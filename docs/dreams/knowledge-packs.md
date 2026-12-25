---
title: Any repository gives its agents current knowledge of the tools it uses, from one tool it installs
type: dream
owner: steward
# owner: the lead session's reading, not a ruling of its own. The operator asked for "the same pattern as the
# django-kedro product" (ruling 9 below), and steward carries that product's chain by that Dream's ruling 9.
status: dreamt
fold-exemption: different-lifecycle   # the lead session's reading, as for django-kedro: a product with its own
                                      # users and releases, which no station's chain can carry as a dated entry.
---

# Any repository gives its agents current knowledge of the tools it uses

> **Seed Dream.** Captured on 2026-12-25 from the operator's words in one working session. It grows from the
> knowledge-pack plan that landed on `main` the same day. `knowledge-packs` is the working name of this Dream
> only. The product gets a name of its own (open question 1).

**Words used here.** The *operator* is the person who commissions this product. The *estate* is the operator's
own repositories, of which this one holds the plans and, by ruling 10, the code. A *station* is one of the
estate's work areas, each with a chain of Dream, Spec and Stories; *steward* is the station that provisions and
deploys, and it carries this product's chain. A *Spec unit* is one product's or one topic's requirement lines
inside a station's Spec. A *harness* is a coding agent's host program, such as Claude Code, Copilot, Cursor or
Devin. A *knowledge pack* is one tool's knowledge in the form a harness loads as a skill: a short card, dated
snapshots of what was read and run, and the questions a model gets wrong from memory. The *lead session* is the
AI session that wrote this page with the operator.

## The Dream

A team opens a repository it has never prepared for agents. It installs one tool. One command later the
repository holds a place for knowledge, a first pack in draft, and a check.

Someone on the team uses a library that changes fast. They name it, and a command lays a pack for it in the
shape every other pack has. They fill it from the library's own sources and from what they ran. From then on
every agent that works in the repository, on any harness, finds that pack in its skill list and opens the card
before it writes a line against the library.

Months later the library moves in the repository's lock file. The check goes red on the next pull request. It
names the pack, the version the pack was verified against and the version the tree now holds, and it names the
page that says what to do. Someone refreshes the pack, and the check goes green. Nobody had to remember that
the knowledge existed.

A second team, in another repository, in another company, does the same with the same tool. Nothing in it
knows this estate. A pack one team wrote can be taken by the other, because both keep the same shape.

When someone asks whether the packs earn the room they take in a model's context, there is an answer. A proof
asks a pack's own questions with the pack and without it, and the result is on a page.

## Why now

**The estate needs it.** Seven knowledge bases were written by hand, each in its own shape, under a folder
one harness names. The operator asked: "why is the nowledge bases sit under .claude/docs/
- what if i only have github copilot or devin".

**The plan exists, and it is bound to this estate.** The knowledge-pack plan of 2026-12-25 gives the packs one
shape and one check. Its tooling is spread over one station's tests, scripts of this repository, another
station's diagnostics and a seed that copies four files into a repository that adopts the pattern. That serves
this repository. It is not something another repository installs.

**The operator asked for more than a cleanup.** "we need this standarization and ability to create, update and
use knowledge bases for everything in this repo and the future..", and of the first plan: "making it easy to
add new knoweldge, keep it current and make it easy to adopt in this repo and for others to take from here".

**A first product set the pattern.** `django-kedro` was seeded on 2026-12-23 as the estate's first product,
with a Dream of its own and a chain under steward. This is the second.

## What is real

Read in the tree on 2026-12-25, at `main` commit `d3b48930`.

**The knowledge.** `.claude/docs/` holds seven knowledge bases, 9,233 lines: BMAD v7, conda-forge upstream,
Kedro, the Kedro ecosystem, Kedro-Viz, Vizro and EGM. Two of them have a card under `docs/reference/`.

**One currency test.** `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py` holds
one snapshot to five versions in the tree. The other six have no check.

**A plan, and nothing built.** Scribe's Dream holds three entries of 2026-12-25, and five stations hold nine
capabilities and 21 Stories, spikes and bug entries for them. Scribe's architecture spine holds one decision,
AD-10, which fixes a pack's layout, its record, its questions, the registry, the check, the marks, the pages
and four later additions: a scaffold, a coverage list, a proof and a rule for growth. Two independent reviews
read that plan. No Story of it is built.

**The plan's tooling is the estate's.** In that plan the pack standard is a test in scribe's package; the
currency check, the scaffold, the page generator and the proof are scripts of this repository; the watch for
upstream releases is a source of doctor's; and another repository gets the pattern when `marshal seed` copies
a registry, a template pack, the check and a runbook into it.

**A first product.** `docs/dreams/django-kedro.md` and the Spec unit `django-kedro` in steward's initiative.
That Dream's first open question asks whether a second product should bring a tier of its own.

**The tree has slots it has not filled.** The target tree in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md` names
`src/packages/` and `src/domains/<slug>/`.

## Operator rulings (2026-12-25)

Each is the operator's own words, or the operator's choice among options the lead session offered.

1. **Every harness.** "why is the nowledge bases sit under .claude/docs/ - what if i only have github copilot
   or devin"
2. **What is wanted.** "what else is needed for consistency, repeatability and resiliency", and "this is only
   the time to add missing cards, currency, and any other weaknesses".
3. **Scope.** "yes, everything identified joins this effort - this is big one time cleanup making us future
   proof, making it easy to add new knoweldge, keep it current and make it easy to adopt in this repo and for
   others to take from here"
4. **The form of a pack.** Of the forms offered: "Agent Skills (Recommended)".
5. **How another repository takes it.** Of the routes offered for the first plan: "Skills CLI plus marshal seed
   (Recommended)". Ruling 9 came later and asks for something another repository installs; open question 8
   asks what the seed does then.
6. **Publishing.** Of the three offered: "Full snapshots too".
7. **Create, update, use.** "we need this standarization and ability to create, update and use knowledge bases
   for everything in this repo and the future.."
8. **Four more parts.** Asked which of four gaps join: "Scaffold command,Coverage list,Proof a pack helps,Growth
   rule". And of the numbers for growth: "12 packs, 300 lines (Recommended)".
9. **A product.** "i want the knowledge base creation and update to be the same pattern as the django-kedro
   product, built here - and able to be installed / used by another repo - resuable independent product"
10. **One repository.** Shown an option that gave each product a repository of its own: "ok this is a problem if
    both need their own repository - i wanted everything to be in a single repository / monorepo style - built
    here in local recipes and eventually python-foundary becomes the target state monorepo"

## What it looks like when real

**The pack.** One tool, or one family of tools, in one folder a harness loads as a skill. A card of a page or
two says when to open the pack, how its sources rank and where each version is read. Behind the card sit the
dated snapshots, each with a record of what it was verified against, and the questions a model answers wrong
from memory, each with the place in a snapshot that answers it.

**Making one.** A person names a tool and one command lays the pack in draft. What it lays is what every pack
has. The checks say what is still missing until it is filled.

**Keeping it true.** A registry in the repository says, for each pack, where the tree holds the versions it
speaks of. A check that needs no network compares the two and fails a pull request when the tree has moved
past a pack. Its message names the next step. A gap that is known and accepted is written down, and the list
of them only shrinks.

**Refreshing one.** One page says how a pack is refreshed, step by step, and puts the move of a recorded
version last. A watch that a person starts names each upstream release no pack has read.

**Knowing what is missing.** A catalog lists the tools a repository uses beside the packs that cover them, and
the tools its owner wants covered next.

**Knowing it helps.** On a person's ask, a proof asks a pack's questions with the pack and without it. The
catalog shows the last result and marks a pack that gave no gain.

**Reading it.** The catalog, each card and each snapshot are pages a person can read on a site.

**Installing it.** Another repository installs the tool, runs one command, and has the same parts. It needs
nothing else of this estate.

**The estate uses what it ships.** This repository's own packs are made, checked and refreshed with the
installed tool. It keeps no private copy of the tooling.

## Constraints

- One repository. The product is built in this repository, and `python-foundry` becomes the repository of the
  target state (ruling 10). No repository is made for it.
- It is independent and reusable: another repository installs it and uses it (ruling 9).
- A pack is an Agent Skill, so that every harness loads it the way it loads any skill (rulings 1 and 4).
- Its plan follows the pattern of the first product: a Dream of its own, a Spec unit that steward carries, and
  planning documents written by the method's personas (ruling 9).
- The pack contract of scribe's spine decision AD-10 is where the product's own contract starts. It was written
  for this estate and is the lead session's design; the Spec may change it.
- A step that starts a model session or sends anything outside the repository runs on a person's ask, each
  time. The proof is such a step.

## Non-goals

- **Not the knowledge.** The product gives a pack its shape, its checks and its refresh. What a pack says about
  a tool is written by the people and agents who use the tool.
- **Not a memory for agents.** It keeps what is true of a tool's versions. What a team decided, and what a
  session learned, stay where the estate keeps them.
- **Not a search engine.** It adds no index and no retrieval service. A harness finds a pack by its name and
  its description.
- **Not a harness.** It does not load skills. It writes what harnesses already load.
- **Not a repository of its own** (ruling 10).

## Open questions for the Spec

1. What is the product called?
2. What is inside the product? The lead session's default, not a ruling: all of the tooling (the pack contract
   and the registry, the scaffold, the standard and currency check, the refresh procedure, the page generator,
   the upstream watch, the proof, and a skill that teaches a harness to use them), and none of this estate's
   own packs. The alternative is create and update only, with the rest left as scripts of this repository.
3. Where does its code sit in this repository? The target tree names `src/packages/` and
   `src/domains/<slug>/`. The first product's Dream asks the same of itself and of a tier for products. One
   answer should serve both.
4. How does another repository install it: from which channel, at which version, and what does a release look
   like when one repository holds many products?
5. Does it stand alone as the first product does, importing nothing of the estate's own code? The lead session
   reads "independent" that way.
6. Under which licence? The first product is fully open source under Apache-2.0; nothing is ruled here.
7. What becomes of the capabilities minted on 2026-12-25 for the estate's own tooling (the check, the scaffold,
   the proof, the upstream watch, the seed's four files)? They become the estate's use of the product; the
   Spec says which lines stay, which change and which retire.
8. What does `marshal seed` do for an adopting repository once a tool can be installed (ruling 5)?
9. What does a repository need that has no lock file of the kind this estate uses?
10. Which harnesses does the product prove itself on, and who runs those proofs?
11. Which planning documents does it get? The lead session's default, not a ruling: a PRD, an architecture
    spine and a test design, then the tickets, with one independent review.
12. What is in the first release, and in what order?

## Kinships

- [[pyforge-scribe]]: the estate's own packs and their recall; its entries of 2026-12-25 hold the first plan.
- [[django-kedro]]: the first product, whose pattern this follows.
- [[pyforge-steward]]: carries this product's chain, the estate's skill list and the cutover.
- [[pyforge-doctor]]: diagnostics; the first plan put the upstream watch there.
- [[pyforge-marshal]]: `marshal seed`, the route by which another repository takes a pattern today.
- [[pyforge-herald]]: the docs site that carries the pages.
- [[foundry-regenerate-not-fold]] and [[foundry-capability-ledger]]: how a capability reaches the target
  repository, and the row each one gets.

## Realization log

- **2026-12-25.** Seeded. Nothing is built. The Spec unit `knowledge-packs` joins steward's initiative with no
  capability line yet. The first plan's tooling Stories are not to be built before the Spec of this product
  says what they become.

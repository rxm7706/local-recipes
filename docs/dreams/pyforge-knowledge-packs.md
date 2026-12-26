---
title: Any repository gives its agents current knowledge of the tools it uses, from one product it installs
type: dream
owner: scribe
# owner: ruled by the operator on 2026-12-25 (ruling 16 below). The unit was registered under steward for a few
# hours the same day, on the lead session's reading of ruling 9: the pattern of the pyforge-pipeline-workbench product.
status: dreamt
fold-exemption: different-lifecycle   # the lead session's reading, as for pyforge-pipeline-workbench: a product with its own
                                      # users and releases, which no station's chain can carry as a dated entry.
---

# Any repository gives its agents current knowledge of the tools it uses

> **Seed Dream.** Captured on 2026-12-25 from the operator's words in one working session. It grows from a plan
> for the estate's own knowledge bases that landed on `main` the same day. The product is PyForge Knowledge Packs;
> its package, its Spec unit and this Dream are named `pyforge-knowledge-packs` (ruling 22).

**Words used here.** The *operator* is the person who commissions this product. The *estate* is the operator's
own repositories; this one holds the estate's plans. A *station* is one of the estate's work areas, each with a
chain of Dream, Spec and Stories; *scribe* is the station that keeps the estate's knowledge, and it carries
this product's chain; *steward* is the station that provisions and deploys, and it holds the pattern for
products. A *Spec unit* is one
product's or one topic's requirement lines inside a station's Spec. A *harness* is a coding agent's host
program, such as Claude Code, Copilot, Cursor or Devin. A *tool* is a library, a framework or a method that a
team works with. A *knowledge pack*, or *pack*, is one tool's knowledge in the form a harness loads as a skill.
*The product* is what this Dream describes: what makes packs, checks them and keeps them current. *The first
plan* is the estate's plan of 2026-12-25 for its own knowledge bases: dated entries on five station Dreams and
the tickets under them. `python-foundry` is the estate's second repository, private, in which the estate's code
is to be rebuilt from its plans; the *cutover* is the move of the root of record to it. *AD-10* is decision 10
of scribe's architecture spine. `marshal seed` is the estate's command that lays a pattern's files into another
repository. The *lead session* is the AI session that wrote this page with the operator.

## The Dream

A team opens a repository it has never prepared for agents. It installs one product. One command later the
repository holds a place for knowledge, a first pack in draft, and a check.

Someone on the team uses a library that changes fast. They name it, and a command lays a pack for it in the
shape every other pack has. They fill it from the library's own sources and from what they ran. From then on
every agent that works in the repository, on any harness, finds that pack in its skill list and opens it
before it writes a line against the library.

Months later the repository moves to a newer version of the library. The check goes red on the next pull
request. It names the pack, the version the pack was verified against and the version the repository now
holds, and it names the page that says what to do. Someone refreshes the pack, and the check goes green.
Nobody had to remember that the knowledge existed.

A second team, in another repository, in another company, does the same with the same product. A pack one team
wrote can be taken by the other, because both keep the same shape.

When someone asks whether the packs earn the room they take in a model's context, there is an answer. A proof
asks a pack's own questions with the pack and without it, and the result is on a page.

## Why now

**The estate needs it.** Seven knowledge bases exist, each in its own shape, under a folder one harness names.
The operator asked: "why is the nowledge bases sit under .claude/docs/ - what if i only have github copilot or
devin".

**The first plan is bound to this estate.** It gives the packs one shape and one check, and another
repository can take a pack with the Skills CLI. Its tooling is another matter: it is spread over one station's
tests, scripts of this repository, another station's diagnostics and a seed that copies four files into a
repository that adopts the pattern. No repository can install that tooling.

**The operator asked for a lasting ability.** "we need this standarization and ability to create, update and
use knowledge bases for everything in this repo and the future..", and of the first plan: "making it easy to
add new knoweldge, keep it current and make it easy to adopt in this repo and for others to take from here".

**A first product set the pattern.** `pyforge-pipeline-workbench` was seeded on 2026-12-23 as the estate's first product,
with a Dream of its own and a chain under steward. This is the second.

## What is real

Read in the tree on 2026-12-25, at `main` commit `d3b48930`.

**The knowledge.** `.claude/docs/` holds seven knowledge bases, 9,233 lines: BMAD v7, conda-forge upstream,
Kedro, the Kedro ecosystem, Kedro-Viz, Vizro and EGM. Two of them have a card under `docs/reference/`.

**One currency test.** `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py` holds
one snapshot to five versions in the tree. The other six have no check.

**A plan, and nothing built.** Scribe's Dream holds three entries of 2026-12-25, two of them on knowledge
packs. Five stations hold nine capabilities for the first plan, and 21 Stories, spikes and bug entries, 15 of
them for those capabilities. Scribe's architecture spine holds one decision for that plan, AD-10. It fixes a
pack's layout, its record, its questions, the registry, the check, the marks and the pages, and four later
additions: a scaffold, a coverage list, a proof and a rule for growth. Two independent reviews read the plan.
No Story of it is built.

**The first plan's tooling is the estate's.** The pack standard is a test in scribe's package. The currency
check, the scaffold, the page generator and the proof are scripts of this repository. The watch for upstream
releases is a source of doctor's. Recall from the packs is scribe's. Another repository gets the pattern when
`marshal seed` copies a registry, a template pack, the check and a runbook into it.

**A first product.** `docs/dreams/pyforge-pipeline-workbench.md` and the Spec unit `pyforge-pipeline-workbench` in steward's initiative.
Its architecture spine puts the product's code in one folder, `src/domains/<name>/`. Its Dream's first open
question, and a note on steward's ticket, ask whether a second product should bring a planning tier of its
own. Its third open question reads: "The foundry is private and the product is open source. How does the code
reach the public?"

**The tree has slots it has not filled.** The target tree in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md` names
`src/packages/` and `src/domains/<slug>/`.

## Operator rulings (2026-12-25)

Each is the operator's own words, or the operator's choice among options the lead session offered.

1. **Every harness.** "why is the nowledge bases sit under .claude/docs/ - what if i only have github copilot
   or devin"
2. **What is wanted.** "what else is needed for consistency, repeatability and resiliency", then "we have
   existinf libraries like graphifyy, cocoindex codegraph that we can use", and "this is only the time to add
   missing cards, currency, and any other weaknesses".
3. **Scope.** "yes, everything identified joins this effort - this is big one time cleanup making us future
   proof, making it easy to add new knoweldge, keep it current and make it easy to adopt in this repo and for
   others to take from here"
4. **The form of a pack.** Of the forms offered: "Agent Skills (Recommended)". Its line read: "Each pack is a skill
   under .agents/skills/: SKILL.md is the card, the dated snapshot sits under references/. Devin, Copilot, Codex, Cursor
   and Gemini CLI load that folder natively; Claude Code gets it through the existing .claude/skills/ links. Adds five
   names to a skill list of 119."
5. **How another repository takes it.** Of the routes offered for the first plan: "Skills CLI plus marshal seed
   (Recommended)". Ruling 9 came later and asks for something another repository installs; open question 8
   asks what the seed does then. Its line read: "Packs are installable as standard skills from this repository, and
   marshal seed lays the registry, currency check, runbook and a template pack into an adopted repository. Adds work in
   marshal's seed manifest."
6. **Publishing.** Of the three offered: "Full snapshots too". Its line read: "Catalog, cards and every snapshot body
   on the site and in /llms-full.txt."
7. **Create, update, use.** "we need this standarization and ability to create, update and use knowledge bases
   for everything in this repo and the future.."
8. **Four more parts.** Asked which of four gaps join: "Scaffold command,Coverage list,Proof a pack helps,Growth
   rule". And of the numbers for growth: "12 packs, 300 lines (Recommended)". The five lines read, in that order:
   "One command lays a new pack: card, snapshot with its record, questions file and registry row. Today creating a pack
   would be a runbook followed by hand. Adds a verb to scribe's CLI."; "The generated catalog also lists every library
   and tool of the estate and whether a pack covers it, so the next packs to write are visible. You keep the priority
   order."; "A Story asks each pack's questions with and without the pack and records the difference. Each run starts
   model sessions, so each needs your explicit ask."; "The standard says when packs merge into one family pack and how
   many skill names knowledge may take. Claude Code already cuts the skill list short at 118 names."; and of the
   numbers, "Five packs today, so seven free. Smallest snapshot today is 798 lines, so none is affected."
9. **A product.** In the operator's words, paraphrased: the creation and update of knowledge bases follows the pattern of
   the pyforge-pipeline-workbench product, built here, an independent product that another repository installs and uses.
10. **One repository.** Shown an option that gave each product a repository of its own: "ok this is a problem if
    both need their own repository - i wanted everything to be in a single repository / monorepo style - built
    here in local recipes and eventually python-foundary becomes the target state monorepo". The ruling speaks
    of both products. This Dream records it for this one; the first product records it in its own Dream.
11. **The pattern for products.** The sessions of the two products agreed one pattern and put it to the
    operator with four questions. Steward's Dream holds it, in its entry of this date, *A product is built here, stands alone and moves as it is*,
    and this Dream copies none of it. The four answers: "Spec unit under a station (Recommended)"; "<slug>-YYYY.M.D (Recommended)";
    "Here until cutover, decide then (Recommended)"; "Moves as it is (Recommended)".
12. **What is inside.** Of three offered: "All tooling (Recommended)". Its line read: the pack format and the
    registry, the scaffold, the standard and currency check, the refresh procedure, the page generator, the
    coverage list, the growth rule, the upstream watch, the proof, and a skill that teaches a harness to use
    them; none of this estate's own packs.
13. **Planning documents.** Of three offered, the full set that pyforge-pipeline-workbench has: a PRD, a press release with its hard
    questions, a naming study, an architecture spine, a design system, a test design and reviews. Its line read: "Adds PR/FAQ,
    naming study and a UX system for the generated pages. More sessions, more of your rulings." The recommended option
    was "PRD, spine, test design".
14. **Licence.** Of two offered: "Apache-2.0, open source (Recommended)". Its line said that pyforge-pipeline-workbench has the
    same licence, and that its code is already public here, since this repository is public.
15. **The first plan's tooling.** Asked what happens to the ten Stories that describe tooling the product
    would hold: "Hold until product Spec (Recommended)". Its line read: each is marked with an open question, which
    blocks its build; the product is built first, and the estate then moves its packs with the installed
    product.
16. **The owning station.** Asked which station owns this product's Spec unit, steward as the first product's
    or scribe, whose subject knowledge is: "Scribe". It was one of two buttons, "Scribe" and "Steward", with no option
    line.

The lines of rulings 4, 5, 6, 8, 13 and 14 were read from the lead session's transcript and added on 2026-12-25.

Rulings 17 to 21 were given on 2026-12-25, after the product's PRD was drafted. Each is the operator's choice among
options that the session which wrote the PRD offered; the PRD holds every option, in its section *Questions the
operator answered*.

17. **The channel.** Asked from which channel another repository installs the product, of four offered: "PyPI,
    then conda-forge (Recommended)". Its line read: publish to PyPI first: any repository installs it with one
    command. conda-forge follows on your ask, from a recipe that reads PyPI. Costs a PyPI account and a project name.
18. **The harnesses.** Asked on which harnesses a person must have seen a pack load before the product is offered
    outside the estate, and who runs those sessions, of four offered: "Installed 3, then Copilot, Devin
    (Recommended)". Its line read: Claude Code, Cursor and Antigravity in the first release; Copilot and Devin before
    the first offer outside. You, or someone you name, run each session by hand. Ruling 24 came later and changes
    this for Copilot and Devin.
19. **The first release.** Of three offered: "Keep: E01 to E07 (Recommended)". Its line read: install, the standard,
    the scaffold, the registry and its readers, the currency check, the refresh page and the skill. Six of the ten
    held entries wait for exactly this. `E01` to `E07` are epics of the product's PRD.
20. **Search.** Asked whether the product searches its own packs, of three offered: "No index (Recommended)". Its line
    read: packs stay easy to search with each harness's own file tools, and the estate's recall stays scribe's
    (Story 52.1).
21. **The two numbers.** Asked whether twelve packs and 300 lines are limits for every repository that uses the
    product, or defaults, of three offered: "Defaults, changeable (Recommended)". Its line read: the product ships 12
    and 300. A repository may set its own in its registry, and the check prints the numbers in force.

Rulings 22 to 25 were given the same day, after the product's naming study and its press release had been written and
reviewed. The PRD holds the options of each, in its section *Questions the operator answered*.

22. **The name.** Offered four names from the naming study, Driftpin, Toolcrib, Trueup and Gaugeblock, the operator
    typed an answer of their own: "Knowledge". Told that the exact name `knowledge` is taken on PyPI and npm, and
    asked which form, of four offered: "Knowledge, as pyforge-knowledge". Its line read: called Knowledge; package and
    command `pyforge-knowledge`, free in all four registries. Ties the name to the estate's own packages, though the
    product stands alone. Minutes later, in the operator's own words: "pyforge-knowledge-packs". The session that
    wrote the PRD reads the last as the name of the package and of the command, in place of `pyforge-knowledge`.
    Whether the product is still called Knowledge in prose is not said.
23. **The first offer outside.** Asked when the product is first offered to repositories outside the estate, of three
    offered: "With the first release". Its line read: invite others as soon as Keep ships. Earlier feedback; no proof
    yet, and Copilot and Devin rest on vendor pages.
24. **Copilot and Devin at the first offer.** Shown that ruling 18 put Copilot and Devin "before the first offer
    outside", and asked what holds now that the first offer comes with the first release, of two offered: "Seen later
    (Recommended)". Its line read: the first offer goes out with Claude Code, Cursor and Antigravity seen. Copilot and
    Devin stand as 'documented', on their vendors' pages, until someone runs them. This is the line of the option you
    chose.
25. **Stop rules.** Asked whether three stop rules that the product's press release proposes are accepted, of three
    offered: "Accept all three (Recommended)". The question named them: the check is noise (under half of ten red
    results led to a text change), packs do not help (under three of five packs gain 40 points in the proof), nobody
    comes (no outside repository six months after the first offer). Its line read: the three rules stand with their
    numbers; each can still be changed once its figure has been measured.

Rulings 26 to 28 were given on 2026-12-25, while the product's design system and test design were being written.

26. **Story scope.** Asked which releases get full Stories now, of two offered: "All four releases". Its line read:
    Stories for all thirteen epics now. Planning is fully complete, but later Stories will likely be rewritten after
    the first release teaches us. The thirteen epics are those of the product's PRD.
27. **Known gaps after adoption.** Asked whether a person may add a new known gap after a repository's first
    adoption, of two offered: "Yes, with reason (Recommended)". Its line read: any time, with a reason and a date; the
    list is printed on every run, and gaps older than 30 days are counted against the estate. The session that wrote
    the PRD reads this as changing "the list of them only shrinks" under *Keeping it true*.
28. **What stop rules 1 and 2 lead to.** Shown that the consequences of two accepted rules were written for a later
    public offer, and rewritten: if the check is mostly noise, fix the pin rules before the next release; if packs do
    not help in the proof, stop presenting packs as helpful knowledge (offer the check alone, or withdraw). Of two
    offered: "Accept both (Recommended)".

Ruling 29 is the operator's own words, given while the tickets were written.

29. **Planning depth.** "All of it - I want to reach a point where the entire product and all releases are planning
    complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at
    run ready".

Rulings 30 to 33 answered four questions put to the operator when the planning was complete.

30. **Approval of the plan.** Told that the whole plan was written (PRD, architecture, command design, test design and
    49 Stories across four releases, with the shared how-to) and asked "Do you approve it?", of three offered: "Approve
    all, merge (Recommended)". Its line read: I mark every Story approved, rerun the gate and merge. Each later release
    is still revisited before it is built.
31. **The folder's lock.** Asked which tool locks the product's own folder, of two offered: "pixi lock (Recommended)".
    Its line read: Same as PyForge Pipeline Workbench and this repository; fits the later conda-forge release.
32. **Dependencies.** Asked whether the product may depend only on PyYAML and `packaging`, with everything else from
    Python's standard library, of two offered: "Only those two (Recommended)". Its line read: Small install, little to
    keep current. A third library needs your yes.
33. **The product's skill in this repository.** Asked whether a Story should install the product's own skill here, so
    agents use the product correctly, of two offered: "Yes, add it (Recommended)". Its line read: One step added to the
    estate's first plan.

Rulings 34 and 35 were given on 2026-12-25 in the lead session, which passed them to the session that kept this page.
The words in quotation marks are as it passed them.

34. **No trademark block.** Asked about the trademark search that held the first product's building, the operator chose
    "Lift the block", whose line read: "Building may start; the search moves to before first release.", and added:
    "dont worry about trademark blocks, we can rename later if needed". The lead session reads those words as covering
    both products. So no Story that builds this product waits on a trademark search, and the search for its name stays an
    act before the first release.
35. **Two levels of readiness.** The operator said: "while the whole product needs to be planned, its more important to
    get to buildable first, and lock down the first release - how do we include this in the bar..". Asked how deep the
    later releases must be planned before the first release starts building, of three offered: "Outline only". Its line
    read: "Later epics and shaping decisions now; their Stories at each revisit". This page reads that as: release Keep
    is what must be ready before building starts, and a later release is finished at its revisit. The Stories already
    written for later releases stay.

Rulings 36 to 42 were given on 2026-12-25 in the lead session, which asked the questions and passed the chosen labels
and their lines to the session that kept this page. No note was typed.

36. **Security reports.** Asked "Knowledge-packs product: where does someone report a security problem in it?", the
    operator chose "GitHub reports, 14 days (Recommended)", whose line read: "Private reports on this repository,
    answered within 14 days. You turn the setting on." The setting was off when the ruling was given. Later the same day the operator told the
    lead session "Private vulnerability reporting has been turned on for local-recipes", and the GitHub API read
    `enabled` as true.
37. **Harness evidence.** "Leave in release 3 (Recommended)", whose line read: "Until then, claim outside only what
    release 1's three watched sessions show."
38. **Speed.** Asked whether `check` must finish in under 5 seconds on a repository with a 5 MB lock file, "Yes, under
    5 s (Recommended)", whose line read: "Adds a timed test; slow code fails it."
39. **The rehearsal.** "Agent runs, I sign (Recommended)", whose line read: "An agent session writes and runs it; you
    read six comparisons and sign."
40. **The maintainer.** "Say one person (Recommended)", whose line read: "The product's first page states that one
    person carries it."
41. **The five interviews.** "Release 1 counts first (Recommended)", whose line read: "Publishing release 1 is the
    first of the five asks."
42. **The other documents.** Told that no approval names this product's Dream, research, press release or naming study, and
    that the operator had not read them in this session, and asked whether they are approved as they stand: "Approve as they stand
    (Recommended)", whose line read: "Recorded as your approval of the four; each had at least one fresh review."

Ruling 43 was given on 2026-12-25 in the lead session, which passed it to the session that kept this page. No note was
typed.

43. **Release Keep approved.** Asked to approve the wording of this product's release 1 (Keep), 34 Stories at commit
    fa404ab4, and told that 28 of the 34 had changed since an approval earlier that day, after three fresh reviews, that the last
    four small fixes had no review, and that its first Story also waits for GitHub private vulnerability reporting, the
    operator chose "Approve at fa404ab4 (Recommended)", whose line read: "Release 1 locks. The session records it, runs
    the full gate and merges. Releases 2 to 4 stay unapproved until their revisits." The commit is
    `fa404ab406d4cd9081e657185e3bbc0e0a88dd6c`.

Rulings 44 and 45 were given on 2026-12-25 in the lead session, which passed them to the session that kept this page. No
note was typed.

44. **Starting the builds.** Asked "How may the fresh session start Story builds?", the operator chose "Per release
    go-ahead", whose line read: "One yes per release; it dispatches that release's Stories itself".
45. **Before building release 1.** Asked how much work on this product should be done before its release 1 is built,
    the operator chose "Everything listed", whose line read: "Fix all seven and all nine additions before any
    building". The list is a second reading of the plan for gaps, made after ruling 43.

Ruling 46 was given on 2026-12-26 in the lead session, which passed it to the session that kept this page. No note was
typed.

46. **Release Keep approved again.** Asked "Knowledge-packs release 1 ("Keep"): approve the wording of its 35 Stories
    at commit 66d30d4f? You approved 34 of them at fa404ab4. Since then 18 changed and 1 is new, from the sixteen gaps
    you chose to fix, the shared page's rules and three fresh reviews. Detectors and quick suites pass; the last small
    edits had no further review.", the operator chose "Approve at 66d30d4f (Recommended)", whose line read: "Release 1
    locks. The session records it, runs the full gate and merges. Nothing is dispatched." The commit is
    `66d30d4ff5ee31f4bdc5ebf8319c96016ecfda64`.


## What it looks like when real

These are outcomes. Where a sentence names a part, such as a registry or a catalog, the part is AD-10's, which
is the lead session's design and where the Spec starts, not where it must end.

**The pack.** One tool, or one family of tools, in one folder a harness loads as a skill. A short card says
when to open the pack, how its sources rank and where each version is read. Behind the card sit dated
snapshots, each with a record of what it was verified against, and the questions a model answers wrong from
memory, each with the place in a snapshot that answers it.

**Making one.** A person names a tool and one command lays the pack in draft. What it lays is what every pack
has. The checks say what is still missing until it is filled.

**Keeping it true.** The repository records, for each pack, where it holds the versions the pack speaks of. A
check that needs no network compares the two and fails a pull request when the repository has moved past a
pack. Its message names the next step. A gap that is known and accepted is written down, and the list of them
only shrinks.

**Refreshing one.** One page says how a pack is refreshed, step by step. A watch that a person starts names
each upstream release no pack has read.

**Growing.** One pack covers one family of tools, and the list of packs has a limit, so that a harness's skill
list stays readable. A full list is answered by a family pack, not by a higher limit (ruling 8).

**Knowing what is missing.** A catalog lists the tools a repository uses beside the packs that cover them, and
the tools its owner wants covered next.

**Knowing it helps.** On a person's ask, a proof asks a pack's questions with the pack and without it. The
catalog shows the last result and marks a pack that gave no gain.

**Reading it.** The catalog, each card and each snapshot are pages a person can read on a site (ruling 6).

**Installing it.** Another repository installs the product, runs one command, and has the same parts.

**The estate uses what it ships.** This repository's own packs are made, checked and refreshed with the
installed product. It keeps no private copy of the tooling.

## Constraints

- One repository, monorepo style. This product's code is built in this repository, and `python-foundry`
  eventually becomes the monorepo of the target state (ruling 10). No repository is made for it.
- It is independent and reusable: another repository installs it and uses it (ruling 9).
- It follows the estate's pattern for products (ruling 11): where its code sits, how it is released, where its
  plan lives and how it reaches the target repository are in steward's Dream, not here.
- It is open source under Apache-2.0 (ruling 14).
- Its package, its folder and its release tag carry the `pyforge-` prefix: the operator's ruling for every product, which
  steward's Dream holds in its entry *Every product's package, folder and release tag carry the brand's prefix*.
- A pack is an Agent Skill, so that every harness loads it the way it loads any skill (rulings 1 and 4).
- Its plan follows the pattern of the first product (ruling 9). The lead session reads that pattern as: a Dream
  of its own, a Spec unit that a station carries (scribe, by ruling 16), and planning documents written by the planning roles of the
  BMAD method. The two products follow one pattern, which their sessions agree and the operator rules.
- The pack contract of AD-10 is where the product's own contract starts. It was written for this estate and is
  the lead session's design; the Spec may change it.
- A step that starts a model session or sends anything outside the repository runs on a person's ask, each
  time. The proof is such a step.

## Non-goals

- **Not the knowledge.** The product gives a pack its shape, its checks and its refresh. What a pack says about
  a tool is written by the people and agents who use the tool.
- **Not a memory for agents.** It keeps what is true of a tool's versions. What a team decided, and what a
  session learned, stay where the estate keeps them.
- **Not a harness.** It does not load skills. It writes what harnesses already load.
- **Not a repository of its own** (ruling 10).

## Open questions for the Spec

1. Answered by ruling 22: the package and the command are `pyforge-knowledge-packs`. The name was searched in four
   package registries and in no trademark register; a project named `pyforge` stands on PyPI, and whose it is was
   not looked up. `pyforge-knowledge-packs` is the name of the Spec unit too.
2. Answered by ruling 12: all of the tooling, and none of this estate's own packs.
3. Answered by the pattern (ruling 11): one folder under `src/domains/`.
4. Answered by the pattern (ruling 11) and by ruling 17: a release carries a tag with the product's slug, and
   another repository installs it from PyPI first, and from conda-forge later on the operator's ask.
5. Answered by the pattern (ruling 11): it imports nothing of the estate's own code.
6. Answered by ruling 14: Apache-2.0.
7. What becomes of the capabilities minted on 2026-12-25 for the estate's own tooling (the check, the scaffold,
   the proof, the upstream watch, the seed's four files)? The lead session's reading: they become the estate's
   use of the product, and the Spec says which lines stay, which change and which retire. The product's PRD
   proposes an answer in its section *What the first plan becomes*; the operator has not ruled on it. The operator
   answers it; it blocks no product Story of release Keep.
8. What does `marshal seed` do for an adopting repository once a product can be installed (ruling 5)? The
   product's PRD proposes that the seed verifies the product as a dependency and lays no copy of it; not ruled. The
   operator answers it, before marshal Story 143.1 is built.
9. What does a repository need that holds its versions in another kind of file than this estate does? The
   product's PRD proposes readers, in its epic `E04`; which ones is its architecture spine's to fix.
10. Answered by rulings 18 and 24: Claude Code, Cursor and Antigravity in the first release; Copilot and Devin
    stand on their vendors' pages until someone runs them; the operator, or someone the operator names, runs each
    session by hand.
11. Answered by ruling 13: the first product's full set.
12. Answered by ruling 19 for the first release: `E01` to `E07` of the product's PRD. What the later releases
    hold, and their order, is the PRD's proposal.
13. Answered by ruling 11: a Spec unit under a station, and no tier.
14. Answered for now by ruling 11: this repository, which is public, until the cutover. Due again before the
    root of record moves.
15. Answered by ruling 11: its folder moves as it is, the named exception to the estate's rule.
16. Answered by ruling 20: no index in the product. Ruling 2 names libraries the estate holds that could build
    one; the first plan gives recall to scribe.
17. Answered by ruling 21: twelve packs and 300 lines (ruling 8) are the product's defaults, and an adopting
    repository may set its own.
18. Answered by ruling 15: they wait.
19. Answered by ruling 16: scribe.

## Kinships

- [[pyforge-scribe]]: carries this product's chain; the estate's own packs and their recall; its entries of
  2026-12-25 hold the first plan.
- [[pyforge-pipeline-workbench]]: the first product, whose pattern this follows.
- [[pyforge-steward]]: the pattern for products, the estate's skill list and the cutover.
- [[pyforge-doctor]]: diagnostics; the first plan put the upstream watch there.
- [[pyforge-marshal]]: `marshal seed`, the route by which another repository takes a pattern today.
- [[pyforge-herald]]: the docs site that carries the pages.
- [[foundry-regenerate-not-fold]] and [[foundry-capability-ledger]]: how a capability reaches the target
  repository, and the row each one gets.

## Realization log

- **2026-12-25.** Seeded. Nothing is built. The Spec unit `pyforge-knowledge-packs` joins steward's initiative with no
  capability line yet.
- **2026-12-25, later.** The operator ruled the pattern for products, what is inside this one, its planning
  documents, its licence and the hold (rulings 11 to 15). Ten entries of the first plan carry an open question
  that blocks their build until this product's Spec says what they become: scribe Stories 50.1, 51.1, 51.2,
  52.2, 52.3, 54.1, 54.2 and 55.1, doctor Story 90.1 and marshal Story 143.1. Scribe Story 50.2 waits behind
  50.1.
- **2026-12-25, last.** The Spec unit moved from steward's initiative to scribe's (ruling 16).
- **2026-12-25, the PRD.** The product's research and its PRD were written under scribe's initiative, in the folder
  `pyforge-knowledge-packs/`, and read twice by independent sessions. The operator answered the five questions that the PRD
  carried (rulings 17 to 21). Nothing is built, and no capability line is minted.
- **2026-12-25, the name and the first offer.** A naming study and a press release with its hard questions were
  written and read by an independent session. The operator named the package and the command, put the first offer
  outside the estate with the first release, and accepted three stop rules (rulings 22 to 25).
- **2026-12-25, completing the plan.** The operator asked: "what remains to complete all planning for knowledge packs -
  I want to be a point when the reusable pattern is defined, and all the planning is complete for knowledge banks
  product", and then: "we should try to learn, share, extend design, test systems from pyforge-pipeline-workbench ;
  after all pyforge-knowledge-packs and pyforge-pipeline-workbench though independent reusable product all launch and
  start in this one mono repo - within pyforge ecosystem ; and local-recipes". Rulings 26 to 28 followed.
- **2026-12-25, the gaps before building.** After release Keep's approval the plan was read once more for gaps, and
  the operator had all of them fixed first (ruling 45). Release Keep's gates now fail where they would have judged
  nothing, a release publishes from a job that does nothing else, and Keep gains one Story, the folder's README. The
  changed Stories wait for a new approval.
- **2026-12-26, release Keep approved again.** The changed Stories and the new one were read three times by
  fresh sessions, every Story was given the surface marshal needs to dispatch it, and the operator approved all 35
  (ruling 46). Nothing is dispatched.

---
title: "pyforge-knowledge-packs: working backwards from its first release"
template: prfaq
label: "PRFAQ (Working Backwards)"
version: 1.2.1
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - "../../../../../../docs/dreams/knowledge-packs.md"
  - "../../../../../../docs/dreams/pyforge-scribe.md"
  - ../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md
  - ../naming-knowledge-packs-2026-12-25/naming-knowledge-packs.md
  - ../reviews/review-prd-2026-12-25.md
  - ../reviews/review-naming-prfaq-2026-12-25.md
  - ../research/t1-field.md
  - ../research/t2-version-files.md
  - ../research/t3-publishing-channels.md
  - ../research/t4-harness-loading.md
  - ../research/t5-estate-prior-art.md
---

# pyforge-knowledge-packs: working backwards from its first release

> This tests a product idea, as of 2026-12-25. Nothing here is built. The operator named the package and its command
> `pyforge-knowledge-packs` (ruling 22), after the
> [naming study](../naming-knowledge-packs-2026-12-25/naming-knowledge-packs.md) had proposed another name. Both quotes
> in the press release are invented for the test, and so is the team in the second; nobody said them. Facts come from
> five research digests of 2026-12-25, cited as T1 to T5 as the PRD cites them; the pages behind T1 to T4 were not
> re-opened for this document. The seed is [the Dream](../../../../../../docs/dreams/knowledge-packs.md), and "ruling
> 17" means number 17 of its operator rulings.
>
> **One day.** The first release, Keep (ruling 19), is also the day on which the product is offered to repositories
> outside the estate (ruling 23, "With the first release"). Version 1.1.0 of this document proposed to wait for the
> third release; the operator ruled otherwise. On that day a person has seen a pack on Claude Code, Cursor and
> Antigravity, and Copilot and Devin stand on their vendors' pages (rulings 18 and 24). The press release therefore
> speaks of the first release alone. The pages, the coverage list, the proof, the upstream watch and taking a pack
> are later releases, and each answer below that touches one says so.
>
> The first product's test came before its PRD. This one comes after: the
> [PRD](../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md) is at version 1.4.2, and the operator has
> ruled the channel (17), the harnesses (18 and 24), the first release (19), search (20), the two numbers (21), the
> name (22), the first offer (23) and three stop rules (25). So this
> document does not ask what to build. It asks whether the PRD's promise survives being said aloud to a stranger, and
> what must be true before the product is offered to one. One independent session read version 1.0.0 of this
> document; [its findings and their answers](../reviews/review-naming-prfaq-2026-12-25.md) are beside it. Nobody has
> reviewed what rulings 22 to 25 changed here. No rendered copy stands beside this file.

## Press release

### pyforge-knowledge-packs fails the pull request that moves a library past your agents' notes on it

**Teams whose coding agents work from written notes on fast-moving tools can now be told, on the pull request that
moves a version, which notes that version has left behind.**

*First release, 2027; day not yet set.* The pyforge-knowledge-packs project today released its first version and invited other
repositories to use it. It is an open-source command-line tool under the Apache-2.0 licence. There is no paid edition
and no hosted service.

A coding agent knows a library as it was when its model was trained. Teams that work with libraries which change
quickly write down what is true at the version they use, and their agents read it. Then someone upgrades the library.
The notes still read as true, nothing says otherwise, and the next agent writes code against a version the repository
no longer has.

With pyforge-knowledge-packs, those notes become a knowledge pack: a folder in the form that coding agents already load as a skill,
with a short card, dated snapshots, and a record in each snapshot of the versions it was verified against. The team
says once where its repository holds those versions. From then on `pyforge-knowledge-packs check` compares the two, needs no network,
and fails the pull request that moves a version past a pack. Its message names the pack, the version the pack was
verified against, the version the repository now holds, and the page that says how to refresh.

"A note about a library is true of one version," said a pyforge-knowledge-packs maintainer. "We wanted the repository to know which
one, and to say so on the day it stopped being that version, not three weeks later in a review."

pyforge-knowledge-packs does not write the notes, and it does not load them. People and agents who use a tool write what is true of
it; the agent's own host program loads the pack as it loads any skill. pyforge-knowledge-packs gives the pack its shape, holds it to
one standard, and says when it has fallen behind. It sends nothing to its authors, and it starts no AI model unless
you ask it to on that call.

"We had four pages on our pipeline framework and no idea which lines the last upgrade had broken," said the lead of a
small data team. "Now the upgrade's own pull request tells us which pack to read again."

**To start,** install pyforge-knowledge-packs from PyPI and run `pyforge-knowledge-packs init` with the name of one library. It leaves a registry, a
first pack in draft, and a check that says what the draft still lacks. Fill the pack, name where your lock holds the
library's version, and add `pyforge-knowledge-packs check` to your pull requests. pyforge-knowledge-packs reads `pixi.lock`, `uv.lock`, `pylock.toml`,
`poetry.lock`, a requirements file of exact pins and `package-lock.json`, and any version that sits under a key in a
TOML, JSON or YAML file or that a pattern finds in a text file.

## Customer FAQ

**Why not let the agent fetch the library's documentation when it needs it?**

Often you should. Several services hand an agent a library's documents on request (T1). They answer for the version
that the agent asks about; the page read for one of them does not say that it reads your lock. They need the network
at the moment of use, and they hold what upstream wrote, not what your team learned. A pack is a folder in your
repository, reviewed like code, and it can hold both. If your library's own documents are good and your agents fetch
them reliably, you may need no pack for that library.

**My library ships its own skill inside its package. Do I still need this?**

Maybe not for that library. At least two tools link the skills that libraries ship in their own packages, at the
version you have installed (T1). Where a library ships a good one, use it: its version always matches. pyforge-knowledge-packs is for
the libraries that ship none, and for what upstream does not say, such as how your own project uses the library.

**I already install skills with the Skills CLI. What does this add?**

The check. The Skills CLI installs, locks and updates skills across many agents; it validates no skill and checks no
dependency version (T1). Keep it. pyforge-knowledge-packs leaves the moving of skill folders to it, and starts where the folder has
arrived.

**What must a pack hold before the check accepts it?**

More than a page of notes. A pack that is no longer a draft needs a card of at most 150 lines, at least one version
named in the record of each snapshot, and at least ten questions, each with its answer, the heading that answers it
and the text a right answer holds. A lone snapshot under 300 lines does not get a pack of its own; it joins a pack
for its family of tools. Until all that is there the pack is a draft: the check lists it and judges nothing of it.
So the first pack costs real work, and the four pages of the team quoted above became one family pack, not four.

**What does a red check tell me, and what does it not?**

A red check means one of two things. Either a version your repository holds no longer agrees with the version a pack
was verified against, and the message says which. Or a pack breaks the standard: a question whose expected text is
gone from its snapshot, for one. Red does not mean that the pack is wrong: the new version may have changed nothing
the pack speaks of. A person, or an agent, reads what changed upstream and decides.

A green check means that every version the check judged agrees. It does not judge a draft, a difference that was
written down as a known gap, or a version that the registry marks as not held in your repository; it lists each of
those, every time. And it never tells you that what a pack says is right.

**Will it be red all the time?**

That depends on the pins you choose. A pin held with the rule `equal` goes red every time your repository takes a new
release of the library, patch releases too. A pin with the rule `floor` looks at the lowest version that your manifest
allows, and goes red only when that rises above the version the pack was verified against; so it stays silent when
your lock takes a newer version that breaks what the pack says. A difference that you accept for a
reason can be written down as a known gap, with its date; whether new gaps may still be added once a repository is
set up is not settled. If a check is red too often people stop reading it, so the project counts how many red
results did lead to a change of text, and holds a third rule ready if that number is low.

**Which lock files does it read?**

The six named above, any TOML, JSON or YAML file where a version sits under a key, and a text file where a pattern
finds it. Other lock formats, more than a dozen of them, wait for a reader of their own (T2). In many lock formats
one package stands at several versions, by environment, platform or marker (T2). pyforge-knowledge-packs therefore reports every
version it finds and where, and a pin says which of them it speaks for. A lock in a format version that pyforge-knowledge-packs does
not know is refused, never guessed at.

**Which coding agents does it work with?**

A pack is an Agent Skill, the form that most coding agents load. The vendors do not agree on the folder: most document
`.agents/skills/`, one documents only its own folder and follows a link into it, and two products list other folders
(T4). pyforge-knowledge-packs keeps one real folder and a link for each agent you name, and ships a table of the folder that each
vendor documents. On this day a person has seen a pack in the skill list of Claude Code, Cursor and Antigravity
(ruling 18). Copilot and Devin stand as documented, on their vendors' pages, until someone runs them (ruling 24). Read
"documented" as a promise of the vendor's page and nothing more. The third release grows the table to three levels:
documented, seen, and measured by a proof run.

**Does a pack make my agent better?**

Nobody can promise that. Scribe's Dream records one study in which instruction files gave agents no reliable gain and
cost about a fifth more; it says no more of the study than that, and an instruction file is always loaded where a
pack is opened on demand. pyforge-knowledge-packs does not argue with it, and in this first release it cannot answer it either. The
proof command comes in the third release. When you ask, it will put a pack's own questions to an agent with the pack
and without it, and write down both counts. That is all it will measure: not real tasks, and not cost. The questions
are ones a model answers wrong from memory, so the result will flatter the pack; it shows that the pack carries the
answers and that the agent finds them. A pack that scores no better with than without will be marked, and you decide
whether to keep it.

**How much of my agent's context does it take?**

Where a vendor documents it, an agent reads at most each skill's name and description at the start of a session, and
the rest when the skill is opened (T4). pyforge-knowledge-packs caps a pack's description at 400 characters and the number of packs at
twelve, which a repository may change (ruling 21). At those numbers the descriptions add 4,800 characters at most.
When the list is full, the answer is one pack for a family of tools, not a longer list.

**Does it call an AI model, or send my code anywhere?**

Nothing in this release does. The check, the standard and the scaffold open no network connection and start no other
program. Two commands of the third release will reach outside, and only when you ask on that call: the proof, which
starts an agent session, and the upstream watch, which asks a public list of releases. pyforge-knowledge-packs sends no usage data.

**Who writes the pack? Can an AI write it?**

You do, with whatever help you choose. No command of pyforge-knowledge-packs writes a pack's content with a model. You may draft one
with any tool; several build skills from a library's documents (T1). pyforge-knowledge-packs then holds the result to the same standard
and the same check as a pack written by hand.

**Can I use a pack that another team wrote? Is that safe?**

Not yet with its help: that is the fourth release, still to come. A pack carries what it was verified against,
and your repository will say where it holds those versions. A pack may hold a card and files to read; the standard
refuses a pack with scripts or one that asks for tools. That narrows what a pack can do. It does not make its text
true: words in a pack can still steer an agent wrongly, so read a pack you take as you would read code you take.

**What if I stop using it?**

Your packs stay valid skills, which an agent loads wherever it reads the folder they sit in. The registry is one
plain file in your repository. Nothing is hosted, so nothing is switched off.

**Is it only for Python projects?**

No. pyforge-knowledge-packs is written in Python and installed as a tool, not as a dependency of your project. A repository with no
Python in it is one of its test cases.

## Internal FAQ

**Does anyone outside the estate want this?**

We do not know.

| Points to demand | Points to little demand |
|---|---|
| Tools exist that lock skills, lint them, and compare a skill's recorded version with an installed or a newer one (T1). That shows people building for the trouble; it does not show people asking | No published tool was found whose main job is the check, after twenty searches (T1). That can mean an open gap, or that few people want it |
| One tool for the maintainers of libraries has a command that fails when a skill's recorded version differs from the installed package, or from npm's newest (T1) | One vendor matched its packages to a project's dependencies and removed that within five months (T1). Why is not known |
| The estate itself has seven knowledge bases and one check, written by hand for one of them (T5) | Every version-staleness check found was for npm (T1, medium confidence) |

Before the product is offered outside, someone should ask five teams that keep such notes whether a red pull request
is what they want. *Proposed; nobody has agreed to do it.*

**When is the product first offered outside?**

With the first release. That is ruled (ruling 23); version 1.1.0 of this document proposed to wait for the third.
It buys earlier word from other repositories. It costs three things: the offer goes out with no proof run, with
Copilot and Devin on their vendors' pages (ruling 24), and before the first two stop rules have been measured.

**Why build it, and not add the check to a tool that exists?**

Because none of them is ours to steer, and a change to someone else's project needs the operator's explicit ask.
Nothing here prevents offering the check upstream later. The contract stays close to the Agent Skills specification
for that reason: a pack remains a plain skill that any such tool can read.

**What if a vendor ships the check next quarter?**

Then the first question is whether it reads `pixi.lock` and the five other places where the estate holds a version,
none of which is a package lock (T5); every staleness check found so far reads npm versions only (T1, medium
confidence). If it does, this document proposes that the estate use it and stop building its own; the Dream says the
estate's packs are checked with the installed product, so that would be the operator's ruling to change. The packs
outlive the product either way.

**What if the proof says that packs do not help?**

Then the product keeps current something of little use, and we should say so. See the stop rules in the verdict.

**Can one maintainer keep six lock readers right?**

It is the riskiest part of the first release. Formats change: `pixi.lock` has had seven format versions (T2). No
library was found that reads the set (T2). The answers in the design are to refuse a format version that a reader
does not know, to keep a fixture repository for each reader, and to let general readers cover a version that sits
under a key in a TOML, JSON or YAML file or that a pattern finds in a text file. A lock format that needs a parser
of its own waits for a named reader.

**What does living in a repository of many products cost?**

Four things, all from T3. Tags carry the product's slug, and nothing may lean on the repository's "latest release".
The plan gives this product's publisher entry on PyPI an environment of its own, which is one of two ways T3 found to
register a second new project from one repository. A pre-commit hook cannot be served from the product's folder. A
conda-forge recipe should take its source from PyPI, so that its version is not read from another product's tag;
that last point is the researcher's inference from the bot's code, not a documented rule.

**Is the first release the right size?**

It is ruled: install, standard, scaffold, registry and readers, check, refresh page and skill (ruling 19). The thinner
cut, the check before the scaffold, was offered and not chosen. Six of the estate's ten held entries wait for exactly
this release.

**What is the worst thing this product could do?**

Give a false green. A reader that misreads a lock, a pin taken out of a record, or a gap written down to quiet the
check would each leave stale notes that look current, and "current" would then be worse than no word at all. The PRD
counts pins taken out, gaps and their age, and rules that were loosened. The second worst is to be believed for more
than it says: a green check is about versions, not truth.

**What do we not know about the coding agents?**

Almost everything we know is a vendor's page read on one day. No agent was started for this plan. One vendor's
documents had moved to another host by that day, and one agent had stopped showing skill descriptions to its model
by default (T4). Who holds the accounts for the Copilot and Devin sessions is not settled beyond ruling 18's words.

**Is the name settled?**

The package and the command are ruled: `pyforge-knowledge-packs` (ruling 22). The naming study had screened 68 words and picked
another. The ruled name is free in the four package registries that were asked. No trademark register, domain or
web page was searched. A project named `pyforge` stands on PyPI, and whose it is was not looked up. The estate's own
command is `pyforge`, so the name reads as a part of the estate; the option that the operator chose from said so in
its own line.

## Verdict

The concept survives as a small tool. Its one new part is the check that holds a pack to the versions in a
repository's own files. Nearly everything else exists somewhere in part. It is worth building for the estate alone,
which needs it for five packs and has ten planned entries waiting on it. Whether it is a product for anyone else is
not shown.

**The weakest point is whether packs help.** The product keeps knowledge current. If that knowledge does not make an
agent's work better, the check guards something of no use, however well it guards it.

The three facts that matter most:

1. No published tool was found whose main job is to hold a skill to the versions in a repository's own lock (T1,
   medium confidence). The halves exist apart.
2. Every version-staleness check found reads npm versions only (T1, medium confidence). The estate holds its versions
   in a conda lock and in five files that are no package lock (T5).
3. One study found no reliable gain from instruction files, at about a fifth more cost (scribe's Dream). The product
   cannot settle that. Its proof counts answers to a pack's own questions, with the pack and without it; it measures
   neither real work nor cost.

### What is solid

The trouble is real and the estate has it seven times. The check is deterministic and needs no network, so it can
stand on a pull request. A pack stays a plain skill, so leaving is free and a vendor's tool can read it. The
non-goals keep the product off ground that installers, registries and documentation services already hold. The
operator has ruled the channel, the first release and the limits, so the first release has a fixed outline.

### What needs more work before the spine

- **The proof's design** (blocks release Prove). The two reviews of the PRD found that a session could read the
  answer key, or the repository itself. The PRD now closes both in words. Fix: the spine shows how, for one agent,
  before the epic is cut.
- **Which readers ship, and how a general reader chooses a row** (blocks the first release). Fix: the thin path on
  fixtures, before the rest of Keep.
- **How loud the check is** (accepted until measured). Fix: three months of the estate's own use, counted.
- **Who the outside user is** (the first offer now comes with the first release). Fix: five conversations before it,
  or count the first release as the first of them.
- **Whether the name is clear to use** (blocks the first release). Fix: someone searches the registers and the web.

### What could sink it

- **Packs do not help.** Fix: apply the second stop rule honestly.
- **Nobody comes.** Fix: apply the third, and keep the product as the estate's own tool without shame.
- **A false green.** Fix: fixtures for every reader, refusal of what is not understood, and the counter-metrics.
- **One person carries it.** Fix: a second maintainer, or say plainly on the product's first page that one person
  carries it.

### Three stop rules

*Ruled: the operator accepted all three, with their numbers (ruling 25). What each rule leads to was written for an
offer after the third release. Ruling 23 moved the offer to the first release, so the last sentence of rules 1 and 2
is reworded here, and that rewording is this document's and is not ruled.*

1. **The check is noise.** Of the first ten red results on the estate's pull requests, or of all red results in the
   first three months if that is more, fewer than half led to a change of a snapshot's text. Then the pin rules are
   reworked before the next release, and its notes say that the check was found too loud. With fewer than ten red
   results the count runs on.
2. **Packs do not help.** In the first proof run on each of the estate's five packs, on Claude Code, fewer than three
   packs reach a gain of 40 points, which is the PRD's Good band. The questions are chosen to favour the pack, so a
   pack that cannot reach it is not carrying its own answers. Then the product stops presenting packs as
   knowledge that helps: its pages present the check alone, or the offer is withdrawn.
3. **Nobody comes.** Six months after the first offer outside, no repository outside the estate has kept a pack under
   the check for 30 days and said so in public, which is how the PRD counts them. Then the work for outside users
   stops, and the product stays the estate's tool.

## Open questions

| Question | Who | By when |
|---|---|---|
| Is the name `pyforge-knowledge-packs` clear to use? No trademark register, domain or web page was searched, and a project named `pyforge` stands on PyPI | Operator | Before the first release |
| Do the reworded last sentences of stop rules 1 and 2 stand? | Operator | Before the first measurement |
| Will five teams that keep such notes say they want a red pull request? | Analyst | Before the first release |
| Who runs the Copilot and Devin sessions, on whose accounts, and when? | Operator (ruling 18 says the operator, or someone the operator names; ruling 24 sets no day) | Not set |
| Does the proof hold against a session that reads outside its copy? | Architect | The spine |
| Which readers ship in the first release, and how does a general reader choose one row of a list? | Architect | The spine |
| May a person add a known gap after a repository's first adoption? | Operator | Before the check is built |
| Who is the second maintainer? | Operator | Before the first release |
| Where does the public source stand after the cutover? | Operator | Before the root of record moves |

## Assumptions

No person was present. These are the product manager's, and none is confirmed.

- [ASSUMPTION: the first release is in 2027.] Press release.
- [ASSUMPTION: the first outside customer leads a small team that already keeps written notes on a fast library and
  runs agents on more than one host program.] Press release, both FAQs.
- [ASSUMPTION: the PRD's proposals stand as written: the readers of its epic `E04`; what the second, third and fourth
  releases hold; the cap of 400 characters; a third pin rule held ready; that the product sends no usage data, writes
  no pack with a model, installs no skill and refuses a pack with scripts or a request for tools. The press release
  and the customer FAQ state these as settled, and the PRD marks each as proposed.]
- [ASSUMPTION: there is no paid edition. The Dream rules the licence, Apache-2.0, and says nothing of editions.]
  Press release.
- [ASSUMPTION: a known gap may be written down at any time. The PRD carries that question to the operator.] Customer
  FAQ.
- [ASSUMPTION: five conversations is a proposed figure. The numbers of the stop rules are ruled (ruling 25); the
  reworded last sentences of rules 1 and 2 are not.] Internal FAQ, verdict.
- [ASSUMPTION: a second maintainer is needed. The PRD lists one maintainer as a risk and sets no such condition.]
  Verdict.
- [ASSUMPTION: if a vendor's tool does the estate's job, the estate should use it.] Internal FAQ.

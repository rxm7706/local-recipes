---
title: "[NAME]: working backwards from the first public release"
template: prfaq
label: "PRFAQ (Working Backwards)"
version: 1.0.0
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - "../../../../../../docs/dreams/knowledge-packs.md"
  - "../../../../../../docs/dreams/pyforge-scribe.md"
  - ../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md
  - ../naming-knowledge-packs-2026-12-25/naming-knowledge-packs.md
  - ../research/t1-field.md
  - ../research/t2-version-files.md
  - ../research/t3-publishing-channels.md
  - ../research/t4-harness-loading.md
  - ../research/t5-estate-prior-art.md
---

# [NAME]: working backwards from the first public release

> This tests a product idea, as of 2026-12-25. Nothing here is built. `[NAME]` stands for a name that is not
> chosen; the [naming study](../naming-knowledge-packs-2026-12-25/naming-knowledge-packs.md) proposes one. Both quotes
> in the press release are invented for the test; nobody said them. Facts come from five research digests of
> 2026-12-25, cited as T1 to T5 as the PRD cites them; the pages behind T1 to T4 were not re-opened for this
> document. The seed is [the Dream](../../../../../../docs/dreams/knowledge-packs.md), and "ruling 17" means number 17
> of its operator rulings.
>
> The first product's test came before its PRD. This one comes after: the
> [PRD](../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md) is at version 1.3.0, and the operator has
> ruled the channel (17), the harnesses (18), the first release (19), search (20) and the two numbers (21). So this
> document does not ask what to build. It asks whether the promise of the PRD survives being said aloud to a stranger,
> and what must be true before the product is offered to one. No rendered copy stands beside this file.

## Press release

### [NAME] fails the pull request when your agents' notes on a library have gone stale

**Teams whose coding agents work from written notes on fast-moving tools can now be told, on the pull request that
moves a version, which notes that version has left behind.**

*First public release, 2027; day not yet set.* The [NAME] project today released [NAME], an open-source command-line
tool under the Apache-2.0 licence. There is no paid edition and no hosted service.

A coding agent knows a library as it was when its model was trained. Teams that work with libraries which change
quickly write down what is true at the version they use, and their agents read it. Then someone upgrades the library.
The notes still read as true, nothing says otherwise, and the next agent writes code against a version the repository
no longer has.

With [NAME], those notes become a knowledge pack: a folder in the form that coding agents already load as a skill,
with a short card, dated snapshots, and a record in each snapshot of the versions it was verified against. The team
says once where its repository holds those versions. From then on `[NAME] check` compares the two, needs no network,
and fails the pull request that moves a version past a pack. Its message names the pack, the version the pack was
verified against, the version the repository now holds, and the page that says how to refresh.

"A note about a library is true of one version," said a [NAME] maintainer. "We wanted the repository to know which
one, and to say so on the day it stopped being that version, not three weeks later in a review."

[NAME] does not write the notes, and it does not load them. People and agents who use a tool write what is true of
it; the agent's own host program loads the pack as it loads any skill. [NAME] gives the pack its shape, holds it to
one standard, and keeps it honest about its age. It sends nothing to its authors, and it starts no AI model unless
you ask it to on that call.

"We had four pages on our pipeline framework and no idea which lines the last upgrade had broken," said the lead of a
small data team. "Now the upgrade's own pull request tells us which page to read again. Two of our packs turned out
not to help at all, and we know that too."

**To start,** install [NAME] from PyPI and run `[NAME] init` with the name of one library. It leaves a registry, a
first pack in draft, and a check that says what the draft still lacks. Fill the pack, name where your lock holds the
library's version, and add `[NAME] check` to your pull requests. The first release reads `pixi.lock`, `uv.lock`,
`pylock.toml`, `poetry.lock`, a requirements file of exact pins and `package-lock.json`, and any version that sits
under a key in a TOML, JSON or YAML file.

## Customer FAQ

**Why not let the agent fetch the library's documentation when it needs it?**

Often you should. Several services hand an agent a library's documents on request (T1). They answer for the version
that the agent asks about; the page read for one of them does not say that it reads your lock. They need the network
at the moment of use, and they hold what upstream wrote, not what your team learned. A pack is a file in your
repository, reviewed like code, and it can hold both. If your library's own documents are good and your agents fetch
them reliably, you may need no pack for that library.

**My library ships its own skill inside its package. Do I still need this?**

Maybe not for that library. Two tools link the skills that libraries ship in their own packages, at the version you
have installed (T1). Where a library ships a good one, use it: its version always matches. [NAME] is for the libraries
that ship none, and for what upstream does not say, such as how your own project uses the library.

**I already install skills with the Skills CLI. What does this add?**

The check. The Skills CLI installs, locks and updates skills across many agents; it validates no skill and checks no
dependency version (T1). Keep it. [NAME] leaves the moving of skill folders to it, and starts where the folder has
arrived.

**What does a red check tell me, and what does it not?**

It tells you that a version your repository holds no longer agrees with the version a pack was verified against, and
which one. It does not tell you that the pack is wrong: the new version may have changed nothing the pack speaks of.
A person, or an agent, reads what changed upstream and decides. A green check tells you only that the versions
agree. It never tells you that what the pack says is right.

**Will it be red all the time?**

That depends on the pins you choose. A pin held with the rule `equal` goes red at every release of the library,
patch releases too. A pin held with the rule `floor` never goes red while the library moves up. A difference that you
accept for a reason can be written down as a known gap, with its date, and the check then lists it and stays green.
If a check is red too often, people stop reading it, so the project counts how many red results did need a change
of text, and holds a third rule ready if that number is low.

**Which lock files does it read?**

The six named above in the first release, and any TOML, JSON or YAML file where a version sits under a key. In many
lock formats one package stands at several versions, by environment, platform or marker (T2). [NAME] therefore
reports every version it finds and where, and a pin says which of them it speaks for. A lock in a format version that
[NAME] does not know is refused, never guessed at.

**Which coding agents does it work with?**

A pack is an Agent Skill, the form that most coding agents load. The vendors do not agree on the folder: most document
`.agents/skills/`, one documents only its own folder and follows a link into it, and two products list other folders
(T4). [NAME] keeps one real folder and a link for each agent you name. It publishes a table with three levels for each
agent: documented by the vendor, seen by a person in the agent's own skill list, and measured by a proof run. The
first release is to be seen on Claude Code, Cursor and Antigravity, and on Copilot and Devin before the project
offers itself outside its home (ruling 18). Read "documented" as a promise of the vendor's page and nothing more.

**Does a pack make my agent better?**

Nobody can promise that. One study found that instruction files gave agents no reliable gain and cost about a fifth
more (scribe's Dream, entry of 2026-12-25). [NAME] does not argue with it. Its third release adds a command that, when
you ask, puts a pack's own questions to an agent with the pack and without it, and writes down both scores. The
questions are ones a model answers wrong from memory, so the result flatters the pack; it shows that the pack carries
the answers and that the agent finds them. A pack that scores no better with than without is marked, and you decide
whether to keep it.

**How much of my agent's context does it take?**

At the start of a session, an agent reads at most each skill's name and description; the rest is read when the skill
is opened (T4). [NAME] caps the length of a pack's description and the number of packs: twelve by default,
which a repository may change (ruling 21). When the list is full, the answer is one pack for a family of tools, not a
longer list.

**Does it call an AI model, or send my code anywhere?**

The check, the standard, the page generator and the scaffold open no network connection and start no other program.
Two commands reach outside, and only when you ask on that call: the proof, which starts an agent session, and the
upstream watch, which asks a public list of releases. [NAME] sends no usage data.

**Who writes the pack? Can an AI write it?**

You do, with whatever help you choose. No command of [NAME] writes a pack's content with a model. You may draft one
with any tool; several build skills from a library's documents (T1). [NAME] then holds the result to the same standard
and the same check as a pack written by hand.

**Can I use a pack that another team wrote? Is that safe?**

From the fourth release, yes: a pack carries what it was verified against, and your repository says where it holds
those versions. A pack may hold a card and files to read; the standard refuses a pack with scripts or one that asks
for tools. That narrows what a pack can do. It does not make its text true: words in a pack can still steer an agent
wrongly, so read a pack you take as you would read code you take.

**What if I stop using it?**

Your packs stay valid skills that any agent loads. The registry is one TOML file. Nothing is hosted, so nothing is
switched off.

**Is it only for Python projects?**

No. [NAME] is written in Python and installed as a tool, not as a dependency of your project. A repository with no
Python in it is one of its test cases.

## Internal FAQ

**Does anyone outside the estate want this?**

We do not know.

| Points to demand | Points to little demand |
|---|---|
| The trouble has a name that people use: tools exist that lock skills, lint them, and compare a skill's recorded version with npm's newest (T1) | No published tool was found whose main job is the check, after twenty searches (T1). That can mean an open gap, or that few people want it |
| One library project ships a command for its own maintainers that fails on version drift (T1) | One vendor matched its packages to a project's dependencies and removed that within five months (T1). Why is not known |
| The estate itself has seven knowledge bases and one check, written by hand for one of them (T5) | Every version-staleness check found was for npm (T1) |

Before the product is offered outside, someone should ask five teams that keep such notes whether a red pull request
is what they want. *Proposed; nobody has agreed to do it.*

**Why build it, and not add the check to a tool that exists?**

Because none of them is ours to steer, and a change to someone else's project needs the operator's explicit ask.
Nothing here prevents offering the check upstream later. The contract stays close to the Agent Skills specification
for that reason: a pack remains a plain skill that any such tool can read.

**What if a vendor ships the check next quarter?**

Then the estate should use it, if it reads `pixi.lock` and the five other places where the estate holds a version,
none of which is a package lock (T5). That is not near: every staleness check found reads npm versions only. The
product is small, and the packs outlive it.

**What if the proof says that packs do not help?**

Then the product keeps current something of little use, and we should say so. See the stop rules in the verdict.

**Can one maintainer keep six lock readers right?**

It is the riskiest part of the first release. Formats change: `pixi.lock` has had seven format versions (T2). No
library was found that reads the set (T2). The answers in the design are to refuse a format version that a reader
does not know, to keep a fixture repository for each reader, and to let general readers that follow a key in a file
cover what no named reader knows.

**What does living in a repository of many products cost?**

Four things, all from T3. Tags carry the product's slug, and nothing may lean on the repository's "latest release".
PyPI needs a publisher entry with an environment of this product's own. A pre-commit hook cannot be served from the
product's folder. A conda-forge recipe should take its source from PyPI, so that its version is not read from another
product's tag; that last point is the researcher's inference from the bot's code, not a documented rule.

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

**Why is the name still open?**

The naming study screened 68 words in four registries and picks one. No trademark register, domain or web search was
done, and the operator has not chosen.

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
2. Every version-staleness check found reads npm versions only (T1). The estate holds its versions in a conda lock
   and in five files that are no package lock (T5).
3. One study found no reliable gain from instruction files, at about a fifth more cost (scribe's Dream). The product
   can measure this for each pack; it cannot assume the answer.

### What is solid

The trouble is real and the estate has it seven times. The check is deterministic and needs no network, so it can
stand on a pull request. A pack stays a plain skill, so leaving is free and a vendor's tool can read it. The
non-goals keep the product off ground that installers, registries and documentation services already hold. The
operator has ruled the channel, the first release and the limits, so the first release has a fixed outline.

### What needs more work before the spine

- **The proof's design** (blocks release Prove). The two reviews of the PRD found that a session could read the
  answer key, or the repository itself. The PRD now closes both in words. Fix: the spine shows how, for one agent, before the
  epic is cut.
- **Which readers ship, and how a general reader chooses a row** (blocks the first release). Fix: the thin path on
  fixtures, before the rest of Keep.
- **How loud the check is** (accepted until measured). Fix: three months of the estate's own use, counted.
- **Who the outside user is** (blocks the first offer outside). Fix: five conversations.
- **The name** (blocks the first code). Fix: the operator chooses, and someone clears it.

### What could sink it

- **Packs do not help.** Fix: apply the second stop rule honestly.
- **Nobody comes.** Fix: apply the third, and keep the product as the estate's own tool without shame.
- **A false green.** Fix: fixtures for every reader, refusal of what is not understood, and the counter-metrics.
- **One person carries it.** Fix: a second maintainer before the first offer outside, or do not call it a product.

### Three stop rules

*Proposed. The operator has not accepted them.*

1. **The check is noise.** After three months of the estate's use, fewer than half of the check's red results led to
   a change of a snapshot's text. Then the pin rules are reworked before any offer outside.
2. **Packs do not help.** After the first proof runs on the estate's five packs, fewer than two show a gain of 20
   points. Then the product is not offered outside as knowledge that helps: it is offered as the check alone, or not
   at all.
3. **Nobody comes.** Six months after the first offer outside, no repository outside the estate keeps a pack under
   the check. Then the work for outside users stops, and the product stays the estate's tool.

## Open questions

| Question | Who | By when |
|---|---|---|
| What is the product called? | Operator, from the naming study | Before the first code |
| Are the three stop rules accepted, with these numbers? | Operator | Before the first offer outside |
| Will five teams that keep such notes say they want a red pull request? | Analyst | Before the first offer outside |
| Who runs the Copilot and Devin sessions, and on whose accounts? | Operator (ruling 18 says the operator, or someone the operator names) | Before the first offer outside |
| Does the proof hold against a session that reads outside its copy? | Architect | The spine |
| Which readers ship in the first release, and how does a general reader choose one row of a list? | Architect | The spine |
| May a person add a known gap after a repository's first adoption? | Operator | Before the check is built |
| Who is the second maintainer? | Operator | Before the first offer outside |
| Where does the public source stand after the cutover? | Operator | Before the root of record moves |

## Assumptions

No person was present. These are the product manager's, and none is confirmed.

- [ASSUMPTION: the first public release is in 2027.] Press release.
- [ASSUMPTION: the first outside customer leads a small team that already keeps written notes on a fast library and
  runs agents on more than one host program.] Press release, both FAQs.
- [ASSUMPTION: the first release holds what ruling 19 names, and the readers that the PRD proposes in its epic
  `E04`.] Press release, customer FAQ.
- [ASSUMPTION: the description cap, the third pin rule and the counts the project keeps are the PRD's proposals.]
  Customer FAQ.
- [ASSUMPTION: five conversations, three months, 20 points, two packs of five and six months are proposed figures.]
  Internal FAQ, verdict.
- [ASSUMPTION: a second maintainer is needed before the product is offered outside. The PRD lists one maintainer as a
  risk and sets no such condition.] Verdict.
- [ASSUMPTION: both quotes in the press release are invented, and the team in the second one is invented too.]
  Press release.

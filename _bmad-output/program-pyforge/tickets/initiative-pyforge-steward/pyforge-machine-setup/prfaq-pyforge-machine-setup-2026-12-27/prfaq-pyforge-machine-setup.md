---
title: "Press release and hard questions: pyforge-machine-setup"
template: prfaq
version: 1.0.0
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - docs/dreams/pyforge-machine-setup.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/ (t1 to t7)"
---

# Press release and hard questions: pyforge-machine-setup

This is written as if release Share were out, when others can use it. It is a test of the promise, not an announcement. Release Match, the first one,
is published nowhere (ruling 4). Nothing here is quoted from a user.

## Press release

**One command says whether a computer is ready for a repository, and a second one makes it so**

*On Windows, macOS and Linux, with the same bash, git, GitHub tool and Python, and with private files that travel locked*

A repository carries its code. It does not carry what a computer needs around it: programs at the right version, settings in the home
folder, a few files with keys, and sign-ins. People who work from several computers set each one up from memory, and find the difference
when something fails.

`pyforge-machine-setup` puts those needs in one file of the repository. Install pixi, run one line, and it names what this computer lacks. Run `setup`,
read what it would change, and say yes. The private files come from one locked file that a passphrase opens on any of your computers, and that a printed code
opens if you forget the passphrase. When you change something on one computer, the check there says so.

It adds lines to your start-up files and replaces none of them. It keeps a copy of all that it changes. It never carries the settings that make a coding agent
trust a folder or stop asking, because those are a decision for each computer.

Coding agents get a skill. An agent can say what is missing and which command you should run. It is shown no key, and the product takes no write from it.

It is a thin layer over tools that people already use: pixi for programs from conda-forge, `mise` for the rest and for settings, and the open
`age` format for the lock. If the product disappears, the lists are plain text, and the `age` program opens the archive.

## Customer FAQ

**What do I install by hand?** pixi. In release Match also a clone of the repository, for which pixi brings git.

**Does it work without a passphrase manager?** Yes. The passphrase is eight words that the product makes. Keep the recovery code on paper.

**Can I choose my own passphrase?** Not in the first release. Anyone who gets the file can try phrases for as long as they like, and people choose
phrases that can be guessed.

**What if I lose both?** The archive cannot be opened, by you or by anyone. Your files are still on your computers. Start a new archive from one of them.

**What if I lose a computer?** Whoever has it may read the files on it, unless its disk is encrypted. Replace the keys. Release Share gives you the list.
Old copies of the archive still open with the old passphrase.

**Will it break my shell?** It adds one line at the top and one at the end of each start-up file, and a new terminal opens even when pixi's bash is gone. The way
back is in the guide.

**Does it change my login shell?** On macOS you run that one command yourself. On Ubuntu bash is the login shell already. Windows has none; its terminal gets a
default profile.

**Why does it want bash, git, gh and Python from pixi, when my system has them?** Each system ships its own versions, and they differ. The system keeps its copies.

**Is a green check a promise?** It says that everything on the repository's list is on this computer. It does not say that the list is complete, that a build passes or
that no newer archive exists.

**Can my agent read my keys?** The product shows it none. But an agent that runs as you can open any file that you can. No tool of this kind can stop that. Use
the harness's own limits, or a separate account.

**Is my archive private if its address leaks?** Its content is. Its size, its date and the fact that it exists are not.

**Do I have to trust the repository?** As much as when you run its code. Its lists name programs to install and commands that check a sign-in.
`setup` shows them first.

## Internal FAQ

**Why build this at all, when `mise` does most of it?** The research said: do not build it as first described (T1). The operator then chose the thin layer
(ruling 1). What is built is what no tool that was read does: one answer for one repository, the sign-ins, the refusal of trust settings, the comparison with pixi's programs,
and the one archive.

**What if `mise` adds these?** Then the product gets smaller. The lists stay, and one module changes. That would be a good end.

**Is there demand?** Nobody measured any. Similar small tools have between 0 and 9 stars (T1). The product is built for one person's computers and one
estate's repositories. A stranger's use is a wish.

**Is one archive the best design?** It is not the strongest one. Files locked one by one in a private Git repository keep a history for each and can be merged. The
operator asked for one archive that is easy to move and to understand. pyforge-machine-setup:AD-10 catches the case that one archive handles worst, two computers that both changed.

**What does it cost to keep?** Three systems, five programs below it that change, and two tables about harnesses that change often. The tables are the
real cost. A table that is 180 days old says so.

**What is the riskiest claim?** "The same on Windows." Nothing has run on Windows yet. The first epic is four trials, and each has its question for the operator if it fails.

**What would make an outsider angry?** A shell that does not open, a key in the wrong place, or a program removed. INV-14, E04-L04 and INV-8 exist for these
three, and each is a priority 0 test.

**Why not publish the first release?** The operator said "nowhere for now". It also means that a fault meets one person who can repair it.

**Which claim did this page have to give up?** An earlier wording said that an agent *cannot* read a key. That is false, and it now says what the
product does and what it cannot do.

## Verdict

The promise holds for the person with several computers and one repository. It holds for a stranger only after release Share, and only if the lists of a second
repository are easy to write.

**Stop rules.** The operator is asked whether to go on when one of these is true.

1. The Engine trial fails on Windows, or passes only with a program that conda-forge does not have.
2. After release Match, the rehearsal on the second computer took more of the person's time than the guide by hand.
3. Before release Share, `mise` or `pixi` does two of the five things that the product adds.

## Open questions

1. Would a person who shares a repository with others ever want one archive for a team? Nothing here supports it, and nothing should without a design of its own.
2. Does "ready" need a last step that runs the repository's own first test? Left to each repository as a `[[step]]` with a check.

## Assumptions

- The person can keep a sheet of paper safe.
- A repository's lists stay short enough to read: under about 60 rows.

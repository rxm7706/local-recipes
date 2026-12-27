---
title: "Press release and hard questions: pyforge-machine-setup"
template: prfaq
version: 1.1.1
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

**One command says what a computer lacks for a repository, and three more put it right**

*On Ubuntu, macOS and Windows 11, with bash, git, GitHub's tool and Python from one source, and with private files that travel locked*

A repository carries its code. It does not carry what a computer needs around it: programs at the right version, settings in the home
folder, a few files with keys, and sign-ins. People who work from several computers set each one up from memory, and find the difference
when something fails.

With `pyforge-machine-setup`, a repository writes those needs down in one file. Install pixi, run one line, and it names what this computer lacks. Run `setup`,
read what it would change, and say yes. The private files come from one locked file that a passphrase opens on any of your computers, and that a printed code
opens if you forget the passphrase. The sign-ins and a few steps stay yours, and it lists them. When you change something on one computer, the check there says so.

It adds lines to your start-up files and replaces none of them. It keeps a copy of all that it changes. It never carries the settings that make a coding agent
trust a folder or stop asking, because those are a decision for each computer.

Coding agents get a skill. An agent can say what is missing and which command you should run. The product shows it no key and refuses a write that it can tell a coding agent started.

It is a thin layer over tools that people already use: pixi for programs from conda-forge, `mise` for the rest and for settings, and the open
`age` format for the lock. If the product disappears, the lists are plain text, and the `age` program opens the archive.

## Customer FAQ

**What do I install by hand?** pixi. On a Mac also Homebrew, when the repository's file takes a program from it. In release Match also a clone of the repository, for which pixi brings git.

**Which computers does it run on?** Ubuntu 24.04 and 26.04 on x86-64, macOS 15 and later on Apple silicon, and Windows 11 on x86-64. On another Linux it brings pixi's programs only.

**What runs on my computer when I type `check`?** The product, pixi and `mise` to list programs, git to ask whether a file is ignored, your own shells to see what they find, and the checks of sign-ins and steps that the repository's
file names. It writes nothing itself.

**Does anything leave my computer?** The product sends nothing. pixi and `mise` download programs, and a sign-in check asks its own service. You move the archive yourself.

**Will my other computers tell me that they are behind?** Not in the first release. Each one says when it last restored an archive. It cannot see that a newer one exists until a later release can look in the place where you keep it.

**Why not a container, a dotfiles manager or a shell script?** A container holds a project's programs, and not your sign-ins or the programs on your desktop. A dotfiles manager carries files, and does not say what one repository needs. A
shell script does it once, and does not tell you what changed since. If one of them is enough for you, use it.

**Does it work without a passphrase manager?** Yes. The passphrase is eight words that the product makes. Keep the recovery code on paper.

**Can I choose my own passphrase?** Not in the first release. Anyone who gets the file can try phrases for as long as they like, and people choose
phrases that can be guessed.

**What if I lose both?** The archive cannot be opened, by you or by anyone. Your files are still on your computers. Start a new archive from one of them.

**What if I lose a computer?** Whoever has it may read the files on it, unless its disk is encrypted. Replace the keys. Release Share gives you the list.
Old copies of the archive still open with the old passphrase.

**Will it break my shell?** It adds a few lines to the top and the end of each start-up file. They are written so that a new terminal opens even when pixi's bash is gone, and each release is tested for that.

**How do I undo it?** The README says how to take its lines out again on each system. It keeps the first copy of every file that it changed. It does not remove the programs that it installed; `pixi global uninstall` and your system's installer do.

**Does it change my login shell?** On macOS you run that one command yourself. On Ubuntu bash is the login shell already. Windows has none; its terminal gets a
default profile.

**Why does it want bash, git, gh and Python from pixi, when my system has them?** Each system ships its own versions, and they differ. The system keeps its copies. On Windows bash comes inside the package `git`, so its version can differ from the one on the other two.

**Is a green check a promise?** It says that all it could judge is as listed, and it counts apart what it could not: a step that no command can check and a program that is not required. It does not say that the list is complete, that a build passes or
that no newer archive exists.

**Can my agent read my keys?** The product shows it none. But an agent that runs as you can open any file that you can. No tool of this kind can stop that. Use
the harness's own limits, or a separate account.

**Is my archive private if its address leaks?** Its content is. Its size, its date and the fact that it exists are not.

**Do I have to trust the repository?** As much as when you run its code. Its lists name programs to install, which `setup` shows first, and commands that check a sign-in or a step, which `check` runs at once. Do not run it in a
repository that you would not build.

## Internal FAQ

**Why build this at all, when `mise` does most of it?** The research said: do not build it as first described (T1). The operator then chose the thin layer
(ruling 1). What is built is what no tool that was read does: one answer for one repository, the sign-ins, the refusal of trust settings, the comparison with pixi's programs,
and the one archive.

**What if `mise` adds these?** Then the product gets smaller. The lists stay, and one module changes. That would be a good end.

**Is there demand?** Nobody measured any. Similar small tools have between 0 and 9 stars (T1). The product is built for one person's computers and one
estate's repositories. A stranger's use is a wish.

**Is one archive the best design?** It is not the strongest one. Files locked one by one in a private Git repository keep a history for each and can be merged. The
operator asked for one archive that is easy to move and to understand. pyforge-machine-setup:AD-10 catches the case that one archive handles worst, two computers that both changed: the second must restore before it may save.

**What does it cost to keep?** Three systems, five programs below it that change, and two tables about harnesses that change often. The tables are the
real cost. A table that is 180 days old says so.

**What is the riskiest claim?** "The same on Windows." Nothing has run on Windows yet. The first epic is four trials, and each has its question for the operator if it fails.

**What would make an outsider angry?** A shell that does not open, a key in the wrong place, or a program removed. INV-14, E04-L04 and INV-8 exist for these
three, and each is a priority 0 test.

**Why not publish the first release?** The operator said "nowhere for now". It also means that a fault meets one person who can repair it.

**Which claims did this page have to give up?** That an agent *cannot* read a key, which is false. That a second command makes a computer ready: private files, sign-ins and a person's steps stay. That bash is the same on Windows. That it takes no write
from an agent: one that opens a terminal of its own and hides its marker gets past, and the README says so.

## Verdict

The promise can hold for the person with several computers and one repository. Nothing is built, and nothing of it has run on macOS or Windows. It can hold for a stranger only after release Share, and only if the lists of a second
repository are easy to write.

**Stop rules.** The operator is asked whether to go on when one of these is true.

1. One of the four trials fails on a system, and the way around needs a program that conda-forge does not have, or leaves that system out.
2. After release Match, the rehearsal on the second computer took more of the person's time than the guide by hand. The guide is timed once before the build, on the same system (test design, *Execution*).
3. Before release Share, `mise` or `pixi` does two of the things that the product adds (PRD, *Problem and users*).

## Open questions

1. Would a person who shares a repository with others ever want one archive for a team? Nothing here supports it, and nothing should without a design of its own.
2. Does "ready" need a last step that runs the repository's own first test? Left to each repository as a `[[step]]` with a check.

## Assumptions

- The person can keep a sheet of paper safe.
- A repository's lists stay short enough to read: under about 60 rows.

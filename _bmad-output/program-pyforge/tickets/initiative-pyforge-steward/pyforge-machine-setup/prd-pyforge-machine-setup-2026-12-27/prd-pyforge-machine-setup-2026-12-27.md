---
title: "A computer that is ready to work on a repository, on Windows, macOS or Linux"
template: prd
label: "Initiative PRD"
version: 1.1.1
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - docs/dreams/pyforge-machine-setup.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25 on the product pattern; the entry of 2026-12-27 on a new machine)"
  - docs/how-to/plan-and-build-a-pyforge-product.md
  - docs/how-to/set-up-macos-windows-or-linux.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t1-field.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t2-shells-and-systems.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t3-private-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t4-harness-settings.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t5-pixi-delivery.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t6-estate-prior-art.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md
---

# A computer that is ready to work on a repository, on Windows, macOS or Linux

`pyforge-machine-setup` is the working name of the product, its package and its command. The operator confirms it with this plan
(the Dream's open question 1). This document says "the product".

**What to read, and what to skip.**

| Who reads | Read | Skip |
|---|---|---|
| Anyone, first (about ten minutes) | [Problem and users](#problem-and-users), the releases in [Scope](#scope-and-non-goals), [Never](#never), [Journeys](#journeys) | The rest |
| The operator | The same, then [Deferred decisions and risks](#deferred-decisions-and-risks) and [Assumptions](#assumptions) | The numbered lines in the epic map |
| Whoever designs, slices or builds | [Invariants](#invariants), [The lists](#the-lists), [The archive](#the-archive), and the epic in hand | Every other epic's numbered lines |

## Table of Contents

- [Problem and users](#problem-and-users)
- [OKRs](#okrs)
- [Scope and non-goals](#scope-and-non-goals)
- [Invariants](#invariants)
- [The lists](#the-lists)
- [The archive](#the-archive)
- [Journeys](#journeys)
- [Capabilities Matrix](#capabilities-matrix)
- [Epic map](#epic-map)
- [Alternatives considered](#alternatives-considered)
- [Deferred decisions and risks](#deferred-decisions-and-risks)
- [Assumptions](#assumptions)

## Problem and users

**For** the people who will design this, slice it into tickets and build it. It builds on the Dream,
[Any computer is ready to work on a repository after one command](../../../../../../docs/dreams/pyforge-machine-setup.md), its four
rulings of 2026-12-27, and seven research files.

**The problem.** A person works on one repository from several computers with different systems. Each computer was set up from
memory. A repository's commits carry its code and not what a computer needs around it: programs at a version, settings in the
home folder, files with keys, and sign-ins. Nothing lists these. So one computer behaves differently from another, and nobody
knows until something fails.

**What was measured** on one Linux machine on 2026-12-27 (the Dream, *What is real*):

- The system's git and Python were older than the ones the repository's lock holds (steward's Dream, entry of 2026-12-27), and a
  program's shell found the system's.

The first archive, made by hand, also showed what goes wrong without such a tool: a sign-in that ended with nobody told, settings that carry trust along, and a second copy of a private file where git would
show it.

**Who it is for.**

| User | What they need | First met in |
|---|---|---|
| **The person with several computers.** Works alone on a repository from Ubuntu, macOS and Windows 11 | Each computer ready after one command, and told when one drifts | Release Match |
| **The coding agent on that computer.** Any harness that loads a skill | To say what is missing and what to run, without reading a key | Release Match |
| **The keeper of a repository.** Writes what its computers need | One file of lists, checked, that holds no value | Release Match for this repository; release Share for another |
| **The person who joins a repository** | To go from an empty computer to a first green check, with no private file of anyone else | Release Share |

**What it is.** A command line program in one small package, a file of lists in each repository, one locked archive, and a skill. It is
a thin layer (ruling 1): `pixi` brings programs from conda-forge, `mise` brings the others and writes settings, and the `age` file format
locks the archive. The product adds what no tool that was read does as a whole (T1, *What nobody does*):

- one answer to "is this computer ready for this repository", across programs, settings, private files and sign-ins;
- the names of trust and permission settings that must not travel, and a refusal to carry them;
- a comparison of a computer with the programs a repository's list names, which `pixi global` lacks;
- an agent that can check everything and is shown no value.

An archive of private files under one passphrase is not new: `yadm` has one (T1). Here it is held to a repository's list.

**What the words do not promise.** "Ready" means that everything on the list is there. It does not mean that a build passes. "Locked" means
that someone who holds the archive and neither secret can read no content. It says nothing about a program that already runs as the
person on that computer: it can read what the person can. *Private value* in this document means the content of a private file. The passphrase and the
recovery code are shown to the person once, and stay in that terminal's history until it is closed.

**Why now.** The person's next computers are about to be set up. `mise` made its setup commands stable in July 2026 and has installed
Windows programs since September (T1). Before that, the thin layer was not possible.

## OKRs

Every figure under *Today* is measured or says that it is not. The bands are the lead's estimates.

**Objective 1. A computer is ready in an hour of a person's time, and stays like the others.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to ready | Minutes of a person's attention, from pixi installed to `check` ending at 0, on a second computer | Not measured; the first archive has run on no second computer | 60 | 30 | 15 | A clock in the rehearsal on each system, each release | E01, E03, E06 |
| **OKR-2** Steps by hand | Steps that the lists leave to a person, on the system that needs most | Not counted | 12 | 8 | 5 | Count of `[[step]]` and `[[account]]` rows, each release | E02, E03 |
| **OKR-3** Same tools | Share of the listed ways to start a shell that find the four programs first, on each system | 1 of the 3 ways tried on one Linux machine | 100% of the ways that E04 marks as held | The same | The same, and no way that is only told finds another copy | The shell test on the three systems, each release | E04 |

**Objective 2. A difference is told, not discovered.**

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-4** Drift found first by a person | Differences between computers that a person met before `check` named them, in three months | Not counted; four were found on 2026-12-27 while the first archive was made | 2 | 1 | 0 | A tally kept by hand | E02, E05 |
| **OKR-5** Repositories | Repositories whose computers are held by their own lists, six months after release Share | 0 | 2 | 3 | 5 | Count of lists files that `check` accepts | E08, E09 |

**Counter-metrics.** Each counts a wrong way to reach the figure beside it.

| For | What is counted | Target |
|---|---|---|
| OKR-1 | Commands that a person typed and the product did not name | 0 |
| OKR-2 | Steps that were dropped from the lists and are still needed | 0 |
| OKR-4 | Rows loosened to `required = false`, and `check` runs that ended at 3 because something could not be judged | Watched |
| All | Private values shown on a screen, in a log or in an agent's transcript | 0 |

While one person is the only user, OKR-1 to OKR-4 are read as findings and OKR-5 waits.

## Scope and non-goals

**What the pattern fixes.** The code stands in one movable folder, `src/domains/pyforge-machine-setup/`, until the root of record moves. It
imports nothing of the estate. It is released from that folder, on its own tag (steward's Constraints, the product pattern).

**The releases.** Each is usable alone.

| Release | A person can | Epics |
|---|---|---|
| **Match** (first) | set up, check, save and restore each of their computers for this repository, on Ubuntu, macOS and Windows; an agent can check | E01 to E07 |
| **Share** | use it for a second repository, get it without a checkout, and recover from a lost computer | E08, E09, E10 |
| **Watch** | see all computers on one page, and let the product fetch and store the archive | E11, E12 |

Release Match is locked when the operator approves its Stories. Release Match is published nowhere (ruling 4): it runs from a checkout of
this repository, which is public and can be cloned before any sign-in.

### Never

- It never sends a private file, a name of a computer or usage data anywhere.
- It never carries a browser sign-in, a folder trust, a permission rule or a switched-off safety prompt.
- It never replaces a start-up file, and never removes a program or a line that a person wrote.
- It never writes to the registry of Windows, and never asks for an administrator's password.
- It never writes on an agent's word.
- It is no password manager, no manager of dotfiles in general and no tool for a fleet of computers.
- It does not keep computers in step by itself. A person starts each save and each setup.
- It does not install graphics drivers, model servers or a private container image.

### Beside what already exists

| Exists | What it does | What the product does instead of repeating it |
|---|---|---|
| `steward init` (T6) | Says what one computer lacks for each kind of work in this repository | Nothing until release Match is done; then one row of `steward init` runs the product's `check` (steward's own Story, after the release) |
| Epic 211 | One checkout that works on three systems, and a guide | The product writes what the guide asks a person to write. The two share one file of programs |
| `docs/governance/machine-baseline.toml` | What a harness's settings must not allow, for this repository | The product holds its own dated table of trust keys. It reads no file of the estate |
| `steward keys` | Encrypts single files on Linux and macOS | Nothing; the product does not use it |
| The operator's first archive | A trial by hand | Release Match replaces it. Story 220.3 adds to the guide that each copy of it is then deleted. The private page that names the operator's computers (word 14) becomes a `[[private]]` row of this repository (Story 220.2) |

### Supported

| System | Versions | Proved on |
|---|---|---|
| Ubuntu, x86-64 | 24.04 and 26.04 | GitHub's `ubuntu-24.04` and `ubuntu-latest`, and one computer by hand |
| macOS, Apple silicon | 15 and later | GitHub's `macos-latest`, and one computer by hand |
| Windows 11, x86-64 | 24H2 and later | GitHub's `windows-latest`, which is Windows Server 2025; Windows 11 itself only by one computer by hand |

A Linux that is not Ubuntu runs `check`, and `setup` there installs only pixi's programs. The Linux subsystem of Windows counts as Ubuntu. Other
systems are refused by name.

## Invariants

Each rule passes or fails. The check after each rule is how a machine or a person decides. The bracket after a title says where the
rule comes from; "proposed" means this document.

- **INV-1 — Stands alone** (the pattern): The product's folder shall import nothing of the estate and read nothing outside itself to
  build or to run its tests. *Check: the folder alone is copied to an empty place, built, installed into a clean environment, and every test
  lane passes there.*
- **INV-2 — Thin** (ruling 1): The product shall install programs and write settings only through `pixi` and `mise`. *Check: a scan of the
  package finds no download, and no call of `apt`, `brew`, `winget` or another installer. The programs that it starts are a closed list: `pixi` and `mise`; git's
  reading commands that say where the main checkout is and whether git ignores or tracks a file; the checks of accounts and steps; and the shells that it tests.* It writes by itself
  only whole files that are its own business: private files and their copies, its state, the archive, its start-up files with the link to bash, the terminal's profile file, and its skill.
- **INV-3 — Looking changes nothing** (the Dream, the lead's proposal): `check`, and `setup` without a yes, shall themselves change no file outside a temporary folder that
  they remove. *Check: the names, sizes, times and contents of the whole trial home are the same before and after each command.* The stated limit: `check`
  starts the person's own shells and the listed checks, and those programs may write.
- **INV-4 — A person writes** (the Dream, the lead's proposal): IF a command would write and no person is at its terminal, THEN it shall refuse before it
  reads a secret. *Check: `setup --apply`, `save` and `restore`, each started without a terminal and each started with a known harness's
  marker in the environment, exit 2, write nothing and ask for nothing.* The stated limit: an agent that opens a terminal of its own and hides
  its marker gets past this.
- **INV-5 — No value shown** (the Dream, the lead's proposal): The product shall put no private value on a screen, in a log, in an argument or in the
  environment of another program. *Check: private files, and settings files that hold a key of another program, hold marker values; no output, error, state file, argument list or environment of any
  command and of any program it starts holds one, in clear or in a common encoding.*
- **INV-6 — Nothing sent** (proposed): The product shall open no connection of its own. *Check: `check`, `save` and `restore` run in a sandbox with no
  network and end as they do outside it, apart from two: a `cask` row and an account with `reach` say that they could not judge, and an account without `reach` says that it is signed out or cannot be reached. `mise` asks the network for
  a `cask` row; `setup --apply` runs `pixi` and `mise`, which download.*
- **INV-7 — Trust never travels** (the Dream, the lead's proposal): The product shall neither save, restore nor write a setting that grants trust or removes a
  prompt. *Check: for each harness file of the package's dated table, a row that carries the file whole is refused; for each key of the table, a row
  that names it is refused, and an archive that was made by hand to hold it is refused at restore. A `line` for a harness file of the table is refused, and so is a `line` anywhere that holds one of the table's command
  options that stop a harness from asking.* The stated limit: an option that the table does not know is not found.
- **INV-8 — Never in clear** (ruling 2): The product shall write private content only into its own place, into the new file that becomes it
  (E06-L02), into the locked archive, or into the folder of copies. *Check: a sandbox records every file that the command and its children write; no other path
  receives a marker value, also when the command is stopped half-way, and git would show none of these paths.*
- **INV-9 — Refuse before the first write** (the shared page): The product shall find every reason to refuse before it changes a
  file. *Check: for each code of the kind `refused`, a trial home with ten other changes waiting is unchanged after the refusal.* A write or an installer that
  fails later has a kind of its own, `failed`, and says what was done.
- **INV-10 — Twice is once** (the Dream, the lead's proposal): WHEN a command that wrote runs again with nothing changed, it shall write nothing and end at 0.
  *Check: `setup --apply`, `restore` and `save` twice; the second run changes no file, its own state included, and says so.*
- **INV-11 — A way back** (the Dream, the lead's proposal): The product shall keep a copy of each file that it changes, outside every checkout, that only the
  person can read. *Check: after each write, the copy holds the bytes from before; a folder that the product makes is `0700`, or has a private access list
  on Windows; the copy of a file's first change is still there after four more writing runs.* A copy of a private file keeps the old key until
  the person deletes it, and the product says where the copies are. A person who keeps the home folder itself in git does not see them there: the folder carries an ignore file of its own.
- **INV-12 — Same answer everywhere** (the Dream): The same state shall give the same codes and the same exit value on each system. *Check: one
  table of states and expected codes runs on the three systems.*
- **INV-13 — Lists hold no value** (the Dream, the lead's proposal): IF a list holds a secret, this computer's name or an absolute path of a person's home, THEN
  the product shall refuse the list. *Check: a fixture of each is refused with its row named, and the value is not printed.* The stated limit: a
  secret with no known shape and the name of another computer are not recognised.
- **INV-14 — Only adds** (the Dream, the lead's proposal): The product shall remove no program, no person's line and no private file, and shall never run
  `pixi global sync`. It removes only copies of its own (INV-11), and a named key of a private `settings` file that the archive's version no longer has. *Check: a trial home with programs, lines and files that the lists do not name still holds each after every command;
  a scan finds no call of `sync`, `uninstall` or `remove`.*
- **INV-15 — Licence** (the estate's rule for products): Every file of the package shall be under Apache-2.0, apart from the word list, which is
  MIT and carries its notice. *Check: a licence scan of the built
  package.* `mise` and `pyrage` are MIT, `pixi` and `age` BSD-3-Clause; the product calls or imports them and copies nothing from them.
- **INV-16 — Released from its folder** (the pattern, ruling 4): A release shall carry the tag `pyforge-machine-setup-YYYY.M.D` and hold nothing
  from outside the folder. Release Match shall be put on no channel. *Check: the built package's file list; no workflow of the folder holds a
  publishing step.*

## The lists

A repository says what its computers need in one TOML file. By default it is `machine-setup.toml` at the root; this repository keeps it at
`docs/governance/machine-setup.toml`, which Story 211.8 of steward starts. The file has `schema = 1`, five kinds of row and two single tables.

| Row | What it holds | Fields |
|---|---|---|
| `[repository]` | Whose lists these are | `name` |
| `[[program]]` | A program, and where each system gets it | `name`, `why`, `required`, `page`; `profiles` (optional: the repository's own words for the kinds of work that need it; the product shows them and judges nothing by them); and a table `from.linux`, `from.macos`, `from.windows` for each system that needs it |
| `from.<system>` | The source on that system | `source`, `package`, `version` (exact, or `any`), `commands` (the names to put on the path, each `name` or `name=program`) |
| `[[setting]]` | A setting that is not private | `name`, `file`, and one of `line` with `place`, or `merge` with keys and values; `systems`, `why` |
| `[[private]]` | A file that a computer needs and no commit carries | `name`, `file`, `kind` (`secret` or `settings`), `keys` (for `settings`), `systems`, `why` |
| `[[account]]` | A sign-in | `name`, `why`, `check` (a program and its arguments, no shell), `reach` (optional: a second command that ends at 0 when the service can be reached), `sign-in` (what a person does), `systems`, `required` |
| `[[step]]` | Something only a person can do | `name`, `why`, `do`, `systems`, `check` (optional) |
| `[shell]` | Which shell people and programs get | `default = "bash"` |

- **`source`** is `pixi`, `apt`, `brew`, `cask`, `winget`, or `person` with the page to download from. A system that is left out does not need the program. A `person` row needs `commands`, because `check` can only look whether they are found; a
  program that brings no command is a `[[step]]`.
- **`version`** may be exact for `pixi`, `apt` and `winget`. For `brew` and `cask` it must be `any`, because `mise` cannot install a named version from them; it
  skips the row and ends at 0 (tried 2026-12-27).
- **`commands`** is all that is put on the path. Without it pixi offers every program of a package, and on Windows the package `git` holds about 250. Two rows may name the
  same package of a system, as `git` and `bash` do on Windows; they must then name the same version, and share one environment.
- **A path** starts with `~/` for the home folder, or is relative to the main checkout, also when the command starts in another worktree of it. So a private file has one place on a computer. With `--lists`, the checkout is the one that holds that file; lists that
  lie in no checkout may use only paths from the home folder. Where a system keeps a file elsewhere, `file` is a table
  by system. The row's `name` is what an archive uses, so one row is one file on every system.
- **`keys`** names the only keys of a settings file that travel. A `settings` row without `keys` is refused, and so is one whose file is not JSON, JSON with comments or
  TOML. Git's own settings have a way for this: a listed line `[include]` points to a small private file that travels whole.
- **An environment variable** is a line in a start-up file: a `[[setting]]`, or, when its value is private, a line that loads a `[[private]]` file.
- **Not on the lists:** a value of a private file, a computer, a person.

**Known already.** The product carries two tables of its own, each with its date: the harness files and keys that never travel
(T4, section 3), and the start-up files of each system (T2). A repository cannot shorten either.

## The archive

One text file, so that any place that keeps text can hold it.

1. A first line: `pyforge-machine-setup archive 1`.
2. Three blocks in the `age` format with its text armour, in this order: the archive's key locked by the passphrase, the same key
   locked by the recovery code, and the content locked by the key.

**The lock**

- Each block uses `age`'s passphrase mode. **The key** is 256 random bits, written as 64 lower-case hexadecimal characters with no line end; those characters are the
  passphrase of the third block. The key belongs to a *line* of archives: each save goes on from the last one and keeps the first two blocks as they are.
- **The passphrase** is made by the product: eight words of the BIP 39 list, 88 bits. Its bytes are the words in lower case, joined by one hyphen. The person cannot choose
  their own in release Match, because a person's own phrase can be guessed offline by whoever holds the file.
- **The recovery code** is made by the product: 32 characters out of 32 signs, 160 bits, shown once, and typed back in part before the
  archive is written. Its bytes are eight groups of four in upper case, joined by one hyphen. What a person types may have spaces or another case; the product
  puts it into these forms.
- **What the lock promises.** An archive that was altered, or made by someone who never held one of the two secrets or the key, does not open. Whoever once held one can open every later archive of
  that line, and can make one that opens. So a person who fears that a secret was seen makes **a new lock**: a new key, a new passphrase and a new code (E05-L09). Old copies still open
  with the old secrets, so the keys inside must be replaced too. Each other computer has to restore the new archive before it saves again. It cannot know that by itself; the product says it when the new lock is made, and a computer that
  has used the new lock refuses an archive with the old one.
- **Without the product,** the `age` program opens it in three steps that the guide gives: the first block with the words gives the key, the third with the key gives a tar file, and `tar` unpacks it.
  This was tried on 2026-12-27 (T7).

**The content** is a tar file with a manifest. The manifest holds the format, the repository's name, the time, the system's kind, this save's id, the ids of all earlier saves of the line, a hash of each of the
first two blocks and of those that a new lock replaced, and for each file its row's name, its kind, the system it came from and its hash. A file name holds the date and the first part of the id, so two saves never share one.

**What each file becomes.** A computer remembers which archive it last used and a hash of what that archive held for each file; this is the *last agreed* version. Two rules follow, and no other text of this plan changes them.

*A save goes on only from the archive that this computer last used* (E05-L06). Any other one must be restored first. So a save never meets a conflict:

| The file | What the new archive holds |
|---|---|
| Its row does not name this system, or the lists no longer name it | What the last archive held, carried over and named, whatever is here |
| Listed for this system, and here as in the last archive | The same |
| Listed for this system, and here but different | This computer's version |
| Listed for this system, here, and not in the last archive | This computer's version |
| Listed for this system and missing here | What the last archive held, carried over and named |
| Listed for this system, neither here nor in the last archive | Nothing; it is named |

A file leaves the archive only by `--drop NAME`, and only when the lists no longer name it; otherwise the next save would bring it back. A row with a new `name` is a new file to the archive.

*A restore decides each file by one table* (E06-L05):

| Here | The archive holds the last agreed version | The archive holds another version |
|---|---|---|
| The same as in the archive | Nothing to do | Nothing to do |
| The last agreed version | Nothing to do | Writes the archive's |
| Changed | Left; named as changed since the last save | **Conflict** |
| Missing | Writes the archive's | Writes the archive's |

A file whose row does not name this system, or that the lists do not name, is not written, and is named. For a `settings` file the version is the named keys: a named key that the archive's version lacks is taken out here, after the copy, so
that a key which was withdrawn does not come back with the next save.

There is no last agreed version when this computer has no usable record, when the last archive used here did not hold the file, when the archive does not follow the one last used here (two computers saved from the same one), and with `--older`. Then each file that is here and differs is a conflict. One conflict stops the
whole restore before its first write, until the person has chosen for each: `--keep here NAME` leaves the file, and `--keep archive NAME` writes the archive's after a copy. After a restore the last agreed version of every file is the archive's, also for a file that was
kept; `check` then names it as changed, and the next save takes it.

## Journeys

**A new computer.** Ana installs pixi on an empty Mac and clones the repository with pixi's git. Ana runs `check`: eleven programs, four
settings and six private files are missing, three accounts are signed out, and one step is Ana's own. `setup` shows a preview; Ana runs it
again with `--apply`. Then Ana downloads the archive from where it is kept, runs `restore`, and types eight words. Three sign-ins later,
`check` ends at 0.

**A change on one computer.** Ana replaces a token on Linux. `check` there says that one private file changed since the last save. Ana runs
`save` with the last archive and moves the new one to its place. On Windows, `check` says that the last restore is nine days old. It
cannot see whether a newer archive exists, and says so. So Ana's own habit, not the product, brings the change to Windows in release Match.

**An agent.** Ana's agent finds that a build fails on `gh`. The skill tells it to run `check --json`. It reads `signed-out` for GitHub and
answers with the command that Ana runs. Asked to "just restore the files", it answers that a person does that.

**Two computers changed.** Ana changed the same settings file on two computers, and saved on the first. On the second, `save` says that this archive is newer than the last one used here, and to
restore it first. `restore` names the file that changed on both, with both times, and writes nothing until Ana says which one to keep. Then `save` goes on.

**A forgotten passphrase.** Ana takes the printed code from its place and runs `restore --recovery`, and then `save ARCHIVE --recovery --new-lock`, which keeps every file and makes a new
passphrase and a new code.

## Capabilities Matrix

| Capability | Release | Epic | OKRs | Command |
|---|---|---|---|---|
| MCHSTP-CAP-1 Start from pixi alone | Match | E01 | OKR-1 | all |
| MCHSTP-CAP-2 Say what is missing | Match | E02 | OKR-2, OKR-4 | `check` |
| MCHSTP-CAP-3 Put programs and settings in place | Match | E03 | OKR-1, OKR-2 | `setup` |
| MCHSTP-CAP-4 The same shell for people and programs | Match | E04 | OKR-3 | `setup`, `check` |
| MCHSTP-CAP-5 Save the private files | Match | E05 | OKR-4 | `save` |
| MCHSTP-CAP-6 Restore them | Match | E06 | OKR-1 | `restore` |
| MCHSTP-CAP-7 An agent checks, a person writes | Match | E07 | counter-metric on values | skill |
| MCHSTP-CAP-8 A second repository | Share | E08 | OKR-5 | `new` |
| MCHSTP-CAP-9 Without a checkout | Share | E09 | OKR-5 | none |
| MCHSTP-CAP-10 After a lost computer | Share | E10 | none | `lost` |
| MCHSTP-CAP-11 All computers on one page | Watch | E11 | OKR-4 | `page` |
| MCHSTP-CAP-12 Fetch and store the archive | Watch | E12 | OKR-1 | `save`, `restore` |

The names of commands of later releases are placeholders.

## Epic map

The numbered lines bind. A line is cited as `E05-L02`.

### E01: Start on a computer that has only pixi

**Capabilities:** MCHSTP-CAP-1. **Moves:** OKR-1. **Needs:** nothing. **Release:** Match.

**Delivers:** the folder with its own package, lock and tests; the command and its ways to end; the reader of the lists; the security address; the
README.

**Done when:** on a computer with pixi and a checkout, one line starts the product, and a wrong list is refused by row.

1. WHEN a person runs the line that the README gives, on a computer whose only added program is pixi, the product shall start. *Check: a
   job on each system with an emptied path that holds pixi and the system's folders.*
2. The product shall read the lists of schema 1 and refuse an unknown schema, key, source, system or kind, with the row's name and line. *Check:
   a fixture for each refusal; exit 2 and code `list-wrong`.*
3. IF there is no lists file where it looked, THEN the product shall say where it looked and how to name one. *Check: code
   `lists-missing`, exit 2.*
4. The product shall end each command with one of five values: 0 as listed or done, 1 differs, 2 refused or failed, 3 could not judge, 130 stopped. *Check: the design system's
   table of endings against values, on the three systems.*
5. The product shall give each finding a code of a closed list, what it is about, and the next step, as text and as JSON. *Check: every code has a
   fixture, and a code outside the list fails a test.*
6. The product shall escape control characters of any text that comes from outside it, and print UTF-8 on each system. *Check: fixtures with an escape
   sequence, NUL and invalid UTF-8.*
7. The product shall find its own programs, `pixi` apart, in its own environment and never on the person's path. *Check: a planted `mise` first on the
   path is not started.*
8. The product shall end a run that is stopped, that loses its reader, that finds the disk full or that meets a fault of its own with the design system's words and value, and never with
   Python's own error text. *Check: a fault is thrown at the edge of each module, with a marker value in its message.*
9. The README shall name each key of the lists, what a green check leaves out, what the product cannot protect, and the way back. *Check: a test fails with any of
   these taken out.*

### E02: Say what a computer lacks

**Capabilities:** MCHSTP-CAP-2. **Moves:** OKR-2, OKR-4. **Needs:** E01. **Release:** Match.

**Delivers:** `check`, over programs, settings, private files, accounts and steps.

**Done when:** each kind of difference that a person can make by hand is named, and an unchanged computer gives 0.

1. `check` shall name each listed program that is missing, has another version, or is not the copy that the person's shell finds first. *Check:
   codes `program-missing`, `program-other-version` and `program-not-first`, each on a trial home.*
2. `check` shall judge the computer and not the environment that started it. *Check: started through `pixi run`, with a system copy first on the
   person's own path, it still names that copy.*
3. `check` shall name each setting that is missing or different, by file and key, without its value. *Check: codes `setting-missing` and
   `setting-differs`; the found value appears in no output.*
4. `check` shall name each private file that is missing, that differs from the last archive used here, or that others can read. *Check: codes
   `private-missing`, `private-changed` and `private-exposed`; a file in a checkout that git tracks or does not ignore is `private-exposed`.*
5. `check` shall run each account's own check and name the ones that are signed out, without that program's output. *Check: code `signed-out`;
   `account-unknown` when the program is missing, slower than 20 seconds, or when the row's `reach` fails too. `gh` ends in the same way signed out and offline (tried 2026-12-27), so a
   row without `reach` says that it is one of the two.*
6. `check` shall list each step that is a person's, as open, done, or not checkable. *Check: codes `step-open` and `step-yours`.*
7. IF something could not be judged and nothing differs, THEN `check` shall end at 3 and never at 0. *Check: each way of not judging has a fixture
   that ends at 3; private files with no usable record of an archive are one, code `private-unknown`.* Five things are only noted, and the last line counts them apart: a step
   that has no check, a row with `required = false`, an old table, a private file that the lists do not name, and a way to start a program that is marked "told" in E04. *Check: a computer with
   each of the five and no difference ends at 0 and names them.*
8. `check` shall say when this computer was last saved or restored, and that it cannot see a newer archive. *Check: the last line of each
   run.*

### E03: Put the programs and settings in place

**Capabilities:** MCHSTP-CAP-3. **Moves:** OKR-1, OKR-2. **Needs:** E02. **Release:** Match.

**Delivers:** `setup`, its preview, and `--apply`.

**Done when:** a trial home on each system goes from empty to a check that names only private files, accounts and steps.

1. `setup` shall show each change it would make, and change nothing. *Check: the preview names each program with its source and each file with
   its lines; INV-3.*
2. WHEN a person runs `setup --apply` and says yes, the product shall make the changes that the preview named, and no other. *Check: the set of
   changed paths equals the preview's.*
3. The product shall install each program from the source its list names, at the version its list names, and put only the listed commands on the path. *Check: `check` names no listed
   program afterwards, on each system, for one program of each source that a runner can install.*
4. The product shall change a settings file by line or by key, and leave every other line, key, comment and the line endings as they were. *Check: fixtures
   with comments, with Windows line endings, and with a link in place of the file.*
5. IF a settings file cannot be read as its kind, THEN the product shall refuse before it changes any file, and name that file. *Check: code
   `file-unreadable`; the trial of 2026-12-27, where the tool below wrote some files and then stopped (T7), is the fixture.*
6. IF an installer needs an administrator, THEN the product shall say so in the preview and let that installer ask. *Check: the preview marks the
   row; the product itself never asks for or passes a password.*
7. WHEN `setup --apply` ends, the product shall list the steps and sign-ins that are left, in the order to do them, the first being to open a new terminal. *Check: the list equals what
   `check` then names.*
8. IF one program cannot be installed, THEN `setup --apply` shall go on with the others, name it, and end at 2. *Check: code `tool-failed`; code `source-missing` where the installer itself is not there, such as Homebrew on a new Mac; programs from conda-forge
   come first, then settings and start-up lines, then the system's installers; a run that was stopped is finished by the next one.*
9. IF pixi already offers a listed command from another environment, holds more in the environment of that name, or has a file there that a person wrote, THEN `setup` shall refuse. *Check: code
   `name-taken`, a fixture for each of the three; an older or newer version of the same program is changed, and the preview says from what to what.*

### E04: Give people and programs the same shell

**Capabilities:** MCHSTP-CAP-4. **Moves:** OKR-3. **Needs:** E03. **Release:** Match.

**Delivers:** the marked lines for each system's start-up files, bash as the default shell, and the check of each way to start a shell.

**Done when:** on each system, every listed way to start bash finds the four programs in pixi's folders.

**The ways to start a shell.** "Held" means that a line below binds it; "told" means that no start-up file reaches it, so `check` names it as a note and counts it apart (`start-told`); "out" means that no start-up file is read, and the README says so.

| Start | Ubuntu | macOS | Windows |
|---|---|---|---|
| A new terminal window, also in an editor | Held | Held | Held, by the terminal's profile |
| A login: `ssh`, a console, `bash -l` | Held | Held | Held |
| A program's `bash -lc` and `bash -ic` | Held | Held | Held |
| zsh, as a login and not | None | Held | None |
| A program started from the desktop | Held, through the session | Told | Told |
| PowerShell and `cmd` | None | None | Told |
| Plain `bash -c`, a scheduled job, a service, a git hook | Out | Out | Out |


1. WHERE the lists ask for bash, `setup` shall put the lines that find pixi's programs first into each start-up file that the system reads. *Check: a
   terminal, a login, `bash -lc` and `bash -ic`, each started from an emptied environment, find bash, git, gh and Python there.*
2. The same lines shall leave the programs of an active pixi environment or Python virtual environment first. An environment that conda itself activates is not told apart, and the README says so. *Check: a login shell inside `pixi run` finds the
   environment's Python and keeps `CONDA_PREFIX`.*
3. `setup` shall make bash the default: on macOS by the command that a person runs, on Windows by the terminal's default profile, and on Ubuntu by
   leaving it. *Check: the row is `ok` after it, and `shell-not-default` before.*
4. IF pixi's bash is missing or does not start, THEN a new terminal shall still open, with the system's shell. *Check: each start with the
   program removed and with it broken, on Windows by the profile's own command, which then gives `cmd`.*
5. `check` shall start each listed kind of shell and name each one that finds another copy first. *Check: code `shell-other-program`, with a planted
   copy for each kind. Where the product's lines are there and a later line of the person's still puts another copy first, the code is `lines-undone`, which names the file for the person, because `setup` has nothing to add.*
6. The lines shall survive a file that returns early, a file that calls another in a loop, and a second run. *Check: the fixtures of the guide's
   test (T7).*
7. The product shall say for each system how to go back. *Check: following it takes out the product's lines and leaves the person's; on a file that nobody changed since, the result is the file from before, byte
   for byte, also after four more writing runs.*

### E05: Save the private files in one locked archive

**Capabilities:** MCHSTP-CAP-5. **Moves:** OKR-4. **Needs:** E02. **Release:** Match.

**Delivers:** `save`, the lock, and the rules for what may travel.

**Done when:** a save on one system makes a file that opens with either secret and holds what the lists name.

1. WHEN a person runs `save --first`, the product shall make a key, a passphrase and a recovery code, show both secrets once, and write the archive only after
   the person typed part of each back. *Check: stopped before that, no archive exists. On a computer that has a line already, it says first which files of the last archive are not here.*
2. WHEN a person runs `save` with the last archive, the product shall keep its key and both secrets, and write a new file. *Check: both old
   secrets open the new file; no existing file is written over.*
3. The product shall make the new archive by the first table of [The archive](#the-archive), and name each file that it carried over or lacks. *Check: one fixture for each row
   of that table; the manifest of the new archive equals the old one's with the changes named.*
4. The product shall save only the named keys of a `settings` file, with the home folder's path written as a marker. *Check: another key does not
   travel; a path in a value comes back as the other computer's home.*
5. IF a row would carry trust or a switched-off prompt, THEN `save` shall refuse and name it. *Check: code `trust-key`, for each file and key of the
   table.*
6. IF the archive is not the last one used on this computer, THEN `save` shall refuse and say to restore it first. *Check: code `restore-first`, for a newer archive, an older one, one that another
   computer made from the same archive, and a computer with no record.*
7. IF the place for the new file lies in a git work tree, THEN `save` shall refuse. *Check: code `place-public`.*
8. WHEN a save ends, the product shall say where the file is, and that moving it is the person's step. *Check: the last lines of the run.*
9. WHERE the person adds `--new-lock`, `save` shall make a new key, passphrase and recovery code, keep every file, and say that old copies still open with the old secrets and that each other computer restores this file before it saves. *Check: neither old secret opens
   the new file; it works with the passphrase and with the recovery code.*
10. The product shall write the archive under another name, open it again with its key, and only then give it its name. *Check: a full disk and a stop at each step leave no file with an archive's
    name that does not open.*

### E06: Restore the private files on the next computer

**Capabilities:** MCHSTP-CAP-6. **Moves:** OKR-1. **Needs:** E05. **Release:** Match.

**Delivers:** `restore`.

**Done when:** an archive made on one system restores on the other two, and a second restore changes nothing.

1. WHEN a person runs `restore` with an archive and its passphrase, the product shall show the archive's date and system and what it would write, and write on a yes. *Check: each file has the
   manifest's hash, or for `settings` the named keys.*
2. The product shall write each private file so that only the person can read it, on each system, whole or not at all. *Check: the file is `0600`; a folder that the product makes is `0700`, and one that was there keeps its
   rights; on Windows the access list names the person, the system and its administrators only. The new file is closed from its first byte. It is made beside the old one under one fixed name; for a place in a checkout it
   is made in git's own folder, which no commit can hold.*
3. IF an archive is altered, cut short, forged or locked by another secret, THEN `restore` shall refuse and write nothing. *Check: code `archive-locked` for
   each; the message says that it cannot tell which it was. A file that is no archive, or of a newer format, is told apart by its first line: code `archive-unknown`.*
4. IF an archive belongs to another repository, or holds a link, a path that leaves its base, or two names that differ only by case, THEN `restore` shall refuse.
   *Check: codes `archive-foreign` and `archive-wrong`, with a fixture for each.*
5. The product shall decide each file by the second table of [The archive](#the-archive), and refuse the whole restore while a conflict has no choice. *Check: a fixture for each cell and for each way to have no
   last agreed version; code `both-changed`, with both times shown.*
6. IF the archive is older than the last one used here, THEN `restore` shall refuse until the person says that they mean it. *Check: code `archive-older`;
   `--older`.*
7. WHERE the person gives the recovery code, `restore` shall open the archive with it, and say to make a new lock. *Check: `--recovery`.*
8. WHEN a restore is stopped half-way, the next one shall finish it. *Check: stopped after each file in turn, the second run gives the full result, and no unfinished file is left.*
9. IF git tracks a private file's place or does not ignore it, THEN `restore` shall refuse before the first write. *Check: code `place-not-ignored`; also for a place that a link leads to.*
10. The product shall leave every other key, comment and line end of a `settings` file as they were. *Check: fixtures of JSON, JSON with comments and TOML; a file that cannot be read as its kind gives
    `file-unreadable`.*
11. IF one of the archive's two locked keys is not the one that the manifest names, THEN the product shall say so. *Check: code `lock-damaged`; `restore` goes on, and `save` refuses with `lock-needed` until `--new-lock` is given.*
12. IF an archive has a lock that a newer one replaced, as far as this computer knows, THEN the product shall refuse it. *Check: code `lock-replaced` at `restore`, until `--older`; code
    `lock-needed` at `save`, until `--new-lock`.*

### E07: Let an agent check and a person write

**Capabilities:** MCHSTP-CAP-7. **Moves:** the counter-metric on values. **Needs:** E02, E03, E05, E06. **Release:** Match.

**Delivers:** the skill, its place on each computer, and the refusal of writes from an agent.

**Done when:** in each harness the estate uses, an agent answers "is this computer ready" from `check`, and asks the person for each write.

1. `setup` shall place the skill in the two folders that the harnesses read, and `check` shall name a copy that is older. *Check: `~/.agents/skills` and
   `~/.claude/skills`; code `skill-old`.*
2. The skill shall tell an agent to run `check` and the preview, to give the person each command that writes, and to open no listed private file. *Check: its text
   holds each rule, and names no tool as allowed beforehand.*
3. The product shall refuse a write that a harness started (INV-4). *Check: the markers of the package's dated table, one by one; code
   `needs-person`.*
4. `check --json` shall hold all that the text holds, and be stable within a schema number. *Check: a fixture of each code in both forms.*
5. The skill and the README shall say that the product cannot stop a program that runs as the person from reading a file. *Check: the sentence is
   there.*

### E08: Write a second repository's lists

**Release:** Share. **Capabilities:** MCHSTP-CAP-8. **Needs:** release Match in use. **Delivers:** a command that writes a first lists file, and one computer
held to more than one repository.

1. WHEN a person runs the command in a repository with no lists, the product shall write a file that `check` accepts.
2. The product shall take programs that the repository's own files already name, and mark each as a proposal.
3. IF two repositories on one computer name different versions of one program, THEN `check` shall name both.
4. Each repository shall keep an archive of its own, so that access to one opens no other.

### E09: Publish it where a bare computer finds it

**Release:** Share. **Capabilities:** MCHSTP-CAP-9. **Needs:** the operator's answer to the Dream's open question 3. **Delivers:** a built
package on the channel that the operator names, with a line that starts it by exact version.

1. WHEN a person runs one line on a computer that has only pixi, the product shall start with no checkout, at the version in the line.
2. The line shall give an exact version, because `pixi exec` keeps what it has and does not look for a newer one (T5).
3. IF a release is bad, THEN the guide shall say how to withdraw it and how a computer that has it is told.

### E10: Recover from a lost computer

**Release:** Share. **Capabilities:** MCHSTP-CAP-10. **Needs:** E05. **Delivers:** a list of what to replace, in order, and a new lock.

1. WHEN a person says that a computer is lost, the product shall list each account and each private file to replace, with the page of each.
2. The product shall make a new key, passphrase and recovery code, and say that each old copy of the archive still opens with the old ones.
3. The product shall mark each value as replaced only when the person says so, and name what is left.

### E11: Show all computers on one page

**Release:** Watch. **Capabilities:** MCHSTP-CAP-11. **Needs:** E05. **Delivers:** a page made on the person's computer from what each save recorded.

1. The product shall show for each computer its system, its last save and restore, and what its last check named.
2. The page shall be private: it travels in the archive and is written into no checkout.

### E12: Fetch and store the archive

**Release:** Watch. **Capabilities:** MCHSTP-CAP-12. **Needs:** the operator's word on the place. **Delivers:** one seam with a first store behind it.

1. WHERE a person names a store, `save` shall put the archive there on the person's yes, and `restore` shall fetch the newest.
2. The product shall send only the locked archive, and say what the store's owner can see.
3. `check` shall say that a newer archive is there. This changes INV-6 for that one call, on the operator's word.

## Alternatives considered

| Way | Why not |
|---|---|
| Build an engine of our own | Merging settings with comments, Windows links and installers is work that others have done (T1). The operator chose the thin layer (ruling 1) |
| No product: a `mise` file and a guide | It leaves the sign-ins, the trust settings, the archive and the drift of `pixi` programs unanswered. The operator chose the product |
| `chezmoi` with `pixi global` and `age` | The longest record of the file managers. It has no list of programs of its own, so the layer above it is larger (T1) |
| `mise`'s own encrypted files in a private Git repository | A real alternative: history for each file. It leaves file names readable, needs a sign-in to Git before the first file, and a key carried by hand (T1). The operator asked for one archive |
| `pixi global sync` with a shared manifest | It removes programs that the manifest does not name, and says so nowhere in its manual (T5) |
| A key for each computer | A lost computer could be shut out, but a new one must be let in by an old one. The operator chose the passphrase and the recovery key (ruling 2) |
| Signing each archive | It would show which computer made it. It would also add a secret to each computer. A new lock answers the case that a secret was seen |
| Letting `save` merge two computers' changes | It was drawn first. A review showed three ways in which an old key would replace a newer one. Now `restore` is the only place where two versions meet |

## Deferred decisions and risks

### Decisions someone must take

| Decision | Who | By when | Until then |
|---|---|---|---|
| The name | The operator, with this plan | Before the first Story | `pyforge-machine-setup` |
| That bash is the default shell on macOS and Windows | The operator, with this plan | Before E04 | The plan is written on "yes" |
| That an agent never starts a write. Word 9 speaks of "an agent / skills" that make the process repeatable | The operator, with this plan | Before Story 213.4 | An agent checks and shows the preview; a person starts each write |
| Where it is published | The operator | Before E09 | Nowhere (ruling 4) |
| Whether the guard of Epic 211 joins the product | The operator, when a second repository asks | At the revisit of release Share | It stays steward's |
| Which place E12 uses | The operator | Before E12 | The person moves the file |

### Risks to the whole

| Risk | What it would cost | What stops it |
|---|---|---|
| **`mise` changes under the product.** It releases on most days, and its setup commands are under six months stable | A setup that breaks, or writes something else | One module speaks to it; its version is locked in the product's own environment; a trial on three systems is the first epic; a new version runs the whole suite before the lock moves |
| **`mise` from conda-forge does not work on a bare Windows 11 computer.** Nobody has shown it | Ruling 1 falls | Trial 1. If it fails, the operator is asked again before anything else is built |
| **A person's shell no longer opens** | A computer that is hard to repair | E04-L04, and the system's shell stays the login shell |
| **A private value leaks through a tool or a log** | A key to replace | INV-5 and INV-8; `mise` is never given a private file |
| **The person loses both secrets** | The archive is gone; the files are still on each computer | The recovery code is typed back in part; `save --first` starts a new line from any computer, and says which files it lacks |
| **A hostile repository.** `check` runs the commands that a repository's lists name for sign-ins and steps | A program of a stranger runs | The same trust as running the repository's own code, and the README says so in its first section. The commands are lists of arguments, which anyone can read in the lists file |
| **`check` is green and the computer is not ready** | False trust | E02-L07, and the words of the last line |

## Assumptions

What the operator has not confirmed. Each is the lead session's.

1. The first release runs from a checkout (read from ruling 4).
2. The product makes the passphrase, and the person cannot choose it.
3. The person moves the archive by hand in release Match.
4. Python is the product's language, although the operator asked for bash scripts for automation. The operator's words are read as all
   shell automation, as in Epic 211: the product starts before bash is there on Windows.
5. One archive for each repository, so that a second repository's keys do not open with the first one's passphrase.
6. The bands of the OKRs.
7. INV-3, INV-4, INV-5, INV-7, INV-10, INV-11, INV-13 and INV-14. The Dream holds them as the lead's proposals, and no word of the operator's states them.
8. What a computer does after two others saved from the same archive: it asks the person, file by file.

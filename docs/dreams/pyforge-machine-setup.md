---
title: Any computer is ready to work on a repository after one command, on Windows, macOS or Linux
type: dream
owner: steward
# owner: the operator's words of 2026-12-27, "like steward that will own it here" (word 9 below).
status: dreamt
fold-exemption: different-lifecycle   # the lead session's reading, as for the two products before it: a product with
                                      # its own users and releases, which no station's chain can carry as a dated entry.
---

# Any computer is ready to work on a repository after one command

> **Seed Dream.** Captured on 2026-12-27 from the operator's words in one working session. `pyforge-machine-setup` is the
> working name of this Dream only; what the product is called is open question 1.

**Words used here.** The *operator* is the person who commissions this product. The *estate* is the operator's own
repositories; this one, `local-recipes`, is public and holds the estate's plans. *Steward* is the station of the estate that
provisions and deploys, and it carries this product's chain. A *harness* is a coding agent's host program, such as Claude
Code, Cursor or Antigravity. *pixi* is a package manager that installs programs from conda-forge on the three systems. A
*private file* is one that a computer needs and no commit carries: a settings file, a key, an env file. *Epic 211* is
steward's epic that makes one checkout of this repository work on the three systems. A *product* is built here, stands
alone and is installed by other repositories; the pattern is steward's (the station Dream's entries of 2026-12-25).

## The Dream

Someone unpacks a new laptop. They install one program by hand, pixi, and run one command. It asks which repository the
laptop is for, reads that repository's lists, and says what it would do: these programs, these settings, these files. They
say yes. When it ends, the laptop matches the others, and a short page names what is left for a person: sign in here,
turn this switch on there.

A month later they change a setting on one computer. The check on each other computer says so, by name. One command saves
the change, and one brings it to the next computer. Nothing was copied by hand, and no key was ever readable by anyone else
on the way.

They ask their coding agent to do it. The agent follows the same steps, runs the check, shows the preview, and hands the
person the commands that write. It never sees a key.

A second repository, in another company, installs the same product and writes its own two lists.

## Why now

**One person, several computers, three systems.** The operator's computers run Ubuntu, macOS and Windows 11. Each was set up, or
will be, from memory.

**The estate's second repository needs the same.** `python-foundry` is to be worked on from the same computers. A setup built
into one repository would be built twice.

**It should run before there is a checkout.** This is the lead session's reading. A public repository can be cloned before any
sign-in, and `local-recipes` is; `python-foundry` is private. A package that pixi installs works for both, and code inside a
repository does not.

## The operator's words (2026-12-27)

1. "we should also have a list of all the machine only / non checked in files that need to be setup on each machine - e.g.
   the gitconfig, env variable, local claude, cursor, gemini settings etc. this should be part of setting up each machine
   and operating system to match the rest"
2. "start with what this machine has", and of the files: "so that they can be downloaded onto different machines"
3. The operator named an online place for one archive of the private files, and accepted what its owner says of its privacy.
   This page is public, so it does not name the place.
4. "for starters lets have a tar.gz file created and stored at ~/ and date stamp it machine_setup-2026-12-27 that atleast
   collects all the scripts, files and setup instructions from this machine and we can test it for portablity - install on
   every one of my machines and OS"
5. "this dream now covers Cross-Platform setup - not just folders, EOL, git settings -"
6. "we should make a list of the installers needed - where to get them and how to install", and "we are looking to make sure
   we have everything needed for local-recipes"
7. "we have probably need bash.rc bashprofile too - we will have bash on ubuntu, - and pixi can help us install and setup
   equivalent versions on mac and windows -- so that we can settle on bash scripts for all automation"
8. "I think all we need is pixi to be installed on a machine - and then we can install gh, git, and  bash - once we have
   that configured - rest is all automatable.. is that correct.."
9. "it should be able automatable through bash scripts, and an agent / skills built through bmad (like steward that will own
   it here) can make everything a repeatable and resuable process to setup / check and manage consistency acorss machines and
   operating systems.."
10. "this needs to be designed as a Pyforge-Shared-Resuable-Product -- wouldnt that be the best way to implement, share and use this"
11. "linux could have its own different version of bash & python - to be use we want to have pix install bash,git, gh
    & python from conda-forge to be able to make sure we have version consistency"
12. "linux windows and mac ship with their own bash, git, python - and that itself can cause issues", "for bash we
    want to make sure we configure bashrc and bashprofile so that both human and machine login have the same
    availability", and "we will have some system specific code - for e.g. mac has a default of zsrh instead of bash as
    default and windows has powershell -"
13. "we need to know how to change macos default to bash and how to setup / use a bash cmd for windows instead of
    poweshell -"
14. "is home machines a part of this plan - if we dont want to share it - it should be in the tar.gz so that we always
    know what the target machines are -"
15. Of the steps for each system: "we should include these into the repo -- as how to or somewhere", and "in fact mac
    windows and linux setup". The page is `docs/how-to/set-up-macos-windows-or-linux.md`.
16. "no we will not build now, we want to raise a PR with all the planning / required work (similar to what we did for
    the other two reusable products) we will build them later -- through cursor or duet or gemini -- right no just
    planning phase work on par with knowledge-pack and pipeline-workbench - as required by
    Pyforge-Shared-Resuable-Products is how far we go"

## What is real

Measured on the operator's Linux machine on 2026-12-27, names only.

**What no commit carries sits in many places:** git's own configuration, the shell's startup files, pixi's configuration and its
list of global tools, a settings file for each harness, sign-ins, and ignored files in the checkout. Some of it is secret.
Nothing listed it before that day. The list with its places is the repository's to write, and it says which kinds are secret
without saying what any of them opens.

**A plain copy would be wrong.** The home folder's path is written into several settings files. One file mixes choices with an
account's sign-in. A settings file can hold a harness's folder trust or a switched-off safety prompt, which must not travel.

**pixi can bring nearly all the tools.** conda-forge holds `git`, `gh` and `bash` for the three systems, and its `git` for Windows
holds a whole Git Bash (checked in the packages' own file lists). Three things stay outside: Windows' two administrator
switches, the desktop programs, which `winget`, `brew` or `apt` can install from a script, and the sign-ins.

**A person's shell and a program's shell differ.** On that machine only an interactive terminal found pixi's programs; a
program's login shell and the desktop session got the system's. Ubuntu's `.bashrc` stops a program's shell near
its start, and macOS puts Apple's folders first again at each login.

**A first archive exists.** Made by hand, outside the repository, with an installer of its own and a list of programs for each
system. It passed a trial with empty home folders acting as each system. No real macOS or Windows computer had run it that
day. Building it found four faults that the product must not repeat:

- an old copy of a key file kept beside the new one in a public checkout, where git does not ignore it;
- a list of global tools that lacked `git` and `gh`, so that the next `pixi global sync` would have removed them;
- a carried setting that switches off a safety prompt, and another that grants folder trust;
- a carried token that its service had already refused.

**What the estate already has.** `steward init` reports what a computer lacks for each kind of work, from a tracked list.
`docs/governance/machine-baseline.toml` states what a harness's settings must not allow. `steward keys` encrypts with `age`,
which the lock holds for the three systems. Epic 211 brings the same bash to each system and a list of programs.

## So the product

These are the lead session's proposals. The PRD and the architecture settle them.

- **It holds the engine, and each repository holds its lists.** One list names the programs, one the private files. A list
  holds names, places and commands, and never a value.
- **Four commands:** set a computer up, check it, save its private files, and show what differs since the last save.
- **It runs from pixi alone,** before any clone, and its steps on the computer are bash on each system.
- **Private files travel in one archive, encrypted on the computer that saves them.** Its address alone then shows
  nothing. Encryption is the lead's addition to word 3.
- **bash, git, gh and Python come from conda-forge,** each at the version the repository's list names, and never from the system
  (word 11).
- **bash is the default shell and finds the same tools,** for a person and for a program (words 12 and 13). The product writes a
  marked block into each start-up file that the system reads, and never replaces the file: bash's on Ubuntu; bash's and zsh's on
  macOS; bash's and a terminal profile on Windows. On macOS and Windows it makes bash the default, and says how to go back.
- **The target computers are named in a private page** that travels in the archive (word 14). A repository's lists name systems,
  never computers.
- **The list names each account a repository needs,** and the check says which sign-in is missing or refused, without its value.
- **It shows each change first, writes only when told to,** keeps a copy of what it replaces outside any checkout, and does
  nothing when it runs a second time.
- **It never carries** a browser sign-in, a folder trust or a switched-off safety prompt. The env files travel with the keys
  they hold.
- **It ships a skill** that every harness loads. An agent runs the check and the preview; a person runs each command that
  writes, because the files hold keys and the settings that limit the agent itself.
- **Steward uses it here:** `steward init` reports its check, and `bmad-agent-steward` offers its procedures.

## Boundaries

- It imports nothing of the estate, and its code and tests read nothing outside its folder (steward's pattern). At work it reads
  the lists a repository gives it and the files those lists name on that computer.
- It does not keep computers in step on its own. A person starts each save and each setup.
- It is no manager of dotfiles in general, no password manager and no tool for a fleet of computers.
- Graphics drivers and model servers are outside it.
- Epic 211 stays steward's and does not wait for this product.

## Open questions

Each has the lead session's pick. None is a ruling.

1. **The name.** Pick: `pyforge-machine-setup`, plain words with the brand's prefix, as the archive's own name says it.
2. **What the first release holds.** Pick: set up, check, save and the skill, on the three systems, for this repository's lists. Each
   computer is held to the lists and to the last save, which keeps them alike. Later: a view of all computers at once, and a
   second repository.
3. **Does the guard of Epic 211 move into it?** The guard refuses names, line endings and paths that one system cannot hold, and
   any repository could use it. Pick: not in the first release; it is one script here until a second repository asks.
4. **Where the archive is kept.** Pick: the place of word 3, behind one seam, so that another store can follow.
5. **Is there a tool that already does this?** `chezmoi`, `mise`, `Ansible` and Nix's `home-manager` each cover a part. The research
   step compares them first. If one of them fits, the product becomes a thin layer over it or is not built.
6. **Where it is published.** Pick: the `selfexplainml` channel first, because pixi installs from it with no sign-in.

## What comes next

The first archive is tried on each of the operator's systems now, and what breaks is written here. Then the nine steps of
`docs/how-to/plan-and-build-a-pyforge-product.md`, of which this Dream is the first. Question 5 is answered
first, because its answer can end the rest. Nothing is built before the operator approves the first release's Stories.

---
title: "Architecture spine: pyforge-machine-setup"
template: architecture-spine
version: 1.1.1
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - docs/dreams/pyforge-machine-setup.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25 on the product pattern)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/ (t1 to t7)"
---

# Architecture spine: pyforge-machine-setup

This document holds what two builders could get wrong in different ways, and the decision that stops each. It repeats no requirement:
the PRD governs what the product does. Decisions are cited as `pyforge-machine-setup:AD-n`.

## Context and inherited invariants

- The PRD's INV-1 to INV-16 bind every decision.
- Steward's product pattern binds the folder, the tag and the independence (steward's ticket, Constraints).
- The shared rules bind the gates, the records and the tests (`docs/how-to/plan-and-build-a-pyforge-product.md`).
- `src/platform/` and the station packages are not used and not imported.

## Coupling radar

Where two parts could disagree in silence.

| Between | What could drift | What holds it |
|---|---|---|
| The preview and the write | `setup` shows one thing and does another | One plan object; `--apply` runs the plan that the preview printed (pyforge-machine-setup:AD-4) |
| `check` and `setup` | `setup` says done, `check` says missing | Both read one comparison; a test runs `check` after each `setup` (pyforge-machine-setup:AD-4) |
| The product and `mise` | A new version writes in another way | One module, a locked version, contract tests against the real program (pyforge-machine-setup:AD-2, pyforge-machine-setup:AD-3) |
| The lists of the product and steward's readiness rows | Two lists of programs | One file, `docs/governance/machine-setup.toml`; Story 211.8 starts it in schema 1, with `profiles` for steward's own words (pyforge-machine-setup:AD-6) |
| The guide and the lines `setup` writes | A person's computer differs from a commanded one, or gets both sets | The same folder, the same files and the same lines; a host test compares them (pyforge-machine-setup:AD-9) |
| `save` and `restore` | One writes what the other refuses, or each settles a conflict in its own way | One rule module judges a row at both ends (pyforge-machine-setup:AD-8); only `restore` settles a conflict (pyforge-machine-setup:AD-10) |
| The trust table and the harnesses | A harness adds a key | The table has a date, and a named keeper; a file with `keys` carries only what is named (pyforge-machine-setup:AD-8) |

## Design paradigm

**Look, plan, ask, act.** Every command is the same four steps in this order.

1. **Look.** Readers gather facts. They change nothing and never raise a value into a message.
2. **Plan.** A pure function compares facts with lists and gives findings and actions. It touches no disk and no clock.
3. **Ask.** The terminal shows the plan and takes a yes. `check` and the preview end here.
4. **Act.** Writers carry out the plan's actions, each after its copy.

The plan step holds nearly all the logic, so nearly all tests need no home folder.

## AI boundaries

The product calls no model. An agent meets it through the skill and `check --json`. What an agent may do is decided by INV-4 in code, not by
the skill's text. The skill explains the rule; the code keeps it.

## Decisions of the first release

### pyforge-machine-setup:AD-1 — One Python package, run from its own small environment

**Binds** E01. **Prevents** two ways to start, and a start that needs this repository's large environments.
**Rule.** The folder holds a `pyproject.toml`, a `pixi.toml` and a `pixi.lock` of its own. One line starts the product from a checkout: `pixi run --frozen
--manifest-path src/domains/pyforge-machine-setup/pixi.toml pyforge-machine-setup <command>`. The environment holds Python, `mise`, `pyrage`, `tomlkit` and the package itself, installed from the folder, and nothing
else at run time. The command starts in the person's folder and looks for the lists from there up to the top of the git checkout. The import name is `pyforge_machine_setup`, outside the estate's `pyforge` namespace. The code starts no bash of its own, except to
test a shell (pyforge-machine-setup:AD-9), because Windows has none at first. The next steps that it prints give this whole line, taken from the way it was started. **Test.** E01-L01 on three systems, also from a folder below the top; the folder's `pixi.lock` is tracked, through an exception in `.gitignore`.

### pyforge-machine-setup:AD-2 — `engine` is the only door to `pixi` and `mise`

**Binds** INV-2, E03. **Prevents** calls spread over the code, and a second way to install.
**Rule.** One module, `engine`, starts `pixi` and `mise`. It takes actions of the plan and gives back facts. Rows with the source `pixi` go to `pixi global
install <package>==<version>` with one `--expose` for each listed command. Rows that name the same package on a system share one environment, named after the package. `apt`, `brew`, `cask` and `winget` go to `mise bootstrap packages`, one call for each program, so that "done" and "not done" can be told. A `person` row starts nothing: its commands are looked for on the path. `mise` ends at 0 when a row is missing
or could not be judged, so `engine` reads its JSON and never its value. Homebrew's desktop programs are `brew-cask` there; `cask` gives only a warning. `engine` never calls `sync`,
`uninstall`, `remove`, `prune` or `unapply`. Before the first install it reads `pixi global list --json` and pixi's folder of programs, and refuses the three cases of E03-L09. It starts programs with a list of arguments, never through a shell. `mise` is found in the product's own
environment, `pixi` as the program that started the product. The versions in a finding come from these two programs' own lists; no found program is started to ask it. **Test.** A scan of the package for process starts; contract tests that run both real programs on three systems.

### pyforge-machine-setup:AD-3 — `mise` works in folders of the product

**Binds** INV-3, INV-14. **Prevents** a person's own `mise` settings joining, and traces in the person's state.
**Rule.** For each run the product writes a `mise.toml` in a temporary folder, drops every `MISE_*` variable that it inherited, sets every folder variable of `mise` to a folder of the
product (T7, part 1) and sets `MISE_CEILING_PATHS` to that temporary folder, because `mise` also reads the files of each parent folder, and on Windows the home folder is one. `check` lets `mise` use the network for `cask` rows only; without a network such a row is `program-unknown`. The product gives `mise` only rows of `[[setting]]`, the start-up lines and packages. It never gives it a private file, a name of one
or an environment with a secret. `mise` refuses a link in place of a file, so `engine` hands it the file behind the link. **Test.** A planted setting plays no part, in the person's settings folder and in a parent folder; the trial home is unchanged after `check`; a marker value is in no folder of `mise`.

### pyforge-machine-setup:AD-4 — One plan for `check`, the preview and the write

**Binds** E02, E03, INV-9, INV-10. **Prevents** a preview that lies.
**Rule.** `plan(lists, facts) -> findings, actions` is the only place where a difference is judged. `check` prints the findings. `setup` prints
the actions; with `--apply` it prints them, asks, looks again, and refuses when the facts have changed. Before the first action it reads every
target file as its kind, and checks that each folder can be written. A source whose installer is not on the computer stops only its own rows (`source-missing`). The actions run in the order of E03-L08. A program that fails is named and the others go on; a file that cannot be written ends the run, with done and not done named. **Test.** The set of paths changed equals the set of the actions; a changed file between the preview and the yes is refused; one failing program leaves the other rows done.

### pyforge-machine-setup:AD-5 — Facts are about the computer, not about the environment that started it

**Binds** E02-L02, E02-L05, E04-L05. **Prevents** a green check that only holds inside `pixi run`, and a false "signed out".
**Rule.** The product rebuilds the environment that the system gives a new login: on Linux and macOS from an emptied environment with the home, the
user and the system's folders; on Windows from the machine's and the user's `Path` in the registry, which it only reads. It looks for programs there, and starts shells
from there, with no input and a limit of 10 seconds. The check of an account runs in the environment that a login shell ends with, read once into memory and never printed, with the desktop session's `XDG_RUNTIME_DIR` and `DBUS_SESSION_BUS_ADDRESS` added, so that a key store and a token variable
answer as they do for the person. **Test.** Started through `pixi run`, `check` names a system copy that stands first for the person; an account that signs in by a variable of a start-up file is not `signed-out`.

### pyforge-machine-setup:AD-6 — One lists file, read by one reader, refused by row

**Binds** E01, INV-13. **Prevents** two schemas, and a wrong list that is half used.
**Rule.** `tomllib` reads the file; the reader checks it against the closed schema of the PRD and gives typed rows or a list of refusals with table, name and
line. `tomllib` gives no lines for a good file, so the reader counts the headers of the text: the third `[[private]]` row begins at the third such header. A file that is no TOML is `list-wrong` with `tomllib`'s own line. No command goes on with a refused list. A list with no row for this system is refused too. A row holds commands only as lists of arguments. Running a repository's lists is as safe as running
that repository's code, and the README says so. Schema 1 grows only by optional fields; anything else is schema 2. **Test.** A fixture for
each refusal; steward's list of Story 211.8 is read by the host's own check.

### pyforge-machine-setup:AD-7 — The lock lives in one module and one process

**Binds** INV-5, INV-8, E05, E06. **Prevents** a passphrase in an argument, a pipe or an environment, and a home-made cipher.
**Rule.** `lock` uses `pyrage`, in memory, and no program. Its whole face is `make() -> key, words, code`, `open(archive, secret)` and `close(content, key, locked keys)`. The
format is the PRD's, section The archive, to the byte: three blocks of `age` with its text armour, each in passphrase mode. Secrets come from Python's `secrets`. They are read from the terminal without echo and are never
an option, a variable or a file. Content over 64 MB is `too-large`. The manifest's hashes of the first two blocks are compared at each opening (E06-L11). **Test.** The five broken archives of T7 give `archive-locked`; a change in the block that was not used gives `lock-damaged`;
one test archive with published secrets stands in the folder, and each system opens it; the `age` program opens it in the guide's three steps.

### pyforge-machine-setup:AD-8 — One module says what may travel

**Binds** INV-7, INV-13, E05, E06. **Prevents** a rule that `save` keeps and `restore` forgets.
**Rule.** `travel` holds the dated table of the files that harnesses read, with the keys in each that grant trust or stop a question, each by its place in the file (from T4). It judges a row, for `save`, for `restore` and for `[[setting]]`. A file of the table never travels whole: its row must be of the kind `settings`, and none of its `keys` may be, hold or lie in a key of the table.
A key counts only in its own file, so another program's `permissions` is no trust key. A row of `[[setting]]` with a `line` has no key to judge, so it is refused for every file of the table, and for any file when the line holds one of the table's command options. The product therefore never has to read an unknown file to judge it. Named keys are read and merged in JSON, JSON with comments and TOML: `tomlkit` for TOML; for the others a small editor of the product's own, which replaces the bytes of one value, adds a key before the closing brace or takes out a named key, and touches no other byte.
The home folder's path in a named key becomes the marker `{home}`; in a whole file it stays and `save` says so. **Test.** Every line of the table runs through all three uses, in each of its file's forms; a table of edits against expected bytes.

### pyforge-machine-setup:AD-9 — The start-up lines are data, and they are the guide's

**Binds** E04. **Prevents** a third version of the lines, and a computer that holds two sets.
**Rule.** The package holds the guide's files: `path.sh` for each system and `hand-over.sh` for macOS, and, for each system, a table of start-up files with the text for the top and the text for the
end. They go to the guide's folder, `~/.config/pyforge/`, which does not carry the product's name and survives a change of it. On Ubuntu and macOS the link `bin/bash` there leads to bash's own program file and not to
pixi's launcher (T7, part 4). The product writes the files of that folder itself, as whole files. `engine` gives the lines in the person's start-up files to `mise`: the top as a line, and the end as a block, because `mise` does not add a line whose text the file already has. A start-up file is judged by its text and not by a mark: one that a person changed by the guide counts as listed, and gets nothing twice. Where the lines are there and another copy is still first, `check` gives `lines-undone` and not a finding that sends the person back to `setup`.
On Windows a terminal profile is added as a fragment file, and the terminal's default is set by key. The profile starts a program of Windows that starts pixi's bash when it starts, and `cmd` when it does not; the Shells trial picks its form, and the guide then takes it. The variable that tells Claude Code which bash to use is a `[[step]]`, because it lies in the registry. On macOS the login shell is changed by the person, as a `[[step]]` that `check` can judge.
**Test.** The trial homes of T7, part 4; each listed start on three systems, with bash missing and broken; a computer set up by the guide gets no change; a test of the host compares the guide's lines with the package's.

### pyforge-machine-setup:AD-10 — State is small, local and holds no value

**Binds** E02-L04, E05-L06, E06-L05, E06-L06. **Prevents** a second copy of the secrets, and an old key over a newer one.
**Rule.** For each repository one file in the person's state folder holds: the id and time of the last archive used here, the ids before it, the hashes of its lock and of the locks that it replaced, and for each
private file a keyed hash of what *that archive* held, never of what was here. The hash of a `settings` file is of its named keys, with the home marker, in one fixed form. The hash's key is random and stands in a second file beside the first. So a short secret cannot be guessed from the first file alone; a program that runs as the person can read both.
The passphrase, the code and the archive's key are never stored. `decide(here, archive, agreed)` is one pure function that holds the PRD's second table, and `save` never calls it, because `save` refuses every archive but the last one used here. An archive *follows* when the last id used here is its own or in its list of earlier ids; it is *older* when its id is in the list here; else two lines have parted, and nothing is agreed. A file that the last archive did not hold has no hash here, so it is a conflict at `restore` when it differs, and `private-changed` at `check`. The function sees only files whose row names this system.
The state is written last. A restore writes it also when it wrote no file, so that a save can go on from that archive; it is left alone when it would say the same as before. A state that is missing, cut short or of a newer version means that nothing is agreed: `check` gives `private-unknown`, `save` gives `restore-first`, and `restore` asks for each file that differs. **Test.** A fixture for each cell of both tables; three computers in turn, with every order of two saves and two restores, never lose a version without a choice.

### pyforge-machine-setup:AD-11 — The product writes private files itself, whole or not at all

**Binds** INV-8, INV-11, E05-L10, E06-L02, E06-L08, E06-L09. **Prevents** a half-written key file, a file that others can read for a moment, and a second copy that git would show.
**Rule.** A new private file is closed to others from its first byte and then moved over the old one. It is made beside the old one, as `.<name>.pyforge-machine-setup-new`. Where the place lies in a git work tree it is made in that work tree's own git folder instead, which no commit can hold; if that folder is on another file system, `restore` refuses before the first write. Leftovers of both kinds are removed when a writing command starts. On Windows
the access list is set on the new file before content is written. A link is followed first, and every rule is judged on the file behind it. Whether git tracks or ignores a place is asked of the person's own git by its reading commands, and so is the place of the main checkout; without a git that answers, a place in a checkout is refused with `tool-missing`. The file from before is copied first to `~/.local/state/pyforge-machine-setup/copies/<time>/`
(on Windows below `%LOCALAPPDATA%`). That folder has an ignore file of its own, for a home folder that is kept in git. The first copy of each file is kept, and those of the last three runs; others are removed. The last lines of each writing command name the folder. An archive is written as `<name>.part`, opened again with its key, and renamed. **Test.** Stopped after each step in turn; a full disk; modes read
during the write; `git status` of the checkout after each stop; three systems.

### pyforge-machine-setup:AD-12 — A person at a terminal, decided in one place

**Binds** INV-4, E07-L03. **Prevents** a command that forgets to ask.
**Rule.** `person()` is called before any secret is read and before any action. It needs input and output to be a terminal, and no marker of a harness
in the environment (a dated table, from T4; seen on 2026-12-27 in Claude Code's child processes: `CLAUDECODE` and `AI_AGENT`). Its refusal says which of the two it was. There is no option that answers yes in advance. **Test.** A table of commands against ways to start them; a scan that each
writer is reached only through it.

### pyforge-machine-setup:AD-13 — One list of codes, one way to an exit value

**Binds** E01-L04, E01-L05, E01-L08, INV-9, INV-12. **Prevents** two meanings of one number.
**Rule.** A code is defined once with its kind (`differs`, `refused`, `failed`, `unjudged`, `note`), its text and its next step. `refused` comes before the first write, `failed` after it. For `check` and the preview the value follows from the
kinds: any `refused` or `failed` gives 2; else any `differs` gives 1; else any `unjudged` gives 3; else 0. `setup --apply`, `save` and `restore` give 2 for `refused` or `failed` and else 0, and name in words what is left. `setup --apply` gives 2 for `source-missing` too, because a listed program was not installed. A row with `required = false` gives a `note`. A group that `--only` left out is the finding `not-looked`, which is `unjudged`. A person who stops, or answers anything but `yes`, gives 130, and so does a reader that goes away. An
error that no code covers gives `unexpected`, of the kind `failed`, with the module, the line and the error's type, never its message, and writes no file. **Test.** Each code has a fixture; a table of endings; a scan finds no other exit.

### pyforge-machine-setup:AD-14 — Released from the folder, put on no channel

**Binds** INV-16, ruling 4. **Prevents** a publication by accident.
**Rule.** The folder's workflow builds and tests; it holds no publishing step and no permission beyond reading. A release of Match is the operator's tag on a
commit whose gates are green. Publication is E09's, with its own decision. **Test.** A scan of the workflow; the built package's file list.

## Decisions that shape later releases

- **Archives belong to repositories** (E08-L04): the manifest names its repository, `archive-foreign` refuses another's, and state is kept for each one. Release Match already does so.
- **A store is a place to put and fetch a file** (E12): `save` and `restore` take a path today, and a store will only turn a name into a path. Nothing
  else changes.
- **The page of computers** (E11) needs a record of each save. The manifest holds the system's kind and the earlier ids from format 1 on. A computer's own name or id is not in it; E11 adds one as an
  optional field.
- **Publication** (E09): T5 found that one `noarch` package needs two builds, because conda-forge has no `bash` for Windows. The product depends on no bash,
  so one build is enough.

## Alternatives

| Decision | Instead of | Why |
|---|---|---|
| pyforge-machine-setup:AD-3 | Letting a repository write a `mise.toml` itself | It would tie each repository to one tool below the product, and nothing would refuse a trust key |
| pyforge-machine-setup:AD-7 | The `age` program with its plugin for scripts | It takes the passphrase from the environment or a file descriptor, which is not proved on Windows; its own authors advise against the plugin (T3) |
| pyforge-machine-setup:AD-7 | A long-lived key pair and a signature | Two more secrets to keep. A symmetric key refuses the file of anyone who never held it |
| pyforge-machine-setup:AD-10 | Letting `save` merge, with a choice for each file | A model of it lost a newer version in three ways (review of 2026-12-27) |
| pyforge-machine-setup:AD-11 | A random name beside the file | In a checkout git would show it |
| pyforge-machine-setup:AD-9 | A script for each shell, kept by hand | The guide's first text failed 13 of 30 checks (T7) |
| pyforge-machine-setup:AD-10 | Keeping the archive's key on the computer | A save without a passphrase would be easier, and any program that runs as the person could open every archive |

## Conventions

- Names: rows, codes and commands in lower case with hyphens. A code is never reused.
- Paths in lists and in output use `/` and `~` on each system.
- Times are written as `YYYY-MM-DD HH:MM` with the offset; the manifest holds UTC.
- Text for people is in one module, so that the design system can be checked against it.
- A test names its line or invariant with the marker `covers("E05-L02")`, its risk with `risk("R-3")` and its priority with `p0` to `p3`.

## Stack

| Part | Version floor (tested) | Licence | From |
|---|---|---|---|
| Python | 3.14.11, for the fix of a Windows path fault in `tarfile` (T3) | PSF-2.0 | conda-forge |
| `mise` | exactly the locked one: the newest that all three systems have, 2026.12.18 on 2026-12-27 | MIT | conda-forge |
| `pyrage` | 1.4.0 | MIT | conda-forge |
| `tomlkit` | 0.15.3, only to merge named keys into a person's TOML file | MIT | conda-forge |
| `pixi` | 0.87.0 | BSD-3-Clause | the person's |

A key of a `[[setting]]` row is written by `mise`. A key of a private `settings` file is merged in memory by `travel` (pyforge-machine-setup:AD-8) and written by pyforge-machine-setup:AD-11, because `mise` may not see it.

## Structural seed and operations

```text
src/domains/pyforge-machine-setup/
  pyproject.toml  pixi.toml  pixi.lock  LICENSE  README.md  SECURITY.md  CHANGELOG.md
  src/pyforge_machine_setup/
    cli.py  lists.py  facts.py  plan.py  engine.py  shells.py
    travel.py  lock.py  archive.py  state.py  write.py  person.py  codes.py  words.py
    data/  path.sh  hand-over.sh  startup.toml  trust-keys.toml  harness-markers.toml  words.txt
    skill/SKILL.md
  tests/  gates/
.github/workflows/pyforge-machine-setup.yml
```

**What must be proved first.** Four trials, before any other work of release Match. A trial that fails goes to the operator with the
question beside it.

| Trial | It holds when | If it fails |
|---|---|---|
| **Engine** | On `macos-latest` and `windows-latest`, `mise` from conda-forge writes a line at the top, lines at the end, a key into JSON with comments and into `.gitconfig`, a second time with no change; judges a `cask` row with a network; and installs one package from `brew` and from `winget` | Is `mise` still the layer below, or does the product write settings itself? |
| **Shells** | The guide's lines give every start of bash the four programs on the three systems, and one form of the terminal's profile gives Windows pixi's bash, and `cmd` when that is missing or broken | Which starts may be left out? |
| **Lock** | `pyrage` locks and opens on the three systems, a private file is closed to others from its first byte on Windows, and a terminal reads the words without showing them | Does Windows get another way to read the passphrase? |
| **Start** | From an emptied path with pixi only, a clone and the folder's own environment start in under three minutes on each system | Is a checkout still the way to start in release Match? |

**Operations.** The product has no server and no service. A new version of `mise` is a change of the folder's lock that runs the contract tests on three systems. The two dated
tables, trust keys and harness markers, are read again at each release; `check` prints a note when a table is over 180 days old.

## Contract index

| Contract | Where it stands |
|---|---|
| Lists, schema 1 | PRD, The lists |
| Archive, format 1 | PRD, The archive; pyforge-machine-setup:AD-7 |
| Codes and exit values | Design system, Messages; pyforge-machine-setup:AD-13 |
| `check --json`, schema 1 | Design system, JSON |
| State file, schema 1 | pyforge-machine-setup:AD-10; private to the product |

## Capability map

| Epic | Modules | Decisions |
|---|---|---|
| E01 | `cli`, `lists`, `codes` | pyforge-machine-setup:AD-1, pyforge-machine-setup:AD-6, pyforge-machine-setup:AD-13 |
| E02 | `facts`, `plan`, `state` | pyforge-machine-setup:AD-4, pyforge-machine-setup:AD-5, pyforge-machine-setup:AD-10 |
| E03 | `engine`, `plan`, `write` | pyforge-machine-setup:AD-2, pyforge-machine-setup:AD-3, pyforge-machine-setup:AD-4 |
| E04 | `shells`, `data/` | pyforge-machine-setup:AD-5, pyforge-machine-setup:AD-9 |
| E05 | `lock`, `archive`, `travel` | pyforge-machine-setup:AD-7, pyforge-machine-setup:AD-8, pyforge-machine-setup:AD-10 |
| E06 | `archive`, `write`, `state` | pyforge-machine-setup:AD-8, pyforge-machine-setup:AD-10, pyforge-machine-setup:AD-11 |
| E07 | `person`, `skill/` | pyforge-machine-setup:AD-12 |

## Where this and the PRD differ

Nowhere known after the review of 2026-12-27, which found four places; each is settled in the PRD. The PRD governs.

## Deferred

- A second repository on one computer: state is ready for it, `check` over several lists is E08's.
- A store, a page and a change of the archive's key: E10 to E12.
- Intel Macs, Linux on Arm and Windows on Arm. conda-forge has `mise` and `pyrage` for them, and nobody tried them.

## Open questions

1. Does `winget` accept an exact version for each desktop program of this repository's list? Desktop programs update themselves, so the list may say `any`. Answered by the Engine trial.
2. Which harnesses set a marker that a child process can read? T4 names Cursor's. The Shells trial records each installed one. A harness with no marker
   is caught by the terminal rule only.

## Assumptions

1. A person's `pixi` is at least the floor. `check` says so when it is not, with `tool-missing`.
2. The first copy and three runs of copies are enough. Nobody asked for the number.
3. The word list of BIP 39 may be shipped (it is MIT licensed; the licence scan of the gates confirms it).

---
title: "Architecture spine: pyforge-machine-setup"
template: architecture-spine
version: 1.0.0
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
| The lists of the product and steward's readiness rows | Two lists of programs | One file, `docs/governance/machine-setup.toml`; Story 211.8 starts it in schema 1 (pyforge-machine-setup:AD-6) |
| The guide and the lines `setup` writes | A person's computer differs from a commanded one | The product's lines are the guide's lines; a host test compares them (pyforge-machine-setup:AD-9) |
| `save` and `restore` | One writes what the other refuses | One rule module judges a row at both ends (pyforge-machine-setup:AD-8) |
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
**Rule.** The folder holds a `pyproject.toml`, a `pixi.toml` and a `pixi.lock` of its own. One line starts the product from a checkout: `pixi run
--manifest-path src/domains/pyforge-machine-setup/pixi.toml pyforge-machine-setup <command>`. The environment holds Python, `mise`, `pyrage`, `tomlkit` and nothing
else at run time. The import name is `pyforge_machine_setup`, outside the estate's `pyforge` namespace. The code starts no bash of its own, except to
test a shell (pyforge-machine-setup:AD-9), because Windows has none at first. **Test.** E01-L01 on three systems; the folder's `pixi.lock` is tracked, through an exception in `.gitignore`.

### pyforge-machine-setup:AD-2 — `engine` is the only door to `pixi` and `mise`

**Binds** INV-2, E03. **Prevents** calls spread over the code, and a second way to install.
**Rule.** One module, `engine`, starts `pixi` and `mise`. It takes actions of the plan and gives back facts. `pixi:` programs go to `pixi global
install <name>==<version>` with an environment for each program; every other source goes to `mise bootstrap packages`. It never calls `sync`,
`uninstall`, `remove`, `prune` or `unapply`. It starts programs with a list of arguments, never through a shell. `mise` is found in the product's own
environment, `pixi` as the program that started the product. **Test.** A scan of the package for process starts; contract tests that run both real programs on three systems.

### pyforge-machine-setup:AD-3 — `mise` works in folders of the product

**Binds** INV-3, INV-14. **Prevents** a person's own `mise` settings joining, and traces in the person's state.
**Rule.** For each run the product writes a `mise.toml` in a temporary folder and sets every folder variable of `mise` to a folder of the
product (T7, part 1). `check` uses temporary folders and no network. The product gives `mise` only rows of `[[setting]]`, the start-up lines and packages. It never gives it a private file, a name of one
or an environment with a secret. **Test.** A planted personal setting plays no part; the trial home is unchanged after `check`; a marker value is in no folder of `mise`.

### pyforge-machine-setup:AD-4 — One plan for `check`, the preview and the write

**Binds** E02, E03, INV-9, INV-10. **Prevents** a preview that lies.
**Rule.** `plan(lists, facts) -> findings, actions` is the only place where a difference is judged. `check` prints the findings. `setup` prints
the actions; with `--apply` it prints them, asks, looks again, and refuses when the facts have changed. Before the first action it reads every
target file as its kind, checks that each folder can be written, and that each source can be used. An action that `mise` refuses ends the run
with the actions done and not done named. **Test.** The set of paths changed equals the set of the actions; a changed file between the preview and the yes is refused.

### pyforge-machine-setup:AD-5 — Facts are about the computer, not about the environment that started it

**Binds** E02-L02, E04-L05. **Prevents** a green check that only holds inside `pixi run`.
**Rule.** The product rebuilds the environment that the system gives a new login: on Linux and macOS from an emptied environment with the home, the
user and the system's folders; on Windows from the machine's and the user's `Path` in the registry. It looks for programs there, and starts shells
from there, with no input and a limit of 10 seconds. **Test.** Started through `pixi run`, `check` names a system copy that stands first for the person.

### pyforge-machine-setup:AD-6 — One lists file, read by one reader, refused by row

**Binds** E01, INV-13. **Prevents** two schemas, and a wrong list that is half used.
**Rule.** `tomllib` reads the file; the reader checks it against the closed schema of the PRD and gives typed rows or a list of refusals with table, name and
line. No command goes on with a refused list. A row holds commands only as lists of arguments. Running a repository's lists is as safe as running
that repository's code, and the README says so. Schema 1 grows only by optional fields; anything else is schema 2. **Test.** A fixture for
each refusal; steward's list of Story 211.8 is read by hand in the trial and by the host's own check later.

### pyforge-machine-setup:AD-7 — The lock lives in one module and one process

**Binds** INV-5, INV-8, E05, E06. **Prevents** a passphrase in an argument, a pipe or an environment, and a home-made cipher.
**Rule.** `lock` uses `pyrage`, in memory, and no program. Its whole face is `make() -> key, words, code`, `open(archive, secret)` and `close(content, key, locked keys)`. The
format is the PRD's, section The archive: `age` with its text armour, three blocks. Secrets come from Python's `secrets`. They are read from the terminal without echo and are never
an option, a variable or a file. Words come from the 2,048-word English list of BIP 39. Content over 64 MB is refused. **Test.** The five broken archives of T7 give `archive-locked`;
the `age` program opens the product's archive in the guide's three steps.

### pyforge-machine-setup:AD-8 — One module says what may travel

**Binds** INV-7, INV-13, E05, E06. **Prevents** a rule that `save` keeps and `restore` forgets.
**Rule.** `travel` holds the dated table of trust keys (from T4) and judges a row and its content, for `save`, for `restore` and for `[[setting]]`. A
`settings` file travels only as the keys that its row names. A whole file of kind `secret` is refused when its path is in the table, or when it parses as JSON or TOML and holds a key
of the table. The home folder's path in a named key becomes the marker `{home}`; in a whole file it stays and `save` says so. **Test.** Every line of the table runs through all three uses.

### pyforge-machine-setup:AD-9 — The start-up lines are data, and they are the guide's

**Binds** E04. **Prevents** a third version of the lines.
**Rule.** The package holds one file `path.sh` and, for each system, a table of start-up files with the line for the top and the line for the
end. `setup` puts `path.sh` in `~/.config/pyforge-machine-setup/` and gives the lines to `mise`. On Windows it adds a terminal profile as a fragment file of the product's own, sets the
terminal's default by key, and sets the variable that tells Claude Code which bash to use. On macOS the login shell is changed by the person, as a `[[step]]` that `check` can judge. The lines start bash's own program file and not
pixi's launcher (T7, part 4). **Test.** The trial homes of T7, part 4; each listed start on three systems; a test of the host compares the guide's lines with the package's.

### pyforge-machine-setup:AD-10 — State is small, local and holds no value

**Binds** E02-L04, E05-L06, E06-L05, E06-L06. **Prevents** a second copy of the secrets, and a conflict that nobody sees.
**Rule.** For each repository one file in the person's state folder holds: the id and time of the last archive used here, and for each
private file a keyed hash of what it held then. The hash's key is random and stays on the computer. So a short secret cannot be guessed from
the file by someone who holds only that file. The passphrase, the code and the archive's key are never stored. A file is *changed here* when its hash
differs from the state, and *changed there* when the archive's differs. Both: refuse. State that is missing or cannot be read counts as "never saved or
restored here", and then a file that differs is a conflict. **Test.** The table of nine cases (unchanged, changed, missing; here and there).

### pyforge-machine-setup:AD-11 — The product writes private files itself, whole or not at all

**Binds** INV-8, INV-11, E06-L02, E06-L08. **Prevents** a half-written key file, and a file that others can read for a moment.
**Rule.** A private file is made in its own folder under a random name, closed to others from its first byte, and then moved over the old one. On Windows
the access list is set on the new file before content is written. A link is followed, and the file behind it is replaced. The file from before is copied first to `~/.local/state/pyforge-machine-setup/copies/<time>/`
(on Windows below `%LOCALAPPDATA%`). Copies of the last three runs are kept; older ones are removed, and `check` says where they are. **Test.** Stopped after each step in turn; modes read
during the write; three systems.

### pyforge-machine-setup:AD-12 — A person at a terminal, decided in one place

**Binds** INV-4, E07-L03. **Prevents** a command that forgets to ask.
**Rule.** `person()` is called before any secret is read and before any action. It needs input and output to be a terminal, and no marker of a harness
in the environment (a dated table, from T4). There is no option that answers yes in advance. **Test.** A table of commands against ways to start them; a scan that each
writer is reached only through it.

### pyforge-machine-setup:AD-13 — One list of codes, one way to an exit value

**Binds** E01-L04, E01-L05, INV-12. **Prevents** two meanings of one number.
**Rule.** A code is defined once with its kind (`differs`, `refused`, `unjudged`, `note`), its text and its next step. The exit value follows from the
kinds: any `refused` gives 2; else any `differs` gives 1; else any `unjudged` gives 3; else 0. A row with `required = false` gives a `note`. Stopping by the person gives 130. An
error that no code covers prints one line with `unexpected`, writes the detail to a file in the state folder without any value, and gives 3. **Test.** Each code has a fixture; a scan finds no other exit.

### pyforge-machine-setup:AD-14 — Released from the folder, put on no channel

**Binds** INV-16, ruling 4. **Prevents** a publication by accident.
**Rule.** The folder's workflow builds and tests; it holds no publishing step and no permission beyond reading. A release of Match is the operator's tag on a
commit whose gates are green. Publication is E09's, with its own decision. **Test.** A scan of the workflow; the built package's file list.

## Decisions that shape later releases

- **Archives belong to repositories** (E08-L04): the archive names its repository, and state is kept for each one. Release Match already does so.
- **A store is a place to put and fetch a file** (E12): `save` and `restore` take a path today, and a store will only turn a name into a path. Nothing
  else changes.
- **The page of computers** (E11) needs a record of each save. The manifest has a field for the system's kind and a random computer id from
  schema 1 on, so that no archive format changes.
- **Publication** (E09): T5 found that one `noarch` package needs two builds, because conda-forge has no `bash` for Windows. The product depends on no bash,
  so one build is enough.

## Alternatives

| Decision | Instead of | Why |
|---|---|---|
| pyforge-machine-setup:AD-3 | Letting a repository write a `mise.toml` itself | It would tie each repository to one tool below the product, and nothing would refuse a trust key |
| pyforge-machine-setup:AD-7 | The `age` program with its plugin for scripts | It takes the passphrase from the environment or a file descriptor, which is not proved on Windows; its own authors advise against the plugin (T3) |
| pyforge-machine-setup:AD-7 | A long-lived key pair and a signature | Two more secrets to keep. A symmetric key gives the same refusal of a forged file |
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
| `mise` | exactly the locked one, 2026.12.19 at first | MIT | conda-forge |
| `pyrage` | 1.4.0 | MIT | conda-forge |
| `tomlkit` | 0.15.3, only to merge named keys into a person's TOML file | MIT | conda-forge |
| `pixi` | 0.87.0 | BSD-3-Clause | the person's |

JSON with comments is read by a small reader of the product for named keys; writes into such files go through `mise`, except for private
`settings` files, which `travel` merges in memory and pyforge-machine-setup:AD-11 writes.

## Structural seed and operations

```text
src/domains/pyforge-machine-setup/
  pyproject.toml  pixi.toml  pixi.lock  LICENSE  README.md  SECURITY.md  CHANGELOG.md
  src/pyforge_machine_setup/
    cli.py  lists.py  facts.py  plan.py  engine.py  shells.py
    travel.py  lock.py  archive.py  state.py  write.py  person.py  codes.py  words.py
    data/  path.sh  startup.toml  trust-keys.toml  harness-markers.toml  words.txt
    skill/SKILL.md
  tests/  gates/
.github/workflows/pyforge-machine-setup.yml
```

**What must be proved first.** Four trials, before any other work of release Match. A trial that fails goes to the operator with the
question beside it.

| Trial | It holds when | If it fails |
|---|---|---|
| **Engine** | On `macos-latest` and `windows-latest`, `mise` from conda-forge writes a line at the top, lines at the end, a key into JSON with comments and into `.gitconfig`, a second time with no change; and installs one package from `brew` and from `winget` | Is `mise` still the layer below, or does the product write settings itself? |
| **Shells** | The guide's lines give every start of bash the four programs on the three systems, and the terminal's fragment gives Windows its default profile | Which starts may be left out? |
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

Nowhere known. The PRD governs.

## Deferred

- A second repository on one computer: state is ready for it, `check` over several lists is E08's.
- A store, a page and a change of the archive's key: E10 to E12.
- Intel Macs, Linux on Arm and Windows on Arm: `mise` and `pyrage` were not looked up for them.

## Open questions

1. Does `winget` accept an exact version for each desktop program of this repository's list? Desktop programs update themselves, so the list may say `any`. Answered by the Engine trial.
2. Which harnesses set a marker that a child process can read? T4 names Cursor's. The Shells trial records each installed one. A harness with no marker
   is caught by the terminal rule only.

## Assumptions

1. A person's `pixi` is at least the floor. `check` says so when it is not.
2. Three runs of copies are enough. Nobody asked for the number.
3. The word list of BIP 39 may be shipped (it is MIT licensed; the licence scan of the gates confirms it).

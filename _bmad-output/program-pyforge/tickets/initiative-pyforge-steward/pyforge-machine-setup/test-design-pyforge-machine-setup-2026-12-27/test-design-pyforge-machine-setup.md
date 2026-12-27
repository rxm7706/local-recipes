---
title: "Test design: pyforge-machine-setup"
template: test-design
version: 1.1.1
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md
---

# Test design: pyforge-machine-setup

Release Match (`E01` to `E07`) is planned in full; later releases by epic. Nothing is built, so nothing here has run. Each number is *proposed* unless
it names its source. Epic 212 of steward's initiative holds the four trials, Epics 213 to 219 are `E01` to `E07`, and Epic 220 holds the gates, the README, the rehearsal and the tag.

## Summary

**Three risks matter most:** a private value that shows up where it should not, a computer whose shell no longer opens, and a green check on a computer that is not ready. Each has a
set of tests that fail when the protection is taken out, and none may be waived for release Match.

## Testability of the design

**What helps.** The plan is a pure function of facts and lists (spine, *Design paradigm*). Most behaviour is a table of facts and expected findings, with no home folder and no clock.

**What needs care.**

| Concern | Why | What the tests do |
|---|---|---|
| The person's real home | A test that writes there does harm | Every test that starts the product sets the home, the state folder and pixi's folder to a fresh one, and a guard fails the run when a path outside it is opened for writing |
| `mise` and `pixi` are real programs | A stand-in would hide a change in them | Contract tests run the locked `mise` and the floor and newest `pixi` on three systems; all other tests use a recorded stand-in |
| Installers need an administrator | A runner has one, a trial home has not | One real package for each of `apt`, `brew` and `winget` on the runners, in a lane of its own |
| A terminal | `save`, `restore` and `--apply` refuse without one | A pseudo-terminal on Linux and macOS, and the console interface on Windows; the Lock trial chooses the library |
| Harness terminals | No runner has a harness signed in | The markers are set by hand; the rehearsal looks at the real ones |
| A fault | An error of Python ends at 1, which here means "differs" | A fault is thrown at the edge of each module, with a marker value in its message, and the run must end at 2 |
| A full disk | Nobody fills a runner's disk | A small file system in memory on Linux; a stand-in that refuses the write on the other two |
| Time | A lock takes about 2 seconds (T7) | One lock for each test module; only the lock's own tests make many |

## Risk register

Probability and impact 1 to 3; score is the product; 6 and above is high. *Closed by* names the Story whose tests or record close the risk.

| Id | Risk | P | I | Score | Mitigation and test | Closed by |
|---|---|---|---|---|---|---|
| R-01 | A private value is printed, logged, passed or left behind | 2 | 3 | **6** | Marker values in private files and in settings files, looked for in clear and encoded, also after a stop and a fault; INV-5, INV-8 | 214.2, 215.3, 217.3, 218.3, 220.1 |
| R-02 | A new terminal does not open, or a program's shell breaks | 2 | 3 | **6** | Each start with bash missing and broken; the way back after four more runs | 216.1, 216.2, 216.3, 216.4, 220.4 |
| R-03 | `check` ends at 0 and something is missing | 3 | 3 | **9** | [The false-green set](#the-false-green-set) | 214.1, 214.2, 214.3, 220.1 |
| R-04 | `mise` changes how it writes, or stops after some writes | 3 | 2 | **6** | Locked version; contract tests; every target read first | 212.2, 215.3 |
| R-05 | `mise` or `pyrage` does not work on Windows as on Linux | 2 | 3 | **6** | The trials come first | 212.2, 212.4 |
| R-06 | A trust key travels | 2 | 3 | **6** | Every line of the table through save, restore and setting | 217.2 |
| R-07 | A hostile archive writes outside its places or fills memory | 1 | 3 | 3 | Fixtures for each kind of bad member; a size limit | 218.1 |
| R-08 | A save or a restore loses a person's newer file | 2 | 3 | **6** | Both tables of the PRD cell by cell; three computers in turn, every order of two saves and two restores; a copy before each write | 217.4, 218.2, 218.3 |
| R-09 | An agent writes | 2 | 3 | **6** | Each command without a terminal and with each marker; the stated limit is in the README | 213.4 |
| R-10 | A hostile repository's lists run a program at `check` | 1 | 3 | 3 | The README's first section and the skill say that this is the same trust as running the repository's code; arguments only as lists | 213.2, 214.3, 220.3 |
| R-11 | `pixi global` removes or replaces a person's program | 2 | 3 | **6** | A home with other programs; a scan for `sync`; the three cases of a taken name | 215.2 |
| R-12 | The trust table is out of date | 3 | 2 | **6** | `keys` carries only what is named; a note after 180 days; the table is read again at each release | 217.2, 220.1 |
| R-13 | A gate passes and has judged nothing | 2 | 3 | **6** | [The gates' own set](#ways-a-gate-can-pass-having-judged-nothing) | 220.1 |
| R-14 | The product is published by accident | 1 | 2 | 2 | No publishing step in the folder's workflow | 220.1 |
| R-15 | The person loses both secrets | 2 | 2 | 4 | Typed back in part; `save --first` from any computer | 217.3 |
| R-16 | `restore` puts a key where git would show it | 2 | 3 | **6** | Places that git tracks, does not ignore, or reaches through a link; `git status` after each stop | 218.3 |
| R-17 | A crash reads as a judgment | 2 | 3 | **6** | A fault at the edge of each module; every ending of the design with its words and value | 213.1, 220.1 |
| R-18 | An archive that does not open takes the name of one that does | 2 | 3 | **6** | A full disk and a stop at each step of the write | 217.3 |

## Test levels

| Level | What | Where it runs |
|---|---|---|
| Unit | Lists, plan, codes, travel, the two tables, archive members, lock | Every system, oldest and newest Python |
| Command | The installed program in a trial home, with stand-ins below it | Every system |
| Contract | The real `mise` and `pixi` | Every system, in a job of its own |
| Shell | Each start of a shell after `setup` | Every system |
| By hand | One real computer for each system | The rehearsal, Story 220.4 |

Every lane runs from the installed package and fails when a module was loaded from the source folder.

## Coverage plan

Each line of `E01` to `E07` and each invariant has at least one test, marked `covers(...)`. Priority 0 is what a release may never miss.

| Priority | Lines and invariants |
|---|---|
| p0 | INV-3, INV-4, INV-5, INV-7, INV-8, INV-9, INV-11, INV-14; E01-L04, E01-L08; E02-L02, E02-L04, E02-L05, E02-L07; E03-L02, E03-L05, E03-L09; E04-L02, E04-L04, E04-L06, E04-L07; E05-L01, E05-L03, E05-L04, E05-L05, E05-L06, E05-L07, E05-L10; E06-L02, E06-L03, E06-L04, E06-L05, E06-L06, E06-L09, E06-L12; E07-L03 |
| p1 | INV-1, INV-2, INV-6, INV-10, INV-12, INV-13, INV-16; the other lines of E01 to E07 |
| p2 | INV-15; the wording of each message; times |

Which Story owes the test of a line stands in that Story's `covers`. The invariants, all of which Story 220.1 runs again:

| Invariant | Test | Level | Story |
|---|---|---|---|
| INV-1 Stands alone | The folder copied alone builds and passes; a scan of the package for `pyforge` | Command | 212.1 |
| INV-2 Thin | A scan for process starts against the closed list | Unit | 212.2, 215.2, 220.1 |
| INV-3 Looking changes nothing | Names, sizes, times and contents of the trial home before and after | Command | 214.1, 214.2, 215.1, 220.1 |
| INV-4 A person writes | Commands against ways to start them, once for the rule and again for each command that writes | Unit, command | 213.4, 215.2, 215.3, 217.3, 218.3, 220.4 |
| INV-5 No value shown | Marker values through every command | Command | 214.2, 214.3, 217.1, 217.3, 218.3, 219.1, 220.1 |
| INV-6 Nothing sent | The sandbox with no network, on Linux | Command | 213.3, 220.1 |
| INV-7 Trust never travels | Each line of the table in all uses, and one line through each command | Unit, command | 217.2, 215.3, 217.3, 218.3 |
| INV-8 Never in clear | A sandbox that records every file which the command and its children write | Command | 212.4, 217.3, 218.3, 220.1 |
| INV-9 Refuse before the first write | Each refusal with ten other changes waiting, on the command that writes | Command | 215.3, 217.4, 218.3 |
| INV-10 Twice is once | A second run of each writing command | Command | 215.3, 217.3, 218.3 |
| INV-11 A way back | The copies after each write and after four more runs | Command | 215.3, 216.1, 218.3 |
| INV-12 Same answer everywhere | One table of states and expected codes, on the three systems | Unit, command | 213.1, 213.3, 216.2, 216.3 |
| INV-13 Lists hold no value | A fixture for each kind of value | Unit | 213.2, 220.2 |
| INV-14 Only adds | A home with other programs, lines and files | Contract | 215.2 |
| INV-15 Licence | A scan of the built package | Command | 212.1, 220.1 |
| INV-16 Released from its folder | The built package's file list; a scan of the workflow for a publishing step | Unit | 212.1, 220.1, 220.5 |

### The false-green set

Each row is a way for `check` to end at 0 while the computer is not as listed, or while nobody can say. Each has a test that must not end at 0.

1. A program is found only inside the environment that started the product. (`program-missing`)
2. The listed version is installed, and another copy is found first. (`program-not-first`)
3. A row has no source for this system by a slip of the pen, such as `window`. (`list-wrong`)
4. `mise` or `pixi` ends with an error, prints nothing, prints what the reader does not know, or ends at 0 with a row that it skipped. (`program-unknown`)
5. An account's check is missing, hangs or runs without a network. (`account-unknown`; `signed-out` for a row without `reach`)
6. A private file exists and is empty. (`private-changed`, or `private-unknown` with no record)
7. A named key is not there or holds another kind of value. (`setting-missing`, `setting-differs`; for a private file `private-changed`)
8. The state file is missing, cut short or from a newer version, and private files are there. (`private-unknown`)
9. `--only` left a group out. (`not-looked`)
10. The lists file is empty, or has rows for no system but another. (`list-wrong`)
11. A start-up file has the line, and a later line undoes it. (`lines-undone`)
12. A shell does not answer in time. (`shell-unknown`)
13. A reader fails and gives back no facts. (`unexpected`)

**Not in the set, because a green run says it in words:** a step that has no check, a row that is not required, an old table, a private file that no list names, a way to start a program that no start-up file reaches, and an archive that is newer elsewhere. The last lines count the first five apart and say the last. A test compares these words.

An account's check that ends at 0 while the person is signed out is a fault of that row, and no test of the product finds it. The README says so.

### Ways a gate can pass having judged nothing

| Way | What fails then |
|---|---|
| A lane collects no test | The lane: it holds a count that it must reach |
| A line of the PRD is missing from `gates/lines.toml` | The lines gate, which reads the PRD's numbered lines when it runs in this checkout; alone, it compares a count and a hash that the last such run wrote |
| A marker names a line that does not exist | The lines gate |
| A test is skipped | Each skip needs a written reason in `gates/waivers.toml` |
| The sandbox confines nothing | A planted command that opens a connection and one that writes outside, both of which must be caught |
| A system's job did not run | The gate reads the three jobs' results by name |
| A stand-in was recorded from another version of `mise` or `pixi` than the locked one | The contract gate |
| A record is older than the code that it speaks for | The records gate: the record's commit is an ancestor of the release, and the folder's source and lock are the same in both |
| An agent wrote a record | The records gate compares the commit's author. An agent that commits under the operator's name is a stated limit, with no test |
| A waiver is past its date, has no reason or no owner | The waiver's own gate |

## Fixtures

- **Trial homes** for each system, from T7: Ubuntu's own files, the guide's lines written by hand, a file that returns early, a `.bash_profile` that hides `.profile`, two files that call each other, zsh, a link in place of a file, Windows line endings, an empty home, a home whose path holds a space.
- **Lists**, one good and one for each refusal.
- **Archives**, one good for each system and one for each refusal, made by the test. One archive with published secrets and no private content stands in the folder, so that every version is held to the same bytes.
- **Marker values**, new random ones for each run, in private files and in settings files. They are looked for in clear, escaped as JSON and by the product's own way, in UTF-16 and in base64.
- **Three computers**, as three trial homes that pass one archive around, with two private files, one row for one system only, one row added later, one key withdrawn and one new lock.
- **Stand-ins** for `pixi` and `mise`, recorded from the contract lane, with the version they were recorded from.

## Quality gates

One command, `pixi run gate-release`, runs them all and ends at 0.

| Gate | Passes when |
|---|---|
| Lines | Each line of `E01` to `E07` and each invariant has a passing test, or a signed record |
| Codes and endings | Each code has a fixture that gives it, and each ending of the design has one with its words and value |
| p0 | All pass on the three systems. None can be waived |
| p1 and p2 | All pass, or a waiver in `gates/waivers.toml` with a reason, an owner and a date |
| Coverage | 95% of branches of `plan`, `travel`, `lock`, `archive`, `state` and `person`; 85% of the rest |
| False green | Each row of the set above is shown failing with its protection taken out |
| Marker | No marker value in any form anywhere outside its place, over the whole run |
| Sandbox | `check`, `save` and `restore` with no network, and with every written file recorded, on Linux |
| Contract | The stand-ins' versions are the locked ones |
| Supply | A licence rule, a vulnerability scan and a static scan end at 0 |
| Risks | `gates/risks.toml` names for each risk of 6 and more its Stories' tests, and they pass. R-01, R-02 and R-03 cannot be waived |
| Trials | `gates/records/trial-<name>.toml` for each of the four, with each row passed or the operator's answer. A trial speaks for the versions that it names, and the gate compares these with the lock |
| Records | The rehearsal's three records were committed by the operator and speak for this code, by the rule above |

## Execution

- Each pull request that touches the folder: unit, command, contract and shell lanes on `ubuntu-latest`, `macos-latest` and `windows-latest`, under 10 minutes each. The shell lane also runs on `ubuntu-24.04`.
- By hand before the first Story of E01: the guide is followed once on a second computer with a clock, so that the product has a figure to be compared with (the press release's second stop rule).
- By hand before the tag: the rehearsal on one computer of each system, with a clock (OKR-1). On Windows it opens the terminal once with pixi's bash renamed.

## For the tickets

- The folder and its job come first, because a trial on macOS or Windows needs a place to run.
- Each Story that writes a file adds its row to the marker test.
- A Story that adds a code adds its fixture.

## Open items

1. Which library gives a terminal to a test on Windows. The Lock trial answers it.
2. Whether `winget` can install on a `windows-latest` runner without a person. The Engine trial answers it; if not, one source is proved by hand only, and the gate names it.

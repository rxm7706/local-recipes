---
title: "Test design: pyforge-machine-setup"
template: test-design
version: 1.0.0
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
it names its source.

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
| Time | A lock takes about 2 seconds (T7) | One lock for each test module; only the lock's own tests make many |

## Risk register

Probability and impact 1 to 3; score is the product; 6 and above is high. *Closed by* names the Story whose tests or record close the risk.

| Id | Risk | P | I | Score | Mitigation and test | Closed by |
|---|---|---|---|---|---|---|
| R-01 | A private value is printed, logged, passed or left behind | 2 | 3 | **6** | Marker values through every command, also stopped half-way; INV-5, INV-8 | 217.3, 218.2, 220.1 |
| R-02 | A new terminal does not open, or a program's shell breaks | 2 | 3 | **6** | Each start with bash missing and broken; the way back byte for byte | 216.1, 216.2, 216.3, 216.4 |
| R-03 | `check` ends at 0 and something is missing | 3 | 3 | **9** | [The false-green set](#the-false-green-set) | 214.1, 214.2, 214.3, 220.1 |
| R-04 | `mise` changes how it writes, or stops after some writes | 3 | 2 | **6** | Locked version; contract tests; every target read first | 212.2, 215.3 |
| R-05 | `mise` or `pyrage` does not work on Windows as on Linux | 2 | 3 | **6** | The trials come first | 212.2, 212.4 |
| R-06 | A trust key travels | 2 | 3 | **6** | Every line of the table through save, restore and setting | 217.2 |
| R-07 | A hostile archive writes outside its places or fills the disk | 1 | 3 | 3 | Fixtures for each kind of bad member; a size limit | 218.1 |
| R-08 | A restore loses a person's newer file | 2 | 3 | **6** | The nine cases of pyforge-machine-setup:AD-10; a copy before each write | 217.4, 218.2 |
| R-09 | An agent writes | 2 | 3 | **6** | Each command without a terminal and with each marker; the stated limit is in the README | 213.4 |
| R-10 | A hostile lists file runs a command through a shell | 1 | 3 | 3 | Arguments only as lists; a scan for a shell start | 213.2, 214.3 |
| R-11 | `pixi global` removes or replaces a person's program | 2 | 3 | **6** | A home with other programs; a scan for `sync`; refuse when a name is already exposed by another environment | 215.2 |
| R-12 | The trust table is out of date | 3 | 2 | **6** | `keys` carries only what is named; a note after 180 days; the table is read again at each release | 217.2, 220.1 |
| R-13 | A gate passes and has judged nothing | 2 | 3 | **6** | [The gates' own set](#ways-a-gate-can-pass-having-judged-nothing) | 220.1 |
| R-14 | The product is published by accident | 1 | 2 | 2 | No publishing step in the folder's workflow | 220.1 |
| R-15 | The person loses both secrets | 2 | 2 | 4 | Typed back in part; `save --first` from any computer | 217.3 |

## Test levels

| Level | What | Where it runs |
|---|---|---|
| Unit | Lists, plan, codes, travel, archive members, lock | Every system, oldest and newest Python |
| Command | The installed program in a trial home, with stand-ins below it | Every system |
| Contract | The real `mise` and `pixi` | Every system, in a job of its own |
| Shell | Each start of a shell after `setup` | Every system |
| By hand | One real computer for each system | The rehearsal, Story 220.4 |

Every lane runs from the installed package and fails when a module was loaded from the source folder.

## Coverage plan

Each line of `E01` to `E07` and each invariant has at least one test, marked `covers(...)`. Priority 0 is what a release may never miss.

| Priority | Lines and invariants |
|---|---|
| p0 | INV-3, INV-4, INV-5, INV-7, INV-8, INV-9, INV-11, INV-14; E02-L07; E03-L02, E03-L05; E04-L02, E04-L04; E05-L01, E05-L05, E05-L06; E06-L02, E06-L03, E06-L04, E06-L05; E07-L03 |
| p1 | INV-1, INV-2, INV-6, INV-10, INV-12, INV-13, INV-16; the other lines of E01 to E07 |
| p2 | INV-15; the wording of each message; times |

### The false-green set

Each row is a way for `check` to end at 0 while the computer is not as listed. Each has a test that must not end at 0.

1. A program is found only inside the environment that started the product.
2. The listed version is installed, and another copy is found first.
3. A row has no source for this system by a slip of the pen, such as `window`. (The list is refused.)
4. `mise` or `pixi` ends with an error, prints nothing, or prints what the reader does not know.
5. An account's check is missing, hangs, or ends at 0 with an error in its text for a program known to do so.
6. A private file exists and is empty.
7. A named key exists and holds another kind of value.
8. The state file is missing, cut short or from a newer version.
9. `--only` left a group out. (The last line and `not_looked_at` say so, and the value is 3.)
10. The lists file is empty, or has rows for no system but another.
11. A start-up file has the line, and a later line undoes it.

### Ways a gate can pass having judged nothing

A lane that collects no test; a line that is missing from the gate's own list; a marker that names a line which does not exist; a sandbox that confines nothing; a system's job that did not run; a record that is older than the
code it speaks for; a waiver past its date; a record that an agent committed under the operator's name (a stated limit, with no test).

## Fixtures

- **Trial homes** for each system, from T7: Ubuntu's own files, a file that returns early, a `.bash_profile` that hides `.profile`, two files that call each other, zsh, a link in place of a file, Windows line endings, an empty home, a home whose path holds a space.
- **Lists**, one good and one for each refusal.
- **Archives**, one good for each system and one for each refusal, made by the test and never kept in the repository.
- **Marker values**, a new random one for each run.
- **Stand-ins** for `pixi` and `mise`, recorded from the contract lane, with the version they were recorded from.

## Quality gates

One command, `pixi run gate-release`, runs them all and ends at 0.

| Gate | Passes when |
|---|---|
| Lines | Each line of `E01` to `E07` and each invariant has a passing test or a signed record; `gates/lines.toml` names the PRD's version and equals it |
| Codes | Each code has a fixture that gives it |
| p0 | All pass on the three systems |
| Coverage | 95% of branches of `plan`, `travel`, `lock`, `archive`, `state` and `person`; 85% of the rest |
| False green | Each row of the set above is shown failing with its protection taken out |
| Marker | No marker value anywhere outside its place, over the whole run |
| Sandbox | `check`, `save` and `restore` with no network, on Linux |
| Supply | A licence rule, a vulnerability scan and a static scan end at 0 |
| Risks | No open risk of score 9; each of 6 and more names a passing test or a dated waiver |
| Records | The rehearsal's three records name this code, are signed by the operator and are not older than its last change |

## Execution

- Each pull request that touches the folder: unit, command, contract and shell lanes on `ubuntu-latest`, `macos-latest` and `windows-latest`, under 10 minutes each.
- By hand before the tag: the rehearsal on one computer of each system, with a clock (OKR-1).
- The trials keep a record that the gates read: `gates/records/trial-<name>.toml`.

## For the tickets

- The folder and its job come first, because a trial on macOS or Windows needs a place to run.
- Each Story that writes a file adds its row to the marker test.
- A Story that adds a code adds its fixture.

## Open items

1. Which library gives a terminal to a test on Windows. The Lock trial answers it.
2. Whether `winget` can install on a `windows-latest` runner without a person. The Engine trial answers it; if not, one source is proved by hand only, and the gate names it.

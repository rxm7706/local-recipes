---
title: "pyforge-knowledge-packs: test design"
template: test-design
label: "System Test Design"
version: 1.0.0
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/reviews/review-spine-2026-12-25.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/ (the first product's test design, read for form only)"
---

# pyforge-knowledge-packs: test design

One document, not two: the product is one command-line process with no service, so there is nothing for a separate
architecture document to hold that the [spine](../arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md)
does not. The [PRD](../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md)'s invariants are INV-1 to
INV-18; its epics are `E01` to `E13`. Release Keep (`E01` to `E07`) is planned in full here; later releases in
outline. Nothing is built, so nothing here has run. Every number is *proposed* unless it names its source.

## Summary

**The risk that matters is a false green:** the check exits 0 while a pack is behind. Two independent reviews of the
spine found five different ways to reach it (a filter that leaves no sighting, a skipped line, an error that exits
with the wrong code, a misread name, a known gap that excused too much). Each is closed in words. Tests must close
each in code, and keep it closed: **every way to reach exit 0 without judging a pin needs a test that fails.**

## Testability of the design

**What helps.** Every module under `cli` is a function of files to a list of items, with no clock, network or state
(spine, *Design paradigm*). So most behaviour is testable on a folder of fixtures, and results are exact strings.

**What needs care.**

| Concern | Why | What the test design does |
|---|---|---|
| Links on Windows | A checkout without symbolic-link support leaves plain files | A fixture where links arrive as files, on every system; one Windows lane for real links |
| The sandbox gate (spine, knowledge-packs:AD-3) | No tool is chosen yet; macOS and Windows may have none | Linux only is required for the gate; the first Story names the tool |
| Lock formats move | `pixi.lock` has had seven format versions (T2) | One fixture for each accepted version; an unaccepted version must exit 2 |
| Harness command lines move | Read on one day (T4) | Keep needs none; the proof's adapter is tested on recorded transcripts |
| Parse time of a large lock | This repository's `pixi.lock` took 0.4 s with PyYAML's C loader and 2.6 s without (measured 2026-12-25) | A budget test on a generated lock, and the spine asks for the C loader where it exists |

**Gap for the spine or PRD.** Neither states a time budget for `check`. *Proposed:* under 5 seconds on a repository
whose lock is 5 MB, on the slowest supported runner.

## Risk register

Probability and impact 1 to 3; score is the product; 6 and above is high.

| Id | Risk | Category | P | I | Score | Mitigation and test | Owner |
|---|---|---|---|---|---|---|---|
| R-01 | A pin is never judged and the run exits 0 | Data | 3 | 3 | **9** | For each way a pin can be skipped, a fixture that must not exit 0 (see [the false-green set](#the-false-green-set)) | E04, E05 |
| R-02 | A reader gives wrong versions or places on a real lock | Data | 2 | 3 | **6** | Golden answers on fixtures of each format version; rehearsal on this repository's own lock | E04 |
| R-03 | An error exits 1 or 0, so a crash reads as a judgment | Technical | 2 | 3 | **6** | Fault injection for every module boundary; all must exit 2 (INV-7) | E02, E05 |
| R-04 | A writing command destroys a person's file or folder | Data | 2 | 3 | **6** | File-system watch on every writing command; foreign folder in a link folder; refusal before first write | E01, E03 |
| R-05 | Links break on a system or checkout | Technical | 3 | 2 | **6** | Plain-file links fixture; Windows lane; `copy` mode round trip | E01 |
| R-06 | The built package imports the estate or reads outside its folder | Technical | 2 | 3 | **6** | Copy the folder alone, build, install, run (INV-1); scan of the wheel | E01 |
| R-07 | A release carries the wrong version or starts on the wrong tag | Operations | 1 | 3 | 3 | Tag and version equality step; tag patterns tested against other tags | E01 |
| R-08 | A dependency reaches the network or starts a process | Security | 1 | 3 | 3 | Sandbox gate on the installed commands | E05 |
| R-09 | A pack or config makes the tool read or write outside the repository | Security | 2 | 3 | **6** | Path-escape fixtures, links included; safe loaders; size bound | E02, E05 |
| R-10 | Config append corrupts a hand-written file | Data | 2 | 2 | 4 | Append to files with comments, inline tables and other orders; parse before write | E01, E03 |
| R-11 | The standard and the specification's validator disagree | Technical | 2 | 2 | 4 | Both run on every fixture; a difference fails | E02 |
| R-12 | A noisy check makes people loosen pins | Business | 2 | 2 | 4 | Not a test: the PRD's OKR-3 measures it | Product |
| R-13 | A harness changes how it loads skills | Business | 3 | 2 | **6** | Dated harness table; a watched session, on a person's ask | E07, E12 |
| R-14 | A proof session reads the answers or the repository | Data | 3 | 2 | **6** | Listings of both copies; transcript with an outside read is set aside | E10 |

## Test levels

| Level | What runs | Where |
|---|---|---|
| Unit | `model`, `versions`, each reader, the standard's rules, the join | On every change |
| Fixture repository | The command line, end to end, on a small folder per reader, code and refusal | On every change |
| Isolation | Import contract; fault injection | On every change |
| Built package | The wheel in a clean environment; the sandbox gate (Linux) | Before a release, and on a change to packaging |
| Matrix | Linux, macOS, Windows on the oldest and newest Python | Before a release |
| Rehearsal by hand | The wheel on a copy of this repository | Before release Keep |

Nothing needs a browser, a database, a container or a model in release Keep.

## Coverage plan

Priority: **P0** a release cannot go without it; **P1** must pass or be waived with a reason; **P2** should pass; **P3**
when cheap. Scenario counts are estimates.

### The false-green set

All P0. Each ends in an exit code that is not 0.

| Way to skip a pin | Expected |
|---|---|
| Name misspelt in the registry | 2, `pin-not-found` |
| Environment or platform misspelt | 2, `pin-not-found`, places listed |
| A place key the reader never sets | 2, `pin-not-found` |
| Two versions, no place | 2, `pin-ambiguous` |
| Package listed without a version | 2, `version-missing` |
| Skipped requirement line names the package | 2, `lines-skipped` |
| Unknown lock format version | 2, `format-unknown` |
| Lock or record that does not parse | 2, `file-unreadable` or `record-invalid` |
| Card that names the mark and does not parse | 2, `file-unreadable` |
| File over the size bound | 2, `file-too-large` |
| Any uncaught error inside a function | 2 |
| Known gap for one version, a second version appears | 1, the second is judged |
| Pin in the record, none in the registry, and the reverse | 1 |
| Marked folder with no block | 1, `pack-not-in-registry` |

### By epic

| Epic | P0 | P1 | P2 | P3 | What the P0 set holds |
|---|---|---|---|---|---|
| E01 Install and prepare | 8 | 6 | 3 | 1 | Alone build and install; `init` writes only what it names; a second `init` writes nothing; `--version` |
| E02 The standard | 15 | 20 | 8 | 2 | Every form code has a fixture that fails and one that passes; INV-16 and INV-17 |
| E03 The scaffold | 5 | 5 | 2 | 1 | The laid pack passes as a draft; refusals write nothing |
| E04 Registry and readers | 20 | 25 | 10 | 3 | Golden answers per reader per format version; key path cases |
| E05 The check | 18 | 14 | 6 | 2 | The false-green set; exit codes; the seven parts of the message |
| E06 Refresh | 2 | 4 | 2 | 1 | `refresh` writes nothing; `page` prints the installed file |
| E07 The skill | 1 | 3 | 2 | 1 | The laid skill passes the validator and names no harness |
| **Total** | **69** | **77** | **33** | **11** | about 190 scenarios |

### Invariants to tests

| Invariant | Test | Level | Priority |
|---|---|---|---|
| INV-1 | Folder copied alone builds and passes; wheel imports no `pyforge` | Built | P0 |
| INV-2 | Release instructions name a package only | Fixture | P2 |
| INV-3 | `watch` and `prove` without `--ask` exit 2 and open nothing | Isolation | P0 |
| INV-4 | Commands of Keep run in the sandbox | Built | P0 |
| INV-5 | Licence scan of the wheel | Built | P1 |
| INV-6 | Tag patterns against a table of tags; version equality step | Unit | P1 |
| INV-7 | Three fixtures per checking command, and fault injection | Fixture, isolation | P0 |
| INV-8 | A fixture per reader kind; the message holds seven parts | Fixture | P0 |
| INV-9 | Sandbox gate | Built | P0 |
| INV-10 | File-system watch per command | Fixture | P0 |
| INV-11 | Two runs compare equal (Show) | Fixture | P1 |
| INV-12 | Schema has no version field outside a gap row | Unit | P1 |
| INV-13 | Validator and standard on every fixture | Fixture | P0 |
| INV-14 | No code path writes a gap row; a closed gap exits 1 | Unit, fixture | P0 |
| INV-15 | A draft through every command | Fixture | P1 |
| INV-16 | Three refusal fixtures | Unit | P0 |
| INV-17 | Link that leaves fails; prose path passes | Unit | P1 |
| INV-18 | Unlisted contract and schema exit 2 and name the page | Fixture | P0 |

### Later releases, in outline

| Release | What is tested | Cannot be automated |
|---|---|---|
| Show | Pages equal across runs; a lock refresh changes no page; drafts have none | A person reads the pages |
| Prove | Watch on recorded answers; grading on recorded transcripts; both proof copies listed | A real proof run and a real sighting in a harness, each on a person's ask |
| Share | A pack made with `pixi.lock` adopted in a repository with `uv.lock` | Nothing |

## Fixtures

Small folders under the product's `tests/fixtures/`, each a repository: one for each reader and each format version it
accepts; one for each message code (52); one for each refusal; one for each false-green way above. No fixture copies a
file of this repository (INV-1). A fixture's expected output is the whole text, compared exactly.

## Quality gates

*Proposed.*

- P0: all pass. P1: all pass, or a waiver with a reason and an owner.
- Every code of the spine has a fixture that raises it; a code with no fixture fails the build.
- Branch coverage of `check`, `readers` and `versions` at 95 percent or more.
- No test is skipped on a supported system without a written reason in the test.
- Before release Keep: the built-package lane, the matrix and the rehearsal by hand have run.

**Entry to build an epic:** its fixtures are named in its Stories. **Exit:** its rows above pass and each new test was
seen to fail with its change reverted (the repository's rule).

## Execution

On a pull request that touches the folder: unit, fixture and isolation lanes on Linux, oldest and newest Python. Before
a release: the built-package lane, the matrix, the supply checks. No lane starts a model or uses the network, except
the release's own publish step.

## For the tickets

- Each Story names the fixtures it adds and the codes it raises.
- The thin path's four trials come first and each leaves a short result file.
- `E02` owns the code list's completeness test; `E04` owns the golden answers; `E05` owns the false-green set.
- Two P0 sets depend on a tool nobody has chosen: the sandbox. The first Story of `E01` names it.

## Open items

| Item | Who | By when |
|---|---|---|
| The sandbox tool, and what stands in for it on macOS and Windows | First Story | Before `E05` closes |
| A time budget for `check` | Operator, on this document's proposal | Before release Keep |
| Coverage bar of 95 percent | Operator or station rule | Before release Keep |

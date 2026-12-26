---
title: "pyforge-knowledge-packs: test design"
template: test-design
label: "System Test Design"
version: 1.5.0
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/reviews/review-spine-2026-12-25.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/ (the first product's test design, read for form only)"
---

# pyforge-knowledge-packs: test design

One document, not two: the product is one command-line process with no service, so there is nothing for a separate
architecture document to hold that the [spine](../arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md)
does not. The [PRD](../prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md)'s invariants are INV-1 to
INV-18; its epics are `E01` to `E13`, all of which get Stories (ruling 26). Release Keep (`E01` to `E07`) is planned in
full here; later releases by epic, as far as is known today (ruling 29 of the Dream); each release's plan is revisited before it is
built. Nothing is built, so nothing here has run. Every number is *proposed* unless it names its source.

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
| The sandbox gate (spine, pyforge-knowledge-packs:AD-3) | No tool is chosen yet; macOS and Windows may have none | Linux only is required for the gate; the first Story names the tool |
| Lock formats move | `pixi.lock` has had seven format versions (T2) | One fixture for each accepted version; an unaccepted version must exit 2 |
| Harness command lines move | Read on one day (T4) | Keep needs none; the proof's adapter is tested on recorded transcripts |
| Parse time of a large lock | This repository's `pixi.lock` took 0.4 s with PyYAML's C loader and 2.6 s without (measured 2026-12-25) | A budget test on a generated lock, and the spine asks for the C loader where it exists |

**The time budget,** ruled (ruling 38): `check` ends in under 5 seconds on a repository whose lock is 5 MB, on the
slowest supported runner. Story 70.1 tests it.

## Risk register

Probability and impact 1 to 3; score is the product; 6 and above is high. *Closed by* names the Story whose tests or
record close the risk.

| Id | Risk | Category | P | I | Score | Mitigation and test | Owner | Closed by |
|---|---|---|---|---|---|---|---|---|
| R-01 | A pin is never judged and the run exits 0 | Data | 3 | 3 | **9** | For each way a pin can be skipped, a fixture that must not exit 0 (see [the false-green set](#the-false-green-set)) | E04, E05 | 60.5 |
| R-02 | A reader gives wrong versions or places on a real lock | Data | 2 | 3 | **6** | Golden answers on fixtures of each format version; the rehearsal on this repository's own lock, checked at publication (Story 70.3) | E04 | 69.3, 69.4, 59.2; 70.2 |
| R-03 | An error exits 1 or 0, so a crash reads as a judgment | Technical | 2 | 3 | **6** | Fault injection for every module boundary; all must exit 2 (INV-7) | E02, E05 | 69.2, 60.5 |
| R-04 | A writing command destroys a person's file or folder | Data | 2 | 3 | **6** | File-system watch on every writing command; foreign folder in a link folder; refusal before first write | E01, E03 | 56.3, 58.2 |
| R-05 | Links break on a system or checkout | Technical | 3 | 2 | **6** | Plain-file links fixture; Windows lane; `copy` mode round trip | E01 | 56.3, 69.1 |
| R-06 | The built package imports the estate or reads outside its folder | Technical | 2 | 3 | **6** | Copy the folder alone, build, install, run (INV-1); scan of the wheel | E01 | 69.1 |
| R-07 | A release carries the wrong version or starts on the wrong tag | Operations | 1 | 3 | 3 | Tag and version equality step; tag patterns tested against other tags | E01 | 56.4 |
| R-08 | A dependency reaches the network or starts a process | Security | 1 | 3 | 3 | Sandbox gate on the installed commands | E05 | 70.1 |
| R-09 | A pack or config makes the tool read or write outside the repository | Security | 2 | 3 | **6** | Path-escape fixtures, links included; safe loaders; size bound | E02, E05 | 56.1, 57.2 |
| R-10 | Config append corrupts a hand-written file | Data | 2 | 2 | 4 | Append to files with comments, inline tables and other orders; parse before write | E01, E03 | 56.1 |
| R-11 | The standard accepts what the specification's validator refuses | Technical | 2 | 2 | 4 | The validator runs on every fixture the standard accepts and must accept it; the standard is stricter by design | E02 | 57.2 |
| R-12 | A noisy check makes people loosen pins | Business | 2 | 2 | 4 | Not a test: the PRD's OKR-3 measures it | Product | — |
| R-13 | A harness changes how it loads skills | Business | 3 | 2 | **6** | Dated harness table; a watched session, on a person's ask | E07, E12 | 62.3 |
| R-14 | A proof session reads the answers or the repository | Data | 3 | 2 | **6** | Listings of both copies; transcript with an outside read is set aside | E10 | 65.1, 65.2 |
| R-15 | The watch reads nothing and reports nothing newer | Data | 2 | 3 | **6** | Refused, limited, unparseable and cut answers each exit 2 | E11 | 66.1 |
| R-16 | A proof result is read as proof of real help | Business | 3 | 2 | **6** | The report and the catalog say what was measured | E10, E08 | 65.4 |
| R-17 | A release gate passes having judged nothing | Operations | 2 | 3 | **6** | Each way in [the gates' own set](#ways-a-release-gate-can-pass-having-judged-nothing) is shown failing | E05 | 70.1 |
| R-18 | A release is published that nobody meant to publish | Security | 2 | 3 | **6** | Only the publish job can publish and every action is pinned; the required reviewer and the tag rule are checked at publication (Story 70.3) | E01 | 56.4; 70.3 |
| R-19 | Text from a repository file reaches a terminal as control sequences, or stops the output | Security | 2 | 2 | 4 | Control characters escaped, output UTF-8, one fixture | E05 | 69.2 |

## Test levels

**Every lane runs from the installed package.** It builds the wheel, installs it into a clean environment and runs
there, and it fails when a module of the product was loaded from the source folder (INV-1; the same rule as the
workbench product's). The install step fetches the two dependencies; no test step uses the network.

| Level | What runs | Where |
|---|---|---|
| Unit | `model`, `versions`, each reader, the standard's rules, the join, against the installed wheel | On every change |
| Fixture repository | The command line, end to end, on a small folder per reader, code and refusal | On every change |
| Isolation | Import contract; fault injection; recorded calls that must not happen | On every change |
| Sandbox gate | The installed commands without network and without process start; **any attempt fails the gate**, even one a dependency swallows | Before a release, Linux |
| Matrix | Linux, macOS, Windows on the oldest and newest Python | Before a release |
| Watched session, on a person's ask | A pack seen in the harness's own skill list | Before release Keep, on Claude Code, Cursor and Antigravity (rulings 18 and 24) |
| Rehearsal by hand | The wheel on a copy of this repository | Before release Keep |
| Rehearsal by hand | Each later release's own, on scratch repositories (Stories 64.4, 67.3 and 68.4) | Before that release |

Nothing needs a browser, a database or a container in release Keep, and only the watched sessions start a model.

## Coverage plan

Priority: **P0** a release cannot go without it; **P1** must pass or be waived with a reason; **P2** should pass; **P3**
when cheap. Scenario counts are estimates.

### The false-green set

All P0. None may exit 0.

| Way to skip a pin | Expected |
|---|---|
| Package name misspelt in `lookup` | 2, `pin-not-found` |
| Key path that matches nothing or two rows | 2, `path-not-found` |
| Pin `name` misspelt in the registry | 1, `pin-not-in-registry` and `pin-not-in-record` |
| Every place value misspelt | 2, `pin-not-found`, places listed |
| One place value of several misspelt | 2, `pin-not-found` |
| A place key the reader never sets | 2, `pin-not-found` |
| Two versions, no place | 2, `pin-ambiguous` |
| A sighting without a version beside one with a version | 2, `version-missing` |
| Skipped requirement line names the package | 2, `lines-skipped` |
| Unknown lock format version | 2, `format-unknown` |
| Lock that does not parse, record that does not parse | 2, `file-unreadable` or `record-invalid` |
| Card that names the mark and does not parse | 2, `file-unreadable` |
| File over the size bound | 2, `file-too-large` |
| `floor` on a held sighting, `equal` on a range | 2, `rule-not-for-kind` |
| `floor` on a specifier with no lower bound | 2, `no-lower-bound` |
| A `floor` side that is no version | 2, `version-not-compared` |
| A requirement text that is no requirement | 2, `value-not-read` |
| Unknown config key | 2, `config-invalid` |
| Config path that leaves the repository | 2, `path-leaves-root` |
| `skills-root` set and missing, no pack block | 2, `skills-root-missing` |
| Any uncaught error inside a function | 2 |
| Every pin of a pack `held = false` | 1, `no-held-pin` |
| Pin block with no reader | 1, `pin-unmapped` |
| Known gap with places named, a second version appears | 1, the second is judged |
| Known gap with no place, a second version appears | 2, `pin-ambiguous` |
| Marked folder with no block | 1, `pack-not-in-registry` |
| Snapshot file with a record and no block | 1, `snapshot-not-in-registry` |
| Snapshot file with no record and no block | 2, `record-invalid` and `snapshot-not-in-registry` |
| Snapshot block with no file | 1, `snapshot-missing` |

### Green that judges nothing, by design

These runs exit 0, and a reader could take their green to mean more than it does: no pin was judged, or a
difference was accepted. Each needs a test that compares the last line whole.

| Run | Expected last line |
|---|---|
| Every pack is a draft | `check: no pin was judged (<n> drafts). <notes> Exit 0.` |
| `--only standard` | `check: form only, no version judged. Exit 0.` |
| The config lists no pack and there is no skills root | the note `no-packs`, and `check: no pin was judged (no packs). <notes> Exit 0.` |
| `--only currency` and every pin is `held = false` | `check: no pin was judged (<n> pins not held). <notes> Exit 0.` |
| A known gap accepts a difference | `check: <n> pins judged, <m> difference accepted as a known gap. <notes> Exit 0.` |

### Ways a release gate can pass having judged nothing

All P0. Story 70.1 shows each one failing.

| Way | What fails it |
|---|---|
| A line or an invariant left out of `gates/lines.toml` | A script compares the list with the PRD it names, in the release workflow and before the tag; a test marked with a line the list does not hold fails the gate |
| A risk left out of `gates/risks.toml` | The same script, against this register |
| A risk of score 6 or more that names no test and no record | It counts as open |
| A test lane that collects no test, or a lane no job runs | The gate, and the workflow script |
| A vulnerability scan given an empty or partial list | The export must hold every package the built metadata names |
| A sandbox that confines nothing | A planted command that opens a socket, and one that starts a process, each fail the gate |
| A product workflow that never ran, so `gh pr checks` reads green | The Story names the jobs, and each is listed as pass |
| A record anyone wrote with `result: pass` | The author of the record's last commit |
| A record made for other code | The record's `commit` against the tagged commit |
| `pixi run gate` passing on one system, read as three | The publish job needs the matrix jobs and the sandbox job |

### By epic

| Epic | P0 | P1 | P2 | P3 | What the P0 set holds |
|---|---|---|---|---|---|
| E01 Install and prepare | 8 | 8 | 3 | 1 | Alone build and install; `init` writes only what it names; a second `init` writes nothing; `--version` |
| E02 The standard | 34 | 14 | 8 | 2 | Each form code has a fixture that fails and one that passes; INV-16 and INV-17 |
| E03 The scaffold | 5 | 5 | 2 | 1 | The laid pack passes as a draft; refusals write nothing |
| E04 Registry and readers | 20 | 25 | 10 | 3 | Golden answers per reader per format version; key path cases |
| E05 The check | 36 | 14 | 6 | 2 | The false-green set; exit codes; the seven parts of the message |
| E06 Refresh | 3 | 4 | 2 | 1 | `refresh` writes nothing; `page` prints the installed file; a repository's own page is named |
| E07 The skill | 4 | 3 | 2 | 1 | The laid skill passes the validator and names no harness; the three watched sessions |
| **Total** | **110** | **73** | **33** | **11** | about 230 scenarios |

Also in the epics' rows: text and JSON hold the same items (`E05`); `--help`, `NO_COLOR`, ASCII and the six last lines
(`E05`); the config search order and `--root` (`E01`); the package metadata names exactly PyYAML and `packaging`
(`E01`); the name refusals (`E03`); a repository with no Python project and the proposed link folders (`E01`); a person
goes from red to green with the refresh page alone (`E06`, a signed record).

### Invariants to tests

| Invariant | Test | Level | Priority |
|---|---|---|---|
| INV-1 | Folder copied alone builds and passes; wheel imports no `pyforge` | Built | P0 |
| INV-2 | Release instructions name a package only | Fixture | P2 |
| INV-3 | `watch`, and `prove` with a pack, without `--ask` exit 2; the recorded socket and process calls are empty | Isolation | P0 |
| INV-4 | Commands of Keep run in the sandbox | Built | P0 |
| INV-5 | Licence scan of the wheel | Built | P1 |
| INV-6 | Tag patterns against a table of tags; version equals tag; the wheel holds no file from outside the folder | Unit, built | P1 |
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
| INV-17 | Link that leaves fails; prose path passes | Unit | P0 |
| INV-18 | Unlisted contract and schema exit 2 and name the page | Fixture | P0 |

### Later releases, by epic

Priority as above. Each row is a scenario group; the epic's Stories name their tests.

| Epic | P0 | P1 | P2 | Cannot be automated |
|---|---|---|---|---|
| E08 Pages | Equal bytes across two runs; a lock refresh changes none; drafts have none; `page-stale` for a differing, missing or orphaned page; no write outside the pages folder, no network, no process | `publish-snapshots = false`; links into `references/` rewritten; a hand-written file stays | Catalog order; "no gain" shown | A person reads the pages |
| E09 Coverage | Each manifest reader's whole answer; a package not used is a note; wanted rows untouched | The list file with groups and comments; PEP 503 matching | A name in two ecosystems | Nothing |
| E10 The proof | Both copies listed and hold no answer; a scratch folder inside the root refused; no `--ask`, no session; a read outside sets the question aside | Recorded transcripts graded; the run file and the row's fields; no `proofs-file`, no session; `proof-no-gain` | A harness with no adapter gets the copies, the run file and the hand route | One real run, on a person's ask |
| E11 The watch | No `--ask`, no connection; refused, limited and cut are exit 2, never "nothing newer"; exit never 1 | Both list kinds; commit pins; a tag that does not match | A redirect to another host refused | A real upstream, on a person's ask |
| E12 Harness evidence | No level above its evidence; a broken evidence file fails the build; `measured` without its proof rows fails it | The 90-day mark at 90 and 91 days | `init` proposes from the same table | A person's sighting in each harness |
| E13 Taking a pack | Both ways across `pixi.lock` and `uv.lock`; refusals write nothing | `pin-unmapped` until filled; `held = false`; origin kept | A pack of another contract version refused | Nothing |

Ways to a green result that judged nothing, in the later releases. Each is a row with its own test.

| Command | Way | Expected |
|---|---|---|
| `pages --check` | A page that is missing, or one that nothing produces | 1, `page-stale` |
| `pages --check` | No `pages-folder` | 2, the refusal |
| `prove` | No `--ask` | 2, the refusal, and no session |
| `prove` | A question whose transcript shows a read outside its copy | the question counts for neither side, and the row says how many |
| `prove --grade` | A transcript that is missing | 2, the refusal, and no row |
| `watch` | A refused, limited, unparseable or cut answer | 2, `upstream-unreadable` |
| `watch` | A tag pattern that matches no tag, or a source of an unknown kind | 2, `upstream-unreadable` |
| `adopt`, then `check` | A pin that no one mapped | 1, `pin-unmapped` |
| `adopt` | A pack of a contract number this release does not read | 2, the refusal |

Risks of later releases, added to the register: **R-15** a watch reads nothing and says nothing newer (2 x 3 = 6, E11);
**R-16** a proof result is read as proof of real help (3 x 2 = 6, the report says what it measured, E10).

R-14, R-15 and R-16 belong to release Prove, and every other risk to release Keep.

## Fixtures

Small folders under the product's `tests/fixtures/`, each a repository: one for each reader and each format version it
accepts; one for each message code (54 in release Keep); one for each refusal; one for each false-green way above. No fixture copies a
file of this repository (INV-1). A fixture's expected output is the whole text, compared exactly, with the one value
that comes from the clock, `captured` in a new pack, masked.

## Quality gates

*Proposed.* Each gate is a command that exits 0, or a signed record that a command checks: a person's walk or session is
a record with its commit, date, steps and result. These rules are the workbench product's, adopted here.

- A test says what it covers with `@pytest.mark.covers("E05-L01")` or `@pytest.mark.covers("INV-7")`, and its priority
  with `@pytest.mark.priority("P0")`. The folder registers both markers and a run fails on any other. Each Story marks
  its tests as it writes them. A gate finds a passing test or a signed record for every numbered line of the release's
  epics and every invariant in scope, and fails on a marker that names a line its list does not hold.
- P0: all pass. P1 and P2: all pass, or a waiver with a reason, an owner and an expiry.
- Of the risks of the release being published: none with score 9 is open, and each with score 6 has its test or its
  signed record, or the operator's waiver with an expiry.
- The gate reads only files of the product's folder: `gates/lines.toml`, `gates/risks.toml`, `gates/waivers.toml`
  and the records under `gates/records/`. `gate-release` also reads the release workflow, the PRD and this test design
  at the paths it is given.
- A signed record is a Markdown file under `gates/records/` whose frontmatter holds `commit`, `date`, `by` and
  `result` (`pass` or `fail`), with each step in its body. A harness record also holds `harness`, `version` and `level`
  (pyforge-knowledge-packs:AD-18).
- A signed record counts only where the commit that last changed the file is authored by the maintainer that the
  folder's `pyproject.toml` names. One limit: an agent session on the maintainer's machine commits under the same name,
  so this check cannot tell the maintainer's record from one an agent wrote.
- At publication, the `commit` of each signed record is an ancestor of the tagged commit, and between the two no file under the folder's `src/`, nor its lock, has changed. Otherwise `gates/waivers.toml` holds an
  unexpired waiver that names the record.
- The author rule holds for `gates/waivers.toml` too. The history checks are gates run in a checkout, not lanes of
  INV-1's copy test, and they fail where there is no history. The author is matched on the git author name that the
  folder's `pyproject.toml` lists.
- Each trial of the thin path leaves a record under `gates/records/` (`trial-alone.md`, `trial-readers.md`,
  `trial-keys.md`, `trial-join.md`) with `commit`, `date`, `by` and `result`, and each command with its exit value. A trial record is the
  builder's and no signed record: the gate fails where one is missing or its `result` is not `pass`, and checks neither
  its author nor its age.
- Release Keep's invariants in scope are 1, the first half of 2, 4 to 10 and 12 to 18. INV-3 and INV-11 belong to
  later releases, and the second half of INV-2 cannot hold before a release exists.
- Every code of the spine has a fixture that raises it; a code with no fixture fails the build.
- Branch coverage of `check`, `readers` and `versions` at 95 percent or more.
- No test is skipped on a supported system without a written reason in the test. No test sleeps for a fixed time.
- Before release Keep: the sandbox gate, the matrix, the rehearsal by hand and the three watched sessions.
- Supply: the sdist's contents listed and read; no file from outside the folder; attestations made and read back from
  PyPI; tag equals version.
- Scans: `bandit` over `src/` reports no finding of medium severity or higher, and `pip-audit` reports no known
  vulnerability in the runtime dependencies exported from the folder's lock as a requirements file, or a waiver names
  it. The export holds every package the built metadata names, or the gate fails. `pip-audit` reads an advisory service,
  so it is a lane of its own and no test step.
- Licences: each runtime dependency's installed metadata names MIT, BSD-2-Clause, BSD-3-Clause or Apache-2.0.

**Entry to build an epic:** its fixtures are named in its Stories. **Exit:** its rows above pass and each new test was
seen to fail with its change reverted (the repository's rule).

## Execution

On a pull request that touches the folder: unit, fixture and isolation lanes on Linux, oldest and newest Python, each
from the installed wheel, P0 first. Before a release: the sandbox gate, the matrix, the supply checks and the scans.
`pixi run gate` runs on one system what one machine can run. The matrix and the sandbox are jobs of a workflow, and the
release workflow's publish job needs each of them. No test step starts a model or uses the network.

## For the tickets

- Each Story names the fixtures it adds and the codes it raises.
- The thin path's four trials come first. Each leaves a record under `gates/records/`.
- Release Keep's gates (Story 70.1) own the code list's completeness test; `E04` owns the golden answers; `E05` owns
  the false-green set.
- Two P0 sets depend on a tool nobody has chosen: the sandbox. The first Story of `E01` names it.

## Open items

| Item | Who | By when |
|---|---|---|
| The sandbox tool, and what stands in for it on macOS and Windows | First Story | Before `E05` closes |
| How the estate's local gate learns of the product's lanes, which a workflow of its own starts | Steward | Blocks no Story of the product |

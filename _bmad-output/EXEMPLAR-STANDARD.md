---
title: The Dream-to-Code operating model
type: companion
spec: pyforge-marshal
status: ready
created: "2026-07-27"
updated: "2026-12-26"
---

# The Dream-to-Code operating model

This page is the standard of how this estate goes from a Dream to code. It holds the invariants, the initiative that is
the reference, what an initiative's folder contains, where each initiative stands, what a station's tests must have,
and how to verify all of it.

**Who reads it.** The owner of a new station or a new product, and anyone who changes a check that judges one.

**What it does not hold.** It points to these pages and copies none of them:

| For | Read |
|---|---|
| The names, statuses, ids, folders and markers of the chain, and the order of its steps | `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` |
| How a product is planned, reviewed and released | `docs/how-to/plan-and-build-a-pyforge-product.md` |
| The tiers, the policy lines and the pull request checklist | `AGENTS.md` |
| The installed BMAD skills and who wields each | `docs/reference/bmad-estate-llms-full.md` |
| Every detector, its scope and its task | `docs/reference/detectors.md` |
| What an exit code means in each program | `docs/reference/judgement-vocabulary.md` |

Where this page and the chain standard disagree on a name, a status, an id or a folder, the chain standard wins and this
page changes.

## What the standard is for

One question must have a mechanical answer for every initiative: *is this station's record complete, and does the code
still answer to it?* The initiatives grow at different speeds and hold different work, so their shape has to be the same
for the question to have one answer. The invariants fix that shape, the checks decide it, and the conformance table says
where each initiative stands.

A rule on this page names the check that holds it. Where no check holds a rule, the page says so. A rule without a check
is held by a reader's care and by review alone.

## The invariants

There are six. They bind every Dream, every Spec, every initiative and every detector. None has an exception for a small
piece of work: a tier with nothing to say says so in one line, and a judgement of size is not something a check can read.

| Invariant | Held by | Holds at |
|---|---|---|
| INV-0, INV-1, INV-2, INV-3 | `dream-chain` | exit 0 |
| INV-4, that a detector is owned | `spec-surface`, and the registry in `scripts/detectors.py` | exit 0 |
| INV-4, that the owner is not the subject | the three tests named under INV-4, for doctor's sources and the two shared gates; for any other script, no check | the tests pass |
| INV-5, one declaration and one register | one check for each convention, listed under INV-5 | exit 0 |

A doctor source exits 0 when nothing fails and 2 when something does. A finding whose name ends in `-unevaluable` is a
warning that the source could not read its input: it exits 0 and it is no pass.

`chain-completeness` has invariants of its own, INV-A to INV-D. They are that detector's and are not on this page.

### INV-0: every Spec declares its owner Dream

**Rule.** A Spec is a slug that an initiative ticket names in its frontmatter. The ticket's `owner-dream:` mapping gives
that slug the path of its Dream.

**Why.** Without the link the chain cannot be walked, and INV-1 and INV-2 cannot be measured.

**The check.** `dream-chain` reads `owner-dream:` and `surface:` of the nine initiative tickets. `memlog-fidelity-check`
also holds that each Dream named there exists.

**How it fails.** `spec-without-dream-link`, for a slug in `surface:` that `owner-dream:` does not name. A frontmatter
block that does not parse is `unparseable-frontmatter`, a warning, and is never read as "no Spec".

### INV-1: every Dream has a Spec

**Rule.** Every file of `docs/dreams/` except its README has a Spec. No status is exempt, `dreamt` and `archived`
included.

**Why.** The Spec of an early Dream is what makes the Dream reviewable. The Spec of an abandoned one records what was
abandoned and why.

**The check.** `dream-chain`. A Spec covers a Dream through `owner-dream:`, through `covers-dreams:`, or through a
`## Satellite: <title>` heading of its ticket that holds the Dream's title.

**How it fails.** `dream-without-spec`, naming the Dream, its owner and the ticket where the Spec belongs.

### INV-2: owning is becoming, at the planning tier

**Rule.** A Dream names one station in `owner:`, and its whole planning chain sits in that station's initiative
(Charter § *5. The Stations*).

| Dream `owner:` | Its chain sits in |
|---|---|
| a station (`marshal`, `mason`, `atlas` and the rest) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/` |
| `guild` | `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/` |

`guild` owns only what no station can: the Charter, and a gate that judges all eight stations. The `guild_dreams` list of
`docs/governance/guild-roster.json` names those Dreams, and adding to it is a decision of the Charter.

A product or a cross-station seam is no owner. It is a Spec of its own in the ticket of the station that owns it, with a
`fold-exemption:` from the roster's closed list, and its documents sit in a folder named for it in that initiative.

**Planning home and package identity are two things.** What a Spec ships is its `surface:`. The Spec of a product sits in
its owner's initiative and the product keeps its own package.

**Why.** An unowned Dream is work nobody answers for. A chain filed away from its owner makes the owner look clean while
its findings sit elsewhere.

**The check.** `dream-chain`, and `bmad-drift` for a Dream that names no station (`dream-unowned`). `chain-sprawl`
refuses a new Dream file or Spec that has no exemption.

**How it fails.** `spec-location-mismatch` for a Spec outside its owner's initiative, `owner-unassigned` for a Dream that
claims `guild` and is not in the roster's list.

### INV-3: one build tree, sharded

**Rule.** All planning sits in one program tree, `_bmad-output/program-pyforge/`. Each station's initiative holds a PRD
folder, an architecture folder and a breakdown, `tickets/tickets.toml`, whose epics each have a folder. The guild's
initiative has no PRD and no architecture: it owns no product.

**Why.** Every reader, human or program, finds the same document in the same place for every station. One resolver,
`pyforge.core.planning_store`, answers where that place is.

**The check.** `dream-chain` for the three parts. `chain-completeness` for the tree inside them: each epic of the
breakdown has a folder, each folder is in the breakdown, each plan belongs to an entry.
`tests/scripts/test_planning_store_has_one_resolver.py` for the resolver.

**How it fails.** `prd-not-sharded`, `architecture-not-sharded` and `epics-missing`, each naming the initiative and the
skill that writes the missing part.

### INV-4: every detector has an owning station, and it is never the station it judges

**Rule, first half: a detector is owned.** A source of doctor's has a row in the registry
`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py` that names the station it judges and the
station that owns it. A detector that is a script is claimed by one Spec's `surface:`.

**Rule, second half: the owner is not the subject.** A station keeps its own guards before it writes. It is not the final
word on itself, and it may not weaken, re-threshold or disable a check that judges it (Charter § *6. Doctor*). A gate
that can red all eight stations belongs to no station: the coverage gate is in the surface of the guild's initiative.

**Why.** A station that owns the check of its own work grades itself, and the grade fails in the one case that matters,
when that station's own code is what broke.

**The checks for the first half.**

- `spec-surface` fails a tracked file that no Spec claims and `scripts/spec_surface_allowlist.txt` does not list
  (`ungoverned`). An allowlist line is an exemption with its reason, not an owner.
- `scripts/detectors.py` fails a script that looks like a detector and declares no scope or has no task.
- `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py` fails a source with no registry row.

**The checks for the second half.**

- `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py` fails a source of doctor's that imports the
  package of a station it judges. It allows one import, with its reason written beside it: the `warden-doctor` source
  relays what warden reports of its own environment, which is no judgement of an artifact.
- `src/shared/packages/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py` and
  `src/shared/packages/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py` hold the two gates that
  judge every station outside every station's package.

**What no check holds.**

- For a detector that is a script, nothing compares its owner with its subject, and nothing fails a script that two
  Specs claim. On 2026-12-26 the scan finds 30 such scripts: 22 in one Spec's surface, one
  (`scripts/llms_full_check.py`) in two, and seven on the allowlist with no owner.
- Doctor owns every source of its registry. One of them, `env-hygiene`, names doctor as its subject too, and the sources
  whose subject is the whole fleet judge doctor's own initiative with the rest. No other station judges that row.

### INV-5: one convention, and one register of its exceptions

**Rule.**

1. A convention is declared once. Code reads the declaration and never carries a copy.
2. A detector never carries a private accommodation for one station. Such a branch is a second copy of the convention,
   free to drift from the first, even while it works.
3. A deviation is fixed in the data. Where the data cannot change, the exception has a row in that convention's one
   register, with its reason. A register that is a dated baseline only shrinks.

**Why.** A private accommodation hides a deviation from every other reader. Four programs that each guess at one
station's shape are four places to repair.

| Convention | Declared in | Its register of exceptions | The check |
|---|---|---|---|
| Stations, Dream statuses, exemption reasons, exit codes | `docs/governance/guild-roster.json` | the `KEPT` tables of the test | `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py` |
| The estate's names, and the terms no tracked file holds | `docs/governance/canonical-names.toml` | the same file's `[[check.skip]]` and `exempt` | `canonical-names-check` |
| Where the planning store is | `src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py` | the `PINS` table of the test, empty | `tests/scripts/test_planning_store_has_one_resolver.py` |
| One Dream and one Spec for each station | the roster's `fold_exemptions` | the unit's own `fold-exemption:`, and `docs/governance/chain-sprawl-baseline.json` | `chain-sprawl` |
| A requirement cites a capability | the chain standard § 12 | `docs/governance/fr-baseline.json` | `fr-without-cap` |
| A capability is cited by its prefixed id | `docs/foundry/capability-id-map.yaml` | `scripts/cap_citation_files.toml` | `cap-citation-check` |
| An architecture decision is cited with its spine | the station's spine | `scripts/.ad-citation-baseline.json` | `ad-citation-check` |
| A tracked file has a governing Spec | each ticket's `surface:` | `scripts/spec_surface_allowlist.txt` | `spec-surface` |
| One Python version | `pixi.toml`, the `interpreter` feature | none | `target-version-check` |

**What no check holds.** Rule 2 has no check of its own. Review holds it, with this question: does this branch name one
station?

## The Exemplar

**`initiative-pyforge-mason` is the reference.** Copy its shape when you lay a new station's chain, and compare with it
when a document and a check seem to disagree.

**How the reference is chosen.** It is a station initiative that no check of the
[conformance table](#conformance-status) fails, that shows every part of this standard, and that is judged by checks
another station owns. The reference follows the table when it changes. On 2026-12-26 no check of the table fails doctor,
mason, scribe or warden:

- warden's PRD has no memlog and no status;
- doctor and scribe have no `integration/` suite, and doctor owns the checks that judge it;
- mason is left.

**What to copy from it:**

- one Dream, `docs/dreams/pyforge-mason.md`, at `specified`, with every later idea a dated section of it;
- a ticket whose frontmatter names one Spec, its Dream and its surface;
- a PRD, an architecture and a brief, each in its own dated folder with its own memlog;
- every capability in four places that agree: the ticket, the companion, the id map and the ledger;
- three test suites, `unit/`, `integration/` and `meta/`, and a test that holds the split of its two halves.

**What not to copy from it.** Three requirements are open there, and no check fails them: two References lines of its
ticket and three folder names in its README lead nowhere, and seven of its files are of no registered kind.

### The stages of a chain

A chain has sixteen stages. `scripts/fleet_scan.py` declares them, and
`python -m pyforge.doctor.sources chain-completeness --layers --project pyforge-<station>` reports which a station holds.
A stage that does not apply is declared so: `ux` applies only to a chain with a user interface of its own.

| Stage | Where it sits | Who writes it |
|---|---|---|
| Dream | `docs/dreams/pyforge-<station>.md` | the owner, with the operator's words verbatim |
| Deck | `presentations/pyforge-<station>/project/` | herald (`docs/how-to/presentation-deck.md`) |
| Spec | the initiative ticket and its `.memlog.md` | `bmad-agent-po` |
| Research | dated `domain-`, `market-` and `technical-` folders, and `research/` | `bmad-deep-recon` |
| Brief | `brief-pyforge-<station>-<date>/` | `bmad-agent-analyst` |
| PRD | `prd-pyforge-<station>-<date>/` | `bmad-agent-pm` |
| UX | a `ux-` document in the initiative folder | `bmad-agent-ux-designer` |
| Architecture | `architecture-pyforge-<station>-<date>/` | `bmad-agent-architect` |
| Context | `AGENTS.md`, or the package's own | `bmad-project-context` |
| Epics | the breakdowns, `tickets.toml`, and each epic's file | `bmad-agent-po` |
| Sprint | the statuses, read from the same breakdowns and the plans they join | `_bmad/method/scripts/tickets.py` |
| Test architecture | the package's `tests/` | `bmad-tea`, and each Story's builder |
| Gates | dated `implementation-readiness-report-` folders | whoever reviews the plan's readiness, by hand |
| Code | `src/shared/packages/pyforge-<station>/` | `bmad-agent-dev`, dispatched by marshal |
| Verified | the pixi task `pyforge-<station>-test` | the Story that adds the test |
| Retrospective | `retros/`, and `epic-<slug>-retrospective.md` beside an epic | `bmad-retrospective` |

## The initiative folder in detail

The tree is drawn in the chain standard § 1. This section says what each kind of file is for, who writes it, and what
fails when it is wrong. The registry of the kinds is the shape rules of
`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py`, and a new kind is added there first.

**The contract**

| File | What it holds | Written by | Held by |
|---|---|---|---|
| `initiative-pyforge-<station>.md` | the Spec: its capabilities and requirements, one line each, then Constraints, Boundaries, References and Notes. Its frontmatter carries `owner-dream:`, `covers-dreams:`, `surface:` and `fold-exemption:` by Spec slug | `bmad-agent-po` | `dream-chain`, `spec-lint`, `ticket-trace` |
| `.memlog.md` | the decisions, one line each, oldest first; a decision is written here before the line it changes | the memlog script of `bmad-agent-po`, append only | `memlog-fidelity-check` |
| `capabilities-pyforge-<station>/` | one section for each capability: its intent and its success | `bmad-agent-po` | `capability-ledger` |
| `contract.md` | the public surface of the station's package | the Story that changes the surface | the package's `tests/meta/test_public_contract.py` |
| any other companion | one enumeration that a line of the ticket compresses | the Story that changes it | see [the kernel/companion rule](#the-kernelcompanion-rule) |

**The planning documents**

| File | What it holds | Written by | Held by |
|---|---|---|---|
| `prd-pyforge-<station>-<date>/` | the PRD, its `.memlog.md`, and any addendum or review | `bmad-agent-pm` | `dream-chain`, `fr-without-cap` |
| `architecture-pyforge-<station>-<date>/` | the spine of decisions, its `.memlog.md` and its `reviews/` | `bmad-agent-architect` | `dream-chain`, `ad-citation-check` |
| `brief-`, `domain-`, `market-` and `technical-` folders, `research/` | the inputs, each in a folder or file with its date | `bmad-agent-analyst`, `bmad-deep-recon` | `chain-currency-sweep-check`, by date |
| `test-architecture.md` | each Story against the tests that cover it | generated by `scripts/bmad_tea_playwright.py` | `tea-playwright-check` |
| `test-design-architecture.md`, `test-design-qa.md`, `test-design/` | the risks and the levels that answer them | `bmad-tea-test-design` | review |

**The tickets**

| File | What it holds | Written by | Held by |
|---|---|---|---|
| `tickets/tickets.toml` | one `[[epic]]` for each epic, in build order | `_bmad/method/scripts/tickets.py` | `chain-completeness` |
| `tickets/epic-<slug>/epic-<slug>.md` | the epic: what it covers and what must stay true | `bmad-agent-po` | `ticket-trace`, `spec-lint` |
| `tickets/epic-<slug>/tickets/tickets.toml` | one `[[entry]]` for each Story, with `covers` and `after` | `_bmad/method/scripts/tickets.py` | `chain-completeness`, `forward-dependency` |
| `story-<slug>.md`, and `bug-` and `spike-` files | the Story's requirements and how each is verified | `tickets.py pull`, then `bmad-agent-po` | `spec-lint`, `ticket-trace` |
| `story-<slug>-plan.md` or `story-<slug>-result.md` | the Story's status and its build record | `bmad-agent-dev`; marshal marks `done` when the Story lands | `chain-completeness`, `story-status`, `ledger-regression` |
| `epic-<slug>-retrospective.md`, `retros/` | what the work taught | `bmad-retrospective` | `chain-currency-sweep-check`, by date |

**The records beside them**

| File | What it holds | Written by | Held by |
|---|---|---|---|
| `deferred-work-ledger.md` | each deferral, its evidence and its resolution | `scripts/deferred_work_intake.py`; a person writes the resolution | `deferred-work` |
| `marshal-policy.toml` | the station's settings for a dispatch, where they differ from marshal's defaults | by hand, reviewed | `marshal config` reads it |
| `rekey-<date>.md` | the old and new id of everything a fold renumbered | the pull request that folds | `ledger-regression` reads it |
| `retired-<date>.md` | the key of each `done` Story a pull request removes because what it built is gone | the pull request that removes them | `ledger-regression` reads it |
| `README.md` | what the folder holds and where it differs from the others on purpose | by hand | no check |
| `<unit>/` | the documents of one Spec unit: a seam's contract, or a product's whole plan | the unit's owner | the checks of each kind above |

Execution output is not here. It sits in `_bmad-output/projects/pyforge-<station>/implementation-artifacts/`, which git
ignores, and nothing under it is ever tracked.

## The conformance table

The requirements come first, and the status of each initiative follows. A requirement's number is stable: cite it as
*requirement 7 of the conformance table*.

### The requirements

| # | Requirement | Why it is load-bearing | The check |
|---|---|---|---|
| **1** | The PRD is `prd-<slug>-<date>/prd-<slug>-<date>.md`, with its `.memlog.md` beside it. A product's decisions are on its initiative's memlog | One place to look, and the reason behind each line beside it | `dream-chain` holds the folder; none holds the memlog |
| **2** | The architecture is `architecture-<slug>-<date>/architecture-<slug>-<date>.md`, with its `.memlog.md`. A product's folder opens with `arch-spine-` | The same | `dream-chain` for the folder, `memlog-fidelity-check` for the memlog |
| **3** | The PRD and the architecture carry `status`, `created` and `updated` | A reader who was not there can tell whether a document is final and how old it is | none |
| **4** | Each capability has a line in the ticket, a section in the companion, a row with a marker in the id map and a row in the capability ledger | The Spec is the unit of contract. The four places answer four questions: what, how it is proved, where it stands, where it goes | `capability-ledger` for the ledger and the id map; none for the section or the marker |
| **5** | `sources:` lists what the ticket is derived from, `companions:` lists what a reader downstream must read, and every path in both exists | Two relationships. Mixed, they leave no answer to *what is normative here?* | none |
| **6** | Each companion is named in the ticket's body, by the line it enumerates or under References, and every reference resolves | A companion nobody is pointed to is documentation, not contract | none |
| **7** | A Story's files sit beside its entry in the ticket tree, and nothing under `implementation-artifacts/` is tracked | Execution output dies with its worktree, and a contract must not | the session guard, and `bmad-drift` for marshal's folder |
| **8** | A Story that has started has a plan or a result file that says where it stands | Otherwise the record reads as if nothing were built | `chain-completeness`, `story-status` |
| **9** | A deferral that a build wrote is a row of the tracked ledger, and a closed row cites its evidence | What a build put off is lost with its worktree unless a tracked file holds it | `deferred-work` |
| **10** | `README.md` says what the folder holds and explains each deliberate difference | The next reader has no session to remember | none |
| **11** | A Story's `after` names entries or epics that exist, an entry ready to start never waits on one later in build order, and each path a ticket gives as context is there | A dependency a program cannot read is one it dispatches into | `ticket-trace`, `forward-dependency` |
| **12** | Every test file sits in `unit/`, `integration/` or `meta/` | The folder tells a reader and a coverage gate which suite a test belongs to | none |
| **13** | Every file is of a registered kind, and a dated name ends in `-YYYY-MM-DD` | A file no rule names is a file no check reads | `bmad-drift`, for marshal's initiative alone |
| **14** | A package's `requires-python` is the floor its environment installs | A floor nothing runs reads as verified and is not | `target-version-check` |

### Conformance status

Measured on 2026-12-26 at commit `558afc18d`, with the commands of [Verifying conformance](#verifying-conformance).
`ok` is no finding, a number is a count of findings, and `n/a` marks a requirement that does not apply. The last column is
`chain-currency-sweep-check`: no document of the chain is older than what it is derived from.

| Initiative or unit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | Current |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| atlas | ok | ok | ok | ok | ok | ok | ok | ok | ok | stale | ok | 1 | 28 | ok | stale |
| doctor | ok | ok | ok | ok | ok | 1 | ok | ok | ok | stale | ok | ok | 8 | ok | ok |
| herald | 1 | ok | ok | 1 | ok | ok | ok | ok | ok | stale | ok | ok | 14 | ok | stale |
| marshal | ok | ok | ok | ok | ok | 2 | ok | ok | 8 | stale | ok | ok | ok | ok | stale |
| **mason** | ok | ok | ok | ok | ok | 2 | ok | ok | ok | stale | ok | ok | 7 | ok | ok |
| scribe | ok | ok | ok | ok | ok | 2 | ok | ok | ok | stale | ok | ok | 28 | ok | ok |
| steward | ok | ok | ok | 28 | ok | 2 | ok | ok | 1 | stale | ok | ok | 61 | ok | ok |
| warden | 1 | ok | 1 | ok | ok | ok | ok | ok | ok | stale | ok | ok | 13 | ok | ok |
| guild | n/a | n/a | n/a | 27 | ok | ok | ok | ok | n/a | none | ok | n/a | ok | n/a | n/a |
| `pyforge-knowledge-packs` (scribe) | ok | ok | ok | ok | none | none | ok | ok | ok | ok | ok | n/a | 22 | n/a | n/a |
| `pyforge-pipeline-workbench` (steward) | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | n/a | 43 | n/a | n/a |

`dream-chain` reports no finding for any row, so INV-0 to INV-3 hold for all of them.

**What each open cell is:**

- **1 and 3.** Herald's and warden's PRD folders have no `.memlog.md`. Warden's PRD has no `status`.
- **4.** A capability whose row of the id map has an empty marker: one of herald's, 28 of steward's, 27 of the guild's.
- **5 and 6.** Scribe's ticket lists no document of `pyforge-knowledge-packs`. A number under 6 is a line of the ticket's
  References whose path leads nowhere.
- **9.** A deferral that a plan holds and the ledger does not.
- **10.** Each station's README names folders or files that are not there. The guild's initiative has no README.
- **12.** `src/shared/packages/pyforge-atlas/tests/tools/test_live_artifactory_transport.py` sits outside the three
  suites.
- **13.** A file of no registered kind. Most are companions at the top of an initiative folder, epic memlogs and a
  product's documents. `bmad-drift` judges marshal's initiative alone, so no check fails them. The figures of scribe and
  steward leave out the files of their product, which has its own row.
- **Current.** The PRD and the architecture of atlas and marshal are dated before their code, and herald's brief before
  its research. The `--layers` command below, with `--json`, names each pair.

**This table is a measurement with a date, not a promise.** The commands decide. When they and the table disagree,
measure again and write what they say.

Two checks are not in the table because each judges a change, not a state: `ledger-regression` compares a branch with
`main`, and `spec-surface` compares the tree with the last stamped baseline. A pull request answers to both.

## The test-suite standard

**One layout, for every package:**

```
tests/
├── conftest.py        fixtures the suites share, where there are any
├── unit/              fast and isolated, tests of the CLI's contract included
├── integration/       real engines, builds and end-to-end gates
├── meta/              the package's rules about itself
├── fixtures/          data, never collected
└── _support/          helper modules, never collected
```

- **The level decides the folder, not the subject.** A test that needs something provisioned (a browser, a server, a
  built artifact) is an integration test. A test of a command's arguments and exit code is a unit test.
- **A subject is a folder inside a suite**, `unit/<topic>/` or `integration/<topic>/`, never a sibling of `unit/`.
- **A package needs `unit/` and `meta/`.** It has `integration/` when it has a test of that level. Doctor and scribe have
  none.
- No check holds the three names. `scripts/run_station_coverage_gate.py` measures these folders and nothing else, so a
  test in another folder is not measured.

**Two halves, for every station.** A module that reads the repository outside its own package carries
`pytestmark = pytest.mark.live_tree`, a marker the package's `pyproject.toml` declares. A test marked `slow` runs in
neither half and has a task of its own.

| Half | Task | Runs |
|---|---|---|
| Package | `pyforge-<station>-test` | the modules without the marker. They read nothing outside the package, so the half can judge a rebuild of it |
| Live tree | `pyforge-<station>-live-test` | the marked modules. A missing input is a failure there, never a skip |

Each task runs in `-e pyforge-<station>`. Mason, scribe and warden each hold the split with a test of their own
(`src/shared/packages/pyforge-mason/tests/meta/test_live_tree_split.py` is the one to copy), and doctor holds its package
half to the whole of its surface (`src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py`).
Steward's `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` holds that continuous
integration runs a half when any file that half reads changes.

**What every station's suites must have:**

1. `tests/meta/test_public_contract.py`, which fails when the package's public surface and the initiative's `contract.md`
   differ. All eight have it.
2. For each rule the package states about itself (one owner of an exit code, one caller of an adapter, no import of a
   judged station), a meta-test that fails on a planted violation. A guard that matches nothing is a failing test, not a
   passing one.
3. A coverage floor of 80% on each source module a pull request touches (`scripts/coverage_gates_ci.py`, task
   `pyforge-<station>-coverage-gate`). The floors are in `docs/governance/coverage-thresholds.toml`, which no station
   edits for itself. That file also sets 70% for `integration/`. No gate judges that figure:
   `scripts/run_station_coverage_gate.py` measures it for one station on request.
4. For a new test, a run that shows it failing before its fix (`AGENTS.md` § *Behavioural guidelines*).
5. For each skip, a reason in writing. Scribe keeps a closed list of its skips, and doctor pins the count of its own.

What each station's tests are about is the testing charter's, `docs/reference/test-charter.md`. The shared test tools are
the package `src/shared/packages/pyforge-testing-kit/`, and its contract is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md`.

## The kernel/companion rule

A **kernel** is a compressed normative sentence of a ticket: a requirement line or a Constraint. The word names what the
sentence does. It is never a name for the Spec (Charter § *Branding*).

> If a normative claim in the kernel cannot be reviewed or refuted without an enumeration,
> that enumeration is a **companion**: a contract, not documentation.

| Kernel claim | Without the table | Companion |
|---|---|---|
| Each dataset has one producing pipeline and a declared time to live | cannot be verified | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md` |
| Gates are never weakened, and the verify set only grows | cannot be enforced against a set nobody listed | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/gate-contract.md` |
| Three degradation markers, never interchanged | three words that look like synonyms | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/degradation-contract.md` |
| The verdict lattice is frozen at seven rungs | names an order and does not show it | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/verdict-contract.md` |

1. **The ticket holds the sentence and the companion holds the table.** A companion that argues has become a second
   kernel. Its argument goes to the memlog.
2. **The sentence names its companion inline**, and the ticket lists the companion under `companions:` and under
   References.
3. **A companion sits in the initiative folder.** A companion of one Spec unit sits in the unit's folder. The prefix
   table of `docs/foundry/capability-id-map.yaml` says which folder that is.
4. **A companion that a program can read has a test that reads it.** Every station's `contract.md` has one, and so has
   atlas's `catalog-contract.md`. A table no test reads is held by review.
5. **The capabilities companion is the one every initiative has.** The ticket says what a capability is in one clause;
   the companion keeps its intent and its success, which names the command that proves it.
6. **A capability's text changes through `bmad-agent-po`**, its decision first on the memlog, in the ticket and in the
   companion together.

## Provenance rules

1. **Never fabricate a session record.** A plan's or a result file's record says what happened. Where a session left no
   record, write one from durable evidence (the pull request, its merge date, the commits, the files changed) and label
   it as derived.
2. **A recovered original keeps its shape.** A Story file recovered word for word keeps its shape and the banner that
   says so, even where its siblings look different. Say in the README why it differs.
3. **Derive counts; do not restate them.** A number comes from the code, the tree or a command at the moment it is read.
   Where a page needs one, it gives the date and the command, as the conformance table does.
4. **A correction stays on the record, and the record is the memlog.** A wrong claim gets a `correction` line on the
   initiative's memlog that says what was claimed and why it was wrong. The page then says only what is true
   (the chain standard § 11).
5. **Your own earlier claim is not evidence.** Read the file again in the session that cites it.

**What is cited, and in which form:**

| Cited | Form | The check |
|---|---|---|
| A fact in a file | `path:line`, from the repository's root, or `path::name` for a function or a test | `deferred-work`, in a ledger's `verified:` and `resolution:` lines |
| A command's verdict | the command in backticks, then its exit code | the same |
| A capability | `<PREFIX>-CAP-n`, always with its prefix (`STEWRD-CAP-201`) | `cap-citation-check` |
| A requirement of a ticket | `<PREFIX>-REQ-n` | `ticket-trace` |
| A requirement of a PRD | `FR-n` or `NFR-n`, followed by the capability it realizes, `← <PREFIX>-CAP-n` | `fr-without-cap` |
| An architecture decision | `<spine>:AD-n`; the plain `AD-n` only inside its own project | `ad-citation-check` |
| A Story | `<epic>.<entry>`, with its station outside that station's own files (`doctor Story 83.3`) | none |
| A deferral | `DW-<STATION>-<n>` | `deferred-work` |
| A section of a page | the page's path, then § and the heading's own words | none |
| A ruling | its date, and the operator's words verbatim | none |

**A closed deferral cites what closed it.** `fixed` needs a `path:line` and a test node. `already fixed` needs a
`path:line`. `obsolete` needs a `path:line`, or a command with its exit code. `duplicate of <id>` needs a row that exists
and one cited fact.

**Never cite a file only one machine has**: a path in a home folder, or an agent's private memory. `home-path-citations`
fails it.

## Verifying conformance

Run each task as `pixi run -e pyforge-guild <task>` from the repository's root, and read the verdict from the exit code,
never through a pipe. The second column is what the task runs.

| Task | Command | Holds at | A finding exits |
|---|---|---|---|
| `dream-chain-check` | `python -m pyforge.doctor.sources dream-chain` | 0 | 2 |
| `memlog-fidelity-check` | `python scripts/memlog_fidelity_check.py` | 0 | 1 |
| `chain-sprawl-check` | `python -m pyforge.doctor.sources chain-sprawl` | 0 | 2 |
| `chain-completeness-check` | `python -m pyforge.doctor.sources chain-completeness` | 0 | 2 |
| `ticket-trace-check` | `python -m pyforge.doctor.sources ticket-trace` | 0 | 2 |
| `spec-lint-check` | `python -m pyforge.doctor.sources spec-lint` | 0 | 2 |
| `forward-dependency-check` | `python -m pyforge.doctor.sources forward-dependency` | 0 | 2 |
| `story-status-check` | `python -m pyforge.doctor.sources story-status` | 0 | 2 |
| `capability-ledger-check` | `python -m pyforge.doctor.sources capability-ledger` | 0 | 2 |
| `fr-without-cap-check` | `python -m pyforge.doctor.sources fr-without-cap` | 0 | 2 |
| `deferred-work-check` | `python -m pyforge.doctor.sources deferred-work` | 0 | 2 |
| `bmad-drift-check` | `python -m pyforge.doctor.sources bmad-drift` | 0 | 2 |
| `chain-currency-sweep-check` | `python scripts/chain_currency_sweep_check.py` | 0 | 1 |
| `cap-citation-check` | `python scripts/cap_citation_check.py` | 0 | 1 |
| `ad-citation-check` | `python scripts/ad_citation_check.py` | 0 | 1 |
| `tea-playwright-check` | `python scripts/tea_playwright_check.py` | 0 | 1 |
| `target-version-check` | `python scripts/target_version_check.py` | 0 | 1 |
| `canonical-names-check` | `python scripts/canonical_names_check.py` | 0 | 1 |
| `governance-currency` | `python scripts/governance_currency_check.py` | 0 | 1 |
| `ledger-regression-check` | `python -m pyforge.doctor.sources ledger-regression` | 0 | 2 |
| `spec-surface-check` | `python -m pyforge.doctor.sources spec-surface` | 0 | 2 |

`pixi run -e pyforge-guild detectors-ci` runs all of them but `canonical-names-check`, with the rest of the
repository-scope detectors. Its exit 0 is part of the merge bar (`AGENTS.md` § *Running and verifying*).

**One station's chain, stage by stage.** Exit 0 when the stages are there and current, 2 when one is not:

```bash
python -m pyforge.doctor.sources chain-completeness --layers --project pyforge-mason
```

**The requirements no check holds.** Requirements 7 and 12 are one line each. Each prints nothing and exits 1 when the
requirement holds:

```bash
git ls-files | grep '/implementation-artifacts/'
git ls-files 'src/shared/packages/pyforge-*/tests/*' | grep '/test_[^/]*\.py$' | grep -vE '/tests/(unit|integration|meta)/'
```

This script counts requirements 1, 3, 4, 5, 6 and 13 for each initiative. It exits 0 and judges nothing:

```python
import re
import subprocess
from pathlib import Path

import yaml
from pyforge.core.planning_store import initiative_dir, initiatives
from pyforge.doctor.sources import factory


def front(path):
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


root = Path.cwd()
tracked = subprocess.run(["git", "ls-files", "_bmad-output"], capture_output=True, text=True, check=True).stdout.splitlines()
rows = yaml.safe_load((root / "docs/foundry/capability-id-map.yaml").read_text(encoding="utf-8"))["capabilities"]
units = factory._spec_companion_folders(root)
for name in initiatives():
    folder = initiative_dir(root, name)
    ticket = folder / f"{folder.name}.md"
    body = ticket.read_text(encoding="utf-8").split("---", 2)[2]
    documents = [d for kind in ("prd", "architecture") for d in folder.glob(f"{kind}-pyforge-{name}-*")]
    listed = [path for key in ("sources", "companions") for path in front(ticket).get(key) or []]
    cited = re.findall(r"^- [\w ]+ — ([^\s,`]+)", body.split("\n## References", 1)[1].split("\n## ", 1)[0], re.M)
    here = folder.relative_to(root).as_posix() + "/"
    print(
        name,
        "| 1:", sum(not (d / ".memlog.md").is_file() for d in documents),
        "| 3:", sum(not {"status", "created", "updated"} <= set(front(d / f"{d.name}.md")) for d in documents),
        "| 4:", sum(not row["marker"] for row in rows if row["initiative"] == folder.name),
        "| 5:", sum(not (root / path).exists() for path in listed),
        "| 6:", sum(not (root / path).exists() and not (folder / path).exists() for path in cited),
        "| 13:", sum(factory.classify(root / f, root, spec_companions=units) == "UNKNOWN" for f in tracked if f.startswith(here)),
    )
```

**Validate a new detector against a chain you already know**, before you trust what it reports. A detector's own bug
travels outward as a confident, wrong number: one that reads an unparseable file as a missing one reports work that does
not exist.

**A new station or product owner starts here:** lay the initiative as the reference has it, run `dream-chain-check`,
`chain-completeness-check` and `ticket-trace-check` until each exits 0, then add a row to the conformance table.

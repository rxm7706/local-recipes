---
title: "the chain standard draws the v7 tree"
ticket: 3
status: done
deferred:
  - summary: "The chain standard's companion promises no deferred-work family named by a topic word after the last fold, and the ledgers hold 33 families named by a word or a lane letter instead of a station"
    evidence: >-
      Counted on 2026-12-24 on branch `w46-guild` over the eight tracked ledgers. A row is a heading of level two to four
      that starts with `DW-`; its family is the run of letters its id opens with, station names left out; its status is
      the last status line of its block. That gives 33 families with 1,307 rows, 377 of them open. `FU` holds 946 rows
      and `FRR` 206. The others are AD, AUD, BL, BMAD, BOARD, CANOPY, CC, CHAIN, COVERAGE, CROSS, DASHBOARD, HYGIENE,
      LEDGER, OM, OPS, PRESENTON, RT, SPRINTPLAN, STATUS, SURFACE, SYNC, VOCAB and the lane letters A to I. A further
      448 rows have an id that opens with a number and are not among the 33. The promise is the success clause of
      CHNSTN-CAP-9 at
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md:133`,
      and section 6 of the chain standard says the families were to re-key through the fold map. Fix: either re-key the
      families to station ids through a re-key map for each initiative, or change the clause through `bmad-agent-po` with
      a memlog decision.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md:133
    severity: low
  - summary: "Three rules of the chain standard are not met on the tree and each needs a ruling: station Dreams that read `realized`, a roster comment that calls `in-progress` grandfathered, and memlog types outside the closed thirteen"
    evidence: >-
      Read on 2026-12-24. (1) Section 4 of the chain standard says a station Dream never reads `realized`;
      `docs/dreams/pyforge-doctor.md:5`, `docs/dreams/pyforge-herald.md:5` and `docs/dreams/pyforge-warden.md:5` read
      `status: realized`. (2) Section 4 says the rebase ended the grandfathering of `in-progress` and that it is the
      station ticket's word now; `docs/governance/guild-roster.json:205` and `:230` to `:233` call it grandfathered and
      say no new Spec may be minted at it, and `:252` to `:254` list it in `spec_statuses_grandfathered`. (3) Section 5
      gives the memlog entry type as a live enum of 13. A scan of the nine initiative memlogs finds 12,420 entry lines.
      17 of them open with a word outside the thirteen: gap (`initiative-pyforge-marshal/.memlog.md:179`), finding
      (`initiative-pyforge-scribe/.memlog.md:116`), requirement (`initiative-pyforge-doctor/.memlog.md:1658`),
      amendment-proposed and open (`initiative-pyforge-guild/.memlog.md:6` and `:10`), input and fix
      (`initiative-pyforge-marshal/.memlog.md:116` and `:1286`), shipped (`initiative-pyforge-steward/.memlog.md:2541`).
      One more opens `(event,` followed by a date (`initiative-pyforge-doctor/.memlog.md:434`). The memlogs of PRDs,
      briefs, spines and epics were not scanned. Fix: a ruling for each, then change the standard or the tree to match.
    location: docs/governance/guild-roster.json:230
    severity: low
  - summary: "Capability markers do not meet section 4 of the chain standard: 57 capabilities carry none, and 186 carry text outside the three closed qualifiers"
    evidence: >-
      Measured on 2026-12-24 on `docs/foundry/capability-id-map.yaml`. 57 rows have an empty marker: GLDCHR 8 of 8,
      GATCOV 3 of 4, FTFLAG 7 of 7, CHNSTN 11 of 11, UNIFY 21 of 21, PLTFRM 6 of 6 and ACCEL 1 of 1; the first is at
      line 2144. Section 4 says a capability carries exactly one marker. Of the 868 `ready` and `shipped` markers, 186
      hold text after the date that is none of `not met`, `operator act open` and `superseded by CAP-n` (for example
      an `amended` note, `extends CAP-5` or a Story number), while section 4 names those three qualifiers and says no
      other marker exists. Fix: a ruling on each, then give the 57 a marker and either allow the remarks or move them
      out of the markers.
    location: docs/foundry/capability-id-map.yaml:2144
    severity: low
  - summary: "Names and identifiers the tree writes do not meet sections 5 and 6 of the chain standard: deferred-work ids, station finding ids, open questions, one detector task and marshal's commit subjects"
    evidence: >-
      Measured on 2026-12-24. Deferred work: of the 2,995 `DW-` headings the ledgers held before this Story's six
      further rows, none had the form `DW-<STATION>-<n>`; 1,236 open with the station in lower case (as
      `DW-doctor-89-3`, which `scripts/deferred_work_intake.py` minted), 4 are upper case with more parts and 1,755 do
      not open with a station name. Finding ids: section 6 gives `<STATION>-<n>` such as `MARSHAL-033`; marshal's
      source holds 348 distinct `MRS-` ids (among them `MRS-STATUS-019`,
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py:67`) and no `MARSHAL-<n>` one.
      Open questions: section 6 gives `OQ-n`, closed in frontmatter; the initiative tickets of doctor, herald,
      marshal, steward and warden hold `Open question:` lines in their bodies, and `grep -cE 'OQ-[0-9]+'` reads 0 on
      each of the nine tickets. Detector task: section 5 gives `<noun>-check`, and `scripts/detectors.py --list` names
      one task without the suffix, `governance-currency`. Commit subjects: section 5 allows `type(scope):` under
      `recipes/` and the CFE changelog; marshal writes `marshal: ...` subjects
      (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1331`). Fix: a ruling for each form,
      then change the standard or the tree to match.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1331
    severity: low
  - summary: "Capabilities minted since 2026-12-19 are recorded as `decision` memlog entries, not `capability` ones, and some recent success clauses name no exit code"
    evidence: >-
      Section 2 of the chain standard says a capability cites its Dream section in a `capability` entry of the
      initiative's memlog, and that its success names the command or test and the exit code. Measured on 2026-12-24:
      of the 31 id-map rows marked `(ready <date>)` with a date of 2026-12-19 or later, none has a `(capability ...)`
      memlog entry that names its id, and each is named by a `decision` entry (for example STEWRD-CAP-211 in steward's
      memlog, line 3359). Of the 158 capabilities whose ready or shipped marker is dated 2026-11-02 or later, 51 have
      a success text in the companion without the word `exit`. That counts a word, so a clause that states its result
      another way is in the 51 too. Fix: write a `capability` entry at the mint and name the exit code in the clause,
      or rule that the standard changes.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:3359
    severity: low
  - summary: "The architect override still says a Constraint is minted as a capability through `bmad-agent-po`, a skill that is not installed"
    evidence: >-
      Read on 2026-12-24. `_bmad/custom/bmad-agent-architect.toml:13` says a Constraint that promises a visible
      guarantee is minted as a CAP through `bmad-agent-po`, and `ls -d .agents/skills/bmad-agent-po` finds no such folder.
      Section 12 of the chain standard says the same rule travels in that file, and requirement lines are written
      through `bmad-agent-po`. `DW-doctor-89-3-2` holds the same name in the pm override. Fix: name `bmad-agent-po`
      there.
    location: _bmad/custom/bmad-agent-architect.toml:13
    severity: low
  - summary: "Three persona overrides still teach a requirement arrow with no capability prefix, `← CAP-m`, which doctor's resolver rejects."
    evidence: "`_bmad/custom/bmad-agent-pm.toml` line 17 tells a PRD author to write `← CAP-m`, or `← spec-<x> CAP-m` for another Spec's capability; `_bmad/custom/bmad-agent-po.toml` line 13 writes `FR-n ← CAP-m`; `_bmad/custom/bmad-agent-dev.toml` line 55 asks a reviewer about an added `← CAP-m` arrow. Doctor's resolver answers `unprefixed` for a cite with no prefix (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py` line 696), so an arrow written as they teach is a `fr-cap-unresolved` failure. Fix: write `← <PREFIX>-CAP-m` in the three."
    location: "_bmad/custom/bmad-agent-pm.toml:17"
    severity: low
---

# 89.3 result: the chain standard draws the v7 tree

It was built under the id guild Story 4.15, which was withdrawn on 2026-12-24 because the guild builds nothing
itself, and its commits' messages still carry that id.

## What was built

This Story covers no Doctor capability (`covers = []` in the epic's `tickets/tickets.toml`). The guild's line it serves
is CHNSTN-CAP-9, and line 390 of the guild initiative's `.memlog.md` says each guild epic gains its entry for these
Stories once they read done.

Section 1 of `CHAIN-STANDARD.md` draws the program tree. A capability is cited by its prefixed id. Section 4 states
the station status that CHNSTN-CAP-6 has stated since 2026-12-24. Sections 8 and 10 were not edited (the sha1 of each
section's text is the same at `d0845972` and on this branch).

Section 6 said the topic-word deferred-work families re-key through the fold map. It now also says they were not re-keyed
and names `DW-doctor-89-3`.

`test_live_sources_one_chain_standard.py` reads the words of the page's code spans and fenced blocks. It fails on a
path, a script or a `bmad-`, `bmod-` or `skf-` skill that does not resolve in the checkout, and on a line of the section
1 drawing that matches nothing. Five names stay on the page as history; `_HISTORY` in the module lists them with their
sections. Steward's trigger map declares the module in `ROOT_HANDOFF_INPUTS`.

After the review the test also reports a name that ends in `.cfg` or `.txt`, an absolute file name, a file name
under one of the skipped prefixes (`rxm7706/`, `fold/`), and a name with one `:12` tail or one `::name` tail that
resolves to nothing.

Cases the test does not check. Tried on the page with `probe.py` in this lane's scratch folder, and passing:
`spec-<key>.md` and `<anything>.md`, because a `<...>` placeholder is read as any text; a made-up file under
`implementation-artifacts/`, which passes because git ignores that folder; a script path written outside a code span; a
suffix the test does not list (`nope.ini`); a pixi task (`no-such-check`); and a Python name
(`nope_module.nope_name`). The second review tried six more that pass: a line range (`promote_nope.py:12-14`), a tail of
two levels (`nope.py::Cls::func`), a name with an anchor (`nope.md#section`), a name in capitals (`NOPE.MD`), a name
shaped like a package (`pyforge-nope`), and the target of a markdown link (`[x](scripts/nope.py)`). The page uses none of
the six today. Read from its code and not tried: an environment name, and a bare file name that resolves in a
folder other than the one the sentence means.

The four places that named guild Story 4.15 now name doctor Story 89.3: `grep -rn "4\.15"` over the page, the test
module and steward's trigger map prints nothing.

## The deferred-work rows

The build wrote one row into doctor's ledger by hand, under a date-numbered id. That row is removed. The four
`deferred:` entries of this file were ingested with `python scripts/deferred_work_intake.py --fix --project doctor`,
which printed `ingested 4` and the first four ids below. After the review six more entries were added and the same command printed `ingested 6` and the other six.

| Row | Ledger line | What it holds |
| --- | --- | --- |
| `DW-doctor-89-3` | 5067 | the deferred-work families named by a topic word or a lane letter |
| `DW-doctor-89-3-3` | 5089 | three rules of the standard that the tree does not meet, each waiting for a ruling |
| `DW-doctor-89-3-4` | 5100 | the Dreams README's pointers to the sprint ledger file |
| `DW-doctor-89-3-5` | 5111 | no tool or step moves a capability's marker to `shipped`; `--repair` writes an archived marker back over a later one |
| `DW-doctor-89-3-6` | 5122 | 57 capabilities with no marker, 186 markers with text outside the closed qualifiers |
| `DW-doctor-89-3-7` | 5133 | deferred-work ids, finding ids, open questions, one detector task and marshal's commit subjects |
| `DW-doctor-89-3-8` | 5144 | capability mints recorded as `decision`, success clauses with no exit code |
| `DW-doctor-89-3-10` | 5166 | the architect override names `bmad-agent-po` |

The Story records these gaps and fixes none of them.

## Verification & AC Proof

The commands in this table were run on branch `w46-guild`; rows 1 to 4 were run again after the review, at `5b781d99`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The drawing matches `_bmad-output/program-pyforge/` | `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:70` to `:98` | `test_the_drawn_planning_tree_is_the_tree_the_repository_holds`, at `test_live_sources_one_chain_standard.py:141` | Exit 0 on the branch page: each drawn line matches at least one path, and the twelve kinds of file the test lists are drawn |
| The deferred-work row for the topic-word families exists | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md:5067` | `grep -n "^### DW-doctor-89-3:"` on the ledger; `pixi run --frozen -e pyforge-guild deferred-work-check` | Line 5067; `deferred-work-check` exit 0, `every Tier-3 deferral has a tracked twin`, both again at `5b781d99` |
| `detectors-ci` shows no new finding for the page | the same page | `pixi run --frozen -e pyforge-guild detectors-ci`; `python -m pyforge.doctor.sources docs-currency --json` | At `5168ab74`: no `docs-currency` finding has the standard as its page, and the `detectors-ci` output does not name `CHAIN-STANDARD`. `detectors-ci` exits 1 for other findings (Checks). The standard is a stale source of four pages, listed under Checks, so this ask is met for the page and not for the pages that cite it. After the review `detectors-ci` was run once more: its output does not name `CHAIN-STANDARD`, and the four pages still name the standard as a stale source |

## The round after the review

The review of `f5522862` failed the Story on two major findings and listed four minor ones. It found the `verify` line
met and the page still saying things about the tree that were not so.

### What was measured

| Figure | Value | Command, in this lane's scratch folder unless named |
| --- | --- | --- |
| Capability lines on the nine initiative tickets | 1,000; 18 carry a dated marker, each `retired`; 25 more carry an undated `(retired` note | `markers.py`, `grep` |
| Requirement lines on those tickets | 685; 4 carry a `retired` note (MARSHL-REQ-54, 55 and 57, SCRIBE-REQ-19) | `markers.py` |
| Markers in the id map | 789 shipped, 79 ready, 75 retired, 57 empty | `markers.py` |
| Newest `shipped` date in the map | 2026-12-03 | `grep` over the map |
| Marker moves from ready to shipped in the 13 commits that changed the map | none | `history.py` |
| Entries, Story files, plans, result files | 2,387, 75, 2,355, 11 | `count2.py` |
| Entries with a plan and no Story file | 2,311 | `count2.py` |
| Epics with a retrospective | 35 of 677 | a shell loop over the epic folders |

Some of what the lane was given did not hold as stated. Four requirement lines do carry a marker, all `retired`, and
none of the 18 marked capability lines reads `shipped`. The review counted 74 Story files and 2,326 plans with no
Story file of the same name; `tickets.py` joins files to entries by frontmatter, which gives 75 and 2,311 (one Story
file's slug ends in `-result`).

### What changed on the page

The findings, in the review's order.

1. The marker is in the `marker` field of the id map (sections 2, 3 and 4), with the row `DW-doctor-89-3-5`. The rule
   that a capability carries one marker, `ready` until met and `shipped` once met, stands.
2. A Story is its entry in `tickets.toml` and an entry need not have a Story file (sections 0, 1, 2, 3 and 5).
3. The `superseded` sentence now cites ruling (af) for marshal's reading and ruling (bm) for the conversion.
4. The architect override is recorded as `DW-doctor-89-3-10`; section 12 points at it.
5. The test sees more shapes (above).
6. The withdrawn id is replaced in the four places.

Rows `DW-doctor-89-3-6` to `-9` record the other rules found unmet.

### How the page was read

Sections 0 to 12 were read in full. Sections 8, 9 and 10 are unchanged in this round (`sections.py` compares a hash of
each section with `f5522862`).

Not checked: the figures the page dates to an earlier amendment; how the detectors of section 12 behave, beyond their
finding codes being present in Doctor's sources; the section 0 definitions of Path B and the two lanes against the
platform code; and whether the tree meets the Constraint-to-AD rule, the qualified citation rule across Specs and the
fold-PR checklist of section 7.

## Checks

### After the review

Run at `5b781d99`, or on the working tree that was then committed as it, unless the row says otherwise. The red rows are
first.

| Check | Exit | What it printed |
| --- | --- | --- |
| the module with the seven planted names, before the test was changed | 1 | `7 failed, 3 passed` |
| `detectors-ci`, on `5b781d99` with this file and the ledger being edited | 1 | 59 detectors selected; findings from `spec-surface` (five `drift` lines: one for mason, four for warden), `docs-currency` and `ticket-trace` (the steward line below); `platform-policy-suite` measured nothing; `grep -c CHAIN-STANDARD` on the output prints 0 |
| `python -m pyforge.doctor.sources docs-currency --json` | 2 | 39 findings; the pages that name this Story's sources are listed below |
| `python -m pyforge.doctor.sources ticket-trace` | 2 | one `fail`, `ticket-trace-plan-missing-id` for steward, `first 173.1 STEWRD-CAP-15` |
| `python -m pyforge.doctor.sources bmad-drift` | 0 | three `warn` lines on drifted counts |
| `python -m pyforge.doctor.sources chain-completeness` | 0 | `every capability line is covered and entries and plans agree` |
| `test_live_sources_one_chain_standard.py` | 0 | `10 passed` |
| `pyforge-doctor-test` | 0 | `3517 passed` |
| steward `test_station_tests_trigger_map.py` and `test_guild_covers_name_enforcing_work.py` | 0 | `79 passed` |
| `deferred-work-check` | 0 | `every Tier-3 deferral has a tracked twin` |
| `lint-types` | 0 | the ruff, ruff-format and mypy lines read `ok`; `[target-version] ok`; `[precommit-config] ok` |

`docs-currency` pages that name a source this Story changed, or derive from one:

- `docs/how-to/one-chain-station-ops.md`, `docs/how-to/run-and-understand-detectors.md`, `docs/explanation/one-chain-lock-and-mop.md` and `docs/explanation/the-tier-model-and-data-flow.md` name the standard among their stale sources.
- `docs/reference/roadmap.md` is stale against its generator. The page counts 88 open deferred-work entries for doctor, and `scripts/docs_roadmap.py --emit` into the scratch folder
  counts 98.

Not run in this round: `pyforge-doctor-live-test`, `spec_surface_check.py`, the roadmap regeneration and the full `pr-preflight`.

### After the re-home

`5168ab74` is the commit that moved this file, added the four rows and renamed the row on the page. Red first.

| Check | Tree | Exit | What it printed |
| --- | --- | --- | --- |
| `detectors-ci` | `5168ab74` | 1 | 59 detectors selected. `spec-surface` (one `drift` line for mason, five for warden), `docs-currency` (39 red findings) and `ticket-trace` have findings; `platform-policy-suite` measured nothing |
| `python -m pyforge.doctor.sources ticket-trace` | `5168ab74` | 2 | `ticket-trace-plan-missing-id: fail` for steward, `first 173.1 STEWRD-CAP-15`; and a warning that warden's trace timed out waiting for the ticket store (inside `detectors-ci` warden read `ok`) |
| `pyforge-doctor-live-test`, three runs, the third with `PYTEST_XDIST_AUTO_NUM_WORKERS=4` | `5168ab74` | 1 | in each, 1 failed and 1664 passed: `test_live_sources_ticket_trace.py`, `timed out waiting for ticket store` |
| `pyforge-doctor-live-test`, a fourth run, four workers | `5168ab74` | 1 | 1665 passed; then `test_check_speed_budget.py`, 1 failed and 3 passed: median 6.19 s of CPU against 5.0 s |
| `pyforge-doctor-live-test`, four workers | `68ce93b0`, before the re-home | 1 | 1 failed, 1664 passed: `test_live_sources_board.py`, `ledger-key-without-story: pyforge-guild: a plan no entry names`, citing this file at its old path |
| `test_check_speed_budget.py` alone | `5168ab74` | 0 | 4 passed |
| `test_live_sources_ticket_trace.py` alone | `5168ab74` | 0 | 1 passed |
| `test_live_sources_one_chain_standard.py` | `5168ab74` | 0 | 3 passed |
| steward `test_station_tests_trigger_map.py` and `test_guild_covers_name_enforcing_work.py` | `5168ab74` | 0 | 79 passed |
| `deferred-work-check` | `5168ab74` | 0 | `every Tier-3 deferral has a tracked twin` |
| `lint-types` | `5168ab74` | 0 | the ruff, ruff-format and mypy lines read `ok`; `[target-version] ok`; `[precommit-config] ok` |

The machine was loaded while these ran: on 16 CPUs `uptime` read a one-minute load average near 30 to 41 around the
first three live runs and near 23 to 25 around the fourth. The ticket-store test passed in the fourth run and alone, and
the speed budget test passed alone.

The `ticket-trace` finding is not from this file: the steward Story 173.1 result file in this tree does not name
`STEWRD-CAP-15`, which `d020649c` added to that entry's `covers`, and
`git diff --quiet 68ce93b0 5168ab74 -- _bmad-output/program-pyforge/tickets/initiative-pyforge-steward` exits 0. That file
was not edited here.

`docs-currency` pages that name a source this Story changed, or derive from one, read from
`python -m pyforge.doctor.sources docs-currency --json` at `5168ab74`:

- `docs/how-to/one-chain-station-ops.md`: the standard is its one stale source.
- `docs/how-to/run-and-understand-detectors.md`: the standard and one other source.
- `docs/explanation/one-chain-lock-and-mop.md` and `docs/explanation/the-tier-model-and-data-flow.md`: the standard and
  two other sources each.
- `docs/reference/roadmap.md`: stale against its generator. The page says 88 open doctor entries and
  `scripts/docs_roadmap.py --emit` says 92; the four rows of this Story are four of them.

Not run: `spec_surface_check.py` by itself, the roadmap regeneration, the full `pr-preflight` and `pyforge-doctor-test`.

### The build's own record, made before the re-home

These rows and the notes under them are the build's; the commands were not run again at those commits. "First commits"
means the two commits that were recommitted with new messages before the build's hand-back.

| Check | Commit | Exit | What it printed |
| --- | --- | --- | --- |
| `pyforge-doctor-live-test` | `072e9307` | 1 | 1 failed, 1657 passed: the ticket-store lock again |
| `pyforge-doctor-live-test`, one of three runs in a row | `072e9307` | 1 | 1658 passed; then the speed budget test failed, median 5.34 s of CPU |
| `detectors-ci` | `072e9307` | 1 | `docs-currency` is the one with findings |
| `detectors-ci` | `0328a5fd` | 1 | `docs-currency`, and `home-path-citations`: this file cited a path under a home folder. Fixed in the next commit |
| `detectors-ci` | `42a8b0ab` | 1 | 59 detectors selected; `docs-currency` is the one with findings; `platform-policy-suite` measured nothing |
| `detectors-ci` | `5696fdee` | 1 | `docs-currency`, and `ticket-trace`: this file did not name `CHNSTN-CAP-9`. Fixed in `42a8b0ab` |
| `detectors-ci` | `3ff574c3` | 1 | `docs-currency`; this file was not tracked yet |
| `pyforge-doctor-live-test` | `5696fdee` | 1 | 1658 passed; then 1 failed, 3 passed: the speed budget test, median 7.92 s of CPU against 5.0 s |
| `pyforge-doctor-live-test` | `3ff574c3` | 1 | 1 failed, 1657 passed: `test_live_sources_ticket_trace.py`, `timed out waiting for ticket store` |
| `pyforge-doctor-live-test` | first commits | 1 | 1 failed, 1657 passed: the same test and message |
| steward trigger map | before `0857934f` | 1 | 3 failed, 66 passed: the new module was not in `ROOT_HANDOFF_INPUTS` |
| `test_check_speed_budget.py` alone | `42a8b0ab` | 0 | 4 passed |
| `pyforge-doctor-live-test`, the other two of those three runs | `072e9307` | 0 | 1658 passed, then 4 passed, in each |
| `pyforge-doctor-live-test`, three runs in a row | `d0845972`, the base | 0 | each of the three exit 0 |
| `pyforge-doctor-test` | `072e9307` | 0 | 3514 passed |
| `pyforge-doctor-live-test` | `3ff574c3` | 0 | 1658 passed, then 4 passed |
| `pyforge-doctor-live-test` | first commits | 0 | 1658 passed, then 4 passed |
| `test_live_sources_ticket_trace.py` alone | first commits | 0 | 1 passed |
| `pyforge-doctor-test` | `3ff574c3` | 0 | 3514 passed |
| steward trigger map | `0857934f` | 0 | 69 passed; `git diff 0857934f 3ff574c3 --stat` names the standard and nothing else |
| steward `test_cap_citations.py` | `3ff574c3` | 0 | 23 passed |
| `lint-types` | `3ff574c3` | 0 | the `[lint-types]` ruff, ruff-format and mypy lines read `ok`; `[target-version] ok`; `[precommit-config] ok` |
| `deferred-work-check` | before the row's title was reworded | 0 | `every Tier-3 deferral has a tracked twin` |
| `ticket-trace` | the tree of `42a8b0ab` | 0 | `guild: 30 requirement ids declared` and no gap |

The ticket store lock waits 30 seconds (`_bmad/method/scripts/tickets.py:3152`). Counting the nine full live runs of the
build, three were red on the lock timeout and two on the speed budget test. Both tests passed when their module ran alone,
and the three runs at `d0845972` passed. The lock timeout also happens without this change: doctor Story 88.2's lane logs
the same test and message (`gate-doctor-live.txt` in that lane's scratch folder).
`test_live_sources_one_chain_standard.py` starts `git check-ignore` and no `tickets.py`. The build did not show whether
three more tests in the suite change how often `tickets.py` callers overlap.

The build also measured `doctor check` CPU, one warm-up and five runs a side, alternating (`ab_check.py` in its scratch
folder): median 3.84 s and 4.37 s on the branch, 3.96 s and 4.33 s at `d0845972`. The budget is 5.0 s.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `f5522862`: FAIL. It found the `verify` line met and the page still stating two things about the tree that are false and that no row recorded: that a capability's line carries a dated `ready` or `shipped` marker, where the markers are a field of the capability id map; and that a Story file sits beside each plan, where a Story file is written only when an entry is pulled.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `8bb344d1`: PASS, with two minor findings, both corrected in `0c9664c2`. The record said the test reports a name with a line or a function tail, and six shapes the review tried still pass; the page said the initiative tickets hold `Open question:` lines, and five of the nine do. The review measured the two corrected facts on the tree and found them as the page now says, found no rule's meaning moved, found the six new rows' figures and cited lines to hold, and found that a dry run of the id-map script's repair step would write a `shipped` marker over the `retired` one of MARSHL-CAP-47.

The row `DW-doctor-89-3-5` said the design for moving a marker was the operator's to rule; the operator ruled on 2026-12-24 (steward Story 179.1), and `0c9664c2` says so in the row.

Verdict: PASS

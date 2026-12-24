---
title: "the chain standard draws the v7 tree"
ticket: 3
status: in-review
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
  - summary: "Three persona overrides and one how-to page still teach the v6 arrow form `← CAP-m`, which doctor's resolver reads as unprefixed"
    evidence: >-
      Read on 2026-12-24. `_bmad/custom/bmad-agent-pm.toml:19` tells a PRD author to write `← CAP-m` or
      `← spec-<x> CAP-m`; `_bmad/custom/bmad-agent-po.toml:14` writes `FR-n ← CAP-m`; `_bmad/custom/bmad-agent-dev.toml:55`
      asks a reviewer about an added `← CAP-m` arrow; `docs/how-to/one-chain-station-ops.md:52` writes `FR-n ← CAP-m`.
      Section 12 of the chain standard says the v6 forms no longer resolve, reason `unprefixed`. Run on this tree:
      `_SpecIndex.resolve` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py:705`) returns
      `unprefixed` for the cites of `← CAP-1` and `← spec-pyforge-doctor CAP-1`, and resolves `← DOCTOR-CAP-1`. Line 19 of
      the pm override also names the skill `bmad-spec` and the file `spec-pyforge-<s>/SPEC.md`: `.agents/skills/bmad-spec`
      does not exist, and a `find` for folders named `spec-pyforge-*` lists none outside `archive-v6/` and `archive/`.
      DW-steward-165-9-5 holds the same arrow form for `_bmad/custom/bmad-build.toml`, a file that
      `ls _bmad/custom/` does not list. Fix: write `← <PREFIX>-CAP-m` in the four places.
    location: _bmad/custom/bmad-agent-pm.toml:19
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
  - summary: "The Dreams README still sends a reader to each station's `sprint-status-ledger.yaml` for live status, and the tree keeps those files as `archive-v6/` copies"
    evidence: >-
      Read on 2026-12-24. `docs/dreams/README.md:37`, `:105` and `:109` name `sprint-status-ledger.yaml` as where epic and
      story progress is read, and line 109 says `fleet-picture` derives its report from it. A `find` for
      `sprint-status-ledger.yaml` outside `.pixi` lists eight files, each under an initiative's `archive-v6/`, and
      `scripts/fleet_picture.py:10` to `:12` says the report is measured from the ticket tree. Fix: name the ticket tree and
      `fleet-picture` in the three places.
    location: docs/dreams/README.md:37
    severity: low
---

# 89.3 result: the chain standard draws the v7 tree

It was built under the id guild Story 4.15, which was withdrawn on 2026-12-24 because the guild builds nothing
itself, and its commits' messages still carry that id.

## What was built

This Story covers no Doctor capability (`covers = []` in the epic's `tickets/tickets.toml`). The guild's line it serves
is CHNSTN-CAP-9, and line 390 of the guild initiative's `.memlog.md` says each guild epic gains its entry for these
Stories once they read done.

Section 1 of `CHAIN-STANDARD.md` draws the program tree. Sections 0 to 7, 9, 11 and 12 name the v7 ticket, memlog,
epic, Story, plan and result file beside the v6 names they replaced. A capability is cited by its prefixed id. Section 4
states the station status that CHNSTN-CAP-6 has stated since 2026-12-24. Sections 8 and 10 were not edited (the sha1 of
each section's text is the same at `d0845972` and on this branch).

Section 6 said the topic-word deferred-work families re-key through the fold map. It now also says they were not re-keyed
and names `DW-doctor-89-3`.

`test_live_sources_one_chain_standard.py` reads the words of the page's code spans and fenced blocks. It fails on a
path, a script or a `bmad-`, `bmod-` or `skf-` skill that does not resolve in the checkout, and on a line of the section
1 drawing that matches nothing. Five names stay on the page as history; `_HISTORY` in the module lists them with their
sections. Steward's trigger map declares the module in `ROOT_HANDOFF_INPUTS`.

Cases the test does not check, read from its code: a name written outside a code span or a fenced block; a pixi task, an
environment or a Python identifier; and a bare file name that resolves in a folder other than the one the sentence means.

Four places still name guild Story 4.15: lines 7 and 256 of `CHAIN-STANDARD.md`, line 1 of the test module, and line
1922 of steward's `test_station_tests_trigger_map.py` (`grep -rn "4\.15"` over those three files).

## The deferred-work rows

The build wrote one row into doctor's ledger by hand, under a date-numbered id. That row is removed. The four
`deferred:` entries of this file were ingested with `python scripts/deferred_work_intake.py --fix --project doctor`,
which printed `ingested 4` and these ids.

| Row | Ledger line | What it holds |
| --- | --- | --- |
| `DW-doctor-89-3` | 5067 | the deferred-work families named by a topic word or a lane letter |
| `DW-doctor-89-3-2` | 5078 | the v6 arrow form in three persona overrides and one how-to page |
| `DW-doctor-89-3-3` | 5089 | three rules of the standard that the tree does not meet, each waiting for a ruling |
| `DW-doctor-89-3-4` | 5100 | the Dreams README's pointers to the sprint ledger file |

None of the last three gaps is fixed here.

## Verification & AC Proof

The rows were run on branch `w46-guild` after the integration branch was merged in.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test fails on a path, skill or script the standard names that does not exist, and passes after | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_standard.py:115` | `pixi run --frozen -e pyforge-doctor python -m pytest <module> -q -p no:randomly`, with the page as at `d0845972` and then as on this branch | Base page: exit 1, `3 failed`; 26 names resolve to nothing, among them `scripts/bmad-switch` and `_bmad/custom/bmad-prd.toml`. Branch page: exit 0, `3 passed` |
| The drawing matches `_bmad-output/program-pyforge/` | `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:70` to `:98` | `test_the_drawn_planning_tree_is_the_tree_the_repository_holds`, at `test_live_sources_one_chain_standard.py:126` | Exit 0 on the branch page: each drawn line matches at least one path, and the twelve kinds of file the test lists are drawn |
| The page names no `bmad-spec`, `scripts/bmad-switch` or `_bmad/custom/bmad-prd.toml` | the same page | `grep -c -E "bmad-spec\|bmad-switch\|bmad-prd"` on the page | `0`, exit 1 (the base page: `6`) |
| The deferred-work row for the topic-word families exists | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md:5067` | `grep -n "^### DW-doctor-89-3:"` on the ledger; `pixi run --frozen -e pyforge-guild deferred-work-check` | @@ROW4@@ |
| `detectors-ci` shows no new finding for the page | the same page | `pixi run --frozen -e pyforge-guild detectors-ci`; `python -m pyforge.doctor.sources docs-currency --json` | @@ROW5@@ |

## Checks

@@CHECKS@@

## Review

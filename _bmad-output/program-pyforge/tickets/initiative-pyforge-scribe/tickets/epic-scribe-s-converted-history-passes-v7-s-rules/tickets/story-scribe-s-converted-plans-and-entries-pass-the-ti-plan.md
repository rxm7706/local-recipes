---
title: "scribe's converted plans and entries pass the ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-18'
story: 45-2-scribe-s-converted-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-scribe
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: scribe's converted plans and entries pass the ticket trace (Story 45.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried scribe's 44 Epics and 105 entries over from the v6 `epics.md` with their
v6 ids and citations. `tickets.py trace` and doctor's `ticket-trace` source report 78 gaps on the tree, by five
classes: ids no epic covers, ids an epic declares that none of its entries covers, plans that do not name an id their
ticket covers, entries that wait on an epic their own epic does not declare, and epics that wait on an epic later in the
build order. Doctor's source counts them against a tracked baseline that only shrinks and gates nothing yet.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-scribe`, after Story 45.1 (this
Story's `after`). Each class is fixed through Sofia's rules (`board.md`, `ticket.md`) and `STEWRD-CAP-200`'s limits:

- *Plans that miss an id* name it: a done plan gains a `## Covers (v7 ids)` section that names the ids its ticket covers;
  its `status`, its body and its `baseline_revision` stay as they are.
- *Uncovered ids* are restored only where the archived v6 `epics.md` proves it: a Story's `**FR/AD:**` line, read through
  `docs/foundry/capability-id-map.yaml` (`cited_as`) where it names an absorbed Spec's capability. The cover goes on the
  epic (its file and its breakdown entry, kept equal) and, where the epic declares no requirement lines or declares the
  id, on the entry. Every id without such proof goes to `<SCRATCH>/uncovered-proposals.md` for the operator; this Story
  writes no `Parked:` and no `Dropped:` line (ruling (dj)).
- *Entries that wait on another epic* get that epic declared in the waiting epic's `after` in the initiative's
  breakdown, with `needs` naming the awaited and the waiting Stories. An epic that waits on a later epic is placed
  after it in the build order.

## Boundaries & Constraints

**Always:** the ids `tickets.py trace` declares stay the same 64; each restored cover cites its archived line; the
story file's sixteen EARS clauses are the criteria.

**Never:** a minted, split or renumbered id; another plan's `status` or any plan's `baseline_revision`; a `Parked:` or
`Dropped:` line; a Dream, an `archive/` or `archive-v6/` file; a change to `tickets.py`, doctor's source or its baseline
(`ticket-trace-baseline.json`); scribe's code.

## Acceptance Criteria

The story file's sixteen EARS clauses
(`story-scribe-s-converted-plans-and-entries-pass-the-ticket-trace.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`
  declares the same 64 ids, with no plan missing an id or a context path, no dangling cover, no covers drift, and
  uncovered ids only those in the proposals file.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reads scribe's classes at 0, but the proposed ids.
- `tickets.py status` on the initiative reads `unpinned_after`, `undeclared_after` and `order_conflict` empty.
- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 47 files doctor's source hands for scribe>`
  exits 0 (the lint count stays 0).
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-scribe`, `memlog-fidelity-check` and
  `v6-planning-path-check` exit 0; `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` exits 0; scribe's
  `test_spec_not_behind_memlog.py` passes.
- no plan's `status` or `baseline_revision` differs from `9bab3a0565`, except this Story's plan, which moves by `tickets.py mark`.

## Result

**Starting gaps, read 2026-12-18 at the lane head after Story 45.1 (`tickets.py trace`, `tickets.py status` and
`pixi run --frozen -e pyforge-guild ticket-trace-check`):** 78, by class.

| Class | Count | Examples |
| --- | --- | --- |
| uncovered | 26 | `SCRIBE-REQ-16` to `SCRIBE-REQ-26`, `SCRIBE-CAP-5`, 6, 7, 8, 11, 14, 15, 17, 18, 19, 21 to 25 |
| epic-uncovered | 6 | Epic 37 `SCRIBE-CAP-1` and `SCRIBE-CAP-36`; Epic 27 `SCRIBE-CAP-29`; Epic 31 `SCRIBE-CAP-34`; Epic 40 `SCRIBE-CAP-37`; Epic 35 `SCRIBE-CAP-26` |
| plan-missing-id | 16 | the plans of 1.1, 1.2, 1.3, 2.2, 2.3, 2.4 (`SCRIBE-REQ-n`), 44.9 (`SCRIBE-CAP-38`) and 45.2 (`STEWRD-CAP-200`) |
| undeclared-after | 28 | entries of Epics 5, 6, 8 to 18 and 31 that wait on an earlier epic |
| order-conflict | 2 | Epic 31 waits on Epics 32 and 33, which come after it |

(Story 45.1's real plan named `STEWRD-CAP-200`, which cleared one plan-missing-id: the starting count on `main` was 79.)
The ids `tickets.py trace` declares: 64 (`SCRIBE-REQ-1` to `SCRIBE-REQ-26`, `SCRIBE-CAP-1` to `SCRIBE-CAP-38`). No
plan-missing-context, no dangling cover, no covers drift.

**Gaps after, 2026-12-18 at the lane head: 0 in every class.** `tickets.py trace` reads `clean: true` with the same 64
declared ids and no uncovered id, dangling cover, covers drift or plan with a missing id or context path; `tickets.py
status` reads `unpinned_after`, `undeclared_after` and `order_conflict` empty; `ticket-trace-check` reads `ticket-trace:
ok -- pyforge-scribe: 64 requirement ids declared, as many as the ticket's lines; the trace and the tree's order report
no gap`. `uncovered-proposals.md` holds 0 ids (below).

| Class | Before | After |
| --- | --- | --- |
| uncovered | 26 | 0 |
| epic-uncovered | 6 | 0 |
| plan-missing-id | 16 | 0 |
| undeclared-after | 28 | 0 |
| order-conflict | 2 | 0 |
| Total | 78 | 0 |

**Batches:** each row is one commit.

| Batch | Commit | What changed |
| --- | --- | --- |
| 0 | `b484e73fac`, `0222c14a3a` | the Story file, this plan, `refine = true`; nothing in the tree |
| A | `c0dd6b7e0d` | the 26 uncovered and 6 epic-uncovered ids restored on the archived Stories' evidence: the epic's `covers` (file and breakdown), the entry's `covers`, and a `## Covers (v7 ids)` section on 18 entries' plans |
| B | `7b23f1bb38` | seven done plans (1.1, 1.2, 1.3, 2.2, 2.3, 2.4 and 44.9) name the ids their tickets cover |
| C | `506dcec0c4` | 18 `after` edges declared on 14 epics of the breakdown; Epics 32 and 33 built before Epic 31; a `Decision:` line on the initiative's Notes (moved by the review, row R) |
| A2 | `5c8dae9b48` | the 11 `SCRIBE-REQ-n` restored in A are declared on their epics (a `## Requirements` line copied from the initiative's, in Epics 19, 31, 32, 37, 40, 43 and 44), covered by the entries the archived Stories name, and named in their plans |
| R | `6bfa66195a` | the review's L5: the `Decision:` line the initiative's Notes held moves out of the initiative ticket, which is outside this Story's `surface`: the reorder's goes to Epic 31's Notes (the epic whose order moved) and the 14 epics' `after` edges' to Epic 45's Notes |

**Covers restored (32 ids).** Each rests on the `**FR/AD:**` field of the archived Story named in the second column, the
line number in the third; the full field is quoted in that entry's plan (section `## Covers (v7 ids)`). Where the field
names an absorbed Spec's capability (`spec-scribe-knowledge-layers` CAP-5 for `SCRIBE-CAP-15`, and so on),
`docs/foundry/capability-id-map.yaml` lists it under the scribe id (`cited_as`); `spec-pyforge-scribe` CAP-n and `FR-n (CAP-n)`
name the id directly. The arrows of the `SCRIBE-REQ-n` lines were not read as evidence.

| Id | Entries that now cover it | Archived line (`archive-v6/epics.md`) |
| --- | --- | --- |
| `SCRIBE-CAP-1` | 37.3 | 1549 |
| `SCRIBE-CAP-5` | 17.1 | 665 |
| `SCRIBE-CAP-6` | 8.2 | 510 |
| `SCRIBE-CAP-7` | 8.2 | 510 |
| `SCRIBE-CAP-8` | 8.3 | 518 |
| `SCRIBE-CAP-11` | 8.4 | 526 |
| `SCRIBE-CAP-14` | 8.5 | 534 |
| `SCRIBE-CAP-15` | 8.6 | 541 |
| `SCRIBE-CAP-17` | 3.1 | 275 |
| `SCRIBE-CAP-18` | 3.2 | 283 |
| `SCRIBE-CAP-19` | 14.1 | 622 |
| `SCRIBE-CAP-21` | 12.1 | 594 |
| `SCRIBE-CAP-22` | 18.1 | 682 |
| `SCRIBE-CAP-23` | 18.1 | 682 |
| `SCRIBE-CAP-24` | 18.1 | 682 |
| `SCRIBE-CAP-25` | 16.1 | 650 |
| `SCRIBE-CAP-26` | 35.1 | 1467 |
| `SCRIBE-CAP-29` | 27.1 | 1050 |
| `SCRIBE-CAP-34` | 31.3 | 1215 |
| `SCRIBE-CAP-36` | 37.1 | 1515 |
| `SCRIBE-CAP-37` | 40.1 | 1634 |
| `SCRIBE-REQ-16` | 43.1, 43.2, 43.3, 43.4 | 1837, 1853, 1869, 1885 |
| `SCRIBE-REQ-17` | 19.4 | 744 |
| `SCRIBE-REQ-18` | 31.3 | 1215 |
| `SCRIBE-REQ-19` | 31.3 | 1215 |
| `SCRIBE-REQ-20` | 32.3 | 1289 |
| `SCRIBE-REQ-21` | 31.1, 31.3 | 1183, 1215 |
| `SCRIBE-REQ-22` | 37.1, 37.2 | 1515, 1533 |
| `SCRIBE-REQ-23` | 40.1 | 1634 |
| `SCRIBE-REQ-24` | 44.8, 44.9 | 2082, 2097 |
| `SCRIBE-REQ-25` | 44.1, 44.2, 44.12 | 1977, 1992, 2142 |
| `SCRIBE-REQ-26` | 44.3 | 2007 |

By class: 15 of the 26 uncovered ids are `SCRIBE-CAP-n` (Epics 3, 8, 12, 14, 16, 17, 18, whose Epic tickets declare no
requirement lines, so the covers sit on the epic and on the entry) and 11 are `SCRIBE-REQ-n` (on Epics 19, 31, 32, 37, 40, 43
and 44; the epic's `## Requirements` list gained the line, copied from the initiative's, so the entry's cover resolves).
The six epic-uncovered ids (`SCRIBE-CAP-1` and `-36` on Epic 37, `-29` on Epic 27, `-34` on Epic 31, `-37` on Epic 40, `-26` on
Epic 35) each now sit on the entry whose Story names it. No id rests only on a PRD "Shipped by Epic N" line (scribe's PRD
has none) or on the archived FR coverage map (ruling (dq)); `uncovered-proposals.md` therefore holds 0 ids, and lists two
covers, `SCRIBE-REQ-18` and `SCRIBE-REQ-19`, that rest on a Story line which says "re-checked" rather than "built", so the
operator can rule the other way.

**The waits.** 28 entry waits into an epic their own epic did not declare are 18 edges on 14 epics: Epic 5 after 4; Epic 6
after 2 and 4; Epic 8 after 2, 3 and 6; Epics 9 to 17 each after 8; Epic 18 after 16; Epic 31 after 32 and 33. Each `needs`
names the awaited and the waiting Stories. Order conflicts: the two read by the trace were both Epic 31's wait on Epics
32 and 33, which came later in the build order. They are one-way waits (nothing of Epics 32 and 33 waits on Epic 31, and
no Story waits on itself), not the mutual wait of ruling (dr), so no wait became a note: the breakdown now builds Epics
32 and 33 before Epic 31, as `bmad-agent-po`'s board rules say ("reorder"). No epic id changes; order lives in
`tickets.toml`, not in the id.

**Plans touched.** 36 plans outside this Epic gained a `## Covers (v7 ids)` section or paragraph, and no other line:
`git diff 9bab3a0565 -U0 -- '*-plan.md'` shows no changed `status:` or `baseline_revision:` line but this Story's two plans'
`status`. The touched plans that have no `baseline_revision` (30): 8.2 8.3 8.4 8.5 8.6 12.1 14.1 16.1 17.1 18.1 19.4 27.1 31.1 31.3
32.3 35.1 37.1 37.2 37.3 40.1 43.1 43.2 43.3 43.4 44.1 44.2 44.3 44.8 44.9 44.12; those that hold one (8) are 1.1, 1.2, 1.3, 2.2, 2.3,
2.4, 3.1 and 3.2, which are unchanged there.

**Every plan that lacks a `baseline_revision`** (81 of the 103 entries with a plan; 22 hold one; 29.2 and 45.3 have no plan):
81 1.4 1.5 3.3 7.1 8.1 8.2 8.3 8.4 8.5 8.6 9.1 10.1 11.1 12.1 13.1 14.1 15.1 16.1 17.1 18.1 19.4 21.1 21.2 22.1 22.2 23.1 23.2 24.1 24.2 24.3 24.4 24.5 25.1 25.2 27.1 29.1 31.1 31.2 31.3 31.4 32.1 32.2 32.3 33.1 33.2 34.1 35.1 36.1 37.1 37.2 37.3 37.4 38.1 39.1 40.1 40.2 41.1 41.2 42.1 42.2 42.3 42.4 43.1 43.2 43.3 43.4 43.5 44.1 44.2 44.3 44.4 44.5 44.6 44.7 44.8 44.9 44.10 44.11 44.12 45.1 45.2

**Doctor's tracked baseline.** The 78 rows scribe holds in `ticket-trace-baseline.json` (26 uncovered, 6 epic-uncovered,
16 plan-missing-id, 28 undeclared-after, 2 order-conflict) are closed; the file is not this Story's to change, so its
`closed_rows` test reads them until the lead removes them.

**Review revision, 2026-12-19.** The separate review passed this Story and asked for one change (L5), made in the commit of row R: the Decision line is no longer on `initiative-pyforge-scribe.md`, so every file this Story changed is under `tickets/**`. Its advisory note L7 is right: `capability-effect-check` now prints more scribe `no-surface-line` warns (exit 0), because the restored covers sit on archived Stories that carry no `Surface:` line; the rulings direct the restore, and the warns are advisory. After the revision `tickets.py trace` still reads `clean: true` (64 ids), `tickets.py status` reads no `unpinned_after`, `undeclared_after` or `order_conflict`, `ticket-trace-check` reads `ok`, and the checks of the table above read the same exit codes (re-run 2026-12-19).

**Checks** (exit codes at the lane head, each read from its own exit code):

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 47 files>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-scribe` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 (585 passed, 5 skipped) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 (459 passed, 1 skipped) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../tests/meta/test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `ticket-trace-check`, `spec-lint-check`, `fr-without-cap-check`, `capability-ledger-check`, `capability-effect-check` (advisory) | 0 each; scribe reads no gap and no lint finding |
| `chain-completeness-check` (advisory) | 2 from other stations' findings (herald, marshal and others); at the start it also named 15 scribe capability lines that no epic or entry covered, and now names none of scribe's |

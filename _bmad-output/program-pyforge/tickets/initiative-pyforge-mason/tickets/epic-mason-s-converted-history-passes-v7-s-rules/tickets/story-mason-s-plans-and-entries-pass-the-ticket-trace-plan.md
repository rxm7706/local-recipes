---
title: "mason's plans and entries pass the ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-18'
story: 52-2-mason-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-mason
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: mason's plans and entries pass the ticket trace (Story 52.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried mason's v6 epics and stories into the v7 ticket tree with the covers it
could read: the 50 `FR-n` of an epic whose v6 header says `none of FR-1..FR-50`, no cover at all for `FR-51` to `FR-64`
(v6 named them in each Story's `FR/AD` line, not in a coverage map), `after` lists that name a story of an epic its own
epic does not wait on, and plans that never name the ids their entry covers. `tickets.py trace` and doctor's
`ticket-trace` source report 142 gaps for mason.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-mason`, with ruling (dj),
'Restore, then I rule drops (Recommended)'. Each gap is fixed by the evidence of the archived v6 `epics.md` (its
`FR Coverage Map`, each Epic's `FRs covered` line and each Story's `FR/AD` line) or of a done Story's plan, and the
plan below cites it. An id with no such evidence goes to `<SCRATCH>/uncovered-proposals.md` for the operator, and no
`Parked:` or `Dropped:` line is written (ruling (dj)). No requirement line, no memlog entry, no id, no `status` and no
`baseline_revision` changes.

## Boundaries & Constraints

**Always:** an id restored only on evidence read in this session (file and line in this plan); an epic's `covers` in its
file equal to its `[[epic]]` table in the initiative's `tickets.toml`; an entry's `covers` equal to its story file's where
one exists; a dated `Decision:` line in an epic's Notes for each sequencing decision.

**Never:** a change to `tickets.py`, doctor's source or its `ticket-trace-baseline.json`; a minted, split or renumbered
id; a requirement line or a memlog entry (the scribe check judges a ticket behind its memlog); another plan's `status`
or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; mason's code.

## Acceptance Criteria

The story file's eighteen EARS clauses
(`story-mason-s-plans-and-entries-pass-the-ticket-trace.md`, section Requirements) are the criteria; this plan does not
restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-mason pyforge-mason-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-mason`
  declares the same 101 ids as at the Story's start, with no dangling cover and no covers drift.
- `uv run --no-cache _bmad/method/scripts/tickets.py status <initiative>` shows no `undeclared_after`, `order_conflict`,
  `unpinned_after`, `drift` or `problems`, and counts the tickets of every epic but Epic 52 as at the start.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` names for mason only the ids left for the operator.
- `pixi run --frozen -e pyforge-mason pyforge-mason-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-mason`, `memlog-fidelity-check` and
  `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff 9bab3a0565 -- _bmad/method/scripts/tickets.py src/shared/packages/pyforge-doctor/` is empty.

## Result

**Starting count, read 2026-12-18 at `fb48204411` (after Story 52.1):** `tickets.py trace` and doctor's `ticket-trace` source
for mason, 142 gaps (the 143 of `7978755c61` less the one plan-missing id Story 52.1's plan cleared):

| Class | Count | Ids or refs |
| --- | --- | --- |
| uncovered | 23 | `MASON-REQ-51` to `MASON-REQ-64`, `MASON-CAP-9`, `10`, `11`, `12`, `13`, `15`, `20`, `25`, `26` |
| epic-uncovered | 51 | Epic 6 declares `MASON-REQ-1` to `MASON-REQ-50` and no entry covers them (50); Epic 41 declares `MASON-CAP-5` and no entry covers it (1) |
| plan-missing-id | 53 | 12 stories' plans of Epics 1 to 5 and others (listed per batch below) |
| undeclared-after | 13 | entries `11.1`, `23.3`, `30.1`, `37.1` (x5), `37.3`, `37.4` (x4), `51.1` |
| order-conflict | 2 | Epic 37 waits on Epics 38 and 39, which come later in the build order |

**Count at the end:** 0 gaps. `tickets.py trace` reports `clean: true`: `uncovered_ids`, `dangling_covers`, `covers_drift` and each Epic's
`uncovered_ids` are empty, no plan misses an id or a context path, and `tickets.py status` shows no `problems`, `drift`,
`unpinned_after`, `undeclared_after` or `order_conflict`. Batches 1 to 3 left 5 uncovered ids, `MASON-CAP-9` to `MASON-CAP-13` (each
marked `(retired, never built)`), listed in `<SCRATCH>/uncovered-proposals.md` for the operator (ruling (dj)); the operator ruled them
by (ds), 'Cover by Epic 37 (Recommended)', and batch 4 restores the five covers. This Story wrote no `Parked:` or `Dropped:` line. `tickets.py status` counts are unchanged: 155 tickets, 149 `done`, 4 `in-progress`, 1 `backlog`, 1 `review` at the
Story's start, and every ticket outside Epic 52 has the state it had.

| Class | Start | End |
| --- | --- | --- |
| uncovered | 23 | 0 (5 after batch 3; `MASON-CAP-9` to `MASON-CAP-13` by ruling (ds) in batch 4) |
| epic-uncovered | 51 | 0 |
| plan-missing-id | 53 | 0 |
| undeclared-after | 13 | 0 |
| order-conflict | 2 | 0 |

**Rulings of 2026-12-18 read against this build:**

- (ds): `MASON-CAP-9` to `MASON-CAP-13` are covered by Epic 37's Story 37.1, whose archived `FR/AD` line (`archive-v6/epics.md` line 4017,
  `spec-pyforge-mason:CAP-8..CAP-35 amended or re-marked`) re-marks them, as it covers `MASON-CAP-8`. Restored in batch 4 with the five
  edits of ruling (dq)'s recipe; the Epic's Notes carry the Decision line.
- (dq): every cover restored here rests on a Story's `**FR/AD:**` line in `archive-v6/epics.md` (`MASON-REQ-51` to `MASON-REQ-64`,
  `MASON-CAP-5`, `20`, `25`, `26`), on Epic 6's own `FRs covered: none` line (its 50 covers removed), or, for `MASON-CAP-15`, on Story 6.3's
  header and the done plan that names it as its success bar. None rests on the PRD's *Shipped by Epic N* line or on the FR Coverage Map
  read through the `←` arrows alone, so none is held back for that reason; the five ids left after batch 3 were listed for the operator and are covered by (ds).
- (dr): not applied, and the lead accepted the reorder. The two `order_conflict` rows are one Epic, 37, waiting on later Epics 38 and 39 through Stories 37.1, 37.3 and 37.4;
  no Story of Epic 38 or 39 waits on a Story of Epic 37 (their entries carry no `after`), so there is no mutual wait and no loop to close.
  They were cleared by the remedy of `board.md` ('reorder or merge the epics'): Epic 37's table moves after Epic 39's and its `after` is
  declared (batch 3, commit `6004268f8b`). The lead ruled a one-way wait is fixed by reordering ((dr) is for mutual waits only).

**Readers and checks that depend on the changed text:**

- doctor's `ticket-trace` source: `pyforge-mason` warned `ticket-trace-uncovered` for 5 ids after batch 3 and no longer does. The tracked baseline
  (`ticket-trace-baseline.json`, not touched) still holds rows for mason's start gaps, all but the 5 above now closed; shrinking it is doctor's.
- `chain-completeness` (doctor): `MASON` capability lines that no epic or entry covers fall from 8 to 0 (5 after batch 3).
- `capability-effect` (doctor), advisory: five new `capability-effect-document-surface` warns for `MASON-CAP-9` to `MASON-CAP-13` (not applicable, document surface), the class `MASON-CAP-8`, `19` and `21` already have; they appear because the capabilities now have a cover.
- `capability-ledger`, `capability-effect` and `fr-without-cap`: as after Story 52.1, no change from this Story.
- `tickets.py trace` declares the same 101 ids as at `fb48204411` (a script compares the two JSON outputs). No requirement line and no
  memlog entry changed: `git diff 69b78f86cc HEAD` on the initiative ticket and its memlog is empty (the scribe check judges the
  ticket behind its memlog otherwise).

**Checks (exit codes read from each command on the lane head `79541f6050`, after batch 4 and the companion's layout change):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 54 files>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-mason` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-mason pyforge-mason-test` | 0 |
| `pixi run --frozen -e pyforge-mason pyforge-mason-live-test` | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` and `spec-lint-check` (advisory) | 0 (`ticket-trace: ok -- pyforge-mason: 101 requirement ids declared ... no gap`; no lint warn) |
| `git diff 9bab3a0565 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` | empty |

Plans touched with no `baseline_revision` (frontmatter left as it is): this plan, and the plans of entries 4.5, 19.6, 20.1, 22.3, 22.4,
25.17, 25.18, 37.1, 37.2, 38.1, 38.2, 38.3, 39.1, 39.2 and 1.1.

Plans touched with no `baseline_revision`: this plan only (the plans of the done entries changed below are listed above).

**Batches:** each row below is one commit.

| Batch | Commit | What | Gaps after |
| --- | --- | --- | --- |
| 1 | `d24de943e8` | covers restored from the v6 evidence: 54 entries and 13 epics (covers in each epic's file and in the initiative's `tickets.toml`), the Requirements lines of the epics re-rendered from the parent, Epic 6's 50 spurious covers removed | 142 less 51 epic-uncovered and 18 uncovered ids: uncovered 5 (`MASON-CAP-9` to `MASON-CAP-13`, for the operator), epic-uncovered 0, plan-missing-id 105 (the entries gained covers their plans do not name yet), undeclared-after 13, order-conflict 2 |
| 2 | `65c6064365`, then `9bb87e23ab` | 89 plans name the ids their entries cover (105 ids in 88 plans, then the 5 ids of Story 1.1's `legacy_done` plan) | uncovered 5, epic-uncovered 0, plan-missing-id 0, undeclared-after 13, order-conflict 2 |
| 3 | `6004268f8b` | the epic-level `after` declared for each entry wait that crosses epics (Epics 11, 23, 30, 37, 51), Epic 37's table moved after Epic 39's, a dated `Decision:` line in each of those five Epics' Notes | uncovered 5, all other classes 0 |
| 4 | `797b4c4e52` | `MASON-CAP-9` to `MASON-CAP-13` covered by Epic 37's Story 37.1, by operator ruling 2026-12-18 (ds), 'Cover by Epic 37 (Recommended)': the Epic's covers (file and `tickets.toml`), its Requirements lines, the entry's covers, the plan's Covers section and a Decision line in the Epic's Notes | 0 (`tickets.py trace` reports `clean: true`) |
## Covers restored (batch 1)

**Evidence for each restored cover** (`archive-v6/epics.md`, read in this session; a Story's line is the `FR/AD` line of its
`### Story` block, which names `spec-pyforge-mason CAP-n (FR-m)`):

| Id | Restored on (entry refs) | Evidence |
| --- | --- | --- |
| `MASON-CAP-5` | 41.1 | Story 41.1's `FR/AD` line (line 4398): `CAP-3 (realized, no text change), CAP-5 (realized, no text change)` |
| `MASON-CAP-15` | 6.3 | Story 6.3's header (line 1480, 'Realizes rebuild-Spec CAP-2', the recipe-generation slice) and its done plan, which names `MASON-CAP-15` as its success bar (`story-pilot-slice-recipe-generation-built-and-parallel-plan.md`, lines 20, 50 and 77) |
| `MASON-CAP-20` | 19.4, 25.3, 25.4, 25.5, 25.6, 25.7, 25.8, 25.9, 25.10, 25.11, 25.12, 25.13, 25.14, 25.15, 25.16 | the `FR/AD` line of Story 19.4 (line 2142) and of Stories 25.3 to 25.16 (lines 2874 to 3334): `CAP-35 (FR-57), CAP-20, CAP-23` |
| `MASON-CAP-25` | 39.2 | Story 39.2's `FR/AD` line (line 4173): `CAP-19, CAP-21..CAP-26 (their routing sentences)`; the conversion kept `CAP-19` and `CAP-21` and dropped the rest of the range |
| `MASON-CAP-26` | 19.5, 39.2 | Story 19.5's `FR/AD` line (line 2172) and Story 39.2's (line 4173) |
| `MASON-REQ-51` | 19.1, 19.2, 19.3, 19.4, 19.5, 19.6 | the `FR/AD` line of Story 19.1 (line 2075) to Story 19.6 (line 2193): `(FR-51)` |
| `MASON-REQ-52` | 20.1 | the `FR/AD` line of Story 20.1 (line 2235): `(FR-52)` |
| `MASON-REQ-53` | 21.1, 21.2, 21.3, 21.4, 21.5 | the `FR/AD` line of Story 21.1 (line 2273) to Story 21.5 (line 2365): `(FR-53)` |
| `MASON-REQ-54` | 22.1, 22.2, 22.3, 22.4 | the `FR/AD` line of Story 22.1 (line 2408) to Story 22.4 (line 2490): `(FR-54)` |
| `MASON-REQ-55` | 23.1, 23.2, 23.3 | the `FR/AD` line of Story 23.1 (line 2537) to Story 23.3 (line 2587): `(FR-55)` |
| `MASON-REQ-56` | 24.1, 26.1, 26.2 | the `FR/AD` line of Story 24.1 (line 2625) to Story 26.2 (line 3570): `(FR-56)` |
| `MASON-REQ-57` | 25.1, 25.2, 25.3, 25.4, 25.5, 25.6, 25.7, 25.8, 25.9, 25.10, 25.11, 25.12, 25.13, 25.14, 25.15, 25.16, 25.17, 25.18, 25.19, 25.20, 25.21, 25.22, 25.23 | the `FR/AD` line of Story 25.1 (line 2771) to Story 25.23 (line 3520): `(FR-57)` |
| `MASON-REQ-58` | 39.1 | the `FR/AD` line of Story 39.1 (line 4157): `(FR-58)` |
| `MASON-REQ-59` | 37.1 | the `FR/AD` line of Story 37.1 (line 4017): `(FR-59)` |
| `MASON-REQ-60` | 38.1 | the `FR/AD` line of Story 38.1 (line 4096): `(FR-60)` |
| `MASON-REQ-61` | 38.2 | the `FR/AD` line of Story 38.2 (line 4112): `(FR-61)` |
| `MASON-REQ-62` | 38.3 | the `FR/AD` line of Story 38.3 (line 4128): `(FR-62)` |
| `MASON-REQ-63` | 37.2 | the `FR/AD` line of Story 37.2 (line 4033): `(FR-63)` |
| `MASON-REQ-64` | 37.2 | the `FR/AD` line of Story 37.2 (line 4033): `(FR-64)` |

Epic 6 (`epic-the-cfe-rebuild-pilot-slice-parallel-run-and-the`): the conversion gave it `covers: MASON-REQ-1` to `MASON-REQ-50` and a
Requirements line for each. The v6 text says the opposite: `**FRs covered:** none of FR-1..FR-50 — decomposes
`spec-conda-forge-expert-rebuild`'s own contract.` (`archive-v6/epics.md`, line 181, the Epic list's entry for Epic 6; the Epic's own
block at line 1446 carries no FR list). Its 50 ids are covered by Epics 1 to 5, whose `FR Coverage Map` rows (lines 87 to 136) name them.
Epic 6 now declares and covers `MASON-CAP-15` alone.

Ids restored only where a Story's `FR/AD` line names the id; the other ids those lines cite (for example `CAP-23` on Stories 25.3 to
25.16, `CAP-8..CAP-35` on Story 37.1) are covered by other epics already and are not restored here.

**Covers before and after (entries):**

- `19.1`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51"]
- `19.2`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51"]
- `19.3`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51"]
- `19.4`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51", "MASON-CAP-20"]
- `19.5`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51", "MASON-CAP-26"]
- `19.6`: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51"]
- `20.1`: ["MASON-CAP-30"] to ["MASON-CAP-30", "MASON-REQ-52"]
- `21.1`: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]
- `21.2`: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]
- `21.3`: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]
- `21.4`: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]
- `21.5`: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]
- `22.1`: ["MASON-CAP-32"] to ["MASON-CAP-32", "MASON-REQ-54"]
- `22.2`: ["MASON-CAP-32"] to ["MASON-CAP-32", "MASON-REQ-54"]
- `22.3`: ["MASON-CAP-32"] to ["MASON-CAP-32", "MASON-REQ-54"]
- `22.4`: ["MASON-CAP-32"] to ["MASON-CAP-32", "MASON-REQ-54"]
- `23.1`: ["MASON-CAP-33"] to ["MASON-CAP-33", "MASON-REQ-55"]
- `23.2`: ["MASON-CAP-33"] to ["MASON-CAP-33", "MASON-REQ-55"]
- `23.3`: ["MASON-CAP-33"] to ["MASON-CAP-33", "MASON-REQ-55"]
- `24.1`: ["MASON-CAP-34"] to ["MASON-CAP-34", "MASON-REQ-56"]
- `26.1`: ["MASON-CAP-34"] to ["MASON-CAP-34", "MASON-REQ-56"]
- `26.2`: ["MASON-CAP-34"] to ["MASON-CAP-34", "MASON-REQ-56"]
- `25.1`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.2`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.3`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.4`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.5`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.6`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.7`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.8`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.9`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.10`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.11`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.12`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.13`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.14`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.15`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.16`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]
- `25.17`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.18`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.19`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.20`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.21`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.22`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `25.23`: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57"]
- `37.1`: ["MASON-CAP-8", "MASON-CAP-37"] to ["MASON-CAP-8", "MASON-CAP-37", "MASON-REQ-59"]
- `37.2`: ["MASON-CAP-27"] to ["MASON-CAP-27", "MASON-REQ-63", "MASON-REQ-64"]
- `38.1`: ["MASON-CAP-5"] to ["MASON-CAP-5", "MASON-REQ-60"]
- `38.2`: ["MASON-CAP-7", "STEWRD-CAP-175"] to ["MASON-CAP-7", "STEWRD-CAP-175", "MASON-REQ-61"]
- `38.3`: ["MASON-CAP-7"] to ["MASON-CAP-7", "MASON-REQ-62"]
- `39.1`: ["MASON-CAP-36", "CUTOVR-CAP-4"] to ["MASON-CAP-36", "CUTOVR-CAP-4", "MASON-REQ-58"]
- `39.2`: ["MASON-CAP-19", "MASON-CAP-21"] to ["MASON-CAP-19", "MASON-CAP-21", "MASON-CAP-25", "MASON-CAP-26"]
- `6.3`: [] to ["MASON-CAP-15"]
- `41.1`: ["MASON-CAP-3"] to ["MASON-CAP-3", "MASON-CAP-5"]

**Covers before and after (epics; each epic's file and its `[[epic]]` table in the initiative's `tickets.toml` alike), and the
Requirements lines re-rendered from the parent with ids kept (the parent's current text, as `spec.md` says for an epic whose
parent's lines are its only input):**

- Epic 6: 50 ids (`MASON-REQ-1` to `MASON-REQ-50`) to ["MASON-CAP-15"]; its 50 Requirements lines are replaced by one line, `MASON-CAP-15`
- Epic 19: ["MASON-CAP-29"] to ["MASON-CAP-29", "MASON-REQ-51", "MASON-CAP-20", "MASON-CAP-26"]; Requirements lines added: `MASON-REQ-51`, `MASON-CAP-20`, `MASON-CAP-26`
- Epic 20: ["MASON-CAP-30"] to ["MASON-CAP-30", "MASON-REQ-52"]; Requirements lines added: `MASON-REQ-52`
- Epic 21: ["MASON-CAP-31"] to ["MASON-CAP-31", "MASON-REQ-53"]; Requirements lines added: `MASON-REQ-53`
- Epic 22: ["MASON-CAP-32"] to ["MASON-CAP-32", "MASON-REQ-54"]; Requirements lines added: `MASON-REQ-54`
- Epic 23: ["MASON-CAP-33"] to ["MASON-CAP-33", "MASON-REQ-55"]; Requirements lines added: `MASON-REQ-55`
- Epic 24: ["MASON-CAP-34"] to ["MASON-CAP-34", "MASON-REQ-56"]; Requirements lines added: `MASON-REQ-56`
- Epic 25: ["MASON-CAP-35"] to ["MASON-CAP-35", "MASON-REQ-57", "MASON-CAP-20"]; Requirements lines added: `MASON-REQ-57`, `MASON-CAP-20`
- Epic 26: ["MASON-CAP-34"] to ["MASON-CAP-34", "MASON-REQ-56"]; Requirements lines added: `MASON-REQ-56`
- Epic 37: ["MASON-CAP-2", "MASON-CAP-5", "MASON-CAP-6", "MASON-CAP-8", "MASON-CAP-27", "MASON-CAP-37"] to ["MASON-CAP-2", "MASON-CAP-5", "MASON-CAP-6", "MASON-CAP-8", "MASON-CAP-27", "MASON-CAP-37", "MASON-REQ-59", "MASON-REQ-63", "MASON-REQ-64"]; Requirements lines added: `MASON-REQ-59`, `MASON-REQ-63`, `MASON-REQ-64`
- Epic 38: ["MASON-CAP-5", "MASON-CAP-7"] to ["MASON-CAP-5", "MASON-CAP-7", "MASON-REQ-60", "MASON-REQ-61", "MASON-REQ-62"]; Requirements lines added: `MASON-REQ-60`, `MASON-REQ-61`, `MASON-REQ-62`
- Epic 39: ["MASON-CAP-19", "MASON-CAP-21", "MASON-CAP-36"] to ["MASON-CAP-19", "MASON-CAP-21", "MASON-CAP-36", "MASON-REQ-58", "MASON-CAP-25", "MASON-CAP-26"]; Requirements lines added: `MASON-REQ-58`, `MASON-CAP-25`, `MASON-CAP-26`
- Epic 41: covers unchanged (`MASON-CAP-3`, `MASON-CAP-5`), no Requirements line added; only entry 41.1 gains `MASON-CAP-5`

## Plans that name ids (batch 2)

**Plans that now name the ids their entry covers** (88 plans, then the `legacy_done` plan of Story 1.1 that doctor's count leaves out; each gets a `## Covers (v7 ids)` section at its end, the section the other lanes use, naming the ids and, for a cover restored in batch 1, the archive line and the words of the Story's `FR/AD` line that name it; no frontmatter touched, no `status` or `baseline_revision` changed):

- Epic 1: 1.2: MASON-REQ-30, MASON-REQ-35; 1.3: MASON-REQ-32, MASON-REQ-33; 1.4: MASON-REQ-31; 1.5: MASON-REQ-2; 1.6: MASON-REQ-3; 1.7: MASON-REQ-5; 1.8: MASON-REQ-31, MASON-REQ-34; 1.10: MASON-REQ-48, MASON-REQ-49; 1.1: MASON-REQ-36, MASON-REQ-37, MASON-REQ-38, MASON-REQ-39, MASON-REQ-41
- Epic 2: 2.1: MASON-REQ-1, MASON-REQ-4; 2.2: MASON-REQ-42, MASON-REQ-43; 2.3: MASON-REQ-6; 2.4: MASON-REQ-7; 2.5: MASON-REQ-8; 2.6: MASON-REQ-9; 2.7: MASON-REQ-10; 2.8: MASON-REQ-11, MASON-REQ-12; 2.9: MASON-REQ-13; 2.10: MASON-REQ-14
- Epic 3: 3.1: MASON-REQ-40; 3.2: MASON-REQ-15, MASON-REQ-21, MASON-REQ-22; 3.3: MASON-REQ-16, MASON-REQ-19; 3.4: MASON-REQ-20; 3.5: MASON-REQ-16; 3.6: MASON-REQ-23; 3.9: MASON-REQ-15, MASON-REQ-16, MASON-REQ-24, MASON-REQ-50; 3.7: MASON-REQ-17, MASON-REQ-18; 3.8: MASON-REQ-24
- Epic 4: 4.1: MASON-REQ-29; 4.2: MASON-REQ-26; 4.3: MASON-REQ-25, MASON-REQ-27; 4.4: MASON-REQ-28; 4.5: MASON-REQ-27
- Epic 5: 5.1: MASON-REQ-44; 5.2: MASON-REQ-45; 5.3: MASON-REQ-46; 5.5: MASON-REQ-45, MASON-REQ-47
- Epic 19: 19.1: MASON-REQ-51; 19.2: MASON-REQ-51; 19.3: MASON-REQ-51; 19.4: MASON-REQ-51; 19.5: MASON-REQ-51; 19.6: MASON-REQ-51
- Epic 20: 20.1: MASON-REQ-52
- Epic 21: 21.1: MASON-REQ-53; 21.2: MASON-REQ-53; 21.3: MASON-REQ-53; 21.4: MASON-REQ-53; 21.5: MASON-REQ-53
- Epic 22: 22.1: MASON-REQ-54; 22.2: MASON-REQ-54; 22.3: MASON-REQ-54; 22.4: MASON-REQ-54
- Epic 23: 23.1: MASON-REQ-55; 23.2: MASON-REQ-55; 23.3: MASON-REQ-55
- Epic 24: 24.1: MASON-REQ-56
- Epic 25: 25.1: MASON-REQ-57; 25.2: MASON-REQ-57; 25.3: MASON-REQ-57; 25.4: MASON-REQ-57; 25.5: MASON-REQ-57; 25.6: MASON-REQ-57; 25.7: MASON-REQ-57; 25.8: MASON-REQ-57; 25.9: MASON-REQ-57; 25.10: MASON-REQ-57; 25.11: MASON-REQ-57; 25.12: MASON-REQ-57; 25.13: MASON-REQ-57; 25.14: MASON-REQ-57; 25.15: MASON-REQ-57; 25.16: MASON-REQ-57; 25.17: MASON-REQ-57; 25.18: MASON-REQ-57; 25.19: MASON-REQ-57; 25.20: MASON-REQ-57; 25.21: MASON-REQ-57; 25.22: MASON-REQ-57; 25.23: MASON-REQ-57
- Epic 26: 26.1: MASON-REQ-56; 26.2: MASON-REQ-56
- Epic 37: 37.1: MASON-REQ-59; 37.2: MASON-REQ-63, MASON-REQ-64
- Epic 38: 38.1: MASON-REQ-60; 38.2: MASON-REQ-61; 38.3: MASON-REQ-62
- Epic 39: 39.1: MASON-REQ-58; 39.2: MASON-CAP-25

Plans changed that carry no `baseline_revision` (their frontmatter is left as it is): 4.5, 19.6, 20.1, 22.3, 22.4, 25.17, 25.18, 37.1, 37.2, 38.1, 38.2, 38.3, 39.1, 39.2, 1.1.

## After declared and order settled (batch 3)

`tickets.py status` at the start reported 13 `undeclared_after` rows and 2 `order_conflict` rows. The `[[epic]]` table of each waiting
Epic in the initiative's `tickets/tickets.toml` gains `after = [{ epic = <id>, needs = "<the entry waits>" }]`, and a `Decision:` line
in the Epic's Notes records it (`validate-checks.md`, Set: 'the epic's Notes hold a dated `Decision:` line for each sequencing
decision'). The epic file's own `after:` frontmatter, which gates the whole Epic's readiness, is left as it is: every one of these Epics
is `done`.

| Epic (waits) | `after` before | `after` after | Entry waits that required it |
| --- | --- | --- | --- |
| 11 | none | Epic 10 | 11.1 waits on 10.1 |
| 23 | none | Epic 22 | 23.3 waits on 22.2 |
| 30 | none | Epic 29 | 30.1 waits on 29.1 |
| 37 | none | Epics 38 and 39 | 37.1 waits on 38.1, 38.2, 38.3 and 39.1; 37.3 on 38.1; 37.4 on 38.1, 38.2, 38.3 and 39.1 |
| 51 | none | Epic 48 | 51.1 waits on 48.1 |

Epic 37 waited on Epics 38 and 39, which came after it in the build order (`order_conflict`, 2 rows). Its table moves after Epic 39's
in the initiative's `tickets.toml` (the order of the tables is the build order; no id changes, and the entry waits above point from
Epic 37 to Epics 38 and 39 as they did). Epics 11, 23, 30 and 51 wait on an earlier Epic and need no move.

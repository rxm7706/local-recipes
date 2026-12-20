---
title: "Doctor's plans and entries pass the coverage trace"
type: chore
ticket: 2
status: done
created: '2026-12-19'
story: 84-2-doctor-s-plans-and-entries-pass-the-coverage-trace
spec: spec-pyforge-doctor
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: doctor's plans and entries pass the coverage trace (Story 84.2, STEWRD-CAP-200)

## Intent

**Problem:** doctor's `ticket-trace` source (doctor Story 83.11) reports 170 gaps for doctor at the lane's base `ff891140a7`:
78 requirement ids no epic covers, 30 epic ids no entry covers, 17 plans that miss an id their entry covers, 43 entry waits
into an epic its own epic does not declare, and 2 epics that wait on a later epic. The conversion carried each Epic's
`covers` from the archive's `FRs covered` lines and each entry's from its `FR/AD` line only where that line named a
doctor-prefixed id, so an `FR/AD` line that cites a folded Spec's capability (`spec-docs-shelf-alignment CAP-3`) or an FR by
its title lost its cover.

**Approach:** the session path of ruling (dg), on lane branch `v7c-doctor`, with rulings (dj), (dq) and (dr) of 2026-12-18.
Nothing in a requirement line changes (Story 84.1 did that); each edit is to `tickets.toml`, an epic file's `covers:` and
`## Requirements`, an entry's `covers`, or a plan's body.

- **Covers restored from `archive-v6/epics.md` (115 id-entry pairs on 59 entries).** Rule R1: an Epic that declares an id no
  entry covers takes the id on each entry whose Story names it (the `FR/AD` line, or the heading's `(FR-n)` for Epics 1 to
  4). Rule R2: an id no Epic covers takes the first Story, in build order, whose `FR/AD` line names it through the id map's
  `cited_as` or as an own `CAP-n` or `FR-n` and whose Epic already declares covers (the deferral burn-down Epics 40 and 41
  mention capabilities they only amended and declare none). Rule R3 (ruling (dq)): `DOCTOR-CAP-4` to `DOCTOR-CAP-8`, which no
  Story's `FR/AD` line names as its own, take the entries that cover the requirement whose PRD arrow names them (`FR-9`
  to `FR-13`, and the archive's FR coverage map rows, lines 143 to 147). Rule R0: `DOCTOR-CAP-10` takes Story 13.1 on the
  archive's Epic 13 line, `CAP covered: spec-backlog-intake-check CAP-1` (line 179), which the id map's `cited_as` ties to
  `DOCTOR-CAP-10`. Each change is five edits: the initiative `tickets.toml` Epic `covers`, the Epic file's `covers:`, the
  Epic file's `## Requirements` (the parent's current line, no memlog entry for that copy), the entry's `covers` in the
  Epic's `tickets.toml`, and a `## Covers (v7 ids)` section on the entry's plan naming the id and its evidence. Epic 13
  had no `## Requirements` section (its `covers` were empty), so it gained one with its line.
- **Plans name ids (13 plans of Epic 6).** The entries already covered `DOCTOR-REQ-15` and `DOCTOR-REQ-16`; each plan
  gained a `## Covers (v7 ids)` section naming the id, with the archive line of the Story's `FR/AD` line.
- **Waits declared (21 Epic-level `after` entries).** `fix_after2.py` read `tickets.py status` `undeclared_after` and wrote
  `after = [{ epic = n, needs = "..." }]` on the waiting Epic; each waiting Epic's Notes carries a dated `Decision:` line.
- **Order (ruling (dr) and the one-way case).** Epics 57 and 58 are done and wait on each other through single Stories
  (57.3 on 58.1 and 58.2; 58.4 on 57.1, 57.2 and 57.3); no Story waits on itself. Story 57.3's two waits, the ones that
  close the loop, left the machine-read `after` and stand as notes on its entry (`kept as a note by ruling (dr)`), and
  Epic 57 declares no wait on Epic 58. Epic 5's Story 5.2 waits on Story 6.1 of the later Epic 6 (not a mutual pair), so
  Epic 5's table moved after Epic 6's and Epic 5 declares its wait (the brief's step 5 remedy).

## Boundaries & Constraints

**Always:** a cover only where the archive proves it (the `FR/AD` line, the heading, the coverage map or an Epic's
`CAP covered` line), the evidence in the entry's plan; the ids `tickets.py trace` declares unchanged (147); the plan's
`status` and `baseline_revision` of every other plan untouched.

**Never:** a `Parked:` or `Dropped:` line (ruling (dj)); a change to a requirement line, an id, an archive file, a Dream,
doctor's code or `ticket-trace-baseline.json`; any change to entries 3, 4, 5 or 6 of this Epic or their plans (the gate
Stories and the other lanes' Stories).

## Acceptance Criteria

The story file's eighteen EARS clauses (`story-doctor-s-plans-and-entries-pass-the-coverage-trace.md`, section
Requirements) are the criteria; this plan does not restate them. Each is checked under Verification and its evidence is in
Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor`
  and `pixi run --frozen -e pyforge-guild ticket-trace-check` read the gaps in Result.
- `tickets.py trace` declares the same 147 ids before and after; `tickets.py status` counts every ticket outside Epic 84 as
  before and reports no `undeclared_after`, `unpinned_after` or `order_conflict`.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` exits 0 apart from the baseline test named in Result.
- `chain-currency-sweep-check -- --project pyforge-doctor`, `memlog-fidelity-check`, `v6-planning-path-check` and
  `spec_lint.py --fail-on-findings` over doctor's files exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff ff891140a7 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` shows no change to the trace's rules,
  doctor's source or its baseline.

## Result

**Starting count, read 2026-12-19 at `ff891140a7`:** 170 gaps (doctor's `ticket-trace-check`, baseline 170 rows, 0 new).

| Class | At the base | After Story 84.1 | After this Story |
| --- | --- | --- | --- |
| uncovered | 78 | 78 | 1 (`DOCTOR-REQ-40`) |
| epic-uncovered | 30 | 30 | 0 |
| plan-missing-id | 17 | 15 | 2 (`84.3 DOCTOR-CAP-107`, `84.4 DOCTOR-CAP-107`; this plan's own `DOCTOR-CAP-105` is named here) |
| undeclared-after | 43 | 43 | 0 |
| order-conflict | 2 | 2 | 0 |

`tickets.py trace` reports no dangling cover and no covers drift at any point; 147 ids declared.

**What stays open, by the brief's own exclusion:** `DOCTOR-REQ-40` (`FR-40 <- DOCTOR-CAP-107`), the requirement the gate
Stories 84.3 and 84.4 realize, names only those two entries (archive `epics.md` lines 5125 and 5139); their entries,
plans and story files are not this Story's to touch. When their lane builds them it closes all three rows: `covers`
gains `DOCTOR-REQ-40` on entries 3 and 4, Epic 84's `covers` and `## Requirements` gain it, and each plan names
`DOCTOR-CAP-107` and `DOCTOR-REQ-40`. It is listed for the operator in `uncovered-proposals.md` with the proposal `cover Epic 84`; the plan carries no `Parked:` or `Dropped:` line.

**Covers restored, by entry** (the `## Covers (v7 ids)` section of each entry's plan holds the evidence line):

| Entry | Ids | Rule |
| --- | --- | --- |
| 1.2 | `DOCTOR-REQ-1` | R1 |
| 1.3 | `DOCTOR-REQ-2` | R1 |
| 1.4 | `DOCTOR-REQ-3` | R1 |
| 1.5 | `DOCTOR-CAP-4`, `DOCTOR-REQ-9` | R1, R3 |
| 2.1 | `DOCTOR-REQ-5` | R1 |
| 2.2 | `DOCTOR-REQ-4` | R1 |
| 2.3 | `DOCTOR-CAP-4`, `DOCTOR-REQ-9` | R1, R3 |
| 3.1 | `DOCTOR-REQ-6` | R1 |
| 3.2 | `DOCTOR-REQ-7` | R1 |
| 3.3 | `DOCTOR-REQ-8` | R1 |
| 3.4 | `DOCTOR-CAP-4`, `DOCTOR-REQ-9` | R1, R3 |
| 4.1 | `DOCTOR-CAP-5`, `DOCTOR-REQ-10` | R1, R3 |
| 4.2 | `DOCTOR-CAP-6`, `DOCTOR-REQ-11` | R1, R3 |
| 4.3 | `DOCTOR-CAP-7`, `DOCTOR-REQ-12` | R1, R3 |
| 4.4 | `DOCTOR-CAP-8`, `DOCTOR-REQ-13` | R1, R3 |
| 13.1 | `DOCTOR-CAP-10` | R0 |
| 21.2 | `DOCTOR-CAP-57` | R2 |
| 21.3 | `DOCTOR-CAP-71` | R2 |
| 21.5 | `DOCTOR-CAP-28` | R2 |
| 21.8 | `DOCTOR-CAP-34` | R2 |
| 21.11 | `DOCTOR-CAP-19` | R2 |
| 21.12 | `DOCTOR-CAP-72` | R2 |
| 21.14 | `DOCTOR-CAP-74` | R2 |
| 21.16 | `DOCTOR-CAP-76` | R2 |
| 30.1 | `DOCTOR-REQ-17` | R2 |
| 31.1 | `DOCTOR-REQ-18` | R2 |
| 33.1 | `DOCTOR-REQ-19` | R2 |
| 35.1 | `DOCTOR-REQ-20` | R2 |
| 38.1 | `DOCTOR-CAP-29` | R1 |
| 38.2 | `DOCTOR-CAP-88`, `DOCTOR-REQ-21` | R1, R2 |
| 38.4 | `DOCTOR-CAP-1` | R1 |
| 38.5 | `DOCTOR-CAP-42` | R1 |
| 39.1 | `DOCTOR-CAP-42`, `DOCTOR-CAP-43` | R1 |
| 42.1 | `DOCTOR-CAP-86` | R1 |
| 43.1 | `DOCTOR-CAP-11` | R1 |
| 45.1 | `DOCTOR-REQ-22` | R2 |
| 48.1 | `DOCTOR-REQ-23` | R2 |
| 48.2 | `DOCTOR-REQ-24` | R2 |
| 50.1 | `DOCTOR-CAP-93` | R1 |
| 56.1 | `DOCTOR-REQ-25` | R2 |
| 56.2 | `DOCTOR-REQ-26` | R2 |
| 56.3 | `DOCTOR-REQ-27` | R2 |
| 56.5 | `DOCTOR-REQ-32` | R2 |
| 57.1 | `DOCTOR-CAP-26`, `DOCTOR-CAP-27`, `DOCTOR-CAP-30`, `DOCTOR-CAP-31`, `DOCTOR-CAP-32`, `DOCTOR-CAP-33`, `DOCTOR-CAP-35`, `DOCTOR-CAP-37`, `DOCTOR-CAP-38`, `DOCTOR-CAP-39`, `DOCTOR-CAP-40`, `DOCTOR-CAP-41`, `DOCTOR-CAP-44`, `DOCTOR-CAP-45`, `DOCTOR-CAP-46`, `DOCTOR-CAP-47`, `DOCTOR-CAP-48`, `DOCTOR-CAP-49`, `DOCTOR-CAP-50`, `DOCTOR-CAP-51`, `DOCTOR-CAP-52`, `DOCTOR-CAP-53`, `DOCTOR-CAP-54`, `DOCTOR-CAP-55`, `DOCTOR-CAP-56`, `DOCTOR-CAP-58`, `DOCTOR-CAP-60`, `DOCTOR-CAP-61`, `DOCTOR-CAP-63`, `DOCTOR-CAP-64`, `DOCTOR-CAP-65`, `DOCTOR-CAP-66`, `DOCTOR-CAP-67`, `DOCTOR-CAP-68`, `DOCTOR-CAP-70`, `DOCTOR-REQ-29`, `DOCTOR-REQ-30`, `DOCTOR-REQ-31` | R2 |
| 57.2 | `DOCTOR-REQ-28` | R2 |
| 58.3 | `DOCTOR-REQ-33` | R2 |
| 60.1 | `DOCTOR-CAP-2`, `DOCTOR-CAP-3` | R1 |
| 60.2 | `DOCTOR-CAP-2`, `DOCTOR-CAP-3` | R1 |
| 60.3 | `DOCTOR-CAP-2`, `DOCTOR-CAP-3` | R1 |
| 60.4 | `DOCTOR-CAP-2`, `DOCTOR-CAP-3` | R1 |
| 74.1 | `DOCTOR-CAP-101`, `DOCTOR-REQ-34` | R1, R2 |
| 75.1 | `DOCTOR-CAP-101` | R1 |
| 78.3 | `DOCTOR-REQ-36` | R2 |
| 82.1 | `DOCTOR-CAP-11`, `DOCTOR-CAP-12` | R1 |
| 83.1 | `DOCTOR-REQ-37` | R2 |
| 83.7 | `DOCTOR-REQ-35` | R2 |
| 83.9 | `DOCTOR-CAP-15`, `DOCTOR-CAP-16` | R2 |
| 83.10 | `DOCTOR-CAP-23`, `DOCTOR-CAP-24`, `DOCTOR-CAP-25` | R2 |
| 83.11 | `DOCTOR-REQ-38`, `DOCTOR-REQ-39` | R2 |

**Operator ruling (eb) of 2026-12-19 keeps these six covers** (they were this lane's proposals under ruling (dq)): the ids in the table whose rule is R0 or R3 rest on the archive's FR
coverage map read through the PRD arrows, or on an Epic's `CAP covered` line, not on an `FR/AD` line that names them:
`DOCTOR-CAP-4`, `DOCTOR-CAP-5` (also named by Story 40.1's `FR/AD` line), `DOCTOR-CAP-6`, `DOCTOR-CAP-7`, `DOCTOR-CAP-8`
and `DOCTOR-CAP-10`. They are in `uncovered-proposals.md` with their evidence.

**Plans touched that carry no `baseline_revision`** (none was written, changed or inferred): 43 plans, each of an entry under `tickets/` of doctor's initiative:

- `story-a-body-that-says-3-of-9-under-realized-is-a-find-plan.md`
- `story-a-burn-down-story-cannot-read-done-with-an-empty-plan.md`
- `story-a-chain-write-on-a-checkout-that-is-not-the-writ-plan.md`
- `story-a-drafting-session-surfaces-matching-deferred-wo-plan.md`
- `story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
- `story-adoption-tracking-watch-axis-plan.md`
- `story-bmad-drift-comes-home-without-breaking-the-board-plan.md`
- `story-bmad-drift-counts-every-pixi-environment-table-f-plan.md`
- `story-capability-ledger-judges-every-v1-row-by-its-spe-plan.md`
- `story-cve-and-abandonment-watch-axes-plan.md`
- `story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
- `story-docs-currency-measures-before-it-trusts-git-and-plan.md`
- `story-doctor-diagnose-target-prescribe-cli-wiring-json-plan.md`
- `story-doctor-judges-whether-herald-outputs-are-current-plan.md`
- `story-doctor-monitor-diagnose-and-check-say-only-what-plan.md`
- `story-doctor-monitor-fleet-cli-wiring-default-axis-set-plan.md`
- `story-doctor-s-chain-closes-cap-84-reads-shipped-and-t-plan.md`
- `story-doctor-s-plans-and-entries-pass-the-coverage-tra-plan.md`
- `story-doctor-s-public-contract-is-one-companion-file-a-plan.md`
- `story-doctor-warns-once-per-drifted-deck-plan.md`
- `story-every-doctor-source-names-the-branch-it-reads-by-plan.md`
- `story-forward-dependency-comes-home-and-the-harness-co-plan.md`
- `story-fr-without-cap-resolves-every-arrow-against-a-de-plan.md`
- `story-frozen-path-changed-reads-the-ledger-s-rebuildin-plan.md`
- `story-health-scoring-plan.md`
- `story-independence-is-structural-for-every-source-plan.md`
- `story-partition-findings-by-actionability-plan.md`
- `story-persistent-fleet-health-surface-plan.md`
- `story-pr-preflight-runs-the-detector-aggregate-tests-w-plan.md`
- `story-profile-doctor-check-and-bring-it-inside-its-bud-plan.md`
- `story-rank-the-actionable-partition-plan.md`
- `story-root-cause-naming-plan.md`
- `story-safe-upgrade-path-recommendation-plan.md`
- `story-spec-surface-check-py-prunes-the-baseline-keys-o-plan.md`
- `story-the-aggregate-reads-a-source-that-measured-nothi-plan.md`
- `story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
- `story-the-detector-aggregate-tests-run-where-doctor-s-plan.md`
- `story-the-doctor-spec-s-markers-and-text-say-what-the-plan.md`
- `story-the-drift-check-classifies-an-attended-smoke-rec-plan.md`
- `story-the-scripts-shims-retire-plan.md`
- `story-the-shelf-follows-its-own-style-guide-and-the-ma-plan.md`
- `story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
- `story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`

No plan's `status` changed except this Story's own, through `tickets.py mark`.

**Readers of the changes' wording:** doctor's `ticket_trace.py` reads `tickets.py trace` and `status` as the script prints
them and compares each gap with `data/ticket-trace-baseline.json`; the baseline is the lead's file (its rows for the
closed gaps stay until the lead removes them, and `test_live_sources_ticket_trace.py::test_every_baseline_row_is_still_a_gap_on_the_tree`
reds on each closed row until then).

**Checks at the lane's head `05575ed851` (exit code of each command, none read through a pipe):**

| Check | Exit |
| --- | --- |
| `spec_lint.py --fail-on-findings` over the 88 files doctor's source hands | 0 |
| `chain-currency-sweep-check -- --project pyforge-doctor` | 0 |
| `memlog-fidelity-check` | 0 |
| `v6-planning-path-check` | 0 |
| `pyforge-doctor-test` | 0 (3262 passed) |
| `pyforge-doctor-live-test` | 1: one failure, `test_live_sources_ticket_trace.py::test_every_baseline_row_is_still_a_gap_on_the_tree` (closed rows still in `ticket-trace-baseline.json`, the lead's file); 1627 passed, the speed-budget test among them |
| scribe `test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `spec-lint-check`, `ticket-trace-check` (advisory) | 0; `spec-lint: ok -- pyforge-doctor`; trace warns only for the three rows named above |
| `capability-ledger-check`, `fr-without-cap-check` | 0, output identical to the base |
| `capability-effect-check` | 0; 53 advisory warns more than the base (39 `document-surface`, 14 `no-surface-line`) for doctor capabilities that entries now cover, and one `no-surface-line` warn less (`DOCTOR-CAP-12`); no `capability-effect-verified` finding |

## Each changed `after` value, before and after

**Epic-level `after` in the initiative's `tickets.toml`** (21 declarations on 17 Epics; the before value is the field the Epic did not have):

| Epic | Before | After |
| --- | --- | --- |
| 5 | none | epic 6: Story 5.2 waits on Story 6.1 |
| 18 | none | epic 17: Story 18.1 waits on Story 17.1 |
| 39 | none | epic 38: Story 39.1 waits on Story 38.5 |
| 57 | none | epic 56: Story 57.2 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5; Story 57.3 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5 |
| 58 | none | epic 56: Story 58.1 waits on Story 56.4; Story 58.2 waits on Story 56.4; Story 58.4 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5; epic 57: Story 58.4 waits on Stories 57.1, 57.2, 57.3 |
| 66 | none | epic 55: Story 66.1 waits on Story 55.3 |
| 67 | none | epic 57: Story 67.1 waits on Story 57.2 |
| 68 | none | epic 21: Story 68.1 waits on Story 21.9 |
| 69 | none | epic 55: Story 69.1 waits on Story 55.2 |
| 70 | none | epic 34: Story 70.1 waits on Story 34.4 |
| 71 | none | epic 57: Story 71.1 waits on Story 57.3 |
| 75 | none | epic 74: Story 75.1 waits on Story 74.1 |
| 79 | none | epic 30: Story 79.1 waits on Story 30.3 |
| 80 | none | epic 21: Story 80.1 waits on Story 21.9; epic 68: Story 80.1 waits on Story 68.1 |
| 81 | none | epic 79: Story 81.1 waits on Story 79.1; epic 80: Story 81.1 waits on Story 80.1 |
| 84 | none | epic 83: Story 84.1 waits on Stories 83.11, 83.12; Story 84.2 waits on Stories 83.11, 83.12 |
| 85 | none | epic 57: Story 85.1 waits on Story 57.3; epic 71: Story 85.1 waits on Story 71.1 |

**Epic 5's table position:** before, Epic 5 stood before Epic 6 (table positions 5 and 6); after, it stands after it (positions 6 and 5).

**Story 57.3's entry** (ruling (dr)): `after` before `['56.1', '56.2', '56.3', '56.4', '56.5', '57.1', '57.2', '58.1', '58.2']`, notes before `[]`; `after` after `['56.1', '56.2', '56.3', '56.4', '56.5', '57.1', '57.2']`, notes after `['waited on 58.1 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md:3817); kept as a note by ruling (dr)', 'waited on 58.2 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md:3817); kept as a note by ruling (dr)']`. Every other entry of Epic 57 keeps its `after` and notes.

---
title: "herald's plans and entries pass tickets.py trace"
type: chore
ticket: 2
status: done
created: '2026-12-19'
story: 75-2-herald-s-plans-and-entries-pass-tickets-py-trace
spec: spec-pyforge-herald
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: herald's plans and entries pass tickets.py trace (Story 75.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 left herald's coverage trace with 144 gaps at `b1dc55507f`: 89 requirement ids no
epic covers, 5 ids an epic declares that none of its entries covers, 34 prerequisites an entry names in another epic that
the initiative's breakdown does not declare, 3 order conflicts, 5 plans missing an id and 8 plans missing a context path.
`tickets.py trace` reports the first two classes, `tickets.py status` the next two, and doctor's `ticket-trace` source all
six.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-herald`, through `bmad-agent-po`'s
rules for epics and entries (`board.md`). A cover is restored only where an archived Story's `**FR/AD:**` line names it
(ruling (dq)), through the five edits it needs; every id without such a line goes to
`uncovered-proposals.md`, and no `Parked:` or `Dropped:` line is written (ruling (dj)). An undeclared wait becomes the
awaited epic in the waiting epic's `after`, and the epics follow dependency order; the one mutual wait is kept as a note
(ruling (dr)).

## Boundaries & Constraints

**Always:** the ids `tickets.py trace` declares unchanged (131); each restored cover cited to an archive line; a plan that
gains a cover names it in a `## Covers (v7 ids)` section.

**Never:** a minted, split or renumbered id; another plan's `status`; any plan's `baseline_revision`; a `Parked:` or
`Dropped:` line (the one `Dropped:` line of the initiative is operator ruling (ed)'s, written with Story 75.1's rewrite of its id); a Dream, an `archive/` or `archive-v6/` file; a change to a requirement line (Story 75.1's); herald's
code. Story 74.6's plan is not written here: its own Story writes it.

## Acceptance Criteria

The story file's sixteen EARS clauses (`story-herald-s-plans-and-entries-pass-tickets-py-trace.md`, section Requirements)
are the criteria; this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-herald pyforge-herald-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-herald`
  declares the same 131 ids, with no dangling cover, no covers drift and only the ids in `uncovered-proposals.md` uncovered.
- `tickets.py status` shows no `undeclared_after`, `order_conflict`, `unpinned_after`, `drift` or `problems`, and the same
  counts by status (214 tickets, 210 done) apart from this Epic's two Stories.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reports no new gap for herald and no class but `uncovered` and
  Story 74.6's plan.
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test` exits 0.
- The linter reports no finding on the files doctor's `spec-lint` source reads for herald (Story 75.1's count: 0).

## Result

**Starting gaps, read 2026-12-19 at `b1dc55507f` (`tickets.py trace`, `tickets.py status`, doctor's `ticket_trace.gaps`):**

| Class | Start |
| --- | --- |
| uncovered | 89 (25 `HERALD-CAP` ids, 64 `HERALD-REQ` ids) |
| epic-uncovered | 5 (`HERALD-CAP-25` and `HERALD-CAP-4` on Epic 71, `HERALD-CAP-13` on Epic 56, `HERALD-CAP-44` on Epic 41, `HERALD-CAP-48` on Epic 24) |
| undeclared-after | 34 entry waits, 24 epic pairs |
| order-conflict | 3 (Epic 50 after 51 and 52, Epic 51 after 52) |
| plan-missing-id | 5 (Story 74.6: `HERALD-CAP-64`, `HERALD-CAP-65`, `HERALD-CAP-66`; Stories 75.1 and 75.2: `STEWRD-CAP-200`) |
| plan-missing-context | 8 (Story 74.6's story file declares eight paths its stub plan lacks) |
| **Total** | **144** |

The ids declared: 131 (`HERALD-REQ-1` to `HERALD-REQ-64`, `HERALD-CAP-1` to `HERALD-CAP-67`), the same after every batch.

**Batches (each one commit):**

1. Covers restored on the archived Stories' `**FR/AD:**` lines (`4c9056ead1`): 119 covers on 91 entries. 35 of the 64
   requirement ids (`HERALD-REQ-29` to `HERALD-REQ-64` but `HERALD-REQ-49`; 80 covers): each Story that names `FR-n` in its FR/AD
   line covers the id whose provenance is that `FR-n` (for example Story 27.1, `FR-8.1`, covers `HERALD-REQ-29`). 24
   capability ids (and the five below, 39 covers in all): a Story that names an absorbed Spec's capability covers the herald capability that
   `docs/foundry/capability-id-map.yaml` lists it under (`cited_as`, or `provenance` for the live-backend Spec's `LB-n`).
   Five epic-uncovered ids: the entries whose FR/AD line names `HERALD-CAP-4`, `25`, `13`, `44` and `48`.
2. The range `CAP-20..CAP-61` of Story 50.1's FR/AD line (`80305f2cb4`), which the conversion kept as its first id,
   `HERALD-CAP-20`: 41 new covers on one entry (`HERALD-CAP-20` was already there), in its own commit so the lead can revert it (it adds no id to the trace: every
   id of the range that was uncovered has a realizing Story in batch 1).
3. Declared waits (`5ff9c69f2a`): 23 epic-level `after` entries on 19 epics (24 pairs, less the one kept as a note), the
   breakdown in dependency order, and a `Decision:` line in the Notes of Epics 50, 51 and 52. The breakdown moves Epic 52
   before 51 before 50.
4. The rulings of 2026-12-19, relayed by the lead (`709ebb9616`, `82e4715a0a`): (ed) `HERALD-REQ-49` is one clause and a
   `Dropped: HERALD-REQ-49` Notes line, so the trace reads it as parked (Story 75.1's commit); (ee) `HERALD-REQ-1` to
   `HERALD-REQ-28` are covered by Epics 6 to 11 as `epics-planning-scratch-2026-08-08.md` lines 114 to 134 map them, each
   plan's `## Covers (v7 ids)` section citing its line, on the entry of that Epic whose title names the requirement (6.1 to
   6.3, 7.1, 8.1 to 8.4, 9.1 to 9.5, 10.1 to 10.4 and 10.6, 11.2 and 11.3); (ef) `HERALD-CAP-2` on Story 8.1, `HERALD-CAP-5` on
   Story 15.1 and `HERALD-CAP-7` on Story 32.3. 31 covers on 22 entries.

**The mutual wait, ruling (dr).** Epic 50's Stories 50.2, 50.3 and 50.4 wait on Stories 52.1 and 52.2, and Story 52.2
waits on Story 50.3 (`archive-v6/epics.md:2508`); no Story waits on itself, and both Epics are `done`. The closing wait is
the single one, 52.2's on 50.3: it leaves the machine-read `after` of entry 52.2 and stays as a note on it, the archive
copy keeping it. The other direction (three waits of Epic 50 on Epic 52) stays declared, and the build order is 52, 51,
50. The brief's rulings name two done epics that wait on each other through single Stories, and this pair is that shape
with three waits one way and one the other, so it is a call the lead may veto; if it is vetoed, the
pair is a mutual wait that the Story's clause sends to the operator. The operator confirmed it on 2026-12-19, ruling (ec), relayed by the lead: the note under (dr) stands.

**After the batches:**

| Class | Start | End |
| --- | --- | --- |
| uncovered | 89 | 0 (the 32 ids of the first hand-back are ruled: 31 covered, `HERALD-REQ-49` dropped) |
| epic-uncovered | 5 | 0 |
| undeclared-after | 34 | 0 |
| order-conflict | 3 | 0 |
| plan-missing-id | 5 | 3 (Story 74.6) |
| plan-missing-context | 8 | 8 (Story 74.6) |

The 11 gaps of Story 74.6's plan stay because the Story that builds it writes that plan: it needs `HERALD-CAP-64`,
`HERALD-CAP-65` and `HERALD-CAP-66`, and the eight context paths its story file declares. Nothing else of Story 74.6
changed. `tickets.py status` counts the same 214 tickets (210 done) as at the start.

**Checks, read from each command's exit code at `ccfc730131`, after the review folds and the chain-currency reconcile (the plans after it change no checked file):**

| Check | Exit |
| --- | --- |
| `spec_lint.py --fail-on-findings` over the 77 files doctor's source hands for herald | 0 (0 findings; 207 at the start) |
| `chain-currency-sweep-check -- --project pyforge-herald` | 0 (`pyforge-herald: current`) |
| `memlog-fidelity-check` | 0 |
| `v6-planning-path-check` | 0 |
| `pyforge-herald-test` | 0 (1,189 passed, 3 skipped) |
| `pyforge-herald-live-test` (herald has the task) | 0 (5 passed) |
| scribe `test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `ticket-trace-check` | 0: for herald, `plan-missing-id` 3 (in the baseline, 0 new) and `plan-missing-context` 8 (the baseline holds none: Story 74.6's stub plan); no `uncovered` row |
| `spec-lint-check` | 0 (`pyforge-herald: no lint finding`) |
| `git diff b1dc55507f -- _bmad/method/scripts src/shared/packages/pyforge-doctor` | empty |
| doctor's `spec-surface` source | no herald drift |

**Status:** every cover the archive and the rulings prove is restored and every wait is declared. `tickets.py trace` declares
the same 131 ids with no uncovered id, no dangling cover and no covers drift. The Story is `in-review`; the blocked mark of
the first hand-back is cleared. What remains in `ticket-trace-check` for herald is Story 74.6's plan.

**The 32 ids the first hand-back left, ruled 2026-12-19** (`uncovered-proposals.md`, copied below with its rulings): (ee)
`HERALD-REQ-1` to `HERALD-REQ-28`, covered by Epics 6 to 11 as the planning scratch maps them; (ed) `HERALD-REQ-49`, one
clause and `Dropped:`; (ef) `HERALD-CAP-2`, `5` and `7`, covered by Epics 8, 15 and 32.

**Readers of this Story's edits.** Doctor's `capability-effect` source warns `no-surface-line` for a capability a done
Story with no `Surface:` line in its plan covers; the restored covers add such advisories (a warn, not a gate). Doctor's
`ticket-trace-baseline.json` still holds herald's start rows (the lead shrinks it).

**Plans touched, 112** (each gained a `## Covers (v7 ids)` section; `baseline_revision` is neither written nor
inferred). 71 of them carry no `baseline_revision`, and none was given one:

- `epic-a-stale-bytecode-directory-does-not-fail-the-ret/story-the-retired-transport-test-judges-importable-sou-plan.md`
- `epic-every-version-of-a-deck-s-outputs-stays-reachabl/story-each-published-infographic-has-a-history-page-on-plan.md`
- `epic-every-version-of-a-deck-s-outputs-stays-reachabl/story-herald-deck-history-lists-and-writes-every-versi-plan.md`
- `epic-foundation-cli-architecture-shared-infrastructur/story-implement-cli-authentication-authorization-plan.md`
- `epic-foundation-cli-architecture-shared-infrastructur/story-implement-herald-cli-dispatcher-plan.md`
- `epic-foundation-cli-architecture-shared-infrastructur/story-implement-shared-argument-conventions-plan.md`
- `epic-foundation-web-surface/story-design-implement-web-layout-plan.md`
- `epic-herald-s-exit-codes-are-held-to-their-declared-d/story-herald-s-exit-codes-are-held-to-their-declared-d-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-a-currency-check-judges-each-deck-s-structural-d-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-each-deck-s-facts-record-its-station-s-roster-ve-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-five-decks-retire-to-archive-presentations-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-herald-s-docs-pages-state-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-agentic-sdlc-deck-uses-the-fleet-s-current-n-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-atlas-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-design-bridge-retires-with-every-consumer-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-design-only-files-herald-keeps-land-in-the-r-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-doctor-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-genesis-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-herald-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-marshal-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-mason-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-refresh-run-re-derives-every-deck-from-hashe-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-roadmap-shows-shipped-capabilities-by-quarte-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-scribe-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-standard-states-the-present-tests-hold-it-an-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-steward-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-unifying-strategy-deck-states-the-present-plan.md`
- `epic-herald-s-outputs-state-the-present-and-stay-curr/story-the-warden-deck-states-the-present-plan.md`
- `epic-herald-s-pages-facts-and-checks-read-the-ticket/story-deck-facts-are-derived-from-the-ticket-tree-plan.md`
- `epic-herald-s-pages-facts-and-checks-read-the-ticket/story-herald-s-contract-test-docs-sources-skill-and-pe-plan.md`
- `epic-herald-s-pages-facts-and-checks-read-the-ticket/story-the-currency-check-judges-decks-against-the-tick-plan.md`
- `epic-herald-s-pages-facts-and-checks-read-the-ticket/story-the-dossier-s-figures-and-the-fleet-board-count-plan.md`
- `epic-herald-s-pages-facts-and-checks-read-the-ticket/story-the-roadmap-is-counted-from-the-ticket-tree-plan.md`
- `epic-integration-testing-automation-reliability/story-automation-reliability-plan.md`
- `epic-integration-testing-automation-reliability/story-evidence-linking-plan.md`
- `epic-moment-2-progress-visibility/story-implement-on-ship-webhook-weekly-cron-automation-plan.md`
- `epic-moment-2-progress-visibility/story-implement-progress-cli-plan.md`
- `epic-moment-2-progress-visibility/story-implement-progress-data-model-database-schema-plan.md`
- `epic-moment-2-progress-visibility/story-implement-progress-web-tab-plan.md`
- `epic-moment-3-success-proclamation/story-implement-auto-extract-operator-review-gate-plan.md`
- `epic-moment-3-success-proclamation/story-implement-claim-data-model-database-schema-plan.md`
- `epic-moment-3-success-proclamation/story-implement-evidence-validation-plan.md`
- `epic-moment-3-success-proclamation/story-implement-success-cli-plan.md`
- `epic-moment-3-success-proclamation/story-implement-success-web-archive-plan.md`
- `epic-moment-4-operations-notices/story-notice-archive-redirects-plan.md`
- `epic-moment-4-operations-notices/story-notice-authoring-workflow-plan.md`
- `epic-moment-4-operations-notices/story-notice-cli-plan.md`
- `epic-moment-4-operations-notices/story-notice-data-model-archive-storage-plan.md`
- `epic-moment-4-operations-notices/story-notice-lifecycle-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-agents-and-the-changes-feed-read-the-site-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-astro-assembles-the-artifact-mounts-redirects-an-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-docsite-retires-and-one-generator-remains-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-every-number-is-measured-and-every-page-says-wha-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-fonts-and-theme-come-from-one-design-system-plan.md`
- `epic-one-generator-renders-the-whole-pages-site/story-the-overview-gallery-and-deck-family-pages-are-a-plan.md`
- `epic-the-design-sync-loop-one-command-keeps-every-twi/story-the-potx-path-template-filled-powerpoints-and-ev-plan.md`
- `epic-the-docs-site-and-the-herald-pages-share-one-men/story-the-docs-home-links-the-herald-pages-from-its-le-plan.md`
- `epic-the-dossier-s-figures-are-counted-and-its-cutove/story-no-dossier-figure-is-typed-every-stats-band-and-plan.md`
- `epic-the-dossier-states-the-present/story-the-dossier-is-rewritten-from-a-fresh-read-of-th-plan.md`
- `epic-the-herald-spec-says-what-is-true/story-every-herald-capability-s-marker-and-text-say-wh-plan.md`
- `epic-the-herald-spec-says-what-is-true/story-herald-s-public-contract-is-one-companion-and-a-plan.md`
- `epic-the-pages-site-reads-as-one-product/story-every-page-carries-the-one-header-and-dark-is-th-plan.md`
- `epic-the-pages-site-reads-as-one-product/story-every-page-reads-at-phone-width-and-names-itself-plan.md`
- `epic-the-pages-site-reads-as-one-product/story-kedro-viz-opens-under-the-site-header-with-a-way-plan.md`
- `epic-the-pages-site-shows-the-fleet-and-the-guild-and/story-the-fleet-board-and-guild-status-pages-render-at-plan.md`
- `epic-the-pages-site-shows-the-fleet-and-the-guild-and/story-the-kedro-viz-mount-is-an-artifact-handoff-that-plan.md`
- `epic-the-pages-site-shows-the-fleet-and-the-guild-and/story-the-second-host-needs-no-flag-plan.md`
- `epic-the-pages-site-shows-the-fleet-and-the-guild-and/story-the-status-pages-pin-their-snapshot-lines-plan.md`
- `epic-the-whole-deck-family-moves-together/story-deck-facts-refreshes-every-marked-surface-not-ju-plan.md`
- `epic-the-whole-deck-family-moves-together/story-the-exec-summaries-and-the-export-set-follow-the-plan.md`
- `epic-the-whole-deck-family-moves-together/story-the-ten-decks-trios-re-derived-refreshed-and-pus-plan.md`

**Covers restored, by Story** (the Story's `**FR/AD:**` line is at the `archive-v6/epics.md` line shown; each plan's
`## Covers (v7 ids)` section quotes it):

| Story | ids | Archive line |
| --- | --- | --- |
| 27.1 | `HERALD-REQ-29` | 1022 |
| 27.6 | `HERALD-REQ-29` | 1092 |
| 27.2 | `HERALD-REQ-30` | 1036 |
| 27.3 | `HERALD-REQ-31` | 1050 |
| 27.4 | `HERALD-REQ-32` | 1064 |
| 27.5 | `HERALD-REQ-33` | 1078 |
| 40.1 | `HERALD-REQ-34` | 1907 |
| 43.1 | `HERALD-REQ-35` | 2050 |
| 43.2 | `HERALD-REQ-35` | 2067 |
| 43.3 | `HERALD-REQ-35` | 2083 |
| 43.4 | `HERALD-REQ-35` | 2099 |
| 43.7 | `HERALD-REQ-35` | 2150 |
| 28.1 | `HERALD-REQ-36` | 1144 |
| 28.2 | `HERALD-REQ-37` | 1194 |
| 29.1 | `HERALD-REQ-38` | 1250 |
| 29.2 | `HERALD-REQ-39` | 1283 |
| 30.1 | `HERALD-REQ-40` | 1341 |
| 30.3 | `HERALD-REQ-40` | 1406 |
| 30.2 | `HERALD-REQ-41` | 1376 |
| 37.1 | `HERALD-REQ-41` | 1761 |
| 31.1 | `HERALD-REQ-42` | 1443 |
| 31.2 | `HERALD-REQ-42` | 1474 |
| 31.3 | `HERALD-REQ-42` | 1497 |
| 32.1 | `HERALD-REQ-43` | 1533 |
| 32.2 | `HERALD-REQ-43` | 1567 |
| 32.3 | `HERALD-REQ-43` | 1583 |
| 39.1 | `HERALD-REQ-44` | 1860 |
| 42.4 | `HERALD-REQ-44`, `HERALD-REQ-45` | 2019 |
| 42.1 | `HERALD-REQ-45` | 1967 |
| 42.2 | `HERALD-REQ-46` | 1984 |
| 42.3 | `HERALD-REQ-47` | 2002 |
| 43.5 | `HERALD-REQ-48` | 2116 |
| 43.6 | `HERALD-REQ-48` | 2133 |
| 51.1 | `HERALD-REQ-48` | 2442 |
| 55.1 | `HERALD-REQ-48`, `HERALD-REQ-53` | 2619 |
| 50.3 | `HERALD-REQ-50` | 2392 |
| 53.1 | `HERALD-REQ-51` | 2537 |
| 53.3 | `HERALD-REQ-51` | 2569 |
| 53.2 | `HERALD-REQ-52` | 2553 |
| 67.7 | `HERALD-REQ-54`, `HERALD-CAP-14` | 3266 |
| 67.8 | `HERALD-REQ-55` | 3282 |
| 67.4 | `HERALD-REQ-56` | 3218 |
| 67.5 | `HERALD-REQ-57`, `HERALD-CAP-9`, `HERALD-CAP-21`, `HERALD-CAP-22`, `HERALD-CAP-32`, `HERALD-CAP-33`, `HERALD-CAP-36` | 3234 |
| 67.9 | `HERALD-REQ-54`, `HERALD-REQ-56`, `HERALD-REQ-57` | 3298 |
| 67.10 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3314 |
| 67.11 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3330 |
| 67.12 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3346 |
| 67.13 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3362 |
| 67.14 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3378 |
| 67.15 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3394 |
| 67.16 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3410 |
| 67.17 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3426 |
| 67.18 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3442 |
| 67.19 | `HERALD-REQ-54`, `HERALD-REQ-57` | 3458 |
| 67.20 | `HERALD-REQ-54` | 3474 |
| 67.1 | `HERALD-REQ-58` | 3170 |
| 67.2 | `HERALD-REQ-58` | 3186 |
| 67.3 | `HERALD-REQ-58` | 3202 |
| 67.6 | `HERALD-REQ-59` | 3250 |
| 69.1 | `HERALD-REQ-60` | 3530 |
| 69.2 | `HERALD-REQ-60` | 3546 |
| 74.1 | `HERALD-REQ-61` | 3731 |
| 74.2 | `HERALD-REQ-62` | 3746 |
| 74.3 | `HERALD-REQ-63` | 3761 |
| 74.4 | `HERALD-REQ-63` | 3776 |
| 74.5 | `HERALD-REQ-64` | 3791 |
| 20.13 | `HERALD-CAP-3` | 736 |
| 20.1 | `HERALD-CAP-14` | 680 |
| 20.2 | `HERALD-CAP-18` | 686 |
| 20.14 | `HERALD-CAP-19` | 742 |
| 21.3 | `HERALD-CAP-21`, `HERALD-CAP-32` | 776 |
| 21.4 | `HERALD-CAP-21` | 783 |
| 21.5 | `HERALD-CAP-22` | 791 |
| 14.2 | `HERALD-CAP-26` | 395 |
| 14.3 | `HERALD-CAP-27` | 409 |
| 14.1 | `HERALD-CAP-28` | 384 |
| 23.3 | `HERALD-CAP-33` | 919 |
| 23.5 | `HERALD-CAP-35` | 931 |
| 23.6 | `HERALD-CAP-36` | 937 |
| 13.3 | `HERALD-CAP-37` | 330 |
| 13.5 | `HERALD-CAP-39` | 346 |
| 19.2 | `HERALD-CAP-39` | 617 |
| 15.2 | `HERALD-CAP-40`, `HERALD-CAP-42` | 437 |
| 15.1 | `HERALD-CAP-41` | 429 |
| 19.4 | `HERALD-CAP-41` | 658 |
| 22.1 | `HERALD-CAP-43`, `HERALD-CAP-44`, `HERALD-CAP-45`, `HERALD-CAP-46`, `HERALD-CAP-47` | 854 |
| 24.1 | `HERALD-CAP-48` | 954 |
| 24.2 | `HERALD-CAP-49` | 960 |
| 71.1 | `HERALD-CAP-4`, `HERALD-CAP-25` | 3615 |
| 56.1 | `HERALD-CAP-13` | 2642 |
| 41.1 | `HERALD-CAP-44` | 1935 |
| 50.1 | `HERALD-CAP-20` to `HERALD-CAP-61` (the range) | 2359 |

## Ids ruled by the operator (2026-12-19)

The proposals below were accepted as written by rulings (ed), (ee) and (ef) (relayed by the lead): `cover` each Epic named, and `HERALD-REQ-49` one clause plus `Dropped:`. The entry each cover sits on is in batch 4 above.

32 ids stay uncovered after every cover the archived Stories' `**FR/AD:**` lines name was restored (119 covers, plus the range `CAP-20..CAP-61` of Story 50.1). None has such a line. Each row carries its current text, a proposal and the reason. Nothing is written as `Parked:` or `Dropped:` (ruling (dj)); an accepted `cover` is five edits per entry and the lane that holds the plan does them.

| id | text | proposal | reason |
| --- | --- | --- | --- |
| `HERALD-REQ-1` (FR-1.1) | The herald CLI shall route the `progress`, `success` and `notice` subcommands through one unified `herald` command dispatcher ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 6 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 114 (the approved epic structure: Epic 6 holds FR-1.1 to FR-1.3) and Stories 6.1 to 6.3, 'Implement Herald CLI Dispatcher', 'Implement Shared Argument Conventions' and 'Implement CLI Authentication & Authorization', each `done` |
| `HERALD-REQ-2` (FR-1.2) | Every herald subcommand shall share one set of argument conventions: `--json`, date-range selection, station and project filters, and consistent error messages ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 6 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 114 (the approved epic structure: Epic 6 holds FR-1.1 to FR-1.3) and Stories 6.1 to 6.3, 'Implement Herald CLI Dispatcher', 'Implement Shared Argument Conventions' and 'Implement CLI Authentication & Authorization', each `done` |
| `HERALD-REQ-3` (FR-1.3) | The herald CLI shall require operator-role confirmation for write operations and leave read operations public ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 6 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 114 (the approved epic structure: Epic 6 holds FR-1.1 to FR-1.3) and Stories 6.1 to 6.3, 'Implement Herald CLI Dispatcher', 'Implement Shared Argument Conventions' and 'Implement CLI Authentication & Authorization', each `done` |
| `HERALD-REQ-4` (FR-2.1) | The herald web surface shall give its four tabs one navigation, one layout and the Modernist design system ← HERALD-CAP-3, HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 7 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 118 (Epic 7 holds FR-2.1 to FR-2.3) and Story 7.1, 'Design & Implement Web Layout (Header, Tabs, Sidebar, Responsive)', `done` |
| `HERALD-REQ-5` (FR-2.2) | The herald web surface shall show a header with Herald branding and Moment tabs, and a footer with the snapshot timestamp ← HERALD-CAP-3 | cover Epic 7 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 118 (Epic 7 holds FR-2.1 to FR-2.3) and Story 7.1, 'Design & Implement Web Layout (Header, Tabs, Sidebar, Responsive)', `done` |
| `HERALD-REQ-6` (FR-2.3) | The herald web surface shall show all three Moments in one app, with the same pagination, sorting and filtering on every tab ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 7 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 118 (Epic 7 holds FR-2.1 to FR-2.3) and Story 7.1, 'Design & Implement Web Layout (Header, Tabs, Sidebar, Responsive)', `done` |
| `HERALD-REQ-7` (FR-3.1) | Herald shall record each progress entry with its station, date, shipped capabilities, cost and unblock narrative ← HERALD-CAP-11 | cover Epic 8 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 122 (Epic 8 holds FR-3.1 to FR-3.4) and Stories 8.1 to 8.4 (data model, webhook and cron, CLI, web tab), each `done` |
| `HERALD-REQ-8` (FR-3.2) | Herald shall create a progress record from each on-ship event, and from a weekly cron aggregate when a week has none ← HERALD-CAP-11, HERALD-CAP-38, HERALD-CAP-39 | cover Epic 8 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 122 (Epic 8 holds FR-3.1 to FR-3.4) and Stories 8.1 to 8.4 (data model, webhook and cron, CLI, web tab), each `done` |
| `HERALD-REQ-9` (FR-3.3) | The `herald progress` command shall show, update and list progress records by station and filter ← HERALD-CAP-11 | cover Epic 8 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 122 (Epic 8 holds FR-3.1 to FR-3.4) and Stories 8.1 to 8.4 (data model, webhook and cron, CLI, web tab), each `done` |
| `HERALD-REQ-10` (FR-3.4) | The herald web surface shall show the latest progress of each station in a Progress tab with filters, detail and sorting ← HERALD-CAP-11 | cover Epic 8 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 122 (Epic 8 holds FR-3.1 to FR-3.4) and Stories 8.1 to 8.4 (data model, webhook and cron, CLI, web tab), each `done` |
| `HERALD-REQ-11` (FR-4.1) | Herald shall record each success claim with its project name, shipped date, thesis and a list of typed evidence links ← HERALD-CAP-12 | cover Epic 9 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 126 (Epic 9 holds FR-4.1 to FR-4.5) and Stories 9.1 to 9.5 (data model, auto-extract, CLI, web archive, evidence validation), each `done` |
| `HERALD-REQ-12` (FR-4.2) | Herald shall extract a draft success claim from each PR-close event whose gate suite passed, for operator review ← HERALD-CAP-12, HERALD-CAP-38 | cover Epic 9 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 126 (Epic 9 holds FR-4.1 to FR-4.5) and Stories 9.1 to 9.5 (data model, auto-extract, CLI, web archive, evidence validation), each `done` |
| `HERALD-REQ-13` (FR-4.3) | The `herald success` command shall review, publish, list and get success claims ← HERALD-CAP-12 | cover Epic 9 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 126 (Epic 9 holds FR-4.1 to FR-4.5) and Stories 9.1 to 9.5 (data model, auto-extract, CLI, web archive, evidence validation), each `done` |
| `HERALD-REQ-14` (FR-4.4) | The herald web surface shall list published success claims newest first, with evidence badges, filters and search ← HERALD-CAP-12 | cover Epic 9 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 126 (Epic 9 holds FR-4.1 to FR-4.5) and Stories 9.1 to 9.5 (data model, auto-extract, CLI, web archive, evidence validation), each `done` |
| `HERALD-REQ-15` (FR-4.5) | Herald shall validate each evidence link at publish time and again every week ← HERALD-CAP-12, HERALD-CAP-39 | cover Epic 9 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 126 (Epic 9 holds FR-4.1 to FR-4.5) and Stories 9.1 to 9.5 (data model, auto-extract, CLI, web archive, evidence validation), each `done` |
| `HERALD-REQ-16` (FR-5.1) | Herald shall record each notice with its type, component, reason, migration path, deadline, permanent URL and edit history ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-17` (FR-5.2) | The `herald notice author` command shall draft a notice from flags and prompts, and publish it once the operator confirms ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-18` (FR-5.3) | Herald shall file each notice by month and category under a permanent URL, and make the archive searchable ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-19` (FR-5.4) | Herald shall hold each notice in one of three states, draft, published or closed, and allow edits only to a draft ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-20` (FR-5.5) | Herald shall generate a redirect rule when a notice's component name or URL changes, and persist it once the operator confirms ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-21` (FR-5.6) | The `herald notice` command shall author, list, archive and get notices ← HERALD-CAP-13 | cover Epic 10 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 130 (Epic 10 holds FR-5.1 to FR-5.6) and Stories 10.1 to 10.6 (data model, authoring, archive and redirects, CLI, web tab, lifecycle), each `done` |
| `HERALD-REQ-22` (FR-6.1) | Herald shall give every evidence link one schema of type, URL and label, shared by success claims and notices ← HERALD-CAP-12, HERALD-CAP-13 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-23` (FR-6.2) | Herald shall validate evidence links at publish time and weekly, following up to three redirect hops ← HERALD-CAP-12, HERALD-CAP-13, HERALD-CAP-39 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-24` (FR-6.3) | Herald shall retrieve each evidence link by claim ID and link ID, allow unlinking, and keep an audit trail of changes ← HERALD-CAP-12, HERALD-CAP-13 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-25` (FR-7.1) | Herald shall accept on-ship and on-PR-close webhooks that carry the PR URL, commit SHA, test job URL and timestamp ← HERALD-CAP-38 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-26` (FR-7.2) | Herald shall run a weekly scheduler that aggregates the past week's shipping events into one progress record ← HERALD-CAP-39 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-27` (FR-7.3) | Herald shall auto-extract a success claim only from a PR-close event that carries the all-gates-passed signal, and never auto-author a notice ← HERALD-CAP-38 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-28` (FR-7.4) | Herald shall require the operator to author each unblock narrative, success thesis and notice ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13 | cover Epic 11 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epics-planning-scratch-2026-08-08.md` line 134 (Epic 11 holds FR-6.1 to FR-7.4) and Stories 11.1 to 11.3 (integration testing, automation reliability, cross-Moment evidence linking); the matching verbs were built by Stories 6.4, 8.2, 9.2 and 9.5, `done` |
| `HERALD-REQ-49` (FR-14.2) | is the next free id). | rewrite the line, then `Dropped` | The fold wrote the tail of a PRD sentence as a requirement: the PRD names FR-14.2 only as 'the next free id' (`prd-pyforge-herald-2026-08-01.md` lines 1603 and 1715) and defines no such requirement; no Story, epic or memlog names it. The line also still fails the linter (Story 75.1 stopped on it), so the operator rules the line's text (for example one clause: 'The PRD shall number its next functional requirement FR-14.2') and then `Dropped: HERALD-REQ-49` on the initiative's Notes. |
| `HERALD-CAP-2` | Herald shall announce what shipped from the pipeline data the factory already keeps, never hand-written, so every release notable traces to its story. | cover Epic 8 | `HERALD-CAP-2`'s former text says the capability 'shipped as the CLI-triggered v1 in Epics 8-10' (`capabilities-pyforge-herald.md` § HERALD-CAP-2); Stories 8.1 and 8.2 build progress records from the sprint ledgers and run journals. Story 74.6 (open) re-words its phrase on the sprint ledgers, so Epic 74 is the other candidate once 74.6 is built. |
| `HERALD-CAP-5` | Herald shall generate editable PowerPoint from Markdown sources without sacrificing manual refinement. | cover Epic 15 | No archived Story names `HER-5`; the capability is the 'render Markdown to PPTX' slice (`pixi run deck-export`), which Epic 15's Stories 15.1 and 15.2 (the template-fill pipeline and custom shapes) extend. `Parked` is the other reading if the operator holds that the deckcraft framework was never a separate build. |
| `HERALD-CAP-7` | Herald shall apply one visual language, the Modernist design system, across all PyForge surfaces: decks, dashboards, docs, exports and videos. | cover Epic 32 | No archived Story names `HER-7`; the initiative's Notes assume the Modernist design system is 'tokenized and bound to the exports', read by the native pptx export as `ModernistDesignTokens` (`pptx_native.py`), which Story 32.3 realizes (`archive-v6/epics.md` line 1583, AD-5, Modernist design tokens as single authority). The Figma and video round trips the capability names were never built. |

Counts: 28 `HERALD-REQ-1` to `HERALD-REQ-28` (feature groups 1 to 7 of the PRD), 1 `HERALD-REQ-49`, 3 capabilities: 32 ids.

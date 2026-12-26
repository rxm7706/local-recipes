---
title: "74.1: the roadmap is counted from the ticket tree"
type: chore
ticket: 1
created: '2026-12-12'
status: done
story: 74-1-the-roadmap-is-counted-from-the-ticket-tree
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/docs_roadmap.py", "src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py", "docs-site/src/loaders/roadmap-loader.ts", "docs-site/src/lib/status.ts", "docs-site/src/pages/status/roadmap/[...index].astro", "docs-site/src/content.config.ts", "docs/reference/roadmap.md", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings: []
deferred: []
---

# 74.1: the roadmap is counted from the ticket tree

## Intent

`scripts/docs_roadmap.py` counts the roadmap from the v7 ticket tree: each initiative's capability lines (its ticket's
`- <PREFIX>-CAP-<n>:` requirement lines), the dated marker steward Story 164.4 keeps for each in
`docs/foundry/capability-id-map.yaml` (read as data, with the prefixes), the plan statuses by epic through
`pyforge.core.ticket_tree.read_statuses`, the epic titles and statuses of the initiative's `tickets.toml` and epic
files, and the initiative's `deferred-work-ledger.md`, every path from `pyforge.core.planning_store`. The two store
modules are loaded from the checkout the generator sits in, so the `site` environment needs nothing new. Stories at
`built` get their own list and count; `dropped` stories are in no figure; the four governance Specs are read from the
guild initiative and keep the `governance` row.

## Boundaries & Constraints

- No edit to the ticket tree, the id map, a the initiative ticket, a memlog or `docs/map.yaml` (its `sources:` row for the page is
  handed to the lead).
- A fixture store is built with `pyforge.testing_kit.ticket_store`, never by hand.

## Acceptance Criteria


## Binding

HERALD-CAP-65 (the clause tagged for this Story); FR-17.1; herald:AD-23 holds.

## Verification

- `pixi run --frozen -e pyforge-herald pyforge-herald-test` and `pyforge-herald-live-test` (both calls).
- `python scripts/docs_roadmap.py --check` after one regenerate; `pixi run -e site pages-check`.
- `tests/scripts/test_planning_store_has_one_resolver.py` (`-e pyforge-ci`); the two cross-station ratchets.

## Result

Built; in review. Commits on `v7-w2-herald-a`: `826322184e` (herald's own check), `be55102998` (the generator, its
tests, `status.ts` and the roadmap page), `67a8ac132b` (the page regenerated) and `88f3acad8d` (its clean restamp),
`6bb81eea24` (the check runs in the live half). Logs are under the lane's scratch folder, `red/` and `final-74-1b/`.

**Then.**
- `tests/meta/test_roadmap.py` passes in the live half. On the old generator it fails 10 of 12 (`red/74-1-roadmap-untouched.log`),
  the string-constant case among them. Four new cases were shown red with one planted fault each: a `built` story
  counted as started (`red/74-1-built-as-started.log`) and as done (`red/74-1-built-as-done.log`), the ninth
  initiative left out (`red/74-1-no-ninth.log`), and a `REQ` / `R<n>` line counted (`red/74-1-req-counted.log`).
- The cause is outside this Surface. This is the Story's stop-and-ask case. It is handed to the lead, and no reader
  change is needed once the map is repaired.
- `python scripts/docs_roadmap.py --check` exits 0 after one regenerate.

**And.**
- `pages-check` is red before the roadmap renders. The dossier's measurer (`docs-site/scripts/verify_claims.py`, Story
  74.2's reader) exits with "no sprint ledger". The build then stopped at `/status`, which needs `fleet-status.json`,
  the input steward Story 165.11 writes.
- The generator loads the two store modules from its own checkout and imports only the standard library and PyYAML.
- The guard of marshal 139.1 names no file of this Story; its failures are the fold scripts' and were there at the start.
- Herald's own check lists the four files and exits 0 on them. It was shown red on a literal planted in the test
  (`red/74-1-check-planted-test.log`) and in the TypeScript file (`red/74-1-check-planted-ts.log`).
- The governance sentence says the four Specs are read from the guild's initiative; the row keeps its name and counts.

**Bar.**
- Herald package half: 1186 passed at the start and at the end.
- Herald live half, call 1: 20 failing ids at the start, the same 20 at the end. The live half now also runs 48
  site-build tests that skipped at the start because `docs-site/node_modules` was absent. On the wave tip's files
  those 48 fail the same way, because `verify_claims` reports "no sprint ledger" (`final-74-1b/start-replay.log`).
- Herald live half, call 2: 5 passed.
- Ratchets: the same ids at the start and at the end, and no failure line names a file of this Story.
- `lint-types` exits 0.

**After the fold's marker fix** (the lead's ruling D1, 2026-12-12; built 2026-12-16).
- On a scratch clone the repair changed the 22 marker lines of `docs/foundry/capability-id-map.yaml` and a second
  run changed nothing; the map carries them (`42d4c66384`).
- The page is regenerated on the repaired map (`3dd9d37e51`, restamped clean in `6ba7fa26fa`);
  `docs_roadmap.py --check` exits 0.
- The `pages-check` Then is verified at wave close, after Story 74.2 and steward Story 165.11 land (the lead's
  ruling D4). The logs this Result names under `red/` and `final-74-1b/` were lost when `/tmp` was cleared on
  2026-12-13; the review proves red again.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `a01e554ff6728c6d5`, lane
`v7-w2-herald-a`, `789b56a144..f652fcb48f`, which covers this Story, the fold's marker fix, Story 74.3 and Story
74.4) passed this Story and the marker fix, and passed Story 74.4; it sent Story 74.3 back on one line.

Measures, as the reviewer took them. The marker fix: 969 capabilities with no provenance difference, and 23 marker
differences, which are the 22 station rows and one guild row that the guild's own fold leaves alone; planted faults
are named; the repair is idempotent, rewrites only marker lines and leaves an unknown top-level key of the map.
Suites otherwise the same failing ids as the start; the ratchets add only the three `herald_live` handoffs listed by
the lane; `lint-types` exits 0.

It is recorded on the steward initiative's memlog as a Surface reconcile line.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
2. D4: the `pages-check` Then of this Story is verified at the wave's close, after Story 74.2 and steward Story
   165.11 land; the full preflight runs `pages-check`. It is not verified by this close.
3. The two status tags of HERALD-CAP-65 read 'built 2026-12-12; Story 74.1' where they read 'unbuilt; Story
   74.1' (both name only this Story); a decision line on herald's memlog records it. No other word of the
   capability moves.
4. `docs/map.yaml`'s row for the roadmap page (the first deferral) is re-pointed by the wave 2 integration change,
   which also adds `scripts/deck_facts.py` and `tests/scripts/test_deck_facts.py` to the `herald_live` filter and
   `on.pull_request.paths` (those two belong to Story 74.3).

Landed on the wave's branch by cherry-pick with Stories 74.3 and 74.4, as 29 picks of lane `v7-w2-herald-a`: this
Story's `cbffbe120c` to `d7a154cc2b` (the build and its re-run on the repaired map); the fold fix's two commits are
`308d9b62fb` and `66799a6449`. On the wave's branch: the fold's tests 91 passed, the roadmap page current
(`docs_roadmap.py --check`), the deck scripts' tests 183 passed.

Stays open: two deferral entries in this plan, both low (the docs map row, the wave 2 integration change; the
fold's position match, no owner named). The `pages-check` Then, verified at the wave's close. No operator-run proof
is owed.

## Spec Change Log

- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).
  `review_loop_iteration` is 1. One low deferral is added (the fold's position match) and the first one gains the
  lead session's note. The `pages-check` Then is verified at the wave's close, not by this close.

## Covers

The entry covers `HERALD-REQ-61` (FR-17.1).

---
title: '74.2: docs-currency covers the herald pages and the roadmap, and the Design-bridge proofs retire'
type: chore
ticket: 2
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire
spec: spec-pyforge-doctor
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'docs/map.yaml'
  - 'docs/MAP.md'
  - 'docs/how-to/presentation-deck.md'
  - 'docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md'
  - 'docs/how-to/run-herald-live-backend-locally.md'
  - 'docs/how-to/record-progress-claims-and-notices-with-herald.md'
  - 'docs/how-to/troubleshoot-herald-moments.md'
  - 'docs/reference/herald-web-dashboard.md'
  - 'docs/reference/herald-webhook-endpoint.md'
  - 'docs/explanation/herald-four-moments.md'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/live-proof-surfaces.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/live-proof-surfaces.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-registered-page-is-read-and-the-documentat/tickets/story-docs-currency-fails-a-page-that-is-unstamped-sta-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-herald.md
  - docs/map.yaml
  - docs/_STYLE_GUIDE.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/live_proof_surfaces.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** herald rewrites the pages it writes and documents so they say what the tree is (herald Story 67.3), and
ships a generator for the roadmap section of `/status/` (herald Story 67.8). Nothing in the registry makes a later herald
change that invalidates one of those pages red the PR that made it unless each page's `sources:` names what makes it true,
and the roadmap's generated page is not a registry row, so `generated-page-stale` never holds it to its inputs. The
live-proof catalogue also names two rows for the Claude Design bridge, which retires with herald's Design connection: the
Design MCP bridge push row and the `deck sync-all` idempotency row. At the mint, `docs/map.yaml` assigned seven pages to
owner `herald` and `docs/how-to/presentation-deck.md` documents the deck flow under owner `fleet`: eight authored pages.
Herald's `spec-pyforge-herald:HERALD-CAP-65` names nine; the ninth, `docs-site/README.md`, is a station README outside
`docs/` and outside the map's scope (`docs/MAP.md` § Outside this map), so no registry row can hold it, and Story 74.1's
`deck-currency` source judges it with herald's other outputs.

**Approach:** no new check class; the stamps and the generated row do the work, and the catalogue loses two rows.

1. **The herald pages.** For each of the eight pages (`how-to/deploy-the-docs-site-to-github-enterprise-pages.md`,
   `how-to/run-herald-live-backend-locally.md`, `how-to/record-progress-claims-and-notices-with-herald.md`,
   `how-to/troubleshoot-herald-moments.md`, `how-to/presentation-deck.md`, `reference/herald-web-dashboard.md`,
   `reference/herald-webhook-endpoint.md`, `explanation/herald-four-moments.md`), read the page herald Story 67.3 left
   against the tree and set `verified:` to the day it is read and `sources:` to the repository paths that make it true:
   herald's `contract.md`
   (`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`), the deck check script
   herald Story 67.4 ships, the deck sources and modules the page describes. No source names a path herald removed
   (`transport/`, `bridge.py`, `sync_all.py`). A page whose body still cites one is rewritten by herald's story, not
   patched here.
2. **The roadmap row.** Register the roadmap's generated page in `docs/map.yaml` as `kind: generated`, `generator:
   scripts/docs_roadmap.py` writing `docs/reference/roadmap.md` (the script herald Story 67.8 ships, with the `--check --root <path>` contract of every docs
   generator: 0 current, 1 stale). Re-render `docs/MAP.md` with `docs-map-render`; `docs-map-hygiene-check` holds the
   page to the quadrant it sits in.
3. **The proof catalogue.** The two Design rows are already removed from `live-proof-surfaces.md` (the Epic 74 mint, memlog
   2026-11-28). This story adds the guard: in `test_live_sources_live_proof_surfaces.py` (the live-tree half), every glob
   of every remaining catalogue row matches at least one tracked path, so a row whose surface is gone fails instead of
   waiting for a reader to notice. A row that fails today is a broken window to fix now (AGENTS.md § Behavioural
   guidelines 3); the 2026-11-28 measurement found none.
4. **The fixtures.** `test_sources_docs_currency.py` gains fixture trees for the two reds the capability names (a herald
   page whose body cites a removed `transport/` module, and one whose `sources:` entry moved past `verified:`), and one
   for the roadmap row whose generator exits 1.

Ledger key: `74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire`. Type /
Effort / Deps: chore / M / herald Stories 67.3 and 67.8 (cross-station; a reading order, not a ledger `blocked` flip).

### Living CAP citations

- **`spec-pyforge-doctor` DOCTOR-CAP-84** (FR-17), amended 2026-11-28: this story builds the amendment; the marker reads
  `(shipped <date>)` again when it closes. **DOCTOR-CAP-77** (FR-17's neighbour, the live-proof catalogue): two rows retire, no
  text of the capability moves.
- **`spec-pyforge-herald:HERALD-CAP-65`, `spec-pyforge-herald:HERALD-CAP-66`**: the pages state the present; herald's story rewrites
  them, this one holds them. **AD-14**: the herald pages and the roadmap row are rows of the one registry; no renderer is
  touched.
- **Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1).
- **Origin.** `docs/dreams/pyforge-doctor.md` § Realization log, the 2026-11-28 entry; the herald Dream's entry of the same
  date; operator rulings of 2026-11-28 ("include the herald docs pages too"; "a raoadmap is needed to show progression and
  plan", built from "repo data only").

## Boundaries & Constraints

- No change to `docs_currency.py`, `live_proof_surfaces.py` or any source: the capability adds no check class. A change
  the stamps cannot express stops the story and goes back to the Spec.
- Do not rewrite a herald page's prose here: herald Story 67.3 owns the text, and a page that still names a retired
  surface is that story's defect. This story edits frontmatter (`sources:`, `verified:`) and nothing else on those pages.
- `docs/map.yaml` and `docs/MAP.md` move only through the registry's own render (`docs-map-render`); no hand edit
  inside the `docs-map:registry` markers.
- The roadmap's generator is herald's; this story registers its row and never edits it.
- No FAIL class is weakened: if `docs-currency-check` reds on a herald page, fix the page's stamp or its source list, never
  the check.

## I/O & Edge-Case Matrix

| Input | Expected |
|---|---|
| a herald page with `verified:` at or after its sources' last touch, no dead path | `docs-currency-check` reports no finding for it |
| a herald page whose body cites `src/shared/packages/pyforge-herald/src/pyforge/herald/transport/mcp_transport.py` after it is gone | `docs-currency-authored-stale` FAIL naming the page and the path |
| a herald page whose `sources:` file moved after `verified:` | `docs-currency-authored-stale` FAIL |
| the roadmap row's generator exits 1 on `--check` | `docs-currency-generated-stale` FAIL naming the page |
| the roadmap row's generator exits 0 | no finding |
| a catalogue row with a glob that matches no tracked path | the live-tree test fails naming the row and the glob |
| the catalogue today, minus the two Design rows | every glob matches at least one tracked path |

</intent-contract>

## Acceptance Criteria

- **AC1 — The pages are stamped.** On the branch after herald Stories 67.3 and 67.8, `pixi run --frozen -e pyforge-guild
  docs-currency-check` exits 0 with only the OK row, and each of the eight pages carries `verified:` and a `sources:` list
  that names herald's `contract.md` and the deck check script, and no removed path.
- **AC2 — The reds.** Fixture trees in `test_sources_docs_currency.py` show a herald page citing a removed `transport/`
  module and a herald page with a moved source each reading `docs-currency-authored-stale`, and a roadmap row whose
  generator exits 1 reading `docs-currency-generated-stale`; the same trees with the defect removed read clean.
- **AC3 — The roadmap row.** `docs/map.yaml` carries the roadmap's page as `kind: generated` with a `scripts/docs_*.py`
  generator that exists; `docs-map-hygiene-check` and the `docs-map-render` check exit 0 (`docs/MAP.md` equals its render).
- **AC4 — The catalogue.** `live-proof-surfaces.md` holds no row for the Design MCP bridge or `deck sync-all`
  (`grep -c "Claude Design MCP bridge\|sync-all" ...` prints 0), and the live-tree half
  (`pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`) exits 0 with the new assertion that every remaining
  glob matches a tracked path.
- **AC5 — The guard bites.** Adding a row whose glob names a path that does not exist makes the live-tree test fail,
  naming the row; removing the row clears it. Restore the catalogue after the check.
- **AC6 — The suites.** `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` and `pyforge-doctor-live-test` exit 0;
  `detectors-ci` exits 0.

## Binding

- Parent Spec capability: `spec-pyforge-doctor` DOCTOR-CAP-84 (FR-17), amended 2026-11-28; DOCTOR-CAP-77 (two catalogue rows).
- Architecture: AD-14 as written; no AD moves (the spine's § Currency reconciliation — 2026-11-28).
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-28 entry (doctor judges whether herald's outputs are current).
- Epic: Epic 74, Story 74.2. Ledger key `74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire`,
  minted `backlog`.
- Deps: herald Stories 67.3 (the rewritten docs pages) and 67.8 (the roadmap and its generator). Story 74.1 does not
  depend on this one and shares no file.
- Surface: `marshal-policy.toml` `[epic_surfaces]."74"` (added with this mint). The `docs/` globs and `docs/map.yaml` are
  `spec-pyforge-doctor`'s surface; each herald page also sits under `spec-pyforge-herald`'s: reconcile every Spec
  `spec-surface-check` names, with the memlog line naming each path and the reason.
- Minted 2026-11-28 in the one chain commit of the herald-currency branch.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: exit 0 (AC2, AC6).
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` — expected: exit 0 (AC4, AC5).
- `pixi run --frozen -e pyforge-guild docs-currency-check` — expected: exit 0 with only the OK row (AC1, AC3).

**Run before the push (not dispatch gates):**
- `pixi run --frozen -e pyforge-guild docs-map-hygiene-check` and `pixi run --frozen -e pyforge-guild live-proof-surface-check` — expected: exit 0 each.
- `pixi run --frozen -e pyforge-guild detectors-ci`, `lint-types`, `story-status-check` — expected: exit 0 each.
- `pixi run --frozen -e pyforge-guild python scripts/spec_surface_reconcile.py`, then the memlog entries and the scoped stamps for each Spec `spec-surface-check` names, then `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0.
- The AC5 mutation (a row naming a path that does not exist) — expected: the live-tree test fails naming the row. Restore.

## Named, not fixed here

- **The ninth page.** Herald's DOCTOR-CAP-65 counts nine pages; the registry holds eight (seven owner `herald`, and
  `presentation-deck.md`) and `docs-site/README.md` is outside the map. If another herald page sits inside a quadrant
  without a row, `docs-map-hygiene-check` already names it as an unmapped quadrant page; register it here, with its
  stamp, rather than widening the capability.
- **A page's prose.** Herald Story 67.3 owns the text; a retired surface a page still names is its defect.

## Spec Change Log

- 2026-11-28: minted with the DOCTOR-CAP-84 amendment and Epic 74 from the station Dream's 2026-11-28 entry and the operator
  rulings of that day. `type: chore`. The two Design rows of `live-proof-surfaces.md` were removed in the mint (a
  companion edited directly, memlog 2026-11-28); this story adds the guard that keeps a retired surface from leaving a
  row behind.
- 2026-11-28: review follow-up (adversarial review). (1) The new catalogue guard reads every tracked path a catalogue glob names, and the container row names the root `Containerfile` and `.dockerignore`, which fired no doctor job: `.github/workflows/pyforge-station-tests.yml` adds both to `doctor_live_paths` and to the identical `on.pull_request.paths` / `on.push.paths`, and steward's `tests/meta/test_station_tests_trigger_map.py` declares the module under its own root-handoff group, `LIVE_PROOF_CATALOGUE` (the planning globs plus the two files), not `PLANNING`. (2) The two `deck_integrity.py` parameter keys of the module steward Story 152.1 deleted leave `tests/durations/pyforge-doctor-live.json` (shape and key order kept).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 74.2)

As the operator whose herald docs say what the code does only until the next herald change,
I want the registry to hold the pages herald writes or documents, and the roadmap's generated page, to the same stamp, dead-reference and generator rules as every other page, and the live-proof catalogue to stop naming the bridge herald retires,
So that a herald change that invalidates a page reds the PR that made it, and no proof row names a surface that is gone.

**Type:** chore • **Effort:** M • **Deps:** herald:S-67.3, herald:S-67.8 • **FR/AD:** FR-17 ← DOCTOR-CAP-84 (amended 2026-11-28); DOCTOR-CAP-77 (two catalogue rows retire); AD-14
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/map.yaml` (the roadmap's generated row), `docs/MAP.md` (its registry render, by `docs-map-render`), the herald pages the registry assigns to owner `herald` and `docs/how-to/presentation-deck.md` (their `sources:` and `verified:` stamps only), `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/live-proof-surfaces.md`
**Spec:** `planning-artifacts/specs/spec-74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire.md`
**Given** herald Stories 67.3 and 67.8 rewrite the herald docs pages (no Design bridge, no history; `docs-site/README.md`, herald's ninth page, sits outside the registry and is judged through Story 74.1's source) and ship the roadmap's generator, while `docs/map.yaml` lists no roadmap row and the live-proof catalogue named the Design bridge and `deck sync-all` rows until the Epic 74 mint retired them
**When** the roadmap's generated page is registered as a `kind: generated` row naming its `scripts/docs_*.py` generator, each herald page's `sources:` names herald's `contract.md`, the deck check script and the deck sources it describes with `verified:` at or after the rewrite, `docs/MAP.md` is re-rendered, and the live-tree half of the live-proof tests holds every remaining catalogue glob to a tracked path
**Then** `pixi run --frozen -e pyforge-guild docs-currency-check` exits 0 with only the OK row; fixture trees show a herald page citing a removed `transport/` module and a source moved past `verified:` each red `docs-currency-authored-stale`, and the roadmap row's generator exiting 1 reds `docs-currency-generated-stale`
**And** the catalogue holds no row for the Design bridge or `deck sync-all`, a catalogue row whose globs match no tracked path fails the live-tree test, `docs-map-hygiene-check` and `docs-currency-check` exit 0, and `pyforge-doctor-test` and `pyforge-doctor-live-test` are green
**Status:** done

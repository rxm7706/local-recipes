---
title: "74.6: the dossier, the decks and herald's docs pages state the v7 present"
type: chore
ticket: 6
created: '2026-12-19'
status: done
story: 74-6-the-dossier-the-decks-and-herald-s-docs-pages-state-the-v7-present
spec: spec-pyforge-herald
difficulty: 'high'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["docs-site/src/content/dossier/dossier.yml", "presentations/", "docs/how-to/presentation-deck.md", "docs/how-to/troubleshoot-herald-moments.md", "docs/reference/herald-web-dashboard.md", "docs/reference/herald-webhook-endpoint.md", "docs/explanation/herald-four-moments.md", "docs/how-to/run-herald-live-backend-locally.md", "docs/how-to/record-progress-claims-and-notices-with-herald.md", "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md", "src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py", "src/shared/packages/pyforge-herald/tests/meta/data/", "scripts/v6_planning_path_baseline.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/prd-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-pages-facts-and-checks-read-the-ticket/epic-herald-s-pages-facts-and-checks-read-the-ticket.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - scripts/deck_currency.py
  - scripts/v6_planning_path_baseline.toml
  - docs/how-to/presentation-deck.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
warnings: []
---

# 74.6: the dossier, the decks and herald's docs pages state the v7 present

## Intent

The refresh run after the move. The dossier, the ten station decks (the eight stations, `pyforge-genesis` and
`pyforge-unifying-strategy`), the agentic-SDLC deck and herald's eight docs pages describe the chain the estate runs
on: the foundry seed is the Dream, the initiative ticket and that ticket's memlog; the program holds nine initiatives
and eighteen Specs; a skill is named at its path under `.agents/skills/`; a capability is cited by its prefixed id.
No page teaches a sprint ledger, an `epics.md` or a `SPEC.md` that no longer exists. `herald deck sync-all`
re-derives every file whose inputs moved, a second run writes nothing, and `scripts/deck_currency.py --root . --json`
prints the verdict `current`. A new wording test holds the dossier, each station deck's `facts.yaml`, `README.md` and
`src/` files and the eight docs pages to no retired name outside a tracked kept list that only shrinks.

## Boundaries & Constraints

- Must not change: a deck under `archive/presentations/`; the published posters (the operator republishes the ten
  after the merge, ruling (bi)); `presentations/<slug>/published.json`; a file another station's Spec governs, except
  the six docs pages doctor's Spec governs and doctor's memlog lines that reconcile them.
- Never `scripts/.spec-surface-baseline.json`, never `spec_surface_check.py --write-baseline` (the lead stamps), never
  a Dream, an archive copy, `_bmad/method/scripts/**` or `implementation-artifacts/**`.
- A derived file is re-derived by its generator (`herald deck sync-all`, a deck's `npm run extract`), never by hand.
- HERALD-CAP-2's line changes only through `bmad-agent-po`: the memlog decision first, the line after, in one commit;
  its former text already sits in `capabilities-pyforge-herald.md` § HERALD-CAP-2 (Story 75.1) and is not touched.
- `scripts/v6_planning_path_baseline.toml` only shrinks, and only herald's group moves.
- The hand merge (step 1 of the refresh run) needs each published artifact fetched from claude.ai, which only the
  operator's session does; this run does not fetch, and herald never calls claude.ai.

## Acceptance Criteria

The Requirements of the story file (`story-the-dossier-the-decks-and-herald-s-docs-pages-state-the-v7-p.md`), each
an EARS clause, with its Verification table; the Given / When / Then / And of `### Story 74.6` in this initiative's
`archive-v6/epics.md` is their history.

## Binding

HERALD-CAP-64 (the dossier states the present: realized), HERALD-CAP-65 (every output states the present: the
clauses on skill paths, prefixed ids, no ids, no narrative and the wording test), HERALD-CAP-66 (the currency check
and the refresh run: realized); HERALD-CAP-2's phrase on the sprint ledgers re-worded. FR-16.1 and FR-16.4 hold; no
AD moves.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-herald pyforge-herald-test` -- expected: exit 0

**Manual checks:**

- `python scripts/deck_currency.py --root . --json` prints `"verdict": "current"`.
- A second `herald deck sync-all` on unchanged inputs writes no file (`git status --short` empty after it).
- `pixi run --frozen -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py`
  exits 0 on the tree, and exits 1 naming the file and line on a planted `SPEC.md` line in a fixture page (shown red
  first).
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test` exits 0 (`tests/unit/test_dossier_structure.py` and
  `tests/unit/test_deck_history.py` among its tests).
- `pixi run -e site pages-check` exits 0.
- `pixi run -e pyforge-guild docs-currency-check` exits 0 on each rewritten docs page (`docs/reference/roadmap.md`
  may stay red: the lead regenerates it).
- `initiative-pyforge-herald.md` HERALD-CAP-2 names no sprint ledger, with its decision on the memlog first
  (`git log -p` on the ticket and the memlog).
- `pixi run -e pyforge-guild chain-currency-sweep-check -- --project pyforge-herald` exits 0.
- `pixi run -e pyforge-guild v6-planning-path-check` exits 0, and herald's group of
  `scripts/v6_planning_path_baseline.toml` holds no row whose reason names Story 74.6.
- `spec_lint.py --fail-on-findings` on the story file and herald's ticket files; `ticket-trace-check` (herald clean);
  `memlog-fidelity-check`; scribe's `test_spec_not_behind_memlog.py`; `lint-types`.

## Result

Built; in review. Branch `v7c-herald-74-6`, cut from the integration branch at `dfd6d5a751`; 28 commits, 250 files
(the 11 decks' sources and derived files, the dossier, 8 docs pages, the new test and its kept list, herald's ticket,
memlog and deferral ledger, doctor's memlog, the guard's baseline, this plan). Logs and scratch:
`/home/rxm7706/.cache/pyforge-wave2-work/completion/herald-74-6/`.

**Counts, start → end (read 2026-12-19).**

| Measure | Start (`dfd6d5a751`) | End |
|---|---|---|
| `scripts/deck_currency.py --root . --json` | `drifted`, 66 findings (40 `input-hash`, 14 `missing-path`, 6 `cited-verb`, 4 `moved-path`, 1 `verbs-drift`, 1 `cited-task`) | `current`, 0 findings, 0 volatile, 0 unjudged |
| The wording test's findings on the tree | 20, on 18 lines of 15 files (`red/02-findings.txt`) | 0; the kept list holds no row |
| Herald's group of `scripts/v6_planning_path_baseline.toml` | 87 rows, 41 naming Story 74.6 | 46 rows, none naming Story 74.6 (`--prune` removed exactly those 41, no other lane's) |
| `v6-planning-path-check` without the 41 rows | 102 references | 0 |
| `facts.yaml` tree stamps reading `-dirty` | 9 of 10 | 0 of 10 (each deck derived on a clean tree, one commit per deck) |
| `tickets.py trace` gaps on this plan | 11 (3 ids, 8 context paths) | 0; herald's trace clean |
| A second `herald deck sync-all` | | every deck `unchanged`, `git status --short` empty |

**What the run changed.**
- The dossier: the estate note defines the Spec as an initiative ticket in the program's ticket tree, its CAPs cited
  by prefixed id, the program's nine initiatives and eighteen Specs, the memlog as the initiative ticket's, the
  foundry seed (the Dream, the initiative ticket and that ticket's memlog) and a story's plan as its status; the
  modes, the roadmap note, the kernel lede, the Atlas waiver, Marshal's lede, Scribe's compile sources, steward's
  `ledger-query` chip and prose, § 10's lede and its caveat follow. The eyebrow, the footer and the `measured:` of the
  six sections whose prose moved (estate, foundation, marshal, scribe, steward, verified) read 2026-12-19.
- The ten station decks and the agentic-SDLC deck: their authored sources (posters, prototypes, executive
  summaries, Marp sources and narrations, READMEs) state the v7 chain; the knowledge-bases deck cites its proposed
  `wiki-ask` without a pixi task. Every slide fragment is re-extracted (`node scripts/extract-slides.mjs`, the
  extractor imports only `node:` modules) and every derived file is re-derived by `herald deck sync-all --slug`.
  The prose of eight decks was rewritten by three delegated sessions and one more for agentic-SDLC, each briefed
  with `v7-facts.md` in the scratch folder; their reports' judgement calls are listed below.
- Herald's docs pages: `presentation-deck.md` names what a deck's facts are read from; all eight pages' `verified:`
  read 2026-12-19 (six were stale on the base against `scripts/deck_currency.py`, touched 2026-12-19 by a docstring).
- HERALD-CAP-2 (decision on the memlog first, same commit `da51aabfbc`). Before: `Herald shall announce what shipped
  from the pipeline data the factory already keeps, never hand-written, so every release notable traces to its
  story.` After: `Herald shall announce what shipped from the ticket tree and the run journals, never hand-written,
  so every release notable traces to its story.` Its former text stays in `capabilities-pyforge-herald.md`
  § HERALD-CAP-2. Chain currency stays clean (the decision and Story 75.1's reconcile share the date 2026-12-19), so
  no second reconcile was needed.
- DW-herald-74-3-2 and DW-herald-74-3-3 are `resolved` (obsolete) in herald's deferred-work ledger.
- `Surface reconcile` lines on herald's memlog (the dossier, the decks, the new test) and on doctor's (its six docs
  pages); the scoped stamps are the lead's.

**Red first.** The checker stubbed to return nothing: 11 of 17 tests red, the planted `SPEC.md` line among them
(`red/01-stub.log`); the real tree before the rewrite: exit 1 naming 20 lines (`red/02-tree-before-rewrite.log`); a
`SPEC.md` line planted in `docs/how-to/presentation-deck.md` after it: exit 1 naming
`docs/how-to/presentation-deck.md:390` (`red/03-planted-in-listed-page.log`), then reverted; the tree: exit 0.

**Checks at the end (2026-12-19, at `a653104037` plus this plan; each verdict read from its exit code).**

| Check | Exit | Reading |
|---|---|---|
| `pixi run --frozen -e pyforge-herald pyforge-herald-test` | 0 | 1189 passed, 3 skipped (start: the same) |
| `pixi run --frozen -e pyforge-herald pyforge-herald-live-test` | 0 | 869 passed, 60 skipped, then 5 passed (start: 852, 60, 5; the 17 new are the wording test's) |
| `pixi run --frozen -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` | 0 | 17 passed; 1 on the planted line |
| `python scripts/deck_currency.py --root . --json` | 0 | `current`, 0 findings |
| a second `herald deck sync-all` | 0 | every deck `unchanged`; `git status --short` empty |
| `pixi run --frozen -e site pages-check` (after `docs-site-install`) | 0 | |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 | red only on `docs/reference/roadmap.md` and marshal's two pages named below; none of the eight herald pages |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 | |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-herald` | 0 | |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 | |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` | 0 | herald: 131 ids declared, no gap |
| `spec_lint.py --fail-on-findings` on the 80 files `store.lint_tickets(root, "herald")` lists (the story file among them) | 0 | 0 findings |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | 0 | 34 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `scripts/deferred_work_check.py` | 0 | |

**Readings the person reviewing should check (HERALD-CAP-66's one human review).**
1. "No ids" is read as the decks and herald's docs pages (both pass the currency check's `history-marker` rule). The
   dossier keeps its Story, Epic and pull-request numbers in A→B and § 10: each is a claim `asserts:` resolves
   against the ticket tree (`test_dossier_cutover_claims.py`, CUTOVR-CAP-14), not history. Say if they must go.
2. The six dossier sections' `measured:` moved to 2026-12-19 because their prose moved; only the rewritten lines
   were re-read against source, and the asserts resolve true. The other station sections keep 2026-11-26.
3. The deck rewrites, in order of risk: marshal's poster (39 lines; "recover a story spec" became
   `marshal deploy reconcile-completions`; the challenger's accepted finding goes to `bmad-agent-po`); doctor's
   poster (cites `skills-lock.json` where it cited the retired install manifest; durability reads each plan's
   status); steward's persona clause ("no switching a checkout's active BMAD project from a fan-out", from
   `docs/reference/agents-md-on-trigger.md`); the agentic-SDLC deck (a Sofia card on the crew slide, "trace check"
   for readiness, `prfaq` from `bmod-method`'s help). Bare `CAP-n` citations stay in the posters (the currency
   check accepts them for a deck's own Spec), and some headers keep the `spec-pyforge-<station>` name.
4. Look at each poster's render: SVG captions changed length (genesis, marshal, herald).
5. The hand merge was not run: no session fetched the published artifacts, so an edit made on claude.ai since the
   last publish is not in the repository. The operator's republish refuses over a newer unmerged version.
6. Nothing was published and `published.json` is untouched, so each recorded `sha256` now differs from its
   re-derived source until the operator republishes the ten posters (ruling (bi)).

**Reds seen outside this Story's surface, on the base too (no page of this Story's causes them).**
- `docs-currency-check` exit 2: `docs/reference/roadmap.md` generated-stale (the lead regenerates it), and two of
  marshal's pages, `docs/how-to/monitor-the-fleet.md` and `docs/reference/marshal-seed-findings.md`, whose sources
  moved on 2026-12-18 (`216e1f3b09`, `09b0fe5653`, both on the base).
- Steward's `test_station_tests_trigger_map.py`, run in `pyforge-guild`: 3 red, each naming
  `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py` as handing the repository root over without a
  `ROOT_HANDOFF_INPUTS` row; this Story's test is not named.
- `spec-surface` drift on other governors (marshal, scribe, core, testing-charter, doctor's sources) from the
  integration branch.

Plans touched that have no `baseline_revision`: this plan only.

**Review fix round 1 (2026-12-19).** The separate review returned CHANGES
(`/home/rxm7706/.cache/pyforge-wave2-work/completion/review-herald-74-6/REVIEW.md`); fixed in new commits, the plan
stays `in-review`. M1: the agentic-SDLC layout slide labels `.memlog.md` the decision log and gives `prd-<slug>/` and
`architecture-<slug>/` lines of their own (prototype, both Marp twins, fragment 24). M2: the genesis deck's sentences
that taught the sprint ledger (the poster's landing row, fleet-report and work-queue boxes, the loop, the record row,
the fleet counts, section 21's heading; the prototype, the executive summary and three Marp sources) read the plans or
the ticket tree; the deck Marp source's "from the Dreams and memlogs" reads the foundry seeds. The wording test gains
`RETIRED_PHRASES` (`sprint ledger`, `tracked ledger`, `story spec`, any case), scope unchanged: on the base's genesis
sources, the dossier and the docs pages it names 12 phrase findings, among them
`pyforge-genesis-executive-summary-2026-11-28.md:50` and `pyforge-genesis-infographic-deck-narration-2026-11-28.md:39`
(`red/05-widened-on-base-genesis.txt`); on the tree, 0. L1: marshal's poster names only installed skills
(`bmad-agent-pm`, `bmad-agent-architect`, `bmad-agent-ux-designer`, `bmad-tea` · `bmad-tea-*`). L2: herald's poster
heads CAP-2 "Proclaimed from the ticket tree", its notables "from the ticket tree and the run journals". L4: the
dossier note holds a Spec in an initiative ticket and folds eighteen Specs into the nine initiatives. L3 is left for
the person's review. Slides re-extracted; `herald deck sync-all --slug` re-derived agentic-sdlc, pyforge-genesis,
pyforge-herald and pyforge-marshal, one commit each. Checks after the round (exit codes): `deck_currency.py` 0,
`current`, 0 findings; the wording test 0, 20 passed; `deck-facts <slug> --check` 0 on all ten (0 unmarked, 0
mismatch, 0 drifted, 0 unsourced); a second full `herald deck sync-all` 0 with `git status --short` empty;
`pyforge-herald-test` 0 (1189 passed); `pyforge-herald-live-test` 0 (932 passed, the built-site tests among them);
`pages-check` 0; `docs-currency-check` 2, red only on `roadmap.md` and marshal's two pages; `v6-planning-path-check`
0; `lint-types` 0.

## Spec Change Log

- 2026-12-19: plan written by the build session of lane `v7c-herald-74-6`, from the refined story file; it carries
  the story file's eight `context` paths and names HERALD-CAP-64, HERALD-CAP-65 and HERALD-CAP-66, which closes the
  11 trace gaps the conversion stub had (3 ids, 8 context paths, read 2026-12-19 from `tickets.py trace`).
- 2026-12-19: build started; status `in-progress`.
- 2026-12-19: built, every check above read; status `in-review`.
- 2026-12-19: review fix round 1 (M1, M2, L1, L2, L4) folded in new commits; status stays `in-review`.

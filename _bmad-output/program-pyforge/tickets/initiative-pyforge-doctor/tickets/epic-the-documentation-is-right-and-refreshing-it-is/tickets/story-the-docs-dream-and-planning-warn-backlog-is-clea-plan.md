---
title: '30.4: The docs, Dream and planning warn backlog is cleared'
type: bugfix
ticket: 4
created: '2026-10-24'
status: done
baseline_revision: '9ab7ef1cf1'
review_loop_iteration: 3
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py
  - docs/dreams/README.md
  - docs/map.yaml
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** three warn-only detectors carry 146 standing warnings on `main`, and a full-scope `pr-preflight` shows
each detector as one summary line, so the backlog is read as three findings and rides every run unread.

- **`dreams-hygiene` (121).** 64 `dream-readme-missing` (a Dream file with no `docs/dreams/README.md` row), 23
  `dream-status-trailing-comment` (a `status:` line ending in a `#` comment), 32 `kinship-wikilink-dead` (a Kinship
  `[[slug]]` that resolves to no file under `docs/dreams/`), 2 `realization-log-missing` (an archived Dream with no
  `## Realization log`). The README says the 64 are a backlog whose rows are not added by hand.
- **`docs-currency` (20).** `docs/reference/bmad-estate-llms-full.md` is `kind: generated` with no `generator:` in
  `docs/map.yaml` (its generator is scribe's CLI, and `docs-currency` runs only a `scripts/docs_*.py`); 19 authored
  pages name `sources:` that moved past their `verified:` date, and four of them hold dead references (five in all).
  (A preflight run in another worktree also showed `docs/reference/skills-catalog.md` stale; at this branch's base
  its `--check` is current, so it is not part of the 20.)
- **`bmad-output-hygiene` (5).** Orphan planning files: herald
  `deckcraft-board-epics-displaced-2026-08-08.json`; marshal `change-history/sprint-change-proposal-2026-08-12.md` and
  `change-history/sprint-change-proposal-2026-09-01-drain-self-resolution.md`; steward
  `sprint-change-proposal-2026-08-21.md` and `sprint-change-proposal-2026-08-26-mcp-host-cluster.md`.
- **Origin.** Atlas Story 27.6's session listed the three preflight lines as a follow-up; the operator asked for it in
  session and, shown the 146, chose to clear them all ("All 146").

**Approach:**
1. Give `bmad-estate-llms-full.md` a generator `docs-currency` will run: `scripts/docs_bmad_estate.py`, a door that
   hands both modes to `scribe catalog bmad-estate` (`--check` / `--write`) through the same interpreter, with unit
   tests in `tests/scripts/test_docs_bmad_estate.py`; name it in `docs/map.yaml`. `bmad-estate-check` stays the
   detector of record.
2. For each authored-stale page: read each stale source's history since the page's `verified:` date, check every
   claim the page makes that the source backs, correct what changed, fix each dead reference (or mark a deliberate
   historical citation with the `governance-currency:ignore` markers), then set `verified: 2026-10-24`.
3. For each Dream class: move the `status:` comment to the next line; retarget each dead Kinship link to the Dream that
   absorbed its target (a fold's "Consolidated into" banner, a rename), or make it plain text or a plain link where
   none did; add a
   `## Realization log` to each archived Dream without one, from its own history.
4. Add one `docs/dreams/README.md` row per missing Dream, derived from its own frontmatter (`title:`, `status:`), in
   a table for the backlog; replace the README's sentence that rows are not added by hand with the ruling. Most of
   these Dreams are archived, and CHAIN-STANDARD §11 (`spec-one-chain-per-station` CHNSTN-CAP-11, 2026-09-29) moves an archived Dream to
   `archive/docs/dreams/` one station per PR, so each row is interim: it goes in the PR that moves its file
   (`readme-table-orphan` names a row whose file is gone). The §11 moves themselves are not this story.
5. Cite each orphan planning file from the record it belongs to (its companion readiness report, its Spec memlog, or
   its epic).
6. Reconcile every Spec governing a changed file (memlog event naming the paths), stamp each, and re-stamp any
   station chain the 2-day chain-currency gate then reds.

Ledger key: `30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared`.
Type / Effort / Deps: fix / L / S-30.3.

### Living CAP citations

- **`spec-pyforge-doctor` DOCTOR-CAP-84** (documentation currency) and **DOCTOR-CAP-42** (the fleet hygiene sweep): the detectors
  whose backlog this clears. A `fix`, so no CAP, no FR and no flag (`spec-feature-flag-governance` Q1).
- **Origin.** `docs/dreams/pyforge-doctor.md` Realization log, 2026-10-24 (the warn backlog behind three preflight
  lines); the operator's ruling on the `spec-pyforge-doctor` memlog.

## Acceptance Criteria

- **AC1 — Zero warnings.** `python -m pyforge.doctor.sources dreams-hygiene`, `docs-currency` and
  `bmad-output-hygiene` each report no `warn` finding.
- **AC2 — Re-verified, not re-stamped.** Each of the 19 pages' `verified:` moves only with a recorded review of each
  stale source (Auto Run Result lists, per page, what changed and what was corrected).
- **AC3 — Detectors untouched.** No file under `src/shared/packages/pyforge-doctor/src/` changes; under `scripts/`
  only the new `docs_bmad_estate.py` door is added, `spec_surface_allowlist.txt` gains its line and
  `.spec-surface-baseline.json` takes the scoped stamps; doctor's
  `tests/` change only in the live-tree pins; no check, threshold or severity changes.
- **AC4 — README policy.** The README carries a row for every Dream file, and its backlog sentence states the ruling.
- **AC5 — Suites and gates.** `pixi run -e pyforge-doctor pyforge-doctor-test` green; full-scope `pr-preflight` exit 0.

## Boundaries & Constraints

- Docs, Dreams and planning records, plus the one generator door and its tests; no detector code.
- A generated page is changed only by its generator.
- A Dream's narrative is not rewritten; only the named lines and sections change.

</intent-contract>

## Binding

- Parent Spec capability: `spec-pyforge-doctor` DOCTOR-CAP-84, DOCTOR-CAP-42 (a `fix`; no CAP minted).
- Dream: `docs/dreams/pyforge-doctor.md` § *Realization log*, the 2026-10-24 entry.
- Epic: Epic 30, which reopens until this story is promoted (doctor Story 41.5 lets `ledger-regression` accept it).
- Ledger key: `30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared`; status at mint `backlog`.
- Minted and implemented 2026-10-24 in one session; reviewed by an independent reviewer before landing.

## Verification

- `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources dreams-hygiene` (and `docs-currency`,
  `bmad-output-hygiene`) — expected: no `warn` line.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass.
- `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0 after the reconcile and stamps.
- `TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` —
  expected: exit 0.

## Review Triage Log

### 2026-10-24 — Review 1 (independent subagent, read-only): FAIL
- verdicts: 1 blocker, 6 should-fix, 8 nits; all fixed or recorded.
- B1 (the operator decision on the memlog names a skills-catalog regeneration that never happened, and not the
  door): corrected by an appended event (the memlog is append-only).
- S1 (the README rows contradict CHAIN-STANDARD §11's archive move): the rows are stated as interim in the README,
  in Approach 4 and in the residual risks; the tier page says the move is in progress.
- S2 (the door read a scribe CLI that cannot start as stale): `--check` now delegates to
  `bmad_estate_check.run_check`, with a test for that case; the detector's own mapping is `DW-doctor-30-4-1`.
- S3 (two README rows cut multi-line titles): fixed; all 64 rows checked against yaml-parsed titles.
- S4 (the rewritten live orphan test gated every station's orphans): narrowed to the five cited files, joined from
  parts so the test file cannot be their inbound reference. (Review 2 found the narrowed row could still never
  fail; see review 2, should-fix 1.)
- S5 (AC5 evidence missing): the doctor suite, the reconcile, the stamps, the promotion and the full preflight
  are recorded in the Auto Run Result before landing.
- S6 (the README's governing Spec must carry the ruling): a decision entry on `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild`.
- N1 (`intelligence-before-foundry` backticked, not dropped), N2 (`DW-doctor-30-4-2`), N3 (the detectors how-to
  names the no-generator and disallowed-path cases), N4 (`value` rows in pause-ci), N5 (MAP.md row), N6 (counts),
  N7 (`note:` in place of a new `preserved:` field): fixed. N8: no change needed.

### 2026-10-24 — Review 2 (independent subagent, read-only): FAIL, 0 blockers
- verdicts: 5 should-fix, 6 nits; all fixed.
- S1 (the live orphan row could never fail, because the story spec also names the five files and `gather()`
  counts any inbound reference): the row now pins each file to the record that cites it and reads that record;
  removing the readiness report's citation fails it (`no longer cites`), restoring it passes.
- S2 (the door's sibling import broke under `PYTHONSAFEPATH`): it puts its own folder on `sys.path`, as the other
  generators do; `PYTHONSAFEPATH=1 python scripts/docs_bmad_estate.py --check` exits 0.
- S3 (the steward reconcile claimed Kinship retargets that never happened; the charter reconcile left two edits
  out): corrected by appended events.
- S4 (the doctor reconcile named 14 paths in shorthand): a new event names every governed path in full.
- S5 (evidence still pending): reworded; recorded below before landing.
- Nits: the Kinship wording (nothing was dropped), `spec-one-chain-per-station` CHNSTN-CAP-11 qualified, the test
  counts, AC3 and the epic Surface name every changed file class, and the decision's dead-reference clause is
  corrected on the memlog. The stale baseline keys for `pyforge-genesis` are not this story's.

### 2026-10-24 — Review 3 (independent subagent, read-only): PASS, 0 blockers
- verdicts: 1 should-fix carried (S5), 5 nits; all fixed.
- S5: the full-scope preflight result is recorded in the Auto Run Result.
- Nits: the hygiene test's module docstring names the live orphan row's new purpose; the Kinship wording is
  corrected on the memlog, in Approach 3 and in the Dream entry (nothing was dropped); the epic Surface names the
  real citing records and AC3 names the baseline; the steward stamp's `pixi.toml` row is explained below; the
  Charter's quoted amendment says its link was unlinked.

## Spec Change Log

- 2026-10-24: minted with Story 30.4 under Epic 30 from the Dream entry of that date.

## Auto Run Result

- Worktree `.claude/worktrees/exciting-faraday-1e4549-wt-preflight-warn-hygiene-2026-10-24`, branch
  `preflight-warn-hygiene-2026-10-24`, from `9ab7ef1cf1`. Three workers took disjoint file sets (11 how-to pages; 8
  tutorial, reference and explanation pages; the Dream files); the README rows, the orphans, the generator door, the
  MAP.md row and the reconcile were done by the session that owns the story.
- Evidence for AC2 and the Dream classes, per page and per finding:
  `spec-30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared-evidence.md` (beside this spec).
- `dreams-hygiene` 121 → 0: 23 status comments moved verbatim to their own lines; 32 dead Kinship links in 14 files
  retargeted (`deckcraft`, `design-code-bridge`, `modernist-identity`, `video-scripts` → `[[pyforge-herald|…]]`;
  `pyforge-genesis` → `[[pyforge-charter|pyforge-genesis]]`), turned into a relative link (`presentation-deck` →
  `docs/how-to/presentation-deck.md`) or backticked (two sibling-org Dreams that never existed here, and
  `intelligence-before-foundry`, never a Dream); 2 archived Dreams gained a Realization log from their history; 64
  README rows derived from frontmatter (63 with a verified fold target), the count paragraph and the backlog sentence
  rewritten. Found and fixed on the way: commit `1e845b55fc` had cut the first line of the status comment in
  `marshal-run-watch.md`, `library-catalog-manifest-sync.md` and `run-state-one-publisher.md`; restored from
  `1e845b55fc^`.
- `docs-currency` 20 → 0: 19 pages re-verified (content corrected in 17, historical-citation markers only in
  `agent-instruction-notes.md`, nothing needed in `configure-your-coding-agent.md`), five dead references fixed or
  marked historical, and the generator door named in `docs/map.yaml`. Found and fixed on the way: `docs/MAP.md`
  still listed the retired Tier 1 `docs/specs/` folder as live.
- `bmad-output-hygiene` 5 → 0: steward Epic 11 names `sprint-change-proposal-2026-08-21.md` by file; the mcp-host
  readiness report names its proposal; marshal Story 5.10 and the Epic 28 lead-in to 28.18 name theirs; marshal's
  `DW-BOARD-2026-08-08-1` names where the displaced herald epics array is kept.
- Also clean after the change: `docs-map-hygiene`, `general-docs-consistency`, `governance-currency`,
  `dream-chain-check`, `deferred-work-check`, `spec-surface-check`, `story-status-check` (exit 0 each);
  `scripts-lib-test` 985 passed, 3 skipped (before review 1); after it, `test_docs_bmad_estate.py` 8 passed and
  `test_bmad_estate_check.py` 5 passed; `pixi run -e pyforge-doctor pyforge-doctor-test` exit 0 on the final test
  code after review 2 (3,819 passed, 1 skipped, then the task's second leg 4 passed). The live orphan row's mutation:
  removing the mcp-host readiness report's citation fails it (`no longer cites`); restoring it passes.
  `PYTHONSAFEPATH=1 python scripts/docs_bmad_estate.py --check` exits 0.
- Promotion: the feed key, `sprint-ledger-sync -- --project doctor` (30-4 done, epic-30 done again), the epic's
  `**Status:** done` and this spec's `status: done`; doctor's `test-architecture.md` names 30.4
  (`tea-playwright-all`, other stations' fingerprint-only drift reverted). Chain currency: the memlog's 2026-10-24
  entries put the spec ahead of the PRD past the two-day window, so doctor's PRD and spine carry a 2026-10-24
  re-stamp and a currency section and the epics an AMENDED note; `chain-currency-sweep-check` then reads all eight
  stations current.
- Doctor's live-tree pins follow the cleared state: `test_live_tree_dream_readme_missing_count` and
  `test_live_tree_kinship_wikilink_dead_count` assert 0 (AGENTS.md pre-PR item 8's shape); the live orphan row pins
  each of the five files this story cited to the record that cites it, so an orphan added elsewhere stays a warn.
- Scoped stamps (`a7f7ff3a8e`): `--spec pyforge-doctor/spec-pyforge-doctor` and
  `--spec pyforge-steward/spec-pyforge-steward`, from a clean tree after `git add`; `spec-surface-check` exit 0. The
  steward stamp also moved `spec-pyforge-steward`'s baseline row for `pixi.toml`, changed by atlas Story 38.1
  (`ca442c6f75`), which reconciled it on `spec-pyforge-core` and `spec-pyforge-unifying-strategy`; one clean
  co-governor clears a path (the overlap-tolerance rule), so the row was already reconciled, only not restamped. No
  other Spec governs a changed file (`spec-pyforge-charter` sits under `docs/governance/`, which spec-surface does not
  scan). The review-3 nit fixes then touched the doctor test's docstring and memlog, and doctor was stamped again.
- Full-scope `pr-preflight` (`TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full`): first run
  exit 1, only `ledger-direction`'s fail for atlas `27-6` (landed on `main` as `ddb19793d3` after this branch was cut,
  so this branch's atlas ledger lacked it); after merging `origin/main` (`f3420328c6`), exit 0, 26 of 37 lanes. Its
  one remaining note is the expected pre-merge `done-but-unmerged` warn for 30-4. The review-3 nit fixes after it
  are docs, a test docstring, memlogs and the doctor stamp; the pre-push hook's preflight covers them.
- Outside these three detectors and not changed: `status-body-consistency` warns on 12 `SPEC.md` files' open
  questions, none of them touched here.
- Residual risks: the 64 interim README rows (Approach 4); `DW-doctor-30-4-1` (`docs-currency` reads a generator's
  could-not-run exit as stale, so in an env without `pyforge.scribe` the BMAD-estate page reads stale; detector code
  is outside this story); `DW-doctor-30-4-2` (the dead-reference scan's false positives this story reworded around).

## Criteria from v6 epics.md (Story 30.4)

**Type:** fix • **Effort:** L • **Deps:** S-30.3 • **FR/AD:** — (a `fix`, so no new CAP and no FR; `spec-feature-flag-governance` Q1: a `fix` needs no flag) • spec-pyforge-doctor DOCTOR-CAP-84 (documentation currency), DOCTOR-CAP-42 (the fleet hygiene sweep)
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `scripts/docs_bmad_estate.py` (new: the generator door `docs/map.yaml` names for `docs/reference/bmad-estate-llms-full.md`) with `tests/scripts/test_docs_bmad_estate.py` (listed in `tests/scripts/scripts-lib-test.txt`) and its `scripts/spec_surface_allowlist.txt` line, doctor's live-tree pins (`tests/unit/test_sources_chain_dreams_hygiene.py`, `tests/unit/test_sources_hygiene.py`), doctor's deferred-work ledger (two rows), `docs/map.yaml`, `docs/MAP.md` (the retired Tier 1 row), the 19 authored-stale pages under `docs/{tutorials,how-to,reference,explanation}/` (content and `verified:`), `docs/dreams/README.md` (rows and the backlog sentence), the `docs/dreams/*.md` files the three Dream classes name, the five orphan planning files' citing records (marshal's epics and deferred-work ledger, steward's epics and mcp-host readiness report), the memlog of every Spec governing a changed file (the surface reconcile), `scripts/.spec-surface-baseline.json` (the scoped stamps)
**Spec:** `planning-artifacts/specs/spec-30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared.md`
**Given** `9ab7ef1cf1`, where `dreams-hygiene` reports 121 warnings (64 `dream-readme-missing`, 23 `dream-status-trailing-comment`, 32 `kinship-wikilink-dead`, 2 `realization-log-missing`), `docs-currency` 20 (19 `docs-currency-authored-stale`, 1 `docs-currency-generated-stale`) and `bmad-output-hygiene` 5 `orphan-file`, and a full-scope `pr-preflight` shows each detector as one line
**When** the change lands
**Then** `python -m pyforge.doctor.sources dreams-hygiene`, `docs-currency` and `bmad-output-hygiene` report no warning; each authored page was re-read against every source that moved past its `verified:` and corrected where needed before its re-stamp; each Dream file has a README row derived from its frontmatter; each dead Kinship link points at the Dream that absorbed its target or is gone
**And** no detector, check, threshold or severity changes (the generator door is the one new script, with unit tests); the README's "rows are not added by hand" sentence is replaced by the operator's ruling; the full-scope `pr-preflight` exits 0; `pixi run -e pyforge-doctor pyforge-doctor-test` green
**Status:** done

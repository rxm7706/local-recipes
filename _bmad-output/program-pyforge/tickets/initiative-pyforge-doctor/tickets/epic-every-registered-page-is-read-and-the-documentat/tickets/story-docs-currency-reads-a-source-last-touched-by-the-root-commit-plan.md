---
title: "59.9: docs-currency reads a source last touched by the root commit as current"
type: feature
ticket: 9
created: '2026-12-20'
status: built
story: 59-9-docs-currency-reads-a-source-last-touched-by-the-root-commit
spec: spec-pyforge-doctor
difficulty: 'easy'
flag-exempt: detector-or-gate   # a check that judges; the rule changes, the product does not (spec-feature-flag-governance Q1; roster list)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-registered-page-is-read-and-the-documentat/tickets/story-docs-currency-fails-a-page-that-is-unstamped-sta-plan.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** `docs-currency` dates each path a page's `sources:` names by the committer date of the last commit that touched it, and reds the page when that date is later than the page's `verified:` stamp. The repository was reset on 2026-12-20 to one orphan commit, which dated every path to the reset day, so 80 authored pages read stale though none of their sources had changed. A root commit has no parent and carries no change date: it is the start of the history git holds, and a real first commit predates every `verified:` stamp.

**Approach:** The code landed before this Story was minted (the post-reset-refs pull request, merged 2026-12-20), so the Story is minted at `built` and records what exists. `_git_last_touch_date` asks git for the last commit's date and parents (`--format=%cs %P`) and returns the marker `ROOT_COMMIT_TOUCH` when that commit has no parent; `_stale_sources` skips a source carrying the marker, so it is never read as moved past `verified:`. A source touched by any later commit dates from that commit and is stale only when that date is strictly later, as before. The doctor Dream's entry of 2026-12-20, "A history reset to one commit does not make every page stale", states the rule. The operator's rulings (fc) and (fd) of that day on `docs/dreams/pyforge-steward.md` frame the same reset (a commit SHA cited before it stays as written; a full link to an old pull request becomes plain text) and neither names this rule, so the capability is the minting session's reading of them, recorded on the initiative memlog.

Ledger key: `59-9-docs-currency-reads-a-source-last-touched-by-the-root-commit`. Type / Effort / Deps: feature / small / Story 59.7. Joins Epic 59, the epic of the documentation-currency checks, as a fix-forward Story of a done epic (operator ruling 2026-10-04).

### Living CAP citations

- DOCTOR-CAP-113 and DOCTOR-REQ-42 (FR-42); this Story builds them.
- DOCTOR-CAP-84 (documentation currency; the staleness rule of Story 59.7): no text change.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe; doctor's sources exit 0, 2 or 130, never 1.
- A source that does not exist, a source git has no history for, and a shallow or unreadable history keep their findings.

**Never:**
- Never add an exemption listed by path, or read the reset's date.
- Never change how a commit SHA or a pull-request link cited before the reset is read; rulings (fc) and (fd) govern those.
- Never write `done` on this plan by hand; marshal marks it.

## Acceptance Criteria

1. A source whose last touching commit is a root commit reads as current: `test_a_source_touched_only_by_the_root_commit_is_current` passes, and fails with the root-commit rule reverted.
2. A source touched by a later commit still dates from that commit: `test_a_source_touched_on_the_verified_date_is_current`, whose `2021-06-14` case reads FAIL for a source a second commit touched on `2021-06-15`, passes.
3. A source on disk with no git history still reads FAIL: `test_authored_page_with_source_on_disk_but_never_committed_emits_fail` passes.
4. `python -m pyforge.doctor.sources docs-currency` exits 0 on the live tree once the generated roadmap page is current.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources docs-currency` -- expected: exit 0

## Result

Minted 2026-12-20 for a change that had already landed; no code is written by this Story.

### What was built (read in this session)

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:356` defines `ROOT_COMMIT_TOUCH = "root-commit"`, with the reason beside it.
- `docs_currency.py:359` to `:368`, `_git_last_touch_date`: it runs `git log -1 --format=%cs %P` for the source's real path (`:364`), returns `None` when git prints nothing, splits the date from the parents (`:367`), and returns the date when a parent exists and `ROOT_COMMIT_TOUCH` when none does (`:368`).
- `docs_currency.py:444`, `_stale_sources`: `if touched == ROOT_COMMIT_TOUCH: continue`, before the `None` branch (`:446` on) and the strictly-later comparison (`:450`), so the three other outcomes keep their findings.
- `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py:326`, `test_a_source_touched_only_by_the_root_commit_is_current`: a fixture repository with one commit, an authored page stamped `verified: 2021-06-01` whose source that commit (dated `2021-06-15`) alone touched; the source reads OK.

### Red first

The test fails with the fix reverted and passes with it, shown on 2026-12-20 from the repository root:

- With the fix: `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py -q -k root_commit` exit 0, 1 passed, 79 deselected.
- With the fix reverted: the same command with a scratch pytest plugin, outside the repository, that loads `docs_currency.py` as it stood in the snapshot commit `ca9c1759fc` (before the fix; `git diff ca9c1759fc 78967abba7` over the module is the 19 lines above) in place of the module: exit 1, `assert <DoctorStatus.FAIL: 'fail'> == <DoctorStatus.OK: 'ok'>`, 1 failed, 79 deselected.
- The whole file with the fix: `pytest .../test_sources_docs_currency.py -q` exit 0, 80 passed; that includes Acceptance Criteria 2 and 3.

### Acceptance Criteria

1. Met, above (red with the fix reverted, green with it).
2. Met: `test_a_source_touched_on_the_verified_date_is_current` is in the 80 passed (`test_sources_docs_currency.py:298`).
3. Met: `test_authored_page_with_source_on_disk_but_never_committed_emits_fail` is in the 80 passed (`test_sources_docs_currency.py:260`).
4. Met: `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources docs-currency` exits 0 on the minting change. Before it, the source read one `docs-currency-generated-stale` finding for `docs/reference/roadmap.md`, which this Story's entry and ledger row move (regenerated with `scripts/docs_roadmap.py`), and, once the mint was committed, three authored pages whose sources it moved (the capability id map and doctor's contract): `docs/how-to/presentation-deck.md`, `docs/how-to/diagnose-with-doctor.md` and `docs/explanation/the-tier-model-and-data-flow.md` were re-read against the new row and the two changed contract cells, none of their claims moves, and each `verified:` stamp is `2026-12-20`; a `Surface reconcile` line on the doctor memlog names them.

### Left for the closeout

- `pyforge-doctor-test`, `pyforge-doctor-live-test`, `lint-types` and the full `pr-preflight` were not run by the minting session (another full run was in progress on the machine).
- The spec-surface baseline is not stamped: the `Surface reconcile` line is on the doctor memlog and `python -m pyforge.doctor.sources spec-surface` exits 0, but the scoped stamp for `doctor/pyforge-doctor` is the closeout's (never a bare `--write-baseline`).
- The ledger row of DOCTOR-CAP-113 is `rebuild` with the id-map marker `(ready 2026-12-20)`; `steward cutover plan --check` reads `rebuild-never-built` for it until this plan reads `done`, which marshal marks after review, and the marker then becomes `(shipped <date>)`.

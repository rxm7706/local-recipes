---
title: "32.3: A Spec that is behind its memlog reds scribe's live-tree suite"
type: feature
ticket: 3
created: '2026-11-10'
status: done
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
difficulty: 'medium'
story: 32-3-a-spec-that-is-behind-its-memlog-reds-scribe-s-live-tree-suite
spec: spec-pyforge-scribe
surface:
  - src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py
  - src/shared/packages/pyforge-scribe/tests/meta/data/spec_behind_memlog_known.json
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-32-3-a-spec-that-is-behind-its-memlog-reds-scribe-s-live-tree-suite.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - docs/dreams/pyforge-unifying-strategy.md
  - scripts/fleet_scan.py
  - scripts/memlog_fidelity_check.py
  - .github/workflows/pyforge-station-tests.yml
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Ruling 1 of 2026-11-10 makes Dream plus memlog the seed, including `archive/**/.memlog.md` (second
addendum, item 7), and audit SHOULD S6 found that Story 44.13's tool checks only that a memlog file exists. The
deterministic half of fidelity is small: an entry added to a memlog after its Spec was last rendered means the Spec is
behind. Nothing reds that today.

**Approach:** A test-only oracle in scribe's suite; no product code, no new verb, no new detector.

- For each live Spec folder (a `SPEC.md` whose status is not absorbed, archived or superseded: station Specs, declared
  seams and the Guild Specs under `docs/governance/`), C = `git log -1 --format=%H -- <folder>/SPEC.md`; old = the
  entries of `git show C:<folder>/.memlog.md`; an entry of the working-tree memlog that is not in old and is not
  bookkeeping is behind. No date is read from an entry's text or from frontmatter.
- Entries are parsed and classified with `_parse_memlog_body` and `_memlog_entry_is_bookkeeping` imported from
  `scripts/fleet_scan.py` (the suite's `PYTHONPATH` carries `scripts/`), so the repository keeps one definition of
  "the contract moved"; the tag is normalised as that function does (the kind is the text before ` by `).
- Known rows live in `tests/meta/data/spec_behind_memlog_known.json`: Spec folder → rows of `fingerprint` (the first 16
  hex digits of the SHA-256 of the entry line), `kind`, `committed` and `owner` (one of `atlas`, `doctor`, `herald`,
  `marshal`, `mason`, `scribe`, `steward-station`, `warden`, `core-kit`, `control-plane`, `governance`). The file only
  shrinks. The 24 rows of `docs/governance/spec-one-chain-per-station` and
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild` are owned by `control-plane`: steward Story 120.3 re-derives both
  (operator ruling 2026-11-10). Scribe's own Spec is judged with no known row.
- An uncommitted `SPEC.md` change counts as a render. In a shallow clone (CI checks out two commits) C collapses to the
  base tip or the head, so the rule judges exactly the entries the change under test added without a render, and the
  shrink rule runs only when `git rev-parse --is-shallow-repository` prints false (the local merge bar).
- The module carries `pytestmark = pytest.mark.live_tree`.

Ledger key: `32-3-a-spec-that-is-behind-its-memlog-reds-scribe-s-live-tree-suite`.
Type / Effort / Deps: feature (flag-exempt: detector-or-gate) / M / none.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-35, minted at the 2026-11-10 mint (`(ready 2026-11-10)`; FR-53). Story 31.2 flips it to
  `(shipped <date>)` once this story is built.

## Boundaries & Constraints

**Always:**
- Import the classifier from `scripts/fleet_scan.py`; define none.
- Judge every non-bookkeeping entry, events included.

**Never:**
- Do not re-derive a Spec; the LLM comparison stays `memlog-fidelity-check --compare`.
- Do not edit `scripts/memlog_fidelity_check.py` (doctor's; a docstring pointer is a shared request).
- Do not add a capability-entry ratchet: the seed includes the archived memlogs, with no backfill (operator ruling
  2026-11-10).

</intent-contract>

## Acceptance Criteria

- **AC1 — The live tree is clean against the known rows, judged with full history.**
  `test "$(git rev-parse --is-shallow-repository)" = false && PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py -q` exits 0.
- **AC2 — Each case fires on a planted fixture repository and clears on its twin** (a contract entry after the SPEC
  commit; the same commit is clean; `Surface reconcile` and `Story N.M landed` events are clean; a typed tag such as
  `decision by operator, 2026-09-14` is judged as a decision; a known row is tolerated; a stale known row fails with
  full history; a depth-2 clone flags the change under test and skips the shrink rule; an uncommitted `SPEC.md`
  change is a render):
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py -q -k fixture` exits 0 and its summary line reads `8 passed`.
- **AC3 — Scribe's own Spec is judged with no known row allowed.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py -q -k scribe_spec` exits 0 and its summary line reads `1 passed`.
- **AC4 — The known-rows file has the stated shape.**
  `python3 -c "import json,sys,os;b=json.load(open('src/shared/packages/pyforge-scribe/tests/meta/data/spec_behind_memlog_known.json'));own={'atlas','doctor','herald','marshal','mason','scribe','steward-station','warden','core-kit','control-plane','governance'};ok=all(os.path.isfile(k+'/SPEC.md') and isinstance(v,list) and v and all(set(r)=={'fingerprint','kind','committed','owner'} and r['owner'] in own for r in v) for k,v in b.items());print(sum(len(v) for v in b.values()));sys.exit(0 if ok else 1)"`
  exits 0 and prints the number of rows (43 at plan time, in 8 folders).
- **AC5 — One classifier in the repository.**
  `git grep -c 'from fleet_scan import' -- src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py && ! git grep -nE 'def _?(memlog_entry_)?is_bookkeeping' -- src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` exits 0.
- **AC6 — Lint and types.** `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-35 (minted 2026-11-10); FR-53.
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-10 (cutover readiness) entry.
- Epic: Epic 32. Ledger key `32-3-a-spec-that-is-behind-its-memlog-reds-scribe-s-live-tree-suite`, minted `backlog`.
- Deps: none. Wave BUILD-1. Story 31.4 re-measures the known-rows file at the integration head.

## Notes

- Closes audit SHOULD S6 in part (the deterministic half). DW-scribe-cutover-2026-11-10-4 (no scheduled re-derive
  comparison) and -7 (a contract change hidden in a bookkeeping event) hold the rest; Story 31.3 writes both rows.
- Known rows at plan time: 43 in 8 folders (spec-one-chain-per-station 21, spec-pyforge-core 5, spec-pyforge-steward 5,
  spec-pyforge-herald 4, spec-pyforge-unifying-strategy 3, spec-coverage-gate-independence 3, spec-pyforge-mason 1,
  spec-foundry-regenerate-not-fold 1). The file is written from the tree this story builds on; each owning unit has a
  request to re-derive.
- Shared requests (steward-station): the scribe live-test trigger paths carry every station's Spec folders
  (`_bmad-output/projects/*/planning-artifacts/specs/*/SPEC.md` and `.memlog.md`, `docs/governance/spec-*/`), since
  the module reads them by design.
- Not adopted, with the evidence at the plan: a rule for a `Surface reconcile` event that names a path a success
  clause names fires on 268 of 2,356 reconcile events and misses the audit's own case.

## Spec Change Log

- 2026-11-10: minted with Epic 32 at the cutover-readiness mint; the Guild Specs' rows name `control-plane` as owner
  because the operator ruled the same day that steward Story 120.3 re-derives both.
- 2026-11-11: built in wave BUILD-1. The known-rows file is written from the tree the story builds on (the mint head
  plus the wave's uncommitted renders): 84 rows in 6 folders, not the plan's 43 in 8. The mint commits re-rendered
  spec-pyforge-steward, spec-pyforge-herald, spec-pyforge-mason and spec-foundry-regenerate-not-fold, so those rows
  cleared; it appended capability, change, decision and event entries to four memlogs without a render, which their
  build stories re-derive (spec-pyforge-marshal 25 rows, owner `marshal`; spec-pyforge-core 18, of which the 5
  plan-time events, and spec-pyforge-testing-charter 10, owner `core-kit`; spec-pyforge-unifying-strategy 7, of which
  the 3 plan-time events, owner `steward-station`). The 24 rows of the two Guild Specs are unchanged (`control-plane`).
  An entry not yet committed carries no row (warden Story 25.1's entries were rendered in the same wave). `committed`
  is the committer date of the commit that added the entry line, read with `git blame`. The repository root is
  resolved, and `fleet_scan` imported, inside the tests only, so collecting the package half outside the repository
  (Story 33.1) imports nothing from it. Story 31.4 re-measures the file at the integration head.

## Gate findings (build, BUILD-1)

- 2026-11-11, `pixi run -e pyforge-scribe pyforge-scribe-test`: `test_live_tree_no_spec_is_behind_its_memlog` failed the shrink rule on 52 known rows (the gate's count of 53 included the assertion's repr line) that are no longer behind, because this wave re-rendered spec-pyforge-core (18 rows), spec-pyforge-testing-charter (10), spec-one-chain-per-station (21) and spec-coverage-gate-independence (3). Fixed: exactly those rows are pruned from `tests/meta/data/spec_behind_memlog_known.json` (84 rows to 32, 6 folders to 2). No Spec is newly behind; the module passes (10 tests) with full history, and the station suite exits 0.

## Criteria from v6 epics.md (Story 32.3)

As a session that rebuilds from Dream plus memlog,
I want the suite to fail, naming the Spec folder and the entry, when a memlog holds a contract entry its rendered Spec has not followed,
So that the seed's two halves cannot drift apart unnoticed.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-35 (minted 2026-11-10; FR-53)
**Flag:** `flag-exempt: detector-or-gate` (a meta-test that judges; a gated gate reports a silent green, `spec-feature-flag-governance` Q2)
**Surface:** `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` (new; `pytestmark = pytest.mark.live_tree`), `src/shared/packages/pyforge-scribe/tests/meta/data/spec_behind_memlog_known.json` (new)
**Spec:** `planning-artifacts/specs/spec-32-3-a-spec-that-is-behind-its-memlog-reds-scribe-s-live-tree-suite.md`
**Given** ruling 1 makes Dream plus memlog the seed, and Story 44.13's tool checks only that a memlog file exists
**When** this story lands
**Then** for every live Spec folder the test compares the working-tree memlog with the memlog at the commit that last changed `SPEC.md`, and an added entry that is not bookkeeping (as `scripts/fleet_scan.py` classifies it, imported, never redefined) fails the suite naming the folder and the entry, unless a known row with its owner holds it; the known-rows file only shrinks, judged with full history; a shallow clone judges the change under test only
**And** fixture repositories plant each case and its clean twin (8 passed); scribe's own Spec is judged with no known row; `pixi run --frozen -e pyforge-guild lint-types` exits 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-20` (FR-53). Restored on the evidence of `archive-v6/epics.md` line 1289, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-35 (minted 2026-11-10; FR-53).

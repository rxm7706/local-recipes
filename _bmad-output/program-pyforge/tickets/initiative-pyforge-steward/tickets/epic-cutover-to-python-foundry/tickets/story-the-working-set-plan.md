---
title: '44.8: The working set'
type: feature
ticket: 8
created: '2026-09-18'
status: blocked
flag:
  key: pyforge.steward.cutover_working_set
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "A stays the root of record; the working set is A's"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

> **Amended 2026-11-10 (Story 120.3) — a working-set list replaces the move-list manifest, and Mason's root follows the
> root of record.** Operator rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log,
> the entry's ruling 2 and its second addendum): the move-list manifest retires with `steward cutover apply`, so
> the working set is a list and every other recipe stays on `local-recipes`, which is never archived. Ruling 2's
> third consumer of the root of record lands with this story: Mason's ship and submit root resolves through
> `pyforge.core.cutover_root.root_of_record()` (`fnd:CUTOVR-CAP-8`, consumer 3; the seam is marshal Story 117.2). The
> matrix, the binding and the epic excerpt below follow the amended story body in `epics.md`. The ledger key stays
> `blocked`.

<intent-contract>

## Intent

**Problem:** only in-flight and sole-maintainer recipes in `factory/recipes/`

**Approach:** the 7,855-directory universe is never copied.

## Boundaries & Constraints

**Always:**
- The contract is the story body in `epics.md` (Intent, Surface, Given/When/Then).
- Filename is exactly `spec-44-8-the-working-set.md` (CHAIN-STANDARD §5).

**Never:**
- Do not mint a new story or change `epics.md` numbering.
- Do not hand-edit `sprint-status-ledger.yaml`.
- Do not touch `recipes/`.
- Do not flip ledger key `44-8-the-working-set` off `blocked` (operator confirmation required).
- Do not dispatch outward Foundry/archive/conda-forge work without operator confirmation.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| a working-set list with `reason ∈ {in-flight, sole-maintainer, referenced-by-spec}` | the working set is carried into `factory/recipes/` | `factory/recipes/` is exactly that set and island CI asserts its directory count is at most the list's length | fail loud; never silent skip |
| And-clause from epics.md | when the story lands | every other recipe stays on `local-recipes`, which is never archived | n/a |
| And-clause from epics.md (amended 2026-11-10) | Mason ships or submits a recipe | Mason's ship and submit root resolves through `pyforge.core.cutover_root.root_of_record()` (`fnd:CUTOVR-CAP-8`, consumer 3) | never a hard-coded root |
| And-clause from epics.md | when the story lands | — reciprocal note, not a `Deps:` token: **`spec-fleet-stewardship` CAP-1's `recipes/**` surface is mostly archived after this story**; its Dream and Spec carry a dated dormancy note (mason, 2026-09-0… | n/a |

</intent-contract>

## Binding

Parent Spec capability: `fnd:CUTOVR-CAP-5`; `fnd:CUTOVR-CAP-8` (consumer 3, amended 2026-11-10).
Surface: named on the story in epics.md
Ledger key: `44-8-the-working-set`.
Ledger status at mint (unchanged): `blocked`.
Minted 2026-09-18 from `epics.md` so `marshal factory dispatch` can resolve `spec-44-8-the-working-set.md`.

## Epic excerpt

As a platform operator,
I want only in-flight and sole-maintainer recipes in `factory/recipes/`,
So that the 7,855-directory universe is never copied.

**Type:** feature • **Effort:** M • **Deps:** S-44.7 • **FR/AD:** fnd:CUTOVR-CAP-5, fnd:CUTOVR-CAP-8 • fnd:AD-2, fnd:AD-10
**Given** a working-set list with `reason ∈ {in-flight, sole-maintainer, referenced-by-spec}` **When** the working set is carried into `factory/recipes/` **Then** `factory/recipes/` is exactly that set and island CI asserts its directory count is at most the list's length
**And** every other recipe stays on `local-recipes`, which is never archived
**And** Mason's ship and submit root resolves through `pyforge.core.cutover_root.root_of_record()` (`fnd:CUTOVR-CAP-8`, consumer 3), never a hard-coded root
**And** — reciprocal note, not a `Deps:` token: **`spec-fleet-stewardship` CAP-1's `recipes/**` surface is mostly archived after this story**; its Dream and Spec carry a dated dormancy note (mason, 2026-09-09) so the surface is not read later as live (fleet readiness 2026-09-09, mason-E4 / Class D D11)

## Criteria from v6 epics.md (Story 44.8)

> **Amended 2026-11-10 — a working-set list replaces manifest rows, and Mason's root follows the root of record.**
> Operator rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the entry's
> ruling 2 and its second addendum): the move-list manifest retires with `steward cutover apply`, so the
> working set is a list, not manifest rows, and every other recipe stays on `local-recipes`, which is never
> archived. Ruling 2's third consumer of the root of record lands with this story: Mason's ship and submit
> root resolves through `pyforge.core.cutover_root.root_of_record()` (`fnd:CUTOVR-CAP-8`, consumer 3; the seam is
> marshal Story 117.2). The Given and the first two And lines below are rewritten to match (`fnd:CUTOVR-CAP-5` as
> amended at the 2026-11-10 mint). The ledger key stays `blocked`.

As a platform operator,
I want only in-flight and sole-maintainer recipes in `factory/recipes/`,
So that the 7,855-directory universe is never copied.

**Type:** feature • **Effort:** M • **Deps:** S-44.7 • **FR/AD:** fnd:CUTOVR-CAP-5, fnd:CUTOVR-CAP-8 • fnd:AD-2, fnd:AD-10
**Given** a working-set list with `reason ∈ {in-flight, sole-maintainer, referenced-by-spec}` **When** the working set is carried into `factory/recipes/` **Then** `factory/recipes/` is exactly that set and island CI asserts its directory count is at most the list's length
**And** every other recipe stays on `local-recipes`, which is never archived
**And** Mason's ship and submit root resolves through `pyforge.core.cutover_root.root_of_record()` (`fnd:CUTOVR-CAP-8`, consumer 3), never a hard-coded root
**And** — reciprocal note, not a `Deps:` token: **`spec-fleet-stewardship` CAP-1's `recipes/**` surface is mostly archived after this story**; its Dream and Spec carry a dated dormancy note (mason, 2026-09-09) so the surface is not read later as live (fleet readiness 2026-09-09, mason-E4 / Class D D11)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-5` and `CUTOVR-CAP-8`. Restored on the evidence of `archive-v6/epics.md` line 2875, the archived Story 44.8's `**FR/AD:**` field: fnd:CAP-5, fnd:CAP-8 • fnd:AD-2, fnd:AD-10

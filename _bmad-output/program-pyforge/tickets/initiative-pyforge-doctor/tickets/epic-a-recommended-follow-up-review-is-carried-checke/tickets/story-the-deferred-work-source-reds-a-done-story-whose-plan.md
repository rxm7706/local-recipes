---
title: '33.1: The deferred-work source reds a done story whose recommended follow-up review nothing carries'
type: feature
ticket: 1
created: '2026-09-28'
status: done
baseline_revision: '381c90f99cb7e47f09f3e8decb0cd2d92086e9af'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - docs/dreams/pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-follow-up-review-a-landing-recommends-is-carri/tickets/story-finalize-carries-a-recommended-follow-up-review-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-follow-up-review-a-landing-recommends-is-carri/tickets/story-every-landed-follow-up-recommendation-is-backfil-plan.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `spec-pyforge-marshal:MARSHL-CAP-275` carries a follow-up review that a landed story recommends: marshal Story 66.1
makes `dispatch_land_finalize` file a `DW-FRR-<story>` row (`origin: dispatch-followup-review`) for a story whose tracked spec
reads `status: done` with `followup_review_recommended: true`, and Story 66.2 backfills every spec that already reads so and
holds the invariant with a marshal meta test (`tests/meta/test_followup_review_carried.py`). That meta test runs in
`pyforge-marshal-test`, which fires on a marshal diff. A doctor, herald or steward PR that lands a flagged spec by hand, or
edits a ledger and drops a carrying row, is never checked. The operator ruled on 2026-09-28 that the invariant runs on every
PR — through Doctor's `deferred-work` source (`python -m pyforge.doctor.sources deferred-work`, the `deferred-work-check`
task, part of `detectors-ci`). Measured 2026-09-28 (a scratch count over the tracked trees): 210 tracked story specs read
`done` with the flag true; 18 have a carrying row; so the check must wait for 66.2's backfill.

**Approach:** in `sources/chain.py::_check_project_deferred_work`, for each tracked story spec
`planning-artifacts/specs/spec-*.md` of the project (the same files `discover_spec_frontmatter_deferrals` already parses —
read the frontmatter once, through `_frontmatter_parse`), a spec is in scope when `status` reads `done` and
`followup_review_recommended` is an explicit truthy (`true` / `yes` / `1`, case-insensitive — the rule marshal's
`core/dispatch_harness_done.followup_review_recommended` applies; absent, `false`, anything else or unparseable
frontmatter is out of scope). It is carried when the project's tracked `planning-artifacts/deferred-work-ledger.md` holds a
`DW-` entry (heading to next heading) whose `source_spec:` names the spec's filename and whose `origin:` is
`dispatch-followup-review` or `review-budget-followup` — marshal Story 66.2's predicate, reimplemented because Doctor imports
no station's internals. Each uncarried spec appends one finding of kind `followup-review-uncarried` (project, spec path),
which `_gather_deferred_work` turns into a FAIL like every other violation of this source (an unevaluable project stays a
WARN); `_deferred_work_message` names the spec and the remedy: carry it (a `DW-FRR-<story>` row via marshal's renderer, with
`source_spec:` naming the spec) or run the follow-up review, which leaves the flag `false`.

**Blocked until marshal Story 66.2 has landed; the operator flips it.** Before the backfill the check reds `main` 192 times.
The ledger key is minted `blocked` because marshal's `Deps:` parser is station-local, so a cross-station precondition is a
ledger gate (AGENTS.md § Known pitfalls; the herald 27.5 / steward 72.2 precedent). Do not start this story while 66.2 is
unlanded.

**Gate cleared 2026-10-10.** Marshal Story 66.2 is `done` on main: its landing, PR #1760 (merge `d8b2fb7cee`,
"Merge pyforge-marshal/66-2 into main"), is an ancestor of `origin/main` (`git merge-base --is-ancestor d8b2fb7cee
origin/main` exits 0 at `2d90c634f3`), and marshal's ledger row
`66-2-every-landed-follow-up-recommendation-is-backfilled-and-held-by-a-meta-test` reads `done`. Its meta test is on main
(`src/shared/packages/pyforge-marshal/tests/meta/test_followup_review_carried.py`), with the two carrying origins and the
`spec-deferred` negative this story's fixtures mirror. On the same tree `pixi run -e pyforge-guild deferred-work-check`
exits 0. The operator ruled the same day (verbatim): "yes flip the six cleared stories and dispatch them". The ledger key
moved `blocked -> backlog` through a worktree-local Tier-3 feed and `sprint-ledger-sync --project doctor
--allow-regression`; this spec is `ready-for-dev`. Re-read for staleness the same day: every path and symbol the story
names is still on main (`_check_project_deferred_work`, `discover_spec_frontmatter_deferrals`, `_frontmatter_parse`,
`_deferred_work_message`, `_gather_deferred_work` in `sources/chain.py`; marshal's
`core/dispatch_harness_done.followup_review_recommended`; `tests/unit/test_check_speed_budget.py`,
`tests/unit/test_sources_chain_deferred_work.py`). The 2026-09-28 counts in the Problem paragraph are the mint's
measurement and are left as written. No AC changes.

Ledger key: `33-1-the-deferred-work-source-reds-a-done-story-whose-recommended-follow-up-review-nothing-carries`.
Ledger status (do not edit the ledger): `backlog` (flipped from `blocked` on 2026-10-10 by the operator's ruling).
Type / Effort / Deps: feature / S / — (cross-project gate: marshal Story 66.2).

### Living CAP citations

- `spec-pyforge-doctor` DOCTOR-CAP-86 (FR-19; extends DOCTOR-CAP-36, the detector sees what it claims to check).
- Kinship: `spec-pyforge-marshal:MARSHL-CAP-275` (Stories 66.1 and 66.2) — the carry and the meta test whose predicate this reuses.

## Acceptance Criteria

- Given the tree after marshal Story 66.2 When `pixi run -e pyforge-guild deferred-work-check` runs Then no `followup-review-uncarried` finding is reported and it exits 0
- Given a fixture project with one tracked spec reading `status: done` and `followup_review_recommended: true` and a ledger with no row naming it When the source runs Then exactly one FAIL of kind `followup-review-uncarried` names the project and the spec
- Given the same fixture with a ledger row whose `source_spec:` names the spec and whose `origin:` is `dispatch-followup-review` (and, separately, `review-budget-followup`) When the source runs Then that finding is absent — for both row shapes marshal writes (66.1's `DW-FRR-<story>` rendering and the loop's `DW-FU-<story>` rendering with its added `origin:` line)
- Given the same fixture with a row naming the spec under `origin: spec-deferred <fingerprint>`, or a carrying row only in another project's ledger When the source runs Then the finding is still reported
- Given the flag `false`, the flag absent, the flag `no`, or `status: in-review` When the source runs Then no `followup-review-uncarried` finding is reported
- Given the new check removed from `_check_project_deferred_work` When the orphan fixture test runs Then it fails (mutation)
- Given the change When `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` runs Then it passes, `tests/unit/test_check_speed_budget.py` included

## Boundaries & Constraints

**Always:**
- Read tracked files only: the project's `planning-artifacts/specs/spec-*.md` and `planning-artifacts/deferred-work-ledger.md`.
  A Tier-3 dispatch journal is gitignored and absent on a runner; a follow-up that already ran is seen as the flag reading
  `false` (bmad-build-auto writes `false` before its one follow-up pass and forces it `false` at that pass's halt).
- Keep marshal 66.2's predicate exactly: same scope (`done` + explicit truthy), same carrying origins, same per-project
  ledger. Where the two could drift, the fixtures here use the shapes 66.2's meta test uses.
- Follow the source's convention: a violation is a FAIL; an unevaluable project is a WARN.

**Never:**
- Do not import `pyforge.marshal` or any station's internals.
- Do not change `scripts/deferred_work_intake.py`, the ledgers, or marshal's renderer; do not write any row.
- Do not edit `pixi.toml`: the `deferred-work-check` description is a summary that already omits this source's later
  checks, and the finding's own message names the rule.
- Do not start before marshal Story 66.2 has landed; do not flip this story's ledger key.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`; do not run `scripts/bmad-switch`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| orphan | `done` + flag `true`, no row | one FAIL `followup-review-uncarried` naming project and spec | — |
| carried by dispatch | row `origin: dispatch-followup-review`, `source_spec` names it | nothing | — |
| carried by the loop | row `origin: review-budget-followup`, `source_spec` names it | nothing | — |
| other origin | row names it under `spec-deferred …` | still the FAIL | — |
| other project | carrying row only in another project's ledger | still the FAIL | — |
| follow-up ran / explicit false | flag `false` | nothing | — |
| not done | `status: in-review` | nothing | — |
| unreadable frontmatter | unparseable block | out of scope | the existing unparseable handling is unchanged |
| unreadable project | ledger or specs unreadable | `deferred-work-unevaluable` WARN | as today |

</intent-contract>

## Source

Contract authored from `docs/dreams/pyforge-doctor.md`'s 2026-09-28 Realization-log entry *Proposed: a recommended
follow-up review is carried, and Doctor checks it on every PR* and `spec-pyforge-doctor` DOCTOR-CAP-86, with the operator's
2026-09-28 ruling and the direction entry in the Spec's `.memlog.md`.

## Binding

Parent Spec capability: `spec-pyforge-doctor` DOCTOR-CAP-86 (FR-19).
Dream: `docs/dreams/pyforge-doctor.md` § Realization log → *2026-09-28 — Proposed: a recommended follow-up review is carried, and Doctor checks it on every PR*.
Ledger key: `33-1-the-deferred-work-source-reds-a-done-story-whose-recommended-follow-up-review-nothing-carries`.
Ledger status at mint: `blocked` (cross-project gate: marshal Story 66.2). Flipped `blocked` → `backlog` 2026-10-10 by the operator's ruling (66.2 `done`), through the Tier-3 feed and `sprint-ledger-sync --project doctor --allow-regression`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- `pixi run -e pyforge-guild deferred-work-check` — expected: exit 0 on `main` after marshal Story 66.2.
- `pixi run -e pyforge-guild detectors-ci` — expected: no new findings.

## Auto Run Result

Status: done

Summary: Doctor's deferred-work source now FAILs when a project's tracked story spec reads `status: done` with an explicit truthy `followup_review_recommended` but that project's ledger lacks a qualifying `DW-` carry row (marshal 66.2 predicate, reimplemented in `chain.py`).

Files changed:
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` — carry parser, scope helpers, `_check_project_deferred_work` hook, message text
- `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py` — I/O matrix and mutation tests for Story 33.1
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md` — surface reconcile event

Review: two verification-gap patches applied (ledger block span aligned with marshal `_NEXT_HEADING_RE`; tests for `yes`/`1` truthies and path-shaped `source_spec`). Remaining blind-hunter items rejected as false, defer, or out of scope (live-tree integration, speed budget re-run, ledger/epics sync left to PR landing).

Follow-up review recommendation: false (patched counts: medium 0, high 0).

Verification: `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` passed; `pixi run -e pyforge-guild deferred-work-check` exit 0; `python scripts/spec_surface_reconcile.py` OK; followup unit tests 14 passed.

## Review Triage Log

### 2026-10-10 — Review pass
- verdicts: 4 findings — high 0, medium 0, low 0, false 2, maybe-false 0 (plus 2 patched verification-gap)
- findings:
  - `[false]` `[reject]` Live monorepo integration test for zero followup-review-uncarried — deferred-work-check already run on full tree in verification.
  - `[false]` `[reject]` Double spec scan performance — pre-existing deferred-work pattern; speed budget verified by full suite green.
  - `[patch]` `[patch]` Integer `1` / `yes` truthy untested — added parametrized orphan tests.
  - `[patch]` `[patch]` Path-shaped ledger `source_spec` untested — extended carry parametrization with `planning-artifacts/specs/...` shape.
  - `[false]` `[reject]` `_ledger_block_span` vs marshal — fixed to use `_NEXT_LEDGER_HEADING_RE` like marshal 66.2 (classified as patch during triage, applied in code).

## Criteria from v6 epics.md (Story 33.1)

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** FR-19, spec-pyforge-doctor DOCTOR-CAP-86 (extends DOCTOR-CAP-36) •
`spec-pyforge-marshal:MARSHL-CAP-275` • cross-project gate: marshal Story 66.2 must have landed first — the ledger key is minted
`blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local)
**difficulty:** low
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` (`_check_project_deferred_work`: a
`followup-review-uncarried` kind; `_deferred_work_message`: its message and remedy), tests under
`src/shared/packages/pyforge-doctor/tests/unit/` (`test_sources_chain_deferred_work.py`).
**Given** marshal Story 66.2 has backfilled every `done`-and-flagged tracked spec on `main`
**When** `pixi run -e pyforge-guild deferred-work-check` runs
**Then** it reports no `followup-review-uncarried` finding and exits 0
**And** a fixture project with one `done`-and-flagged spec and no carrying row reports exactly one FAIL naming the project
and the spec; a `dispatch-followup-review` or `review-budget-followup` row naming it clears it; a row under another
`origin:`, or in another project's ledger, does not; flag `false` / absent / `no` and status `in-review` report nothing;
`pixi run --frozen -e pyforge-doctor pyforge-doctor-test` green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-REQ-19` (FR-19). Restored `DOCTOR-REQ-19` on `archive-v6/epics.md` line 2585: Story 33.1's `FR/AD` line names `FR-19`.

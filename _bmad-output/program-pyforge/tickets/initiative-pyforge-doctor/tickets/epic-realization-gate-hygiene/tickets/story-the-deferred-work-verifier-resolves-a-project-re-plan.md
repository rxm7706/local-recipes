---
title: 'The deferred-work verifier resolves a project-relative `source_spec` from the project root'
type: bugfix
ticket: 5
created: '2026-09-10'
status: done
baseline_revision: '47afe2e983346381768071e644df772d171e14d3'
review_loop_iteration: 1
followup_review_recommended: false
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-09-02 mechanical re-verification pass stamped herald's
`DW-FU-15-1` as *"source_spec path absent at HEAD; no repo paths cited; ledger status
mapped to still-open,"* even though the file is genuinely present. `source_spec` is
recorded **relative to the project**
(`planning-artifacts/specs/spec-15-1-…md`), which resolves at
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-editable-decks-the-powerpoint-native-pipeline/tickets/story-template-parse-then-fill-produces-a-genuinely-ed-plan.md`
— but the verifier resolved it from the repo root instead, so it never found the
file and re-marked a resolvable, real entry as `still-open` **without ever reading
it**. This is a false-stamp class, not an isolated incident: any entry recorded with
a project-relative `source_spec` is vulnerable to it.

**Approach:** Make the resolver try the project root before declaring a path absent.
Every entry using the project-relative `source_spec` form then resolves correctly. An
entry is never re-stamped `still-open` on the strength of a path the verifier merely
failed to find. A regression test pins the exact `DW-FU-15-1` case. The verdict text
distinguishes "spec absent" (genuinely missing) from "spec not located by this
resolver" (a resolver limitation), so the two failure classes stop reading as
identical.

## Boundaries & Constraints

**Always:**
- The resolver tries the project-relative root (the owning project's own directory,
  e.g. `_bmad-output/projects/<slug>/`) before concluding a `source_spec` path is
  absent.
- A regression test built from herald's `DW-FU-15-1` pins this exact behavior.
- The verdict text distinguishes "spec absent" from "spec not located by this
  resolver" — the two are different facts and must read differently.

**Never:**
- An entry is never re-stamped `still-open` on the strength of a path the verifier
  failed to find — a resolver miss is not evidence the spec is absent.
- The resolver does not silently keep resolving only from the repo root; the
  project-root fallback must be exercised, not just declared.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Project-relative `source_spec`, real regression case | herald `DW-FU-15-1`, `source_spec: planning-artifacts/specs/spec-15-1-…md` | Resolves at `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-editable-decks-the-powerpoint-native-pipeline/tickets/story-template-parse-then-fill-produces-a-genuinely-ed-plan.md`; verdict is not `still-open` on a false "absent" basis | n/a |
| Repo-root-relative `source_spec` (existing working case) | `source_spec` already resolves from repo root today | Continues to resolve exactly as before | n/a |
| Genuinely absent spec file | Neither project-root nor repo-root resolution finds the file | Verdict states "spec absent" | Named, distinct from resolver-miss wording |
| Path present only under project root | Any other entry sharing herald's project-relative recording convention | Resolves correctly via the new project-root-first resolution | n/a |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/` — the deferred-work verification/sweep modules that resolve `source_spec`.
- `scripts/` — the sweep's CLI entrypoint, if `source_spec` resolution lives there rather than in the package.
- `src/shared/packages/pyforge-doctor/tests/unit/` — new regression test built from herald's `DW-FU-15-1`.

## Tasks & Acceptance

**Execution:**
- `fix` — update the `source_spec` resolver to try the project root (the owning project's `_bmad-output/projects/<slug>/` directory) before declaring a path absent.
- `fix` — separate the "spec absent" verdict text from "spec not located by this resolver" so the two are distinguishable.
- `feature` — add a regression fixture/test built from herald's `DW-FU-15-1` pinning the correct resolution and verdict.

**Acceptance Criteria:**
- Given the 2026-09-02 mechanical re-verification stamped herald's `DW-FU-15-1` as "source_spec path absent at HEAD" while the file is present at its project-relative path, when the resolver tries the project root before declaring a path absent, then every entry using the project-relative `source_spec` form resolves.
- An entry is never re-stamped `still-open` on the strength of a path the verifier failed to find.
- A regression test over `DW-FU-15-1` pins the behavior.
- The verdict text distinguishes "spec absent" from "spec not located by this resolver."

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: full suite green

## Spec Change Log

- 2026-09-10: added the missing `## Verification` -> `**Commands:**` section before dispatch. Its absence makes `core.gate.check_spec_binding` (marshal Story 2.7, MRS-GATE-010) unconditionally refuse dispatch verification for any spec authored this way -- confirmed live against `spec-21-13`'s own dispatch run, and again against `spec-21-14`'s.

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 2 findings — high 0, medium 0, low 1, false 1, maybe-false 0
- findings:
  - `[low]` `[reject]` No committed mechanical re-verification script consumes the new helpers yet — the 2026-09-02 fleet refresh was operator/ad-hoc; Story 21.5's contract is the resolver + distinct verdict phrases + regression test, which land in `chain.py` for future sweep callers.
  - `[false]` `[reject]` Project-root is tried only after repo-root, not before — spec requires repo-root-relative paths to keep working and project-root fallback before declaring absent; order matches both constraints.

## Auto Run Result

- **Summary:** Added `resolve_source_spec` to `chain.py` with repo-root-first then project-root fallback, distinct verdict phrases (`spec absent at HEAD` vs `spec not located by this resolver`), and `source_spec_mechanical_still_open_eligible` so resolver misses never alone justify a `still-open` stamp.
- **Files changed:**
  - `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` — Story 21.5 resolver + verdict helpers
  - `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py` — I/O matrix + herald `DW-FU-15-1` regression
  - `spec-21-5-…md` — status / review metadata
- **Review:** 0 patches, 0 deferrals; 2 rejected (see triage log).
- **Follow-up review recommended:** false
- **Verification:** `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — full suite green (824 tests).
- **Residual risks:** A future mechanical re-verification entrypoint must call `source_spec_mechanical_still_open_eligible` before mapping ledger status; no script ships in this story.

## Criteria from v6 epics.md (Story 21.5)

**Type:** bug • **Effort:** S • **Deps:** — • **FR/AD:** spec-deferred-work-resolution-sweep CAP-3/CAP-4 • batch § 2.4 D5 (HIGH) • herald-E3
**Surface:** the `source_spec` resolution in doctor's deferred-work verification path (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/` sweep modules and their `scripts/` entrypoint), `tests/unit/`, a regression fixture built from herald's `DW-FU-15-1`
**Given** the 2026-09-02 mechanical re-verification stamped herald's `DW-FU-15-1` *"source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open"* while the file is present — `source_spec` is recorded **relative to the project** (`planning-artifacts/specs/spec-15-1-…md`) and resolves at `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-editable-decks-the-powerpoint-native-pipeline/tickets/story-template-parse-then-fill-produces-a-genuinely-ed-plan.md`, but the verifier resolved it from the repo root **When** the resolver tries the project root before declaring a path absent **Then** every entry using the project-relative `source_spec` form resolves, an entry is never re-stamped `still-open` on the strength of a path the verifier failed to find, a regression test over `DW-FU-15-1` pins the behaviour, and the verdict text distinguishes "spec absent" from "spec not located by this resolver" — this is the false-stamp class that re-marks resolvable entries open **without reading them**

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-28`. Restored `DOCTOR-CAP-28` on `archive-v6/epics.md` line 1691: Story 21.5's `FR/AD` line names it through `docs/foundry/capability-id-map.yaml` (`cited_as` of `DOCTOR-CAP-28`).

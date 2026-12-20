---
title: "Ticket trace fails a pull request once its count is zero"
type: feature
flag-exempt: detector-or-gate
ticket: 3
status: done
created: '2026-12-19'
story: 84-3-ticket-trace-fails-a-pull-request-once-its-count-is-zero
spec: spec-pyforge-doctor
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py
  - scripts/detectors.py
  - .github/workflows/detectors.yml
  - docs/dreams/pyforge-steward.md
---

# Plan: ticket trace fails a pull request once its count is zero (Story 84.3, DOCTOR-CAP-107)

## Intent

**Problem:** doctor's `ticket-trace` source (doctor Story 83.11, DOCTOR-CAP-105) merged advisory: each class of gap is a
WARN, each gap is counted against `data/ticket-trace-baseline.json`, and the source is neither a row of `detectors-ci` nor
a blocking step. Ruling (au) of 2026-12-07 ('After the merge; gates flip when clean') and the requirement
`DOCTOR-CAP-107` (`DOCTOR-REQ-40`) make it a gate once the rewrite of converted history has brought its count to zero,
and `STEWRD-CAP-200` says it starts failing a pull request in the doctor Story that follows the last count reaching zero,
with nothing exempted or baselined.

**Approach:**

- **The source fails.** Each class's finding (`ticket-trace-<class>`) and `ticket-trace-undeclared` become FAIL instead
  of WARN; the OK row stays the one row for an initiative with no gap. The `ticket-trace-new-gap` finding, the baseline
  file and everything that reads it (`load_baseline`, `closed_rows`, `BaselineUnreadable`) are retired together, since
  nothing may be baselined once the count is zero.
- **The blocking option.** `--fail-unevaluable`, which `hunk-survival` already takes, is valid for `ticket-trace` as well:
  the `-unavailable` and `-unevaluable` WARNs (a script that is absent, exits non-zero or prints no JSON; a store that
  cannot be read) and `degrade_on_exception`'s WARN become FAIL under it and stay WARN without it. One helper in
  `sources/__init__.py` does the conversion for both new users.
- **The wiring.** `scripts/detectors.py` gains the `ticket-trace` row of `_DOCTOR_SOURCE_TASKS` (so `detectors-ci` runs
  it; it is not advisory), `.github/workflows/detectors.yml` gains the blocking step after the advisory sweep, and the
  `ticket-trace-check` task's description loses its 'advisory' wording.
- **Tests first,** each shown red: the gating cases of the story's `verify`, on kit-built fixtures and a fake script
  (no dependence on this repository's counts).

## Boundaries & Constraints

**Always:** the exit domain `{0, 2, 130}`; the source reads Doctor's checkout copy of the script; the findings'
evidence keys other than the baseline's stay as they are; `ticket-trace` joins `detectors-ci` as a row and a blocking
step, never `doctor check`'s default set or `monitor --fleet`'s axes.

**Never:** a baseline, an exemption or an advisory flag for a gap of the real tree (`_ADVISORY_SOURCES` gains no entry);
a change to `tickets.py`; a change to the trace's rules; a requirement line other than the ones named in Result; an
archive copy; a Dream; another lane's Stories or plans.

## Acceptance Criteria

The story file's requirement clauses (`story-ticket-trace-fails-a-pull-request-once-its-count-is-zero.md`, section Requirements) are the criteria; this plan does not restate them.
Each is checked under Verification and its evidence is in Result.

- The count is not zero on this branch: the other stations' rewrite lanes have not merged into the integration branch. The
  source and `detectors-ci` therefore FAIL on the real tree here, as the lead expects; the branch is held from `main`
  until the eighteen rewrite Stories are `done` and the count reads zero (Story Notes, Decision of 2026-12-19).

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace` and `pixi run --frozen -e pyforge-guild ticket-trace-check`
  read the counts in Result; `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` and `pixi run --frozen -e pyforge-guild lint-types` exit 0.
- `python -m pyforge.doctor.sources ticket-trace --json` exits 2 on a scratch copy of the tree with one planted gap and, with `--fail-unevaluable`, 2 on a script that prints no JSON.
- `git diff 8c2c7e857b -- _bmad/method/scripts` shows no change to `tickets.py`.

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.3 (spec-pyforge-steward:STEWRD-CAP-200, the trace rows the doctor rewrite lane left): the entry covers `DOCTOR-CAP-107` and `DOCTOR-REQ-40` (FR-40). Restored `DOCTOR-REQ-40` on `archive-v6/epics.md` line 5125: Story 84.3's `FR/AD` line names `spec-pyforge-doctor CAP-107 (minted 2026-12-07; FR-40)`; the Story and Story 84.4 are the two entries that realize it, and the doctor rewrite lane's Story 84.2 plan lists the three rows it left for this lane.

## Result

**Lane base `8c2c7e857b` (the integration branch's head), read 2026-12-19.** Story 3 of Epic 84, on lane branch `v7c-gates`.

**Starting count by initiative and class** (`pixi run --frozen -e pyforge-guild ticket-trace-check`, exit 0, every finding a WARN): 1196 gaps. doctor 3 (uncovered 1, plan-missing-id 2); guild 30 (uncovered 30); herald 144 (uncovered 89, epic-uncovered 5, plan-missing-id 5, plan-missing-context 8, undeclared-after 34, order-conflict 3); marshal 618 (uncovered 463, epic-uncovered 6, plan-missing-id 11, undeclared-after 126, order-conflict 12); steward 401 (uncovered 113, epic-uncovered 20, plan-missing-id 71, undeclared-after 184, order-conflict 13); atlas, mason, scribe and warden 0 (OK rows).

**Trace rows closed first** (the rows Story 84.2's plan left for this lane): `DOCTOR-REQ-40` was the one uncovered id and `84.3` and `84.4` the two plans missing `DOCTOR-CAP-107`. Epic 84's `covers` (the initiative's `tickets.toml`, the epic file's `covers:` and its `## Requirements`) and entries 3 and 4's `covers` gain `DOCTOR-REQ-40`, each plan names `DOCTOR-CAP-107` and `DOCTOR-REQ-40` and carries a `## Covers (v7 ids)` section; `tickets.py trace` on doctor reads clean with 147 ids declared, and `tickets.py status` reports no `undeclared_after`, `unpinned_after` or `order_conflict`.

**Red first** (commit `0df9c9f896`, before any source edit; `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py "…/test_sources_hunk_survival_counts.py::test_row_fail_unevaluable_is_refused_for_another_source" -q`): exit 1, 28 failed and 22 passed, 16 of the failures this Story's (a class of gap and `ticket-trace-undeclared` read WARN, not FAIL; `gather` took no `unevaluable_fails`; the dispatcher exited 0 on a gap; a report that is not JSON gave no FAIL under the option; the source still held its baseline functions). The wiring cases, same commit: `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_detectors_doctor_sources.py tests/scripts/test_detectors_blocking_steps.py -k "two_gates or gate_step or planted or green_on_this_branch"` exit 1, 8 failed and 3 passed (the `ticket-trace` row and step missing, the planted-gap step command absent). Found after the source edits and shown red by restoring the old files: the gate pin in `test_public_contract.py` (3 tests; `scripts/detectors.py` at the red commit: exit 1, 3 failed) and the fleet probe's tests (`scripts/fleet_picture.py` at the red commit: exit 1, 4 failed).

**After this Story, on the real tree** (`python -m pyforge.doctor.sources ticket-trace --json --fail-unevaluable`, exit 2): 1193 gaps. doctor 0 (OK row); guild 30; herald 144; marshal 618; steward 401, each count the one above for that initiative (the Story changes no count outside doctor's three). The gate fails the pull request that would carry them: expected, and the reason the branch is held. **Not met on this branch:** 'the count is zero over the nine initiatives' and 'each of the eighteen rewrite Stories `done`'; both are the lead's to verify after the other lanes merge (`python -m pyforge.doctor.sources ticket-trace --json` exits 0 and `detectors-ci` exits 0 then).

**Wiring changed** (the Story's surface; `detectors-ci` is `scripts/detectors.py --scope repo`):

- `scripts/detectors.py`: `_DOCTOR_SOURCE_TASKS` gains `("ticket-trace", "ticket-trace-check")` and `("spec-lint", "spec-lint-check")`; neither is in `_ADVISORY_SOURCES`.
- `.github/workflows/detectors.yml`: two blocking steps after the `burn-down-audit` step and before the preflight-receipt step, each `${{ steps.py.outputs.cmd }} -m pyforge.doctor.sources <source> --fail-unevaluable`, no `if:`, no `continue-on-error`, no `|| true`; the header comment names them beside its four scoped exceptions (it keeps its `WITH FOUR SCOPED EXCEPTIONS` pin, which steward's `test_detectors_blocking_steps.py` reads).
- `pixi.toml`: the descriptions of `ticket-trace-check` and `spec-lint-check` (no `cmd` changes). `environment.yaml` needs no regeneration: `pixi project export conda-environment -e build` is byte-identical to the tracked file after the change (a description-only edit moves no dependency; the rule of `docs/reference/agent-instruction-notes.md` step 2 is met).
- `docs/how-to/pixi-tasks.md` and `docs/reference/detectors.md` regenerated (`docs-pixi-tasks`, `docs-detectors`; `docs-github-workflows` unchanged); `docs/how-to/run-and-understand-detectors.md`, and doctor's `contract.md` (the `--fail-unevaluable` row, the two source rows, the check-code list, the inputs and exception-root rows) edited by hand.
- `scripts/fleet_picture.py`'s `ticket_trace_attention` probe read WARNs from `ticket-trace --json` with `check=True`; the gate's exit 2 would have raised it into `could not check the ticket trace`, so it now reads exit 0 and 2, counts FAIL and WARN rows, and drops the baseline wording; `tests/scripts/test_fleet_picture_ticket_trace.py` follows.

**Decisions and assumptions of the build (the Story Notes hold the first two):**

- The FAIL keeps the check code the finding had: `ticket-trace-<class>`, `ticket-trace-undeclared`, `spec-lint-findings`. `DOCTOR-CAP-107`'s companion text named `ticket-trace-gap` and `spec-lint-finding`, codes no source ever reported; its sentence now names the real ones (memlog decision; the reading is this plan's, not the operator's words). A rename would have broken the contract table, the fleet probe and the docs.
- `--fail-unevaluable` is reused for the two gates: it fails each WARN that `models.is_gather_failure` reads as a gather that did not complete (`-unavailable`, `-unevaluable`, `degrade_on_exception`'s), through one helper, `sources.fail_unevaluable` (public in `sources.__all__`; `test_sources_registry.py::test_fail_unevaluable_is_public_and_fails_only_a_warn_that_is_a_gather_failure` pins that an ordinary WARN, an OK row and a FAIL come back unchanged: red first, exit 1 before the `__all__` entry, and exit 1 against a planted mutant that converts every WARN). `hunk-survival` keeps its own inline conversion.
- `__main__.py`'s edits keep `def main` on line 312, because the compiled doctor skill pins an AST anchor there (`test_skf_domain_skill.py`); nothing in `.agents/skills/` changed.
- `ticket-trace`'s baseline (`data/ticket-trace-baseline.json`, 170 rows at the base; its doctor rows already closed by Story 84.2), `load_baseline`, `closed_rows`, `BaselineUnreadable`, `gaps`, `TraceUnavailable` and the `ticket-trace-new-gap` finding are deleted together: `gaps` and `TraceUnavailable` had no caller left but the baseline's own test.

**Capability and requirement lines the Story amends (each decision on `initiative-pyforge-doctor/.memlog.md` first):** `DOCTOR-CAP-105` and `DOCTOR-CAP-106` ('as warnings' and 'gating nothing' become 'as failures'), `DOCTOR-REQ-38` and `DOCTOR-REQ-39` (their requirement lines); the same four lines in Epic 83's `## Requirements`, and the `DOCTOR-CAP-105` and `DOCTOR-CAP-106` lines in Epic 84's (Epic 84 holds `DOCTOR-CAP-105`, `-106`, `-107` and `DOCTOR-REQ-40`, not `-38` or `-39`); the capabilities companion's `DOCTOR-CAP-105`, `DOCTOR-CAP-106` and `DOCTOR-CAP-107` sections (their rules now say FAIL, no baseline, a row of `detectors-ci` and a blocking step); the PRD's `FR-38` and `FR-39` (heading and a dated amendment paragraph, plus a `## Currency reconciliation — 2026-12-19` section); `DOCTOR-CAP-106`'s heading in `docs/foundry/capability-id-map.yaml` and, through `steward cutover plan --regenerate`, in `docs/foundry/capability-ledger.yaml` (its row heading, `updated` and `source_sha`: three changed lines). `DW-doctor-83-11-5`'s resolution line in doctor's deferred-work ledger cited the advisory pin this Story replaced (`hunk-survival-citation` reddened on it); its line now cites the gate pin (obsolete, path:line evidence read 2026-12-19). No id is minted or renumbered: `tickets.py trace` declares the same 147 ids before and after.

**The eighteen rewrite Stories, read 2026-12-19 on the lane's base** (`tickets.py status <initiative>`; none reads `done`, which is the lead's mark after each review and merge):

| Station | Stories | Status on this branch |
| --- | --- | --- |
| doctor | 84.1, 84.2 | built, built |
| scribe | 45.1, 45.2 | built, built |
| atlas | 58.1, 58.2 | built, built |
| mason | 52.1, 52.2 | built, built |
| warden | 39.1, 39.2 | built, built |
| marshal | 140.1, 140.2 | draft, draft (lane unmerged) |
| herald | 75.1, 75.2 | draft, draft (lane unmerged) |
| steward (initiative and guild) | 166.1, 166.2, 166.3, 166.4 | draft, draft, draft, draft (lane unmerged) |

The Story's stop clause (a count above zero, or a rewrite Story not `done`, changes nothing) therefore holds on this branch. The lead's instruction for this lane
builds the gate first (Story Notes, Decision of 2026-12-19); the branch is held from `main` until the count reads zero and the eighteen read `done`.

**Checks at the lane's head (exit code of each command, none read through a pipe):**

| Check | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 (3309 passed) |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` | 0 (1630 passed, then 4 passed; the speed-budget test green) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_detectors_doctor_sources.py tests/scripts/test_detectors_blocking_steps.py tests/scripts/test_fleet_picture_ticket_trace.py -k "two_gates or gate_step or planted or fleet or test_doctor_source"` | 0 (28 passed) |
| `chain-currency-sweep-check -- --project pyforge-doctor`, `memlog-fidelity-check`, `v6-planning-path-check`, `capability-ledger-check`, `fr-without-cap-check` | 0 each |
| scribe `test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `spec_lint.py --fail-on-findings` over doctor's ticket files and the two story files | 0 |
| `python -m pyforge.doctor.sources ticket-trace --json --fail-unevaluable` and `spec-lint --json --fail-unevaluable` on the real tree | 2 and 2 (expected until every lane has merged; counts above) |
| `detectors-ci` on the branch | 1: `ticket-trace` and `spec-lint` FINDINGS (expected), plus rows this Story does not own (listed in the lane's REPORT) |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_step_is_green_on_this_branch[ticket-trace]` and `[spec-lint]` | red here, by design: they run each blocking step on the whole tree and pass once the count is zero |

**Plans touched that carry no `baseline_revision`:** this Story's own two plans, which had none (none written or inferred). No other plan's `status` or `baseline_revision` changed.

**Paths touched outside this Story's `surface:`** (the review's L5; each is needed by the change, and the lead's Surface reconcile line for `doctor/pyforge-doctor` names them):

- Doctor code and tests no Story's surface lists: `sources/__init__.py` (the `fail_unevaluable` helper, its `__all__` entry, the two REGISTRY comments), `models.py` (the two `Source` enum comments), `tests/unit/test_sources_registry.py` (the helper's test), `tests/unit/test_sources_hunk_survival_counts.py` (the refusal message of `--fail-unevaluable` names three sources), `tests/meta/test_public_contract.py` (the gate pin replacing the advisory pin), each under `src/shared/packages/pyforge-doctor/` (`src/pyforge/doctor/` or `tests/`).
- `scripts/fleet_picture.py` (the ATTENTION probe), and under `tests/scripts/`: `test_detectors_blocking_steps.py`, `test_detectors_doctor_sources.py`, `test_fleet_picture_ticket_trace.py`.
- Docs: `docs/how-to/pixi-tasks.md` and `docs/reference/detectors.md` (generated), `docs/how-to/run-and-understand-detectors.md`; `docs/foundry/capability-id-map.yaml` and `docs/foundry/capability-ledger.yaml` (`DOCTOR-CAP-106`'s heading).
- Planning, under `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/`: `.memlog.md`, `initiative-pyforge-doctor.md`, `deferred-work-ledger.md` (the one `DW-doctor-83-11-5` line), `capabilities-pyforge-doctor/capabilities-pyforge-doctor.md`, the PRD, `tickets/tickets.toml`, Epic 83's and Epic 84's epic files and Epic 84's `tickets/tickets.toml`, and the two Stories' own story files and plans.
- Story 84.4's surface, not this Story's: `sources/spec_lint.py` and `tests/unit/test_sources_spec_lint.py`, changed in the same commits.

**Never changed:** `_bmad/method/scripts/` (`git diff 8c2c7e857b -- _bmad` is empty), any archive copy, any Dream, `scripts/.spec-surface-baseline.json` (the deleted baseline file's path still stands in it; the lead's scoped stamp removes it), another lane's Stories or plans.

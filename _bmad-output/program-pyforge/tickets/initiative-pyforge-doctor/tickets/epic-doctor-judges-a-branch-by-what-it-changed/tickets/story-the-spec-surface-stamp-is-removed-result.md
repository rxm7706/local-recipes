---
title: "the spec-surface stamp is removed"
ticket: "1"
status: built
interactive: false
review: none
baseline_revision: "b75194f106363fd70b848bcfc8f10ac51ef8c028"
---

# the spec-surface stamp is removed — result

DOCTOR-CAP-122. The three requirement lines are a stamp-write gate. WHILE `pyforge.doctor.narrowed_docs_checks` is on, that gate also drops the `drift` FAIL, because a skipped stamp cannot clear it. WHILE the flag is off, the read-only verdict still FAILs unstamped drift.

## Reading

`detectors-ci`'s `spec-surface` row is the read-only verdict, not the stamp.

- `scripts/detectors.py:444` registers `("spec-surface", "spec-surface-check")`.
- `pixi.toml:1673-1675` runs that task as `python -m pyforge.doctor.sources spec-surface`.
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1698` leaves `--write-baseline` unported. `gather_spec_surface` at `:2562` is read-only judgement.
- `scripts/spec_surface_check.py:1-16` is the mutation-only residual that writes `scripts/.spec-surface-baseline.json`.

WHILE `pyforge.doctor.narrowed_docs_checks` is on, that stamp writes nothing, a landing does not call it, and `_gather_spec_surface` drops `drift` findings at `chain.py:2633-2637`. A later governed-file change can pass `spec-surface-check` without a stamp. Coverage findings such as `ungoverned` still FAIL.

WHILE the flag is off, or the flag cannot be read (`read_boolean` default False), the stamp still runs and unstamped drift still FAILs (`chain.py:2244-2255`).

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-122 stamp | `scripts/detectors.py:444` keeps the verdict row; `scripts/spec_surface_check.py:543-557` skips the write while the flag is on | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:68` plants a stamp call, then runs `detectors._doctor_source_row("spec-surface", ...)` | On `b75194f10` the plant test already passed (exit 0, 1 passed in 126.89s): detectors-ci never called the stamp. After the send-back, the stamp-removed module plus the two-state flag test: exit 0, 8 passed |
| DOCTOR-CAP-122 land | `scripts/spec_surface_check.py:543-557`; landing skip `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:536-537` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:98` | Red on `b75194f10` before the stamp skip: exit 1, baseline bytes changed, stdout `baseline stamped: ... doctor/foo`. Green after: exit 0 |
| DOCTOR-CAP-122 flag | same stamp skip; fallback is `read_boolean(..., default=False)` at `narrowed_docs_checks.py:12` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:113`; `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py:19` | Flag-off test already green on `b75194f10` (exit 0): the stamp still writes. After the send-back: exit 0 |
| Later governed-file change | `chain.py:2633-2637` drops `drift` WHILE the flag is on | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:128`; `:149`; package half `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:285` | On `ddae51ea5` with the flag on, a trailing newline on `docs/how-to/reconcile-spec-surface.md` made `spec-surface-check` exit 2. After the fix the same plant exits 0, and `--write-baseline` still exits 0 with the baseline untouched |
| Flag-off drift | `chain.py:2244-2255` still emits `drift` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:179`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:258` | Flag-off test green on `ddae51ea5` before the fix (exit 0) and after (exit 0): unstamped drift still exits 2 |
| Flag inventory | `src/platform/config/flags.json:1788-1801`; overlays `src/platform/config/flag-overlays.json:122`, `:261`, `:400`; contract `contract.md:175` | `src/shared/packages/pyforge-core/tests/unit/test_flags.py`; `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py` | core flags 4 passed, exit 0. The two-state test names the key with `flag_states` |
| Must not change `_bmad/method/scripts/tickets.py` | no edit | `git diff --name-only -- _bmad/method/scripts/tickets.py` | empty |

### Red runs

- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py::test_a_landing_stamp_writes_no_stamp_file_when_the_flag_is_on -q --tb=short` on `b75194f10`: exit 1, 1 failed. Baseline bytes changed.
- The plant test and the flag-off test on the same revision: each exit 0. The plant test records that detectors-ci already ran no stamp. The flag-off test records the fallback.
- Send-back on `ddae51ea5`, before the drift skip: `test_a_later_governed_file_change_passes_spec_surface_check_when_the_flag_is_on` exit 1, `assert 2 == 0`, stdout `drift: fail -- doctor/foo: pkg/mod.py`. `test_two_governed_files_under_one_spec_pass_without_a_stamp_when_the_flag_is_on` exit 1, `assert 2 == 0`. `test_unstamped_drift_still_fails_spec_surface_check_when_the_flag_is_off` exit 0.

### Green runs

- The six tests in `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py` plus `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py`: exit 0, 8 passed.
- `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py` and `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py`: exit 0, 78 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3740 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1811 passed then 4 passed.
- Steward `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`: exit 0, 72 passed.
- `pixi run -e pyforge-guild detectors-ci` on the dirty send-back tree: exit 0. `spec-surface` pass. `docs-currency` pass. `flag_gate_check` pass. This session does not stamp.

## Review

Build session; `review: none`. Independent review is a later session.

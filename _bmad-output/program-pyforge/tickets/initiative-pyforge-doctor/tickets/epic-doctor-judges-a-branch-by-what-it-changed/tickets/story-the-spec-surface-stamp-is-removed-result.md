---
title: "the spec-surface stamp is removed"
ticket: "1"
status: built
interactive: false
review: none
baseline_revision: "b75194f106363fd70b848bcfc8f10ac51ef8c028"
---

# the spec-surface stamp is removed — result

DOCTOR-CAP-122. The three requirement lines are a stamp-write gate. They do not delete the read-only spec-surface verdict.

## Reading

`detectors-ci`'s `spec-surface` row is the read-only verdict, not the stamp.

- `scripts/detectors.py:444` registers `("spec-surface", "spec-surface-check")`.
- `pixi.toml:1673-1675` runs that task as `python -m pyforge.doctor.sources spec-surface`.
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1697` leaves `--write-baseline` unported. `gather_spec_surface` at `:2561-2567` is read-only judgement.
- `scripts/spec_surface_check.py:1-16` is the mutation-only residual that writes `scripts/.spec-surface-baseline.json`.

WHILE `pyforge.doctor.narrowed_docs_checks` is on, that stamp writes nothing, and a landing does not call it. WHILE the flag is off, or the flag cannot be read (`read_boolean` default False), the stamp still runs.

The verdict still FAILs unstamped drift (`chain.py:2244-2255`). This Story does not skip that check.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-122 stamp | `scripts/detectors.py:444` keeps the verdict row; `scripts/spec_surface_check.py:543-557` skips the write while the flag is on | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:54` plants a stamp call, then runs `detectors._doctor_source_row("spec-surface", ...)` | On `b75194f10` the plant test already passed (exit 0, 1 passed in 126.89s): detectors-ci never called the stamp. After the change, the same test plus the two siblings: exit 0, 5 passed |
| DOCTOR-CAP-122 land | `scripts/spec_surface_check.py:543-557`; landing skip `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:536-537` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:84` | Red on `b75194f10` before the stamp skip: exit 1, baseline bytes changed, stdout `baseline stamped: ... doctor/foo`. Green after: exit 0 |
| DOCTOR-CAP-122 flag | same stamp skip; fallback is `read_boolean(..., default=False)` at `narrowed_docs_checks.py:12` | `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py:99`; `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py:19` | Flag-off test already green on `b75194f10` (exit 0): the stamp still writes. After the change: exit 0 |
| Flag inventory | `src/platform/config/flags.json:1788-1801`; overlays `src/platform/config/flag-overlays.json:122`, `:261`, `:400`; contract `contract.md:175` | `src/shared/packages/pyforge-core/tests/unit/test_flags.py`; `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py` | core flags 4 passed, exit 0. The two-state test names the key with `flag_states` |
| Must not change `_bmad/method/scripts/tickets.py` | no edit | `git diff --name-only -- _bmad/method/scripts/tickets.py` | empty |

### Red runs

- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py::test_a_landing_stamp_writes_no_stamp_file_when_the_flag_is_on -q --tb=short` on `b75194f10`: exit 1, 1 failed. Baseline bytes changed.
- The plant test and the flag-off test on the same revision: each exit 0. The plant test records that detectors-ci already ran no stamp. The flag-off test records the fallback.

### Green runs

- The three tests in `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py` plus `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py`: exit 0, 5 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 3739 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0, 1808 passed then 4 passed.
- Steward `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`: exit 0, 72 passed.
- `pixi run -e pyforge-guild detectors-ci` after the first commit: exit 1. FINDINGS: `flag_gate_check` (short test names in this result), `spec-surface` drift, `docs-currency` on `docs/how-to/reconcile-spec-surface.md`.
- After the how-to re-verify and the path names in this result: `flag_gate_check` pass, `docs-currency` pass, `ticket-trace` pass. `pixi run -e pyforge-guild detectors-ci` after that commit: exit 1. The remaining FINDINGS row is `spec-surface` drift on files this Story changed. This session does not stamp. The lead stamps and writes the memlog Surface reconcile lines.

## Review

Build session; `review: none`. Independent review is a later session.

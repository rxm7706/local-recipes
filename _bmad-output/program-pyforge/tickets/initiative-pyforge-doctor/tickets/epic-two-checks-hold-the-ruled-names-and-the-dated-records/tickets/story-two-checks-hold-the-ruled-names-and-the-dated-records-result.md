---
title: "two checks hold the ruled names and the dated records"
ticket: 1
status: built
baseline_revision: "720f2c1dd401e0c4f86af673b9698e51c9f801eb"
---

# 91.1 result

DOCTOR-CAP-117 and DOCTOR-CAP-118. The two checks were built on branch `canonical-names` before this Story was minted. The operator ruled "Add the Story" on 2026-12-26.

`T/` is `tests/scripts/`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-117: a ruled-out name is named | `scripts/canonical_names_check.py:250` the scan, `:268` the entry point | `T/test_canonical_names_check.py`; `python scripts/canonical_names_check.py` | 2026-12-26: passed; `canonical-names-check: ok` on this tree |
| DOCTOR-CAP-117: what it cannot judge exits 2 | `scripts/canonical_names_check.py:56`, `:295` | `T/test_canonical_names_check.py:415` and `:426` | passed |
| DOCTOR-CAP-118: a record that leaves is named | `scripts/record_loss_check.py:103`, `:135` | `T/test_record_loss_check.py:76` and `:85` | passed |
| DOCTOR-CAP-118: `--strict` names a reworded line | `scripts/record_loss_check.py:78` | `T/test_record_loss_check.py:92`; `python scripts/record_loss_check.py --strict` | passed; `record-loss-check: ok` on this tree |
| DOCTOR-CAP-118: the same record list as the name check | `scripts/record_loss_check.py:23` | `T/test_record_loss_check.py:144` | before the list was widened: 7 globs unheld, the test failed; after: passed |
| DOCTOR-CAP-118: an unresolvable base exits 2 | `scripts/record_loss_check.py:34`, `:182` | `T/test_record_loss_check.py:105` | passed |

Both test files together: 42 passed.

What is not shown: apart from the record-list test, no run of a test before its code is recorded. The gate runs `record-loss-check` without `--strict`, so a reworded record line passes it.

## Review

Not reviewed. A session other than the one that built the checks reviews this Story.

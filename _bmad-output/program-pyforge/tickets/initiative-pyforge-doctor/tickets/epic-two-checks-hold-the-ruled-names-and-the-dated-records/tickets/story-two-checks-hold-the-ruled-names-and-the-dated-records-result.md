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
| DOCTOR-CAP-117: a ruled-out name is named | `scripts/canonical_names_check.py:267` the scan, `:285` the entry point | `T/test_canonical_names_check.py`; `python scripts/canonical_names_check.py` | 2026-12-26: passed; `canonical-names-check: ok` on this tree |
| DOCTOR-CAP-117: what it cannot judge exits 2 | `scripts/canonical_names_check.py:57`, `:141`, `:204`, `:310` | `T/test_canonical_names_check.py:415`, `:426`, `:440`, `:463`, `:471` | passed |
| DOCTOR-CAP-118: a record that leaves is named | `scripts/record_loss_check.py:119`, `:151` | `T/test_record_loss_check.py:76`, `:85`, `:169`, `:178`, `:184`, `:192`, `:281` | passed |
| DOCTOR-CAP-118: `--strict` names each reworded line | `scripts/record_loss_check.py:93` | `T/test_record_loss_check.py:92`, `:199`, `:226`; `python scripts/record_loss_check.py --strict` | passed; `record-loss-check: ok` on this tree |
| DOCTOR-CAP-118: the same record list as the name check | `scripts/record_loss_check.py:26`, `:83` | `T/test_record_loss_check.py:144`, `:241`, `:248` | passed |
| DOCTOR-CAP-118: a base that is no commit exits 2 | `scripts/record_loss_check.py:55`, `:209` | `T/test_record_loss_check.py:105`, `:211` | passed |

Both test files together: 74 passed.

What is not shown: the gate runs `record-loss-check` without `--strict`. A reworded record line passes it, and so does
a removed line of a record that is no memlog, deferral ledger or Dream and is not emptied.

## Review

First review, 2026-12-26, by a session that did not build the checks: **FAIL**, four clauses not met. It found that
an unreadable tracked file passed the name check or crashed it; that the record check passed a record replaced by a
link or moved out of the records, a removed `###` Dream section, and a path or an option given as the base; that
`--strict` named one line and not each; and that some behaviour had no test. Each was reproduced by a test that failed
(21 cases) and then fixed. A second review by another session is owed.

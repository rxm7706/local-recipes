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

`N` is `scripts/canonical_names_check.py`, `R` is `scripts/record_loss_check.py`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-117: a ruled-out name is named | `N:273` the scan, `:291` the entry point | `T/test_canonical_names_check.py:507`; `python scripts/canonical_names_check.py` | 2026-12-26: passed; `canonical-names-check: ok` on this tree |
| DOCTOR-CAP-117: what it cannot judge exits 2 | `N:57`, `:127`, `:148`, `:210`, `:316` | `T/test_canonical_names_check.py:415`, `:426`, `:440`, `:463`, `:471`, `:500` | passed |
| DOCTOR-CAP-118: a record that leaves is named | `R:122`, `:172` | `T/test_record_loss_check.py:77`, `:86`, `:170`, `:179`, `:185`, `:193`, `:282`, `:315`, `:361` | passed |
| DOCTOR-CAP-118: `--strict` names each reworded line | `R:96` | `T/test_record_loss_check.py:93`, `:200`, `:227`; `python scripts/record_loss_check.py --strict` | passed; `record-loss-check: ok` on this tree |
| DOCTOR-CAP-118: what stays clean | `R:154` | `T/test_record_loss_check.py:63`, `:290`, `:305`, `:326`, `:338` | passed |
| DOCTOR-CAP-118: the same record list as the name check | `R:27`, `:86` | `T/test_record_loss_check.py:145`, `:116`, `:242`, `:249`, `:373` | passed |
| DOCTOR-CAP-118: what it cannot judge exits 2 | `R:58`, `:161`, `:231` | `T/test_record_loss_check.py:106`, `:212`, `:349` | passed |

Both test files together: 89 passed.

What is not shown: the gate runs `record-loss-check` without `--strict`. A reworded record line passes it, and so does
a removed line of a record that did not move, is no memlog and is not emptied: a body line of a deferral row or a Dream
section among them.

## Review

Both reviews, 2026-12-26, by one session that did not build the checks.

First review: **FAIL**, four clauses not met. An unreadable tracked file passed the name check or crashed it. The record
check passed a record replaced by a link or moved out of the records, a removed `###` Dream section, and a path or an
option given as the base. `--strict` named one line and not each. Some behaviour had no test.

Second review: **FAIL**. The first fix made the gate report a memlog entry gone after a Dream was renamed. A body line
of a deferral row or Dream section passed while this file said it did not. A record swapped for one like it passed as a
rename. A file name that is not UTF-8 and `exempt = [1]` crashed the name check.

Each case was reproduced by a test that failed, then fixed. A third review is owed.

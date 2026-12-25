---
title: "a marked import a later commit takes out undoes no fix"
ticket: 3
status: done
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py`; `RUN` is `.pixi/envs/pyforge-guild/bin/python -m pytest T -q -p no:cacheprovider`. The lead wrote this bug.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| DOCTOR-CAP-102: a marked import taken out later leaves the fix standing | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:318` | `RUN`: T `:409` and `:600`, cases `both-gone`, `one-of-two-back` and `a-short-line-gone` | exit 0 |
| DOCTOR-CAP-102: the old line back, or a pure addition gone, still reads as undone | the same | `RUN`: T `:422` and `:600`, the other four cases, and the test under it | exit 0 |
| DOCTOR-CAP-102: red before the change | | `RUN` with `-k 'marked or inert'`, the new tests on the old rule | exit 1, `3 failed, 5 passed` at `7ec88583`; `4 failed, 6 passed` with the cases added since the review |
| DOCTOR-CAP-102: the three test files of the source | | `T`, `test_sources_hunk_survival.py`, `test_sources_hunk_survival_citations.py` | exit 0, `104 passed`; 106 since the review |
| DOCTOR-CAP-102: the tree it was seen on | | `python -m pyforge.doctor.sources hunk-survival` at `3913e3cc` | exit 2 before, naming `DW-marshal-142-1-2`; exit 0 after |

### Not run or not verified

- Doctor's two whole suites were not run on this branch; the full gate runs them.
- The audited range of Stories 77.2 and 78.2 (`29ed526669..3bc0160e1d`) is not in this repository since its history was reset on 2026-12-20, so their counts were not measured again.
- A revert that spells the inert line in another way (an import name without its comma, two names replaced and one restored) passes, as it does for lines that say
  something. An import name that also stands elsewhere in the file still reads as back, so such a fix is still named.

## Review

2026-12-24, one independent review at `7ec88583`: the code sound and the detector made right, not only quiet, on 276,546 generated hunks and the hunks of the last 600 commits, in
which the new rule names nothing the old did not and two of 2,774 hunks differ. It failed on wording. Six texts were corrected as it asked, and the two cases it found no test
for, a short line and a telling line beside an inert one, were added and seen red on its two mutants. The reviewer did not read those corrections.

Verdict: closed by the lead under the operator's rule of 2026-12-24 for a review that fails on wording alone.

---
title: "a marked import a later commit takes out undoes no fix"
ticket: 3
status: in-review
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py`; `RUN` is `.pixi/envs/pyforge-guild/bin/python -m pytest T -q -p no:cacheprovider`. The lead wrote this bug.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| DOCTOR-CAP-102: a marked import taken out later leaves the fix standing | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:315` | `RUN`: T `:409` and `:591`, cases `both-gone` and `one-of-two-back` | exit 0 |
| DOCTOR-CAP-102: the old line back, or a pure addition gone, still reads as undone | the same | `RUN`: T `:422` and `:591`, the other four cases | exit 0 |
| DOCTOR-CAP-102: red before the change | | `RUN` with `-k 'marked or inert'`, the new tests on the old rule | exit 1, `3 failed, 5 passed` |
| DOCTOR-CAP-102: the three test files of the source | | `T`, `test_sources_hunk_survival.py`, `test_sources_hunk_survival_citations.py` | exit 0, `104 passed` |
| DOCTOR-CAP-102: the tree it was seen on | | `python -m pyforge.doctor.sources hunk-survival` at `3913e3cc` | exit 2 before, naming `DW-marshal-142-1-2`; exit 0 after |

### Not run or not verified

- Doctor's two whole suites were not run on this branch; the full gate runs them.
- The audited range of Stories 77.2 and 78.2 (`29ed526669..3bc0160e1d`) is not in this repository since its history was reset on 2026-12-20, so their counts were not measured again.

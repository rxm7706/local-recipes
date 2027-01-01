---
title: "the speed budget warns over five seconds and fails over ten"
ticket: 1
status: built
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 99.1 result

Covers `REQ-01`, `REQ-02`, `REQ-05`, `REQ-03` and `REQ-04`.

`J` is `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_speed_budget_judgment.py -q -p no:cacheprovider`.
`S` is `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py -q -p no:cacheprovider`.
`<scratch>` is `/home/rxm7706/.cache/pyforge-preflight-tmp/w4-99-1`. The baseline is `b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1`.

BUG-06 does not apply as a no-change close. At the baseline, `test_check_speed_budget.py` asserted `median_cpu < _BUDGET_SECONDS` with `_BUDGET_SECONDS = 5.0` (`git show b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1:src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` lines 74 and 157-161). A live median under 5 s is not proof that the test already warned over 5 s and failed over 10 s.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| BUG-01 pass | `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:116-117` | `J`, `test_median_at_most_five_seconds_passes_with_no_warning` (`test_speed_budget_judgment.py:23`) | exit 0; 4.90 s and 5.00 s return with empty stdout and stderr |
| BUG-02 warn | `test_check_speed_budget.py:119-123` | `J`, `test_median_over_five_and_at_most_ten_seconds_passes_and_warns` (`test_speed_budget_judgment.py:31`) | exit 0; 5.10 s and 10.00 s pass and print `WARN` twice |
| BUG-03 names | `test_check_speed_budget.py:88-97`, `:118-120` | `J`, `test_a_warning_names_the_median_cpu_and_the_five_runs` (`test_speed_budget_judgment.py:40`) | exit 0; the warning holds `5.10` and each of the five `cpu/wall` pairs |
| BUG-04 fail | `test_check_speed_budget.py:124` | `J`, `test_median_over_ten_seconds_fails` (`test_speed_budget_judgment.py:49`) | exit 0; 10.10 s raises `AssertionError` matching `10.10` |
| BUG-05 ci | `test_check_speed_budget.py:100-107`, `:121-122` | `J`, `test_a_warning_in_ci_writes_a_github_warning_annotation` (`test_speed_budget_judgment.py:55`) and `test_a_pass_in_ci_writes_no_github_warning_annotation` (`test_speed_budget_judgment.py:66`) | exit 0; with `GITHUB_ACTIONS=true` a warn writes `::warning` naming the median and the five runs; a pass writes no annotation |
| live measure kept | `test_check_speed_budget.py:169-205` | `S` | exit 0; `4 passed` — the live `doctor check` loop is still unmocked; line 205 calls `judge_speed_budget` after the five timed runs |
| how-to | `docs/how-to/run-and-read-pr-preflight.md:197` | read in this session | the page now says the test warns over five seconds and fails over ten |

### Red then green

Judgment tests first, against the baseline module (`J`, exit 2):

```
ImportError: cannot import name 'judge_speed_budget' from 'test_check_speed_budget'
ERROR src/shared/packages/pyforge-doctor/tests/unit/test_speed_budget_judgment.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.41s
```

The same tests against a scratch copy whose `judge_speed_budget` still hard-fails when the median is not under 5.0 s (`<scratch>/mutate_old_hard_fail.py`, exit 1):

```
FAILED ...::test_median_at_most_five_seconds_passes_with_no_warning
FAILED ...::test_median_over_five_and_at_most_ten_seconds_passes_and_warns
FAILED ...::test_a_warning_names_the_median_cpu_and_the_five_runs
FAILED ...::test_a_warning_in_ci_writes_a_github_warning_annotation
4 failed, 2 passed in 0.06s
```

The two that still pass on that old rule are the over-10 fail and the CI pass-with-no-annotation.

After the judgment landed (`J`, exit 0): `6 passed in 0.10s`.

### Gates

Exit codes are read from the command, never through a pipe. `TMPDIR` is `/home/rxm7706/.cache/pyforge-preflight-tmp`.

| Gate | Exit | Output |
|------|------|--------|
| `J` after the fix | 0 | `6 passed` |
| `S` | 0 | `4 passed in 18.19s` |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 | `3734 passed in 30.77s` |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` | 0 | `1803 passed in 100.53s`, then `4 passed in 21.54s` |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | `72 passed in 125.30s` |

### Not run or not verified

- A live median between 5 s and 10 s was not observed on this host; the warn band is proved by the judgment tests with made medians.
- GitHub Actions itself was not run; the annotation is proved by writing to `sys.__stdout__` under `GITHUB_ACTIONS=true`.
- `spec_surface_check.py`, a memlog line, `tickets.py mark`, a push and a PR were not run, as the lane brief says.
- `pixi.toml` task descriptions still name a 5 s speed-budget test; that names the live module, and the ticket's fail-claim surface for this bug is the how-to page.

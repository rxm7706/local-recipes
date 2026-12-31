# Contract — STEWRD-CAP-218

| `pyforge.steward.gate.summary_checks` | on (permanent) | `summary_checks.py` (the summary step's judge; Story 241.1 starts without the CI gate reader) | STEWRD-CAP-218 |
| `pyforge.steward.gate.prove_rows` | on (permanent) | `prove_rows_gate.py` (CI and `pr-preflight` skip prove-rows when off) | STEWRD-CAP-218 |
| `pyforge.steward.gate.detectors_sweep` | on (permanent) | `detectors_sweep_gate.py` (CI skips the repo-scope sweep when off) | STEWRD-CAP-218 |
| `GITHUB_BASE_REF` | `prove_rows_gate.py`, `detectors_sweep_gate.py` | On a CI pull request, the base branch whose `origin/<ref>` flags tree the prove-rows and detectors-sweep switches are read from when `GITHUB_BASE_SHA` is absent. | STEWRD-CAP-218 |
| `GITHUB_BASE_SHA` | `prove_rows_gate.py`, `detectors_sweep_gate.py` | On a CI pull request, the base commit whose flags tree the prove-rows and detectors-sweep switches are read from. | STEWRD-CAP-218 |
| `GITHUB_EVENT_NAME` | `prove_rows_gate.py`, `detectors_sweep_gate.py` | `pull_request` makes the prove-rows and detectors-sweep switches read the pull request's base; otherwise they read `origin/main`. | STEWRD-CAP-218 |

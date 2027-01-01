# Contract — STEWRD-CAP-218

| `pyforge.steward.gate.summary_checks` | on (permanent) | `summary_checks.py` (the summary step's judge; Story 241.1 starts without the CI gate reader) | STEWRD-CAP-218 |
| `pyforge.steward.gate.prove_rows` | on (permanent) | `prove_rows_gate.py` (CI and `pr-preflight` skip prove-rows when off) | STEWRD-CAP-218 |
| `pyforge.steward.gate.detectors_sweep` | on (permanent) | `detectors_sweep_gate.py` (CI skips the repo-scope sweep when off) | STEWRD-CAP-218 |
| `pyforge.steward.gate.pre_push` | on (permanent) | `pre_push_gate.py` (the pre-push hook honors `PYFORGE_PREFLIGHT`; off runs as before) | STEWRD-CAP-218 |
| `pyforge.steward.lane_cache` | on (permanent) | `preflight.py` (after a red run on an unchanged tree, rerun only the lanes that were not green, within the half-hour reuse window; a red lane is never skipped; `preflight-prove-rows` is never cached and always reruns; when every selected lane was green and none must rerun, the whole selection runs again; off runs every selected lane) | STEWRD-CAP-218 |
| `GITHUB_BASE_REF` | `prove_rows_gate.py`, `detectors_sweep_gate.py`, `pre_push_gate.py` | On a CI pull request, the base branch whose `origin/<ref>` flags tree the prove-rows, detectors-sweep and pre-push switches are read from when `GITHUB_BASE_SHA` is absent. | STEWRD-CAP-218 |
| `GITHUB_BASE_SHA` | `prove_rows_gate.py`, `detectors_sweep_gate.py`, `pre_push_gate.py` | On a CI pull request, the base commit whose flags tree the prove-rows, detectors-sweep and pre-push switches are read from. | STEWRD-CAP-218 |
| `GITHUB_EVENT_NAME` | `prove_rows_gate.py`, `detectors_sweep_gate.py`, `pre_push_gate.py` | `pull_request` makes the prove-rows, detectors-sweep and pre-push switches read the pull request's base; otherwise they read `origin/main`. | STEWRD-CAP-218 |
| `PYFORGE_PREFLIGHT` | `pre_push_gate.py` | The pre-push hook's local switch (Story 241.4): `off`, `touched` or `full`. Unset runs `touched`. `off` lets the push through and journals the opt-out. Any other value refuses the push. | STEWRD-CAP-218 |

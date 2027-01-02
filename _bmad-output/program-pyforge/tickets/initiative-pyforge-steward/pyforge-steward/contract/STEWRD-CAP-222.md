# Contract — STEWRD-CAP-222

| `pyforge.steward.gate_flags` | on (permanent) | `gate_surfaces.py` and `pyforge.core.gate_flags` (remaining gates read origin/main; off runs each gate as it did on Story 245.1's start) | STEWRD-CAP-222 |
| `GITHUB_BASE_REF` | inherited through `pyforge.core.gate_flags` | On a CI pull request, the base branch whose flags tree remaining gates read when `GITHUB_BASE_SHA` is absent. When `origin/<base>` is also absent, the reader takes `HEAD^1`. | STEWRD-CAP-222 |
| `GITHUB_BASE_SHA` | inherited through `pyforge.core.gate_flags` | On a CI pull request, the base commit whose flags tree remaining gates read. | STEWRD-CAP-222 |
| `GITHUB_EVENT_NAME` | inherited through `pyforge.core.gate_flags` | `pull_request` makes remaining gate switches read the pull request's base; otherwise they read `origin/main`. | STEWRD-CAP-222 |

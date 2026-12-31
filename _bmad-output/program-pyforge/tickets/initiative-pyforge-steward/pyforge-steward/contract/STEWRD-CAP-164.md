# Contract — STEWRD-CAP-164

| `steward keys audit` | `--drift`, `--path`, `--secrets`, `--inventory`, `--json`, `--format` | — | STEWRD-CAP-1, STEWRD-CAP-164 | Scans for host-unscoped credential attachment (`--drift`) or plaintext secrets (`--secrets`); `--inventory` checks that no payload serves both GitHub Enterprise scopes. |
| `steward keys exec` | `--scope`, `--approval`, `--inventory` | `<argv>` | STEWRD-CAP-164 | Runs the command after `--` with a scoped GitHub Enterprise token in `GH_ENTERPRISE_TOKEN` and `GH_HOST`, the only delivery path; behind `pyforge.steward.ghe_fleet_credentials`. |
| `pyforge.steward.ghe_fleet_credentials` | off | `keys.py`, `cli.py` (`steward keys exec`, the GitHub Enterprise host) | STEWRD-CAP-164 |
| `GITHUB_API_BASE_URL` | `keys.py` | Set to a host other than github.com, with `pyforge.steward.ghe_fleet_credentials` on: the GitHub Enterprise host `steward keys` resolves. | STEWRD-CAP-164 |
| The CFE HTTP delegate `.agents/skills/conda-forge-expert/scripts/_http.py`, located and loaded by `keys.py` | `steward keys audit --drift`, the GitHub Enterprise host | STEWRD-CAP-49, STEWRD-CAP-164 |
| Local state under `.steward/` (gitignored, all but the tracked `keys-inventory.yaml`): the preflight journals `preflight-runs.jsonl` and `preflight-skips.log`, `estate-refresh/` journals, `ci-vars.json`, `ci-status.json`, the workspace bookkeeping, `keys-exec.log` | the duties that write them | STEWRD-CAP-159, STEWRD-CAP-156, STEWRD-CAP-167, STEWRD-CAP-166, STEWRD-CAP-104, STEWRD-CAP-164 |

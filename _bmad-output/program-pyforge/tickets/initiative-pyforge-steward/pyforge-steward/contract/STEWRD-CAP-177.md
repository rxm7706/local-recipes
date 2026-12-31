# Contract — STEWRD-CAP-177

| `steward deploy nic up` | `-f`, `--config`, `--yes`, `--json`, `--format` | — | STEWRD-CAP-176, STEWRD-CAP-177, STEWRD-CAP-178 | Runs `nic deploy`, then installs the config's packs as Argo CD Applications behind `pyforge.steward.nkp_packs`; refuses a missing pack CLI before `nic` starts. On any provider but local kind it refuses without the operator's `--yes` (Story 118.9; an agent's `--yes` is denied by `session_denials` `steward-deploy-nic-up-yes`), and after every cloud `up`, whatever `nic` exited, it scans `origin/main..origin/<branch>` for a secret-shaped value. |
| `pyforge.steward.nkp_packs` | on (kill switch) | `deploy_nic_packs.py` (the pack step of `steward deploy nic up`) | STEWRD-CAP-177 |

# Contract — STEWRD-CAP-104

| `steward workspace start` | `--from`, `--json`, `--format` | `<slug>` | STEWRD-CAP-104, STEWRD-CAP-158 | Creates a scratch worktree on a new branch from `origin/main` (or `--from`) and records it. |
| Local state under `.steward/` (gitignored, all but the tracked `keys-inventory.yaml`): the preflight journals `preflight-runs.jsonl` and `preflight-skips.log`, `estate-refresh/` journals, `ci-vars.json`, `ci-status.json`, the workspace bookkeeping, `keys-exec.log` | the duties that write them | STEWRD-CAP-159, STEWRD-CAP-156, STEWRD-CAP-167, STEWRD-CAP-166, STEWRD-CAP-104, STEWRD-CAP-164 |

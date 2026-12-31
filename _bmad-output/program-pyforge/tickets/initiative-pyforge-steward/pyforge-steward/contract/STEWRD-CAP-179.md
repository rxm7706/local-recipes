# Contract — STEWRD-CAP-179

Companion to `SPEC.md` (STEWRD-CAP-179, ready 2026-11-10; FR-53; canopy:AD-7, the CLI is the sole public contract; decision
| `0` | `cli.EXIT_OK` | `steward` | The duty ran and reported ok; also `--help`, `--version` and a bare `steward`. | STEWRD-CAP-179 (canopy:AD-8) |
| `1` | `cli.EXIT_FAILED` | `steward` | A duty ran and reported not ok: the only legitimate 1 (`steward cutover plan --check` with a finding, `steward ci status` on a partial read, `steward estate plan --due` overdue, `steward deploy nic up` whose post-`up` scan of the cloud GitOps range finds a secret-shaped value, or cannot read the range after `nic deploy` succeeded). | STEWRD-CAP-179 (canopy:AD-8), STEWRD-CAP-178 |
| `2` | `cli.EXIT_USAGE` | `steward` | Usage: an argparse error or a retired verb; a kill switch or a flag-gated verb whose flag is off; a bad `PYFORGE_ENVIRONMENT` or overlay; the usage refusals of `steward deploy nic`, `steward cutover plan`, `steward workspace clean` and `steward keys exec`. | STEWRD-CAP-179 (canopy:AD-8), spec-feature-flag-governance:FTFLAG-CAP-7 |
| `70` | `cli.EXIT_INTERNAL` | `steward` | An internal error: an exception escaped a duty (EX_SOFTWARE). | STEWRD-CAP-179 (canopy:AD-8) |
| `130` | `cli.EXIT_INTERRUPTED`, `preflight_verify.EXIT_INTERRUPTED` | `steward` | Interrupted (128 + SIGINT); `steward preflight verify-deferred` when its child was. | STEWRD-CAP-179 (canopy:AD-8), STEWRD-CAP-159 |

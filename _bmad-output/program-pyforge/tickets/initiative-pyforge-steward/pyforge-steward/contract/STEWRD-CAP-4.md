# Contract — STEWRD-CAP-4

| `steward budget set` | `--cap`, `--json`, `--format` | — | STEWRD-CAP-4 | Declares a machine-readable ceiling (`1500usd/month`). |
| `steward budget show` | `--json`, `--format` | — | STEWRD-CAP-4 | Prints the declared ceilings. |
| `steward budget check` | `--json`, `--format` | — | STEWRD-CAP-4 | Reports spend against the ceiling; v1 has no metered source and exits 3. Every `budget` verb sits behind `pyforge.steward.budget`. |
| `pyforge.steward.budget` | on (kill switch) | `cli.py` (`steward budget`) | STEWRD-CAP-4 |
| `3` | `cli.EXIT_BUDGET_NOT_CONFIGURED` | `steward` | `steward budget check`: no metered spend source is configured (the only answer v1 gives). | STEWRD-CAP-4 |

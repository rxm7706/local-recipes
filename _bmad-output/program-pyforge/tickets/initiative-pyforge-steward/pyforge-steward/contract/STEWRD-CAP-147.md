# Contract — STEWRD-CAP-147

| `steward ledger-query` | `--unimplemented`, `--unlinked`, `--ready`, `--running`, `--station`, `--status`, `--epic`, `--search`, `--format`, `--output`, `--sync-postgres`, `--flag`, `--json` | — | STEWRD-CAP-146, STEWRD-CAP-147, STEWRD-CAP-148, STEWRD-CAP-149, STEWRD-CAP-150 | One query engine over every station's tracked ledger; exporters behind the `ledger_query_*` keys, overridable with `--flag`. |
| `pyforge.steward.ledger_query_dossier_export` | off | `sprint_ledger_query.py` (`steward ledger-query --format static-dossier`) | STEWRD-CAP-147 |
| `pyforge.steward.ledger_query_herald_facts` | off | `sprint_ledger_query.py` (`--format herald-facts`) | STEWRD-CAP-147 |
| `pyforge.steward.ledger_query_jira_github_matrix` | off | `sprint_ledger_query.py` (`--format sync-matrix`, `jira-csv`, `github-json`) | STEWRD-CAP-147 |
| `pyforge.steward.ledger_query_postgres_sync` | off | `sprint_ledger_query.py` (`--sync-postgres`) | STEWRD-CAP-147 |
| `pyforge.steward.ledger_query_vizro_dataset` | off | `sprint_ledger_query.py` (`--format atlas-dataset`) | STEWRD-CAP-147 |

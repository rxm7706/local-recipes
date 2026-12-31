# Contract — STEWRD-CAP-141

| `steward glass` | `--json` | — | STEWRD-CAP-141 | As-of glass: standup and shipped freshness over the inbound corridor. |
| `steward glass export` | `--format`, `--flag`, `--json` | — | STEWRD-CAP-141 | Renders the two-row standup and shipped table, behind `pyforge.steward.glass_export` (or `--flag enable_glass_export=true`). |
| `pyforge.steward.glass_export` | off | `glass.py`, `sprint_ledger_query.py` (`steward glass export`) | STEWRD-CAP-141 |
| `DJANGO_SETTINGS_MODULE` | `dashboard/corridor_load.py`, `dashboard/glass_query.py`, `dashboard/passport_mint.py`, `dashboard/passport_sync.py`, `dashboard/quarantine_admit.py` | Unset and Django unconfigured: the module configures Django itself before an ORM write. | STEWRD-CAP-139, STEWRD-CAP-140, STEWRD-CAP-141 |

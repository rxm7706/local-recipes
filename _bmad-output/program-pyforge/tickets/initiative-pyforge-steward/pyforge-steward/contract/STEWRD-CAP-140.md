# Contract — STEWRD-CAP-140

| `steward passport` | `--json`, `--format` | — | STEWRD-CAP-140 | Vendor work-passport identity. |
| `steward passport mint` | `--vendor-id`, `--jira-key`, `--github-item-id`, `--title`, `--json`, `--format` | — | STEWRD-CAP-140 | Mints a fresh Work Passport UUID per inbound key; never merges by key. |
| `DJANGO_SETTINGS_MODULE` | `dashboard/corridor_load.py`, `dashboard/glass_query.py`, `dashboard/passport_mint.py`, `dashboard/passport_sync.py`, `dashboard/quarantine_admit.py` | Unset and Django unconfigured: the module configures Django itself before an ORM write. | STEWRD-CAP-139, STEWRD-CAP-140, STEWRD-CAP-141 |

# Contract — STEWRD-CAP-139

| `steward load` | `--corridor`, `--json`, `--format` | — | STEWRD-CAP-139 | The extract corridor; transports are declared in `corridor.yaml`. |
| `steward load inbound` | `--file`, `--waybill`, `--transport`, `--json`, `--format` | — | STEWRD-CAP-139 | Loads an inbound extract, idempotent on batch sha and waybill. |
| `steward load outbound` | `--file`, `--waybill`, `--transport`, `--slice`, `--signer`, `--json`, `--format` | — | STEWRD-CAP-139, STEWRD-CAP-142 | Loads an outbound extract; default deny without a named slice and signer. |
| `DJANGO_SETTINGS_MODULE` | `dashboard/corridor_load.py`, `dashboard/glass_query.py`, `dashboard/passport_mint.py`, `dashboard/passport_sync.py`, `dashboard/quarantine_admit.py` | Unset and Django unconfigured: the module configures Django itself before an ORM write. | STEWRD-CAP-139, STEWRD-CAP-140, STEWRD-CAP-141 |
| The data directories outside the wheel: `src/shared/packages/pyforge-steward/catalog/`, `corridor/` and `measures/` (each from `root_layout.STEWARD_PACKAGE_DIR`) | `steward catalog`, `steward load`, `steward quarantine`, `steward measure` | STEWRD-CAP-117, STEWRD-CAP-139, STEWRD-CAP-44 |

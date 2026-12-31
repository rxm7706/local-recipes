# Contract — STEWRD-CAP-171

| `pyforge.steward.marketplace_pages` | off; dev on | `marketplace_pages.py` (the marketplace Pages index; `--flag-env` hands it to `pages.yml`) | STEWRD-CAP-171 |
| `python -m pyforge.steward.marketplace_pages` | module | Renders the marketplace Pages index; `--flag-env` prints `PYFORGE_MARKETPLACE_PAGES=1` or `0` for `pages.yml`. | STEWRD-CAP-171 |
| `docs/foundry/marketplace/README.md` (its documented render snippet) | `pyforge.steward.marketplace_pages.write_plugin_manifests`, `pyforge.steward.marketplace_pages.write_site_from_index` | STEWRD-CAP-171 |

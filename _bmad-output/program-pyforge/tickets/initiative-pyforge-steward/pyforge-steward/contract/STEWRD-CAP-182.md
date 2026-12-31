# Contract — STEWRD-CAP-182

| No other station is imported: a verdict another station owns is read from that station's command by exit code (`session.py`'s former `pyforge.doctor` import left with Story 123.3, so no exception and no deferred-work id remains) | `tests/meta/test_portability.py` holds it | STEWRD-CAP-182 |
| `root_layout.STATION_PACKAGES` | `src/shared/packages` (with `STATION_PACKAGES_DIR`, `STEWARD_PACKAGE_DIR`, `MARSHAL_PACKAGE_DIR` derived from it) | the data directories, `steward upgrade pin-fan-out`, the preflight's station paths | STEWRD-CAP-182 |
| `root_layout.CI_DEFAULT_REPOSITORY` | `rxm7706/local-recipes` | `steward ci`: the repository whose workflows and pause variables it reads (`ci.DEFAULT_REPO`) | STEWRD-CAP-182 |
| `root_layout.BOOTSTRAP_DEFAULT_URL` | `https://github.com/rxm7706/local-recipes.git` | `steward setup --url`'s default: the clone must hold the root sentinel | STEWRD-CAP-182 |
| `root_layout.MARKETPLACE_GIT_URL` | `https://github.com/rxm7706/local-recipes.git` | the public marketplace's clone URL (`catalog.PUBLIC_MARKETPLACE_GIT_URL`), published from `docs/foundry/marketplace` | STEWRD-CAP-182 |
| `root_layout.MARKETPLACE_OWNER` | `rxm7706` | the owner name the rendered `marketplace.json` names | STEWRD-CAP-182 |

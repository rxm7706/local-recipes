# Contract — STEWRD-CAP-117

| `steward catalog` | `--catalog`, `--json`, `--format` | — | STEWRD-CAP-117 | The estate BMAD catalog; a bare `steward catalog` runs `check`. |
| `steward catalog check` | `--catalog`, `--json`, `--format` | — | STEWRD-CAP-117 | Binds declared backends and sources to plugins, validates listings, detects manifest drift. |
| `steward catalog render` | `--check`, `--catalog`, `--json`, `--format` | — | STEWRD-CAP-117, STEWRD-CAP-120, STEWRD-CAP-123, STEWRD-CAP-169 | Regenerates the Claude and Codex marketplace manifests (estate catalog: also the Frame index and browse list); `--check` reports drift and writes nothing. |
| `steward catalog pointers` | `--catalog`, `--json`, `--format` | — | STEWRD-CAP-117 | Prints how the installer, Claude and Codex point at this catalog. |
| `CONDA_PREFIX` | `deploy_nic.py`, `provision.py`, `catalog.py` | Where `nic` is found (`$CONDA_PREFIX/bin/nic`); the active environment when the Guild env directory is absent; a wielded module's installed share tree. | STEWRD-CAP-176, STEWRD-CAP-3, STEWRD-CAP-117 |
| The data directories outside the wheel: `src/shared/packages/pyforge-steward/catalog/`, `corridor/` and `measures/` (each from `root_layout.STEWARD_PACKAGE_DIR`) | `steward catalog`, `steward load`, `steward quarantine`, `steward measure` | STEWRD-CAP-117, STEWRD-CAP-139, STEWRD-CAP-44 |

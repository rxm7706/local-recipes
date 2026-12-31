# Contract — spec-python-foundry-cutover:CUTOVR-CAP-8

| `steward cutover flip` | `--to`, `--flags`, `--json`, `--format` | — | spec-python-foundry-cutover:CUTOVR-CAP-8 | Sets `pyforge.cutover_root`; refused while a Marshal loop runs; stamps the Realization log. |
| `pyforge.cutover_root` | `local-recipes` (variants `local-recipes`, `foundry`) | written by `steward cutover flip`; read by `pyforge.core.cutover_root` (metadata owner steward). The operator flips it by hand once the Launch slice is proven | spec-python-foundry-cutover:CUTOVR-CAP-8 |
| `BMAD_LOOP_HOME_ROOT` | `cutover.py` | Marshal's override for where loop homes live; `steward cutover flip`'s loop guard reads run states under it (default `~/.bmad-loops`). | spec-python-foundry-cutover:CUTOVR-CAP-8 |

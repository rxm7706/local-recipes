# Contract — spec-pyforge-unifying-strategy:UNIFY-CAP-5

(spec-pyforge-unifying-strategy:UNIFY-CAP-5, steward Story 22.9); `steward ledger-query` and `steward glass export` keep
| `steward` | `--version` | — | spec-pyforge-unifying-strategy:UNIFY-CAP-5 | The program. `--version` prints `steward <version>`; a bare `steward` prints help and exits 0. |
| `steward` | console script | `pyforge.steward.cli:main`, the CLI above. | spec-pyforge-unifying-strategy:UNIFY-CAP-5 |
| `pyforge steward` | pyforge-core front door | The same `steward` script through `pyforge.core.dispatch`. | spec-pyforge-unifying-strategy:UNIFY-CAP-5 |
| `python -m pyforge.steward` | module | `__main__.py`: the same `main()`. `python -m pyforge.steward.cli` is the same again. | spec-pyforge-unifying-strategy:UNIFY-CAP-5 |

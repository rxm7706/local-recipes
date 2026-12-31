# Contract — STEWRD-CAP-6

| `pyforge.steward.frame_upstream_check` | on (kill switch) | `frames.py` (`python -m pyforge.steward.frames --upstream-check`) | STEWRD-CAP-6 |
| `2` | `frames.EXIT_COULD_NOT_RUN`, `frames.EXIT_USAGE` | `python -m pyforge.steward.frames` | Could not run; `--upstream-check` with `pyforge.steward.frame_upstream_check` off (steward's usage code, no new one). | STEWRD-CAP-53, STEWRD-CAP-6 |
| `python -m pyforge.steward.frames` | module | The Frame four-field preflight (pixi task `frame-preflight`); `--upstream-check` (pixi task `frame-upstream-check`) checks against the pinned upstream validator. | STEWRD-CAP-53, STEWRD-CAP-6 |

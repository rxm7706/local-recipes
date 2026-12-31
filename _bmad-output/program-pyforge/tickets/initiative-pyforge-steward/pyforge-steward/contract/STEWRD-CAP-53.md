# Contract — STEWRD-CAP-53

| `0` | `frames.EXIT_OK` | `python -m pyforge.steward.frames` | Every Frame passes the four-field preflight. | STEWRD-CAP-53 |
| `1` | `frames.EXIT_FAIL` | `python -m pyforge.steward.frames` | A Frame fails it. | STEWRD-CAP-53 |
| `2` | `frames.EXIT_COULD_NOT_RUN`, `frames.EXIT_USAGE` | `python -m pyforge.steward.frames` | Could not run; `--upstream-check` with `pyforge.steward.frame_upstream_check` off (steward's usage code, no new one). | STEWRD-CAP-53, STEWRD-CAP-6 |
| `python -m pyforge.steward.frames` | module | The Frame four-field preflight (pixi task `frame-preflight`); `--upstream-check` (pixi task `frame-upstream-check`) checks against the pinned upstream validator. | STEWRD-CAP-53, STEWRD-CAP-6 |

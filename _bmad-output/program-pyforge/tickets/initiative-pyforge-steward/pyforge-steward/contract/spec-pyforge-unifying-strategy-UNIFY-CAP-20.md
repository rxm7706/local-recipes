# Contract — spec-pyforge-unifying-strategy:UNIFY-CAP-20

| `start_duty` | MCP tool | Takes `target` (one of the three below) and `assertion`; starts a supervised run and returns `{"handle": …}` at once. | spec-pyforge-unifying-strategy:UNIFY-CAP-20 |
| `get_duty` | MCP tool | Takes `handle` and `assertion`; returns the supervisor's record of that run. | spec-pyforge-unifying-strategy:UNIFY-CAP-20 |
| `run_duty` | supervisor runner, not an MCP tool | The `start_duty` payload: the closed table's steward row. Behind `pyforge.steward.start_tool_cli`. | spec-pyforge-unifying-strategy:UNIFY-CAP-20 |
| `ci-status` | target | `steward ci status --json` | spec-pyforge-unifying-strategy:UNIFY-CAP-20, CAP-166 |
| `estate-plan` | target | `steward estate plan --json` | spec-pyforge-unifying-strategy:UNIFY-CAP-20, CAP-167 |
| `estate-status` | target | `steward estate status --json` | spec-pyforge-unifying-strategy:UNIFY-CAP-20, CAP-167 |
| `pyforge.steward.start_loop_dispatch` | off | the host: `django_pyforge/station_cli.py` (`start_loop` only for an admin); owned by steward | spec-pyforge-unifying-strategy:UNIFY-CAP-20 |
| `pyforge.steward.start_tool_cli` | on (kill switch) | the host: `django_pyforge/station_cli.py` (every start tool's verb table); owned by steward | spec-pyforge-unifying-strategy:UNIFY-CAP-20 |

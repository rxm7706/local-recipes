# Contract — spec-pyforge-unifying-strategy:UNIFY-CAP-8

| `PYFORGE_ASSERTION_PUBLIC_KEY` | `dashboard/consumers.py` | The public key the `/ws/events/` consumer verifies an assertion with, when the Django setting is absent. | spec-pyforge-unifying-strategy:UNIFY-CAP-8 |
| `REDIS_BROKER_URL` | `dashboard/consumers.py` | The broker the `/ws/events/` consumer streams from, when the Django setting is absent. | spec-pyforge-unifying-strategy:UNIFY-CAP-8 |
| the host `src/platform/config/asgi.py` | `pyforge.steward.dashboard.asgi.application`, loaded by name with `importlib.import_module` for `/ws/events/` | spec-pyforge-unifying-strategy:UNIFY-CAP-8 |

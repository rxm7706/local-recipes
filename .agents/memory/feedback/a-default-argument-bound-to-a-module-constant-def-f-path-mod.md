---
name: "a-default-argument-bound-to-a-module-constant-def-f-path-mod"
description: "Resolve a module constant inside the function, not as a default argument, or a monkeypatch never reaches it"
metadata:
  type: feedback
---

A default argument bound to a module constant (`def f(path=MODULE_PATH)`) is evaluated once, when the module is imported. A test that monkeypatches `module.MODULE_PATH` afterwards does not reach `f`, which keeps the old value, so the test passes or fails against the real tree instead of its fixture.

**Why:** `conda_forge_atlas.open_db(path=DB_PATH)` bound its default at import, so atlas tests that repointed `DB_PATH` still opened the real atlas database (`conda_forge_atlas.db`, in the conda-forge-expert skill's gitignored data folder), and under xdist every worker shared it (commit 28dfc3f00e, mason Story 51.1).

**How to apply:** write `def f(path=None)` and resolve `path = MODULE_PATH if path is None else path` inside the body, or have the test pass the value as an argument. When a monkeypatched constant seems to be ignored, look for a default argument that captured it.

Enforcement: prose — this record

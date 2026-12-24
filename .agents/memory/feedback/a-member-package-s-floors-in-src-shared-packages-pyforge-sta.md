---
name: "a-member-package-s-floors-in-src-shared-packages-pyforge-sta"
description: "Raise a member package's own floor to move a library; the estate refresh moves only root pixi.toml floors"
metadata:
  type: feedback
---

A member package's floors, in src/shared/packages/pyforge-<station>/pixi.toml [package.run-dependencies] and its pyproject.toml, are not moved by pyforge steward estate refresh, which upgrades only what the root pixi.toml declares, and pixi lock keeps a record while its spec allows it. So a library an environment holds only through a member stays where it was locked.
**Why:** 2026-12-24, steward Story 180.1 (STEWRD-REQ-88): three days after an estate refresh the four environments that carry atlas still locked kedro 1.6.0 and vizro 0.1.60 under the member's floors kedro >=1.5.0 and vizro >=0.1.59, while the lab environment, floored in the root manifest, held 1.9.0 and 1.0.1.
**How to apply:** to move such a library, raise its floor in both of the member's manifests and write the lock again with the pinned pixi. A package no manifest names, reached through another one (kedro-telemetry through kedro-viz), needs a floor in the feature. The same holds when an upstream cap lifts: no later lock takes the newer release by itself, so raise the floor then.

Enforcement: prose — this record

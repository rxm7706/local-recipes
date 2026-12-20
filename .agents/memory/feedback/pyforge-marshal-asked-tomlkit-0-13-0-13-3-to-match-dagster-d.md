---
name: "pyforge-marshal-asked-tomlkit-0-13-0-13-3-to-match-dagster-d"
description: "Before keeping a cap our package mirrors from an upstream, read the lock: the mirror can outlive the upstream's own cap"
metadata:
  type: feedback
---

pyforge-marshal asked `tomlkit >=0.13,<0.13.3` to match dagster-dg-core's cap of 1.13.15. dagster-dg-core 1.13.28, the version in the lock, asks `<0.16,!=0.13.3`, so marshal's cap alone held every `estate` environment at tomlkit 0.13.2, and with it headroom-ai at 0.42.0 (0.45.0 needs `tomlkit >=0.15.2`). The comments still blamed dagster.

**Why:** steward Story 162.1 (PR #2494, 2026-12-04, the operator's ruling "lift it"). The refresh's latest-up stopped at headroom-ai 0.42.0 although 0.45.0 was published three days earlier.

**How to apply:** when a refresh stops short of a package's latest, list every requirement on its blocking dependency from pixi.lock (each package's `depends`, the path packages included) before blaming an upstream. A cap in our own pyproject.toml or package pixi.toml that cites an upstream is re-read against that upstream's current build at each refresh.

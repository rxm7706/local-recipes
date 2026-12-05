---
name: "a-conda-forge-recipe-carries-a-package-s-base-run-requiremen"
description: "A conda-forge build drops its PyPI extras' pins; read Requires-Dist of any extra the estate relies on"
metadata:
  type: feedback
---

A conda-forge recipe carries a package's base run requirements, not its `[extra]` requirements, so the solver never sees an extra's caps. headroom-ai 0.37.0 and 0.42.0 declare `mcp>=1.30.0,<2.0.0` for their `[mcp]` and `[proxy]` extras; the estate resolved mcp 2.3.0 and the headroom MCP server crashed at start (`'Server' object has no attribute 'list_tools'`). headroom-ai 0.45.0 moved those extras to `mcp>=2.2.0,<3.0.0`.

**Why:** 2026-12-04: the user-scope headroom MCP server failed with "Connection closed". The Guild lists the `[proxy]` extra's packages by hand in pixi.toml, and nothing checked them against the extra's own ranges.

**How to apply:** when a feature hand-lists an extra's packages, read `importlib.metadata.metadata(pkg).get_all('Requires-Dist')` for that extra after each refresh. Check every range against the lock, and run the extra's entry point (here `headroom mcp serve` with an `initialize` message) before trusting it.

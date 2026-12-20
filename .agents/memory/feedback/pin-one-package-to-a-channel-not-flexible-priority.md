---
name: "pin-one-package-to-a-channel-not-flexible-priority"
description: "Take one package from a second channel with a channel = pin; flexible channel-priority re-solves the whole feature"
metadata:
  type: feedback
---

To take one package from a second channel, pin it in its dependency table with `channel = "<name>"`. Setting `channel-priority = "flexible"` on a pixi feature changes the solve of every environment that carries the feature, not only the package you wanted.

**Why:** on 2026-10-08, herald 32.1 tried `channel-priority = "flexible"` for one SelfExplainML package; the re-lock moved python, mypy and conda (a conda downgrade in pyforge-container). The package is now channel-pinned, and the reason is recorded beside it in `pixi.toml` (the `pptxgenjs-plus` line, about line 1024). The one flexible feature today, python-agent-platform (`pixi.toml` line 209), is a deliberate fallthrough a pin cannot express: SelfExplainML's slowapi only after conda-forge's builds are exhausted.

**How to apply:** write `pkg = { version = "...", channel = "SelfExplainML" }`. Re-lock starting from main's `pixi.lock` and accept the lock only if `git diff pixi.lock` moves that package and nothing else.

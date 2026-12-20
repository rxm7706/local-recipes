---
name: "when-a-bmad-floor-in-pixi-toml-moves-by-a-reviewed-edit-and"
description: "After a BMAD floor moves by a reviewed edit, regenerate the suite recipe with generate-bmad-suite --lock-diff"
metadata:
  type: feedback
---

When a `bmad-*` floor in `pixi.toml` moves by a reviewed edit and not by an estate refresh, no refresh journal names it and `estate reconcile` does not regenerate `recipes/bmad-suite/recipe.yaml`. Regenerate it from the lock: `pixi run -e cfe generate-bmad-suite -- --lock-diff "$(git merge-base refs/remotes/origin/main HEAD)"`, with `--dry-run` first. **Why:** the generator's plain mode reads each member's newest upstream release; on 2026-12-06 it offered `bmad-method` 7.2.0 over the cap below 7 (steward Story 100.13). **How to apply:** never follow a reviewed-edit move with the plain mode. A package `docs/governance/pin-policy.yaml` holds is never raised past the higher of its suite floor and its locked version in any mode, and reads `[held]`.

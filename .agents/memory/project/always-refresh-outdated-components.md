---
name: "always-refresh-outdated-components"
description: "Standing ruling 2026-08-22: refresh any outdated component in the effort that finds it, channel copies included"
metadata:
  type: project
---

Standing operator ruling of 2026-08-22: when a component is found outdated (a pin, a channel artifact, a vendored copy, a listing row), refresh it in the same effort that found it, or record it with an owner and a trigger. "Harmless because shadowed" (conda-forge wins the solve) is not a reason to leave a stale copy. The one exception is a declared hold: a row in `docs/governance/pin-policy.yaml` with an authority and an `until`.

**Why:** during the bmad-suite channel work of 2026-08-22, a stale earlier `bmad-method` build on the SelfExplainML channel made a current suite look outdated in the channel listing. The operator settled the refresh-or-drop question with "refresh to current" and made it standing policy for any outdated component. The pin policy states the same direction for pixi pins: `pinning_strategy: latest-up`, `floors_never_lower: true`.

**How to apply:** for pixi pins, follow `docs/how-to/refresh-the-estate.md` (`estate plan`, then `estate refresh` without `--transitive`, in a worktree that lands through a PR). For a stale channel artifact, build it locally from the current recipe and hand the upload to the operator: publishing to a channel is outward work the operator confirms. Anything left open becomes a deferred-work row with an owner, per `.agents/memory/feedback/pre-existing-findings-fix-now-is-the-default.md`.

---
name: "render-the-steward-catalog-after-a-suite-member-bump"
description: "After bumping any bmad-suite member recipe, run steward catalog render; the marketplace manifests embed member versions"
metadata:
  type: feedback
---

`src/shared/packages/pyforge-steward/catalog/.claude-plugin/marketplace.json` and `src/shared/packages/pyforge-steward/catalog/.agents/plugins/marketplace.json` are generated from the suite member recipes and carry each member's version. A member bump without a re-render leaves them stale: `steward catalog check` reports `manifest-drift` ("... is stale; run steward catalog render"), and steward's catalog tests red the preflight.

**Why:** on 2026-09-25 (PR #1607) bumping `recipes/bmad-method-test-architecture-enterprise` left the manifest at the old version and redded `test_catalog::test_real_tree_check_is_ok_and_manifests_are_in_sync` and `test_cli::test_each_duty_dispatches_and_succeeds[catalog]`, which cost a full preflight round.

**How to apply:** after the bump run `pixi run -e pyforge-steward pyforge steward catalog render`, then `pixi run -e pyforge-steward pyforge steward catalog check`. The regenerated manifests sit in steward's package, so name each one on `spec-pyforge-steward`'s memlog and stamp that Spec scoped before the push.

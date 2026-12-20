---
name: "split-a-feature-instead-of-dropping-a-shared-package"
description: "When dropping a package from a shared feature, give the environments that keep it a feature of their own"
metadata:
  type: feedback
---

Dropping a package from a feature changes every environment that composes the feature, the laptop SBOM included. Give the environments that keep it their own feature (as `playwright-full-chromium` does for the laptop and container environments) so their package sets do not move.

**Why:** PR #2431 (2026-11-27, steward Story 117.32) dropped full Chromium from CI environments only.

**How to apply:** List the environments composing the feature (`grep -n '<feature>' pixi.toml`) before editing it.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (3)

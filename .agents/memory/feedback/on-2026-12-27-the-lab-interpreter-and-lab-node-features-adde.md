---
name: "on-2026-12-27-the-lab-interpreter-and-lab-node-features-adde"
description: "A new pixi feature the SBOM does not cover needs its row in docs/foundry/sbom-gaps.md in the same PR"
metadata:
  type: feedback
---

On 2026-12-27 the lab-interpreter and lab-node features added to pixi.toml for PR 60 reddened the doctor scripts lane: sbom-gaps.md is derived from the pixi features outside the SBOM and test_live_document_matches_derivation compares it. How to apply: add the feature row (kind, disposition, reason, owner) whenever a pixi feature is added, then stamp the steward spec surface for the page.

Enforcement: detector — sbom-gaps-check and test_sbom_gap_derive live-document test

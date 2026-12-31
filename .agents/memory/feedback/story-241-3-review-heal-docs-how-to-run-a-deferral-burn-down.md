---
name: "story-241-3-review-heal-docs-how-to-run-a-deferral-burn-down"
description: "After 241.3, how-to pages say CI Detectors sweep is merge enforcement; receipt is optional"
metadata:
  type: feedback
---

Story 241.3 review heal: docs/how-to/run-a-deferral-burn-down.md and docs/reference/agents-md-on-trigger.md still said a full pr-preflight was the merge bar, that CI waited on pyforge/preflight-full, or that the detectors sweep was advisory. Those pages now match detectors.yml: the Detectors sweep is blocking and the receipt is optional evidence. AGENTS.md's merge-bar line sits inside the bmad:context block, so it was left for bmad-project-context.

Enforcement: prose — docs-currency-check and independent review

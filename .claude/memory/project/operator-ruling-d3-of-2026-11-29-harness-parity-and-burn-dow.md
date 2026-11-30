---
name: "operator-ruling-d3-of-2026-11-29-harness-parity-and-burn-dow"
description: "D3: a full green pr-preflight posts the pyforge/preflight-full status on HEAD; CI requires it on non-recipe PRs"
metadata:
  type: project
---

Operator ruling D3 of 2026-11-29 (harness-parity and burn-down gates; the Tier-3 gap analysis HARNESS-PARITY-GAP-ANALYSIS.md section 1): a full green pr-preflight posts the commit status pyforge/preflight-full on HEAD through gh api, and the Detectors job requires it on every pull request outside recipes/; no local gh pr create refusal. Every machine needs gh auth that can post a status (steward init row gh-status-write).

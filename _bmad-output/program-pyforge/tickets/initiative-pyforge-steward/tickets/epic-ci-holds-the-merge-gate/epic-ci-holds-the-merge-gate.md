---
type: epic
title: "CI holds the merge gate, and local preflight is the agent's choice (STEWRD-CAP-218)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-218]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
surface: [".github/workflows/cfe-regression-net.yml", ".github/workflows/pages.yml", ".github/workflows/pyforge-pip-install.yml", ".github/workflows/pyforge-station-tests.yml", ".github/workflows/marshal-local-recipes-seed-oracle.yml", ".github/workflows/platform-ci.yml", ".github/workflows/detectors.yml", "docs/governance/rulesets/required-checks.json", "src/shared/packages/pyforge-steward/**", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "scripts/protected_refs_ruleset_check.py", "scripts/_protected_refs_ruleset_lib.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/preflight_receipt_check.py", "scripts/detectors.py", "docs/governance/machine-readiness.yaml", "src/shared/packages/pyforge-doctor/**", "scripts/pre_push_preflight.sh", ".pre-commit-config.yaml", "docs/governance/preflight-budgets.toml"]
updated: 2026-12-31
---

# CI holds the merge gate, and local preflight is the agent's choice (STEWRD-CAP-218)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Planning and building run in parallel without constant merge conflicts". Phase 1 of the parallel-work effort. Today a pull request cannot merge without a full-preflight receipt on its exact head, and the receipt is issued only to a branch that holds the current tip of main. This epic moves the gate into CI and makes local preflight a choice.

## Outcome

A pull request whose CI checks are green merges without a local full preflight.

## Requirements

- STEWRD-CAP-218: Steward shall hold a pull request's merge gate in CI, with local preflight left to the agent.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 241.1 | each path-filtered workflow reports one summary check | STEWRD-CAP-218 |
| 241.2 | prove-rows runs in CI behind its flag | STEWRD-CAP-218 |
| 241.3 | CI enforcement replaces the preflight receipt step | STEWRD-CAP-218 |
| 241.4 | the pre-push hook honors the local preflight switch | STEWRD-CAP-218 |

## Done when

- Stories 241.1 to 241.4 are done. Epic 241 closes. STEWRD-CAP-218 stays `(ready)` until Story 248.1 is done or dropped.
- The operator has applied the ruleset change, and the live rules on main list each summary check.
- A pull request with no receipt and green CI is mergeable, and one with a planted detector failure is blocked.

## Boundaries

- Non-goal: Editing the session hook or the roster's denial rows, which stay the operator's to edit.
- Non-goal: Applying the ruleset on GitHub, which is the operator's act.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-218 declares the permanent flag `pyforge.steward.gate.detectors_sweep`.
- Decision: 2026-12-29 — five Stories, as the approved plan lists them, in one ordered lane because they share the CI workflows and the preflight code. Summary checks and prove-rows come first, so the receipt step goes only once CI enforces the gate; the local switch and the lane cache follow.
- Decision: 2026-12-29 — this epic follows doctor Epic 96, the flag groundwork, and each Story declares its flag.
- Decision: 2026-12-30 — Story 241.1 starts without the gate reader. Stories 241.2 to 241.5 wait only on rewritten doctor Story 96.4. Gate flags are binary on/off.
- Decision: 2026-12-29 — the operator applies the ruleset change on GitHub (Story 241.1).
- Decision: 2026-12-29 — the Stories land with scribe Epic 72 in one Phase 1 pull request.
- Decision: 2026-12-29 — the operator approved the wording of each Story, and each Story reads refined: true.
- Decision: 2026-12-31 — operator ruling: defer Story 241.5 and move it out of Epic 241. Epic 241 closes on Stories 241.1 to 241.4. Do not build or amend 241.5 now.
- Decision: 2026-12-31 — Epic 241 tickets.toml description drops the lane-reuse clause so it matches the epic Outcome.
- Decision: 2026-12-31 — Epic 241 Done when closes on Stories 241.1 to 241.4. STEWRD-CAP-218 stays ready until Story 248.1 is done or dropped. `--ship` refuses while 248.1 covers that capability.

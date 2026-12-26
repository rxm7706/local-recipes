---
id: 2
type: story
title: "Release Prove passes its gates and is published"
parent: epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen
covers: [KNWPCK-CAP-12]
invariants: [INV-2, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1, "66.1", 3]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-knowledge-packs*", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Release Prove passes its gates and is published

## Description

The gates of the test design run over release Prove's lines, and the operator publishes it from the folder.

## Requirements

Verify: The gate over lines and invariants passes with the lines of `E10`, `E11` and `E12` in scope; the lanes of Epic 70 are green on the release's commit; the tag's workflow run is green; the package installs from PyPI into a clean environment and answers `--version` with the new release; the GitHub release is not marked latest; the result file records the address.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator publishes the release.

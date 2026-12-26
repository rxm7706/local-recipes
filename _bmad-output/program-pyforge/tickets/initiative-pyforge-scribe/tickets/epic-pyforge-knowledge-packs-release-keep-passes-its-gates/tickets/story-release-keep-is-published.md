---
id: 3
type: story
title: "Release Keep is published"
parent: epic-pyforge-knowledge-packs-release-keep-passes-its-gates
covers: [KNWPCK-CAP-1]
invariants: [INV-2, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [2, "62.3", "61.3", 4]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Release Keep is published

## Description

The first publication from the folder on the product's tag, by the operator. The publishing environment with its reviewer, the tag ruleset and the publisher on PyPI are the operator's acts before it.

## Requirements

Verify: On the tagged commit `pixi run gate-release` exits 0 and the lanes are green; the tag's workflow run is green; the package installs from PyPI into a clean environment and `--version` prints the tag's version; the GitHub release is not marked latest; the result file records both addresses. The folder's `README.md` claims a harness only where a record of Story 62.3 shows it. Before the tag, on the commit to be tagged, the workflow script exits 0 on the release workflow and the comparison script exits 0 on the PRD and the test design, and each signed record that `gate-release` calls stale is made again on that commit or waived by a dated waiver; the result file records each exit value. Before the tag too, `gh api repos/rxm7706/local-recipes/environments/pypi-pyforge-knowledge-packs` shows a required reviewer, and `gh api repos/rxm7706/local-recipes/rulesets/<id>` of an active tag ruleset names `refs/tags/pyforge-knowledge-packs-*` and holds the deletion and update rules; after publication PyPI's provenance address of each of the two files, `https://pypi.org/integrity/pyforge-knowledge-packs/<version>/<file>/provenance`, answers 200 and names this repository and the release workflow; the result file records each command and its answer.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/epic-pyforge-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator: are the publisher on PyPI, the publishing environment with its reviewer and the tag ruleset in place, and has the name been searched?

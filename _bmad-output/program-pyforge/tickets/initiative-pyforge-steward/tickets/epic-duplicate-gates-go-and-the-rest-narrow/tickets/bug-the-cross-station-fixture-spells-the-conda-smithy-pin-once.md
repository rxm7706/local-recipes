---
id: 4
type: bug
title: "the cross-station fixture spells the conda-smithy pin once"
parent: epic-duplicate-gates-go-and-the-rest-narrow
covers: [STEWRD-CAP-223]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md"]
surface: ["src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml", "src/shared/packages/pyforge-steward/**", "scripts/**", "tests/scripts/**", "pixi.toml", ".github/workflows/**", "docs/governance/**", "docs/reference/skills-catalog.md", "docs/reference/library-llms-full.md", "docs/reference/bmad-estate-llms-full.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-atlas/tests/**", "src/shared/packages/pyforge-doctor/tests/**", "src/shared/packages/pyforge-herald/tests/**", "src/shared/packages/pyforge-marshal/tests/**", "src/shared/packages/pyforge-mason/tests/**", "src/shared/packages/pyforge-scribe/tests/**", "src/shared/packages/pyforge-warden/tests/**", "src/platform/tests/**", "src/platform/pyproject.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# the cross-station fixture spells the conda-smithy pin once

## Description

The steward fixture `src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml` repeats `pixi.toml`'s conda-smithy CalVer pin at line 1137. The pin test fails on `main`.

## Reproduction

1. Check out `main`.
2. Run `pixi run -e pyforge-guild pytest .agents/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py::test_the_lint_pin_is_spelled_once_in_pixi_toml`.
3. The test fails because the fixture spells the pin again at line 1137.

## Cause Hypothesis

Story 246.2 copied the pin into the fixture. More than one spelling remained.

## Acceptance Criteria

- **BUG-01 — one spelling:** The fixture shall not spell the conda-smithy CalVer pin.
- **BUG-02 — pin test:** WHEN the pin test runs, it shall pass.
- **BUG-03 — no-change proof:** IF the pin test already passes on current code, THEN the implementer shall record that proof in the result file without editing this ticket.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- test — .agents/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1a. It lands in the same PR as the other step 1 fixes.

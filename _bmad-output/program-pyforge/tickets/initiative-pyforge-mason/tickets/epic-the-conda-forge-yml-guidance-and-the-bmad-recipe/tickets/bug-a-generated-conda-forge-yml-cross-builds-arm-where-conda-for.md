---
id: 2
type: bug
title: "a generated conda-forge.yml cross-builds ARM where conda-forge has runners"
parent: epic-the-conda-forge-yml-guidance-and-the-bmad-recipe
covers: [MASON-CAP-26]
context: [docs/dreams/pyforge-mason.md, .agents/skills/conda-forge-expert/reference/conda-forge-yml-reference.md]
after: []
refined: true
hitl: false
risk: medium
severity: P2
surface: [".agents/skills/conda-forge-expert/**", ".agents/skills/mason-feedstock-platform-expansion/**"]
---

# a generated conda-forge.yml cross-builds ARM where conda-forge has runners

## Description

For a compiled recipe the conda-forge-expert skill writes a `conda-forge.yml` that builds `linux_aarch64` on `linux_64` and
`osx_arm64` on `osx_64`. conda-forge has runners for both platforms, and a core member asked for them in review. A
cross-built leg also skips its tests when conda-forge has no emulator for it, as on `osx_arm64`.

The renderer serves every new compiled recipe, so a wrong value would reach each feedstock that starts from it.

## Reproduction

At `9d469d589`, from the repository root, `render_conda_forge_yml(compiled=True, noarch_python=False, python_wheel=False)`
in `.agents/skills/conda-forge-expert/scripts/_cfy_template.py` returns a file with `build_platform: {linux_aarch64: linux_64,
osx_arm64: osx_64}` and no `provider`. Expected: `provider: {linux_aarch64: default, osx_arm64: default}` and no
`build_platform`.

The review: the staged-recipes pull request of `skillsctl`, number 36449, 2026-12-30, on its `conda-forge.yml`: "We don't
want to cross-compile, but use the native runners".

## Cause Hypothesis

The renderer was written when conda-forge had no ARM runner that was on by request. The skill's pages say a `provider` line
changes nothing, which holds only beside a `build_platform` line for the same platform.

## Acceptance Criteria

- **BUG-01 — Native ARM:** WHEN the skill renders a `conda-forge.yml` for a compiled recipe, the renderer shall set
  `provider` to `default` for `linux_aarch64` and `osx_arm64`.
- **BUG-02 — No cross-build:** The rendered file shall hold no `build_platform` entry for `linux_aarch64` or `osx_arm64`.
- **BUG-03 — Proof on conda-smithy:** WHEN the pinned conda-smithy rerenders a feedstock with the rendered file, conda-smithy
  shall place both legs on ARM runners.
- **BUG-04 — Guidance:** The skill's text shall name the native runner as the first choice for ARM and `build_platform` for
  platforms with no runner.
- **BUG-05 — Regression tests:** WHEN the test suite runs, the changed tests shall fail without the fix and pass with it.
- **BUG-06 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record proof in
  `bug-a-generated-conda-forge-yml-cross-builds-arm-where-conda-for-result.md` without editing this file (superseding `BUG-01` to `BUG-05`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "we need to add this to CFE / our repo in local-recipes -- so that our skill and LLMs know best practices".
- Decision: 2027-01-01, operator, on the Test Architect feedstock: "cross for ppc64le, keep native for arm64".
- Assumption: the operator did not ask for the renderer by name.

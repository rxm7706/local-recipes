---
title: "a generated conda-forge.yml cross-builds ARM where conda-forge has runners"
ticket: 2
status: built
baseline_revision: "9d469d589e00bc9eed296dbe00c2eb03f58c2a50"
---

# 55.2 result

MASON-CAP-26. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

`R` is `.agents/skills/conda-forge-expert/scripts/_cfy_template.py`.

## Fix

For a compiled recipe `R` writes `provider: {linux_aarch64: default, osx_arm64: default}` where it wrote a `build_platform`
map of the same two platforms.

## Acceptance

| Criterion | Evidence |
|---|---|
| BUG-01, BUG-02 | `test_maturin_compiled_emits_arm_block` in `tests/unit/test_recipe_generator.py` and `test_each_kind_gets_its_own_keys` in `tests/unit/test_submit_pr.py`. |
| BUG-03 | conda-smithy 2026.12.22 rerendered a copy of the Skill Forge feedstock, which builds for each platform, with the rendered file: `linux_aarch64` on `ubuntu-24.04-arm` and `osx_arm64` on `macos-15`. |
| BUG-04 | `reference/conda-forge-yml-reference.md` (Native first, Shapes 3 and 4, the baselines and the pre-seed section), `SKILL.md` G82 and G83, both `conda-forge.yml` templates, and the cross-compilation, platform-expansion and migration guides. Mason's own `mason-feedstock-platform-expansion` skill says the same. |
| BUG-05 | The four compiled cases of `test_each_kind_gets_its_own_keys` failed on the old assertion once `R` changed, and pass on the new one. |
| BUG-06 | Not used: the reproduction failed on the baseline. |

Not proved here: an ARM build of a new recipe on conda-forge's runners. The evidence is the rerendered job list.

## Review

Review 1, 2027-01-01, an independent agent that did not build this: BUG-04 not met, the others met.

| Finding | Severity | Answer |
| --- | --- | --- |
| G83, the migration guide and four passages of the curated page still taught the cross-build, and Mason's platform-expansion skill named both keys for one target | medium-high | all corrected; a search of `.agents/skills` for the two cross-build lines finds only the two places that say when not to use them |

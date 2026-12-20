---
name: "a-bmad-suite-member-s-conda-package-name-is-bmad-the-upstrea"
description: "A bmad-suite member's conda name is bmad-<upstream repo name>; its pin joins the suite test's baseline set"
metadata:
  type: feedback
---

A bmad-suite member's conda package name is bmad-<the upstream repository's base name>, even when its npm or PyPI name lacks the prefix. A new member's pin joins BASELINE_LOCAL_RECIPES_BMAD_PINS in `tests/packaging/test_bmad_suite_full_feature.py` in the same pull request, and no guard test is bent to fit another name.

**Why:** the operator corrected a proposal that named a member by its npm name; the recipes under recipes/bmad-* and the pin set follow the rule.

**How to apply:** read the upstream repository's name before naming the recipe.

Enforcement: prose — this record

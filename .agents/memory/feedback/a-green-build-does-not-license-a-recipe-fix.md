---
name: "a-green-build-does-not-license-a-recipe-fix"
description: "A green recipe build does not make a fix permitted; read the conda-forge-expert rule and the recipe's comments first"
metadata:
  type: feedback
---

A green local build says the recipe built, not that the fix is allowed. Story 25.19 lowered `python_min` on 13 recipes, all green, while the conda-forge-expert skill's rules 4 and 5 and `test_no_redundant_python_min.py` forbid it; an independent review caught it.

**Why:** the fix turned a `failed` into a `success`, the shape the acceptance criterion wanted, and the ruled record was already on `main` in another recipe and in the recipes' own CFE comments.

**How to apply:** before a fix class spans more than a few recipes, grep the skill for the field it touches and read each recipe's CFE comments; check `git show <base>:recipes/<name>/recipe.yaml` for the record it held; run `test-ci-meta`, not only the station suite. When an acceptance criterion pushes toward a value, treat an easy `success` as suspect.

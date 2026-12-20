# Python Version Policy (`python_min`)

Procedural rules for setting `python_min` in conda-forge recipes. The current floor (3.10) and the active build matrix are documented in `recipe-yaml-reference.md` § "Python Build Matrix"; this file covers when and how to apply each rule.

## Rules for setting `python_min`

1. **New `noarch: python` recipes (recipe.yaml v1)** — always use the CFEP-25 triad:
   ```yaml
   context:
     python_min: "3.10"        # global floor; increase if upstream requires it
   requirements:
     host:
       - python ${{ python_min }}.*
     run:
       - python >=${{ python_min }}
   tests:
     - python:
         imports: [mypackage]
         pip_check: true
         python_version: ${{ python_min }}.*
   ```

2. **New `noarch: python` recipes (meta.yaml v0)** — use:
   ```yaml
   {% set python_min = "3.10" %}
   requirements:
     host:
       - python {{ python_min }}
     run:
       - python >={{ python_min }}
   test:
     requires:
       - python {{ python_min }}
   ```

3. **When to use a value higher than `3.10`** — only when the upstream `python_requires` metadata explicitly requires a higher version. Always verify before setting `python_min` above the global floor.

4. **A `python_min` below the current floor stays when it is the release's range** (operator ruling 2026-12-16). `koalas` (3.5), `pandas-profiling` (3.7) and `typing` (2.7) are that case. SEL-004 and `tests/meta/test_no_redundant_python_min.py` flag only a value equal to the floor; that line is omitted because pinning supplies it. A new recipe the current matrix can build does not declare a lower `python_min`.

5. **Compiled packages** — use `python >=3.10` (no python_min variable; the build matrix handles versioning via the global pin).

6. **When reviewing existing recipes with `python_min: '3.9'`** — run `optimize_recipe` (SEL-002 will flag it) and update to `'3.10'` unless the upstream package's own `python_requires` is `>=3.9,<3.10` (i.e., genuinely 3.9-only).

7. **Overriding `python_min` upward on an abi3 binary recipe** — when the upstream Cargo.toml declares `pyo3 abi3-py3XX` with `XX > 10` (e.g. `abi3-py311`), set `python_min` in both `context:` AND a recipe-local `recipe/conda_build_config.yaml`:

   ```yaml
   # recipe.yaml
   context:
     python_min: "3.11"
   build:
     skip: not (match(python, python_min ~ ".*") and is_abi3)
     python:
       version_independent: ${{ is_abi3 }}
   ```

   ```yaml
   # recipe/conda_build_config.yaml
   python_min:
     - "3.11"
   ```

   Use the rustworkx-pattern skip rule (`not (match(python, python_min ~ ".*") and is_abi3)`), NOT the tree-sitter-pattern (`is_abi3 and not is_python_min`). The latter mis-aligns when `python_min` exceeds the pinning default — see SKILL.md G21. Full pattern documentation in [`abi3-matrix-collapse.md`](abi3-matrix-collapse.md).

## References

- [CFEP-25: python_min](https://github.com/conda-forge/cfep/blob/main/cfep-25.md)
- `recipe-yaml-reference.md` § "Python Build Matrix" — current matrix and floor history
- `abi3-matrix-collapse.md` — abi3 binary recipe matrix-collapse pattern

# Python Version Policy (`python_min`)

Procedural rules for setting `python_min` in conda-forge recipes. The conda-forge floor is the `python_min` value of conda-forge-pinning: read it there, never from a page (`recipe-yaml-reference.md` § "Python Build Matrix" has the command). This file covers when and how to apply each rule.

## Rules for setting `python_min`

1. **New `noarch: python` recipes (recipe.yaml v1)** — always use the CFEP-25 triad, and declare no `python_min`: the pinning supplies it.
   ```yaml
   requirements:
     host:
       - python ${{ python_min }}.*
     run:
       - python >=${{ python_min }}
   tests:
     - python:
         imports: [mypackage]
         pip_check: true
         python_version:
           - ${{ python_min }}.*
           - "*"
   ```
   The test runs on the floor and on the newest Python. A single version is a conda-smithy lint error (R1-004) unless `run` caps Python.

2. **New `noarch: python` recipes (meta.yaml v0)** — the same triad, with no `{% set python_min %}`:
   ```yaml
   requirements:
     host:
       - python {{ python_min }}.*
     run:
       - python >={{ python_min }}
   test:
     requires:
       - python {{ python_min }}.*
   ```

3. **When to set `python_min`** — only to go above the floor, when the upstream `requires-python` metadata asks for it: `context:` in v1, `{% set python_min = "3.X" %}` in v0. Verify the metadata first.

4. **A `python_min` below the floor** — the destination decides.
   - **Local mirror** (`recipes/` in this repo): it stays when it is the release's range (operator ruling 2026-12-16). `koalas` (3.5), `pandas-profiling` (3.7) and `typing` (2.7) are that case.
   - **Pull request to a feedstock or to staged-recipes**: drop it, unless `run` caps Python below the floor (operator decision of 2026-12-23). conda-forge's noarch page asks for the removal when the package's minimum is at or below the floor, and conda-smithy hints it (R-052, a hint and never an error).

   A value equal to the floor is deleted in both places. SEL-004 and `tests/meta/test_no_redundant_python_min.py` flag only that value. A new recipe the current matrix can build does not declare a lower `python_min`.

5. **Compiled packages** — no `python_min`. Declare plain `python` in `host` and `run`; the build matrix supplies the versions. Leave out the ones upstream does not support with `skip: match(python, "<3.X")`.

6. **When reviewing an existing recipe with a below-floor `python_min`** (for example `'3.9'`) — apply rule 4: keep it in the mirror, drop it from the outward pull request. Do not raise it to the floor as a new literal.

7. **Overriding `python_min` upward on an abi3 binary recipe** — when the upstream Cargo.toml declares a `pyo3 abi3-py3XX` above the floor (e.g. `abi3-py312` while the floor is below 3.12), set `python_min` in both `context:` AND a recipe-local `recipe/conda_build_config.yaml`:

   ```yaml
   # recipe.yaml
   context:
     python_min: "3.12"
   build:
     skip: not (match(python, python_min ~ ".*") and is_abi3)
     python:
       version_independent: ${{ is_abi3 }}
   ```

   ```yaml
   # recipe/conda_build_config.yaml
   python_min:
     - "3.12"
   ```

   Use the rustworkx-pattern skip rule (`not (match(python, python_min ~ ".*") and is_abi3)`), NOT the tree-sitter-pattern (`is_abi3 and not is_python_min`). The latter mis-aligns when `python_min` exceeds the pinning default — see SKILL.md G21. Full pattern documentation in [`abi3-matrix-collapse.md`](abi3-matrix-collapse.md).

## References

- [CFEP-25: python_min](https://github.com/conda-forge/cfep/blob/main/cfep-25.md)
- `recipe-yaml-reference.md` § "Python Build Matrix" — where to read the current matrix and floor
- `abi3-matrix-collapse.md` — abi3 binary recipe matrix-collapse pattern

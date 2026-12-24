# Testing Recipes Guide

Complete guide for testing conda-forge recipes locally and in CI.

## TDD Prove-It Pattern for Recipe Development

*From `test-driven-development`. Applies the RED-GREEN-REFACTOR cycle to conda recipe development.*

### Core Principle

Tests in a recipe are **proof**, not afterthoughts. Write the test section first — before you know if the build works — then iterate until the tests pass. "The build succeeded" is not the same as "the package is correct."

### RED-GREEN-REFACTOR for Recipes

**RED** — Write tests that will fail (because the package doesn't build yet):
```yaml
tests:
  - python:
      imports:
        - mypackage
        - mypackage.core       # fails until build completes
      pip_check: true          # fails until all deps are declared
  - script:
      - mycommand --version    # fails until entry_points are correct
```

**GREEN** — Iterate `trigger_build()` → `get_build_summary()` until all tests pass.

**REFACTOR** — Once green, tighten: remove duplicate imports, ensure every `python` test of a `noarch: python` package lists both `${{ python_min }}.*` and `"*"` under `python_version`.

### Prove-It Pattern: Fixing Failing Tests

When a test fails, apply this sequence — never skip a step:

```
1. Write a test that reproduces the failure (if not already in the recipe)
2. Confirm the test fails with the current recipe
3. Fix the root cause in the recipe (deps, entry_points, build script)
4. Confirm the test now passes
5. Do not remove the test — it is now a regression guard
```

**Anti-pattern**: Adding `pip_check: false` to silence a pip check failure without fixing the missing dependency. The failure is telling you something is wrong with `run:` requirements.

### Minimum Viable Test Section

Every recipe submitted to staged-recipes must have at minimum:

```yaml
# Python packages (noarch: python also needs python_version, see below)
tests:
  - python:
      imports:
        - mypackage
      pip_check: true

# Libraries / CLI tools
tests:
  - script:
      - mycommand --version
  - package_contents:
      lib:
        - mylib                    # libmylib.so, libmylib.dylib, mylib.dll
```

Recipes with no `tests:` section are flagged by `optimize_recipe()` with TEST-001. CI will accept them but reviewers will ask for tests.

### CFEP-25 Test Requirement for noarch: python

For `noarch: python` packages, every `python` test **must** name two Pythons, the floor and a newest one. The conda-forge lint fails a test that names one, or none, unless `run` caps Python with a `<` bound. The floor is conda-forge-pinning's `python_min`: declare no `python_min` unless upstream needs a higher one.

```yaml
tests:
  - python:
      imports:
        - mypackage
      pip_check: true
      python_version:
        - ${{ python_min }}.*   # floor
        - "*"                   # latest
```

Missing `python_version` in tests means the CFEP-25 triad is incomplete — `optimize_recipe()` SEL-002 will flag it.

---

## Testing Hierarchy

```
1. Lint recipe        → Catch syntax/policy errors
2. Render recipe      → Verify variable substitution
3. Build package      → Compile and package
4. Run tests          → Verify functionality
5. Install test       → Check installation works
```

## Quick Test Commands

```bash
# Lint with the pinned conda-smithy (from the repository root)
pixi run -e cfe validate recipes/my-package

# Render only (check variables)
rattler-build build -r recipe.yaml --render-only

# Full build
rattler-build build -r recipe.yaml -c conda-forge

# Build with debug output
rattler-build build -r recipe.yaml -c conda-forge -vvv
```

## Linting

### Why Lint?

Linting catches:
- Missing required fields
- Policy violations
- Common mistakes
- Best practice issues

### Running Linter

```bash
# From the repository root; one recipe per call
pixi run -e cfe validate recipes/my-package
```

`validate` lints with the conda-smithy that `CFE_CONDA_SMITHY_SPEC` in `pixi.toml` pins.

### Common Lint Errors

| Error | Solution |
|-------|----------|
| `missing license_file` | Add `license_file: LICENSE` |
| `missing maintainers` | Add `recipe-maintainers` in extra |
| `should be noarch` | Add `noarch: python` or justify arch-specific |
| `uses deprecated URL` | Use `files.pythonhosted.org`, not `pypi.io` |
| `missing stdlib` | Add `${{ stdlib("c") }}` with compilers |

## Local Building

### Using rattler-build

```bash
# Basic build
rattler-build build -r recipes/my-package/recipe.yaml -c conda-forge

# Specify target platform
rattler-build build -r recipe.yaml --target-platform linux-64 -c conda-forge
rattler-build build -r recipe.yaml --target-platform osx-arm64 -c conda-forge

# Keep build directory for debugging
rattler-build build -r recipe.yaml --keep-build -c conda-forge

# Render only (no actual build)
rattler-build build -r recipe.yaml --render-only
```

### Using conda-build

```bash
# Basic build
conda-build recipes/my-package -c conda-forge

# With variants
conda-build recipes/my-package -c conda-forge --variants "{'python': '3.12'}"

# Test existing package
conda-build --test /path/to/package.conda

# Keep work directory
conda-build recipes/my-package --keep-old-work
```

### Using build-locally.py

```bash
# Interactive platform selection
python build-locally.py

# Specific platform
python build-locally.py linux64
python build-locally.py win64
python build-locally.py osx64
python build-locally.py osxarm64

# Filter recipes
python build-locally.py --filter "my-*"
```

## Writing Tests

### Python Package Tests (recipe.yaml)

```yaml
tests:
  # Import test
  - python:
      imports:
        - mypackage
        - mypackage.submodule
        - mypackage.utils
      pip_check: true

  # CLI test
  - script:
      - mycommand --version
      - mycommand --help

  # Full test suite
  - script:
      - pytest tests/ -v --tb=short
    requirements:
      run:
        - pytest
        - pytest-cov
    files:
      source:
        - tests/
        - conftest.py
```

### Python Package Tests (meta.yaml)

```yaml
test:
  imports:
    - mypackage
    - mypackage.submodule

  commands:
    - pip check
    - mycommand --version
    - mycommand --help
    - pytest tests/ -v --tb=short

  requires:
    - pip
    - pytest
    - pytest-cov

  source_files:
    - tests/
    - conftest.py
```

### Library Tests (recipe.yaml)

```yaml
tests:
  # Check files exist
  - package_contents:
      lib:
        - mylib                    # libmylib.so, libmylib.dylib, mylib.dll
      include:
        - mylib/*.h
      bin:
        - mytool                   # mytool.exe on Windows

  # Run test program
  - script:
      - mytool --version
      - if: unix
        then: test -f $PREFIX/lib/libmylib${{ SHLIB_EXT }}
      - if: win
        then: if not exist %LIBRARY_BIN%\mylib.dll exit 1
```

### Library Tests (meta.yaml)

```yaml
test:
  commands:
    - mytool --version
    - test -f $PREFIX/lib/libmylib${SHLIB_EXT}           # [unix]
    - if not exist %LIBRARY_BIN%\mylib.dll exit 1        # [win]
    - test -f $PREFIX/include/mylib/header.h             # [unix]
```

## Test Strategies

### Minimal Tests (Required)

Every package needs at minimum:

```yaml
# Python
tests:
  - python:
      imports:
        - mypackage
      pip_check: true

# Library
tests:
  - package_contents:
      lib:
        - mylib                    # libmylib.so, libmylib.dylib, mylib.dll
```

### Comprehensive Tests

```yaml
tests:
  # 1. Import test
  - python:
      imports:
        - mypackage
        - mypackage.core
        - mypackage.utils
      pip_check: true

  # 2. CLI test
  - script:
      - mypackage --version
      - mypackage --help

  # 3. Unit tests
  - script:
      - pytest tests/unit -v
    requirements:
      run:
        - pytest
    files:
      source:
        - tests/unit/

  # 4. Downstream test (one `downstream:` item per package)
  - downstream: dependent-package
```

### Skip Problematic Tests

```yaml
tests:
  - script:
      # Skip network tests
      - pytest -k "not network" tests/
      # Skip slow tests
      - pytest -m "not slow" tests/
      # Skip GPU tests
      - pytest --ignore=tests/gpu/ tests/
    requirements:
      run:
        - pytest
```

### Platform-Specific Tests

```yaml
# recipe.yaml
tests:
  - script:
      - if: unix
        then:
          - test -f $PREFIX/lib/libfoo.so
          - ldd $PREFIX/lib/libfoo.so
      - if: osx
        then:
          - otool -L $PREFIX/lib/libfoo.dylib
      - if: win
        then:
          - if exist %LIBRARY_BIN%\foo.dll echo OK
```

## Testing Variants

### Test Multiple Python Versions

```bash
# Build a compiled recipe for one Python. Pass the platform file, which names
# c_stdlib (without it `stdlib("c")` does not render) and the channel (so no
# `-c`: "channel_sources and channels cannot both be set"), and leave the
# pinning file out: overlaid on it, a single-value override fails on the
# is_python_min zip key.
rattler-build build -r recipe.yaml -m .ci_support/linux64.yaml --variant python=3.12
rattler-build build -r recipe.yaml -m .ci_support/linux64.yaml --variant python=3.13
```

### Test with conda_build_config.yaml

```yaml
# conda_build_config.yaml for testing
python:
  - "3.12"
  - "3.13"

numpy:
  - "1.26"
  - "2.0"
```

## Debugging Failed Tests

### Inspect Build Environment

```yaml
tests:
  - script:
      # Debug output
      - echo "PREFIX=$PREFIX"
      - echo "PATH=$PATH"
      - which python
      - python --version
      - pip list
      - ls -la $PREFIX/lib/     # [unix]
      # Actual test
      - python -c "import mypackage"
```

### Keep Test Environment

```bash
# conda-build: keep environment
conda-build recipes/my-package --keep-old-work

# Check test env
ls /path/to/conda-bld/my-package_*/work
```

### Interactive Debugging

```bash
# Create test environment manually
mamba create -n test-env -c conda-forge -c local my-package pytest
mamba activate test-env

# Debug interactively
python -c "import mypackage; print(mypackage.__file__)"
pytest tests/ -v --pdb  # Drop into debugger on failure
```

## CI Testing

### View CI Logs

```bash
# GitHub Actions
gh run view --log

# Specific job
gh run view <run-id> --job=<job-id> --log
```

### Restart Failed Tests

```
@conda-forge-admin, please restart ci
```

### Test Configuration

```yaml
# conda-forge.yml
workflow_settings:
  store_build_artifacts: true  # Save for debugging
```

## Test Best Practices

### 1. Test What Matters

```yaml
# Good: Tests actual functionality
tests:
  - python:
      imports:
        - mypackage
      pip_check: true
  - script:
      - python -c "from mypackage import main_function; main_function()"

# Bad: Tests nothing useful
tests:
  - script:
      - echo "test passed"
```

### 2. Include pip_check

```yaml
tests:
  - python:
      imports:
        - mypackage
      pip_check: true  # Verify all dependencies resolved
```

### 3. Test CLI Tools

```yaml
tests:
  - script:
      - mytool --version  # Verify executable runs
      - mytool --help     # Verify help works
```

### 4. Don't Over-Test

```yaml
# Good: Quick import test
tests:
  - python:
      imports:
        - mypackage

# Excessive: Full test suite in CI
# (Better to run in upstream CI)
tests:
  - script:
      - pytest tests/ -v --cov --cov-report=xml
```

### 5. Handle Test Data

```yaml
tests:
  - script:
      - pytest tests/
    files:
      source:
        - tests/
        - data/test_data.json   # Include test data
```

## Test Matrix

### Testing Checklist

| Test Type | Priority | Example |
|-----------|----------|---------|
| Import | Required | `imports: [mypackage]` |
| pip_check | Required | `pip_check: true` |
| CLI --version | High | `mytool --version` |
| CLI --help | High | `mytool --help` |
| File existence | Medium | `test -f $PREFIX/lib/...` |
| Unit tests | Optional | `pytest tests/unit/` |
| Integration | Optional | `pytest tests/integration/` |

## Downloading artifacts from a PR (v8.14.0)

After staged-recipes' Azure CI publishes `.conda` files for a PR, the
v8.14.0 `pr-artifacts` pixi task / `download_pr_artifacts` MCP tool
pulls them down as a local `file://` mamba channel — no Azure UI
click-through, no PAT, no `az login`. Useful for reviewer smoke-tests
("install the artifact before approving") and offline test runs.

```bash
# 1. Fetch every conda_pkgs_* artifact from a PR (default = latest run).
pixi run -e cfe pr-artifacts 33693
# → build_artifacts/pr/33693/<buildId>/extracted/{linux-64,osx-64,win-64}/*.conda
# → build_artifacts/pr/33693/<buildId>/pr-artifacts.json  (manifest + cache key)

# 2. Install from the local channel into a throwaway env.
mamba create -n smoke -c file://$PWD/build_artifacts/pr/33693/<buildId>/extracted gh-copilot-cli
mamba run -n smoke gh-copilot --version

# Optional flags worth knowing:
#   --build-id 1536673        # skip gh-CLI lookup; download a specific run
#   --all-runs                # fetch every Azure rebuild on the PR
#   --platforms linux-64      # only extract one platform's subdir
#   --keep-zips               # preserve the .zip files alongside extracted/
#   --force                   # re-fetch even when pr-artifacts.json shows it cached
#   --json                    # emit the manifest to stdout (MCP consumes this)
```

The fetch is **anonymous and read-only** against the public
`conda-forge/feedstock-builds` Azure project; `_http.skip_auth=True` is
hard-wired to prevent `JFROG_API_KEY` / `GITHUB_TOKEN` from leaking
cross-host. Feedstock PRs work too — pass the full URL
(`https://github.com/conda-forge/<pkg>-feedstock/pull/N`) and the
check-row auto-detect picks up `<pkg>-feedstock`.

This is the inverse of v8.13.2's `recipe-build-cross` (which produces
artifacts locally when Azure CI doesn't cover the target platform).
Use `pr-artifacts` when CI did build; use `recipe-build-cross` when it
didn't.

## Resources

- [conda-build Testing](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#test-section)
- [rattler-build Tests](https://rattler-build.prefix.dev/latest/reference/recipe_file/#tests-section)
- [pytest Documentation](https://docs.pytest.org/)
- [Azure DevOps Build Artifacts REST API](https://learn.microsoft.com/en-us/rest/api/azure/devops/build/artifacts/list)

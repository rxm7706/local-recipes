# Version Pinning Reference

Comprehensive guide for dependency version pinning in conda recipes.

## Overview

Version pinning ensures:
- **Reproducible builds**: Same dependencies across builds
- **ABI compatibility**: Correct library versions at runtime
- **Solver performance**: Constrained solution space

## Pinning Hierarchy

```
Global pins (conda-forge-pinning)      <- base
    ↓ overridden by
recipe/conda_build_config.yaml
    ↓ narrowed by
inline requirements
```

Each lower level overrides or tightens the one above. On a feedstock the
"feedstock" and "recipe" variant files are the same
`recipe/conda_build_config.yaml`.

## Pin Expression Syntax

### Basic Constraints

| Expression | Meaning |
|------------|---------|
| `>=1.0` | Version 1.0 or newer |
| `<2.0` | Version before 2.0 |
| `>=1.0,<2.0` | Between 1.0 and 2.0 |
| `==1.2.3` | Exactly 1.2.3 |
| `!=1.2.0` | Not version 1.2.0 |
| `1.0.*` | Any 1.0.x version |

### Combined Constraints

```yaml
requirements:
  run:
    - numpy >=2.0
    - python >=3.12
    - click >=8.0,<9
```

## conda_build_config.yaml

### Global Pins (Root Level)

The global values live in conda-forge-pinning's `conda_build_config.yaml`.
Read them there; a copy on this page goes stale. In a `cfe` environment the
file is installed at the environment root:

```bash
grep -A6 -E '^(python|python_min|numpy):' "$CONDA_PREFIX/conda_build_config.yaml"
```

The floor for `noarch: python` (CFEP-25) is its `python_min`.

### Current Global Pins

These are managed globally and propagate via migrators. Read today's values:

```bash
grep -A6 -E '^(c_compiler_version|cxx_compiler_version|cuda_compiler_version|openssl|libboost_devel|hdf5|libarrow|pytorch):' "$CONDA_PREFIX/conda_build_config.yaml"
```

> **Important**: Never pin compiler versions manually in recipes. Use `${{ compiler("c") }}` and let the global pin resolve the version. The `compiler_stack` config option is deprecated.

### Recipe-Specific Override

```yaml
# recipes/mypackage/conda_build_config.yaml
python_min:
  - "3.12"  # Above the global floor: upstream requires it

numpy:
  - "2.0"   # Only build against numpy 2.0
```

### Pin Run As Build

Propagate build-time version to runtime:

```yaml
pin_run_as_build:
  python:
    min_pin: x.x
    max_pin: x.x
  numpy:
    min_pin: x.x
    max_pin: x.x
```

## Global Pinning (conda-forge-pinning)

conda-forge maintains global pins at:
https://github.com/conda-forge/conda-forge-pinning-feedstock

Key pins include:
- Python versions
- NumPy versions
- Compiler versions
- CUDA versions

### Checking Current Pins

```bash
# View pinning package
mamba search conda-forge-pinning -c conda-forge

# View specific pin
curl -s https://raw.githubusercontent.com/conda-forge/conda-forge-pinning-feedstock/main/recipe/conda_build_config.yaml | grep -A5 "^python:"
```

## pin_subpackage

Pin outputs within the same recipe.

### recipe.yaml Syntax

```yaml
requirements:
  run:
    # Default - a range, not an exact pin: version 1.2.3 gives >=1.2.3,<2.0a0.
    # The exact build needs exact=true.
    - ${{ pin_subpackage("libmypackage") }}

    # Upper bound only
    - ${{ pin_subpackage("libmypackage", upper_bound="x.x") }}
    - ${{ pin_subpackage("libmypackage", upper_bound="x.x.x") }}
    - ${{ pin_subpackage("libmypackage", upper_bound="x") }}

    # Exact pin
    - ${{ pin_subpackage("libmypackage", exact=true) }}

    # Lower and upper bounds
    - ${{ pin_subpackage("libmypackage", lower_bound="x.x", upper_bound="x.x.x") }}
```

### meta.yaml Syntax

```yaml
requirements:
  run:
    - {{ pin_subpackage('libmypackage') }}
    - {{ pin_subpackage('libmypackage', max_pin='x.x') }}
    - {{ pin_subpackage('libmypackage', max_pin='x.x.x') }}
    - {{ pin_subpackage('libmypackage', exact=True) }}
    - {{ pin_subpackage('libmypackage', min_pin='x.x', max_pin='x.x.x') }}
```

### Bound Examples

For package version `1.2.3`:

| `upper_bound` | Result |
|---------------|--------|
| `x` (default) | `>=1.2.3,<2.0a0` |
| `x.x` | `>=1.2.3,<1.3.0a0` |
| `x.x.x` | `>=1.2.3,<1.2.4.0a0` |
| `exact=true` | `==1.2.3` plus the build string |

The lower bound stays the full version unless `lower_bound` shortens it.

## pin_compatible

Pin to a package from host requirements.

### recipe.yaml Syntax

```yaml
requirements:
  host:
    - plotly
  run:
    - ${{ pin_compatible("plotly") }}
    - ${{ pin_compatible("plotly", upper_bound="x.x") }}
    - ${{ pin_compatible("plotly", lower_bound="x.x", upper_bound="x.x.x") }}
```

### meta.yaml Syntax

```yaml
requirements:
  host:
    - plotly
  run:
    - {{ pin_compatible('plotly') }}
    - {{ pin_compatible('plotly', max_pin='x.x') }}
```

The package name is a placeholder for one with no `run_exports`. Do not do this
with `numpy` (see § NumPy ABI Compatibility).

## run_exports

Automatically add runtime dependencies when package is used.

### Strong vs Weak

| Type | When applied |
|------|--------------|
| `strong` | Added to run when the package is a build or host dependency |
| `weak` | Added to run only when the package is a host dependency |
| `weak_constraints` | As `weak`, but into `run_constraints` |
| `strong_constraints` | As `strong`, but into `run_constraints` |
| `noarch` | Added only for downstream `noarch` packages |

### recipe.yaml

`run_exports` is a key of `requirements`. Under `build` rattler-build refuses the
recipe (`unknown field 'run_exports'`).

```yaml
requirements:
  run_exports:
    strong:
      - ${{ pin_subpackage(name, upper_bound="x.x") }}
    weak:
      - ${{ pin_subpackage(name, upper_bound="x") }}
```

### meta.yaml

```yaml
build:
  run_exports:
    - {{ pin_subpackage(name, max_pin='x.x') }}

  # OR with strength
  run_exports:
    strong:
      - {{ pin_subpackage(name, max_pin='x.x') }}
    weak:
      - {{ pin_subpackage(name, max_pin='x') }}
```

## Ignoring run_exports

Override automatic propagation.

### recipe.yaml

```yaml
requirements:
  ignore_run_exports:
    by_name:
      - libfoo           # Ignore this package's exports
      - libbar
    from_package:
      - ${{ compiler("cuda") }}  # Ignore all from CUDA
```

### meta.yaml

```yaml
build:
  ignore_run_exports:
    - libfoo
    - libbar

  ignore_run_exports_from:
    - {{ compiler('cuda') }}
```

## CFEP-25: python_min

Required for `noarch: python` packages. Declare no `python_min` at the floor:
conda-forge-pinning supplies it (see `python-min-policy.md`).

### recipe.yaml

```yaml
build:
  noarch: python

requirements:
  host:
    - python ${{ python_min }}.*
    - pip
  run:
    - python >=${{ python_min }}
```

### meta.yaml

```yaml
build:
  noarch: python

requirements:
  host:
    - python {{ python_min }}.*
    - pip
  run:
    - python >={{ python_min }}
```

### Override python_min

```yaml
# recipes/mypackage/conda_build_config.yaml
python_min:
  - "3.12"  # Package requires Python 3.12+
```

## Common Pinning Patterns

### Multi-Output Library

```yaml
# recipe.yaml
outputs:
  - package:
      name: libmypackage
    requirements:
      run_exports:
        - ${{ pin_subpackage("libmypackage", upper_bound="x.x") }}

  - package:
      name: mypackage
    requirements:
      host:
        - ${{ pin_subpackage("libmypackage", exact=true) }}
      run:
        - ${{ pin_subpackage("libmypackage", exact=true) }}
```

```yaml
# meta.yaml
outputs:
  - name: libmypackage
    build:
      run_exports:
        - {{ pin_subpackage('libmypackage', max_pin='x.x') }}

  - name: mypackage
    requirements:
      host:
        - {{ pin_subpackage('libmypackage', exact=True) }}
      run:
        - {{ pin_subpackage('libmypackage', exact=True) }}
```

### NumPy ABI Compatibility

```yaml
# recipe.yaml
requirements:
  host:
    - python
    - numpy
  run:
    - python
    - numpy

# meta.yaml
requirements:
  host:
    - python
    - numpy
  run:
    - python
    - numpy
```

`numpy` in `host` is enough: its `run_exports` sets the runtime range. Add
`numpy >=X` to `run` only when upstream needs a higher floor. Never
`pin_compatible` numpy: it makes the build's numpy the runtime floor.

### C/C++ Library ABI

```yaml
# recipe.yaml
requirements:
  run_exports:
    # Major version compatibility
    - ${{ pin_subpackage(name, upper_bound="x") }}

# meta.yaml
build:
  run_exports:
    - {{ pin_subpackage(name, max_pin='x') }}
```

### Strict Compatibility

```yaml
# recipe.yaml
requirements:
  run_exports:
    strong:
      - ${{ pin_subpackage(name, exact=true) }}

# meta.yaml
build:
  run_exports:
    strong:
      - {{ pin_subpackage(name, exact=True) }}
```

## run_constraints (meta.yaml: run_constrained)

Optional/soft dependencies with version constraints.

### recipe.yaml

```yaml
requirements:
  run_constraints:
    - scipy >=1.0           # If scipy installed, must be >=1.0
    - matplotlib >=3.0      # If matplotlib installed, must be >=3.0
```

### meta.yaml

```yaml
requirements:
  run_constrained:
    - scipy >=1.0
    - matplotlib >=3.0
```

## Variant Configuration

### Matrix Builds

```yaml
# conda_build_config.yaml
python:
  - "3.12"
  - "3.13"
  - "3.14"

numpy:
  - "2.1"
  - "2.3"

# Creates 6 variants: 3 python x 2 numpy
```

### Zip Keys

Build specific combinations only:

```yaml
# conda_build_config.yaml
python:
  - "3.12"
  - "3.13"
  - "3.14"

numpy:
  - "2.1"
  - "2.1"
  - "2.3"

zip_keys:
  - [python, numpy]

# Creates 3 variants: (3.12, 2.1), (3.13, 2.1), (3.14, 2.3)
```

### Excluding Combinations

rattler-build loads `variants.yaml` (or `conda_build_config.yaml`) found next
to `recipe.yaml`. To drop a combination use `build.skip` in the recipe; variant
files have no skip key:

```yaml
# recipe.yaml
build:
  skip:
    - win and match(python, "3.12.*")
```

## Platform-Specific Pins

```yaml
# conda_build_config.yaml
# macOS SDK — minimum is 11.0 since Feb 2026.
MACOSX_SDK_VERSION:
  - "11.0"          # [osx]
```

**CUDA.** The active variants are the pinning's `cuda_compiler_version` list; do
not copy it into a recipe. CUDA 11.8 was removed Jun 2025, and the old opt-back
through `.ci_support/migrations/cuda118.yaml` no longer works.

**Minimum GPU architecture** (optional): add `cuda_arch_version` to
`recipe/conda_build_config.yaml` and `cuda-arch ${{ cuda_arch_version }}.*` to the
`host` and test requirements; conda-forge CI sets `CONDA_OVERRIDE_CUDA_ARCH`
from it. Without the `.*` rattler-build refuses the spec ("missing range
specifier").

### Active Variant Matrix (May 2026)

This repository's `.ci_support/` holds these variant configs:

| Variant config | Platform | Purpose |
|---|---|---|
| `linux64.yaml` | linux-64 | Default Linux x86_64 build (no CUDA) |
| `linux64_cuda129.yaml` | linux-64 | Linux x86_64 with CUDA 12.9 |
| `linux64_cuda130.yaml` | linux-64 | Linux x86_64 with CUDA 13.0 |
| `linux64_cuda102.yaml`, `linux64_cuda110.yaml`, `linux64_cuda111.yaml`, `linux64_cuda112.yaml`, `linux64_cuda118.yaml`, `linux64_cuda120.yaml` | linux-64 | Older CUDA configs still on disk; do not build a new recipe against them |
| `linux_aarch64.yaml` | linux-aarch64 | Linux ARM64 (no CUDA) |
| `osx64.yaml` | osx-64 | macOS Intel |
| `osxarm64.yaml` | osx-arm64 | macOS Apple Silicon; the file the skill's local builder reads |
| `osx_arm64.yaml` | osx-arm64 | Same content as `osxarm64.yaml` |
| `win64.yaml` | win-64 | Windows x86_64 |
| `local_testing_overrides.yaml` | linux, osx | `c_stdlib_version` values for local builds, not for CI |

`linux64.yaml` and `linux_aarch64.yaml` no longer pin a Python or a `python_min` (May 2026 upstream change). A recipe at the default floor declares no `python_min`: conda-forge-pinning supplies it (SKILL.md § Python Version Policy rule 6).

### NVIDIA Tegra (ARM aarch64 SOC)

CUDA 12.9 packages can be built for NVIDIA Tegra devices on linux-aarch64. CUDA 13.0+ uses SBSA-compliant binaries — Tegra-specific builds are not required there. Source: conda-forge news, Jan 7, 2026.

### MPI Variants

External MPI packages were reorganized on **Jan 29, 2026** under the new label `conda-forge/label/mpi-external`. The old packages on `main` were marked broken to resolve solver issues.

```yaml
# conda_build_config.yaml — standard MPI matrix
mpi:
  - nompi
  - mpich
  - openmpi
```

Users who need an external (system) MPI implementation must enable the new label explicitly:

```bash
conda install -c conda-forge -c conda-forge/label/mpi-external mpich
```

## CI Support Files

Platform-specific configs a rerender writes into a feedstock's `.ci_support/`:

```
.ci_support/
├── linux_64_.yaml
├── linux_aarch64_.yaml
├── osx_64_.yaml
├── osx_arm64_.yaml
├── win_64_.yaml
└── linux_64_python3.12.yaml
```

### Example ci_support file

```yaml
# .ci_support/linux_64_python3.12.yaml (rerender writes it; never edit it)
c_compiler:
  - gcc
c_compiler_version:
  - "<the pinning's c_compiler_version on the day of the rerender>"
cxx_compiler:
  - gxx
cxx_compiler_version:
  - "<the pinning's cxx_compiler_version>"
python:
  - "3.12"
target_platform:
  - linux-64
```

## Debugging Pins

### Render Recipe

```bash
# rattler-build
rattler-build build -r recipe.yaml --render-only

# conda-build
conda-render recipes/mypackage
```

### Check Solver

```bash
# Check dependencies
mamba repoquery depends mypackage

# Check what needs this package
mamba repoquery whoneeds mypackage

# Solve environment
mamba create -n test --dry-run mypackage
```

### View Package Metadata

```bash
# From conda-forge
curl -s "https://conda.anaconda.org/conda-forge/linux-64/mypackage-1.0.0-py312h123_0.conda" | tar -xO info/index.json | jq
```

## Best Practices

### 1. Use Global Pins When Possible

Let conda-forge-pinning handle common dependencies:
```yaml
requirements:
  host:
    - python      # Uses global python versions
    - numpy       # Uses global numpy versions
```

### 2. Pin Libraries by Major.Minor

```yaml
requirements:
  run_exports:
    - ${{ pin_subpackage(name, upper_bound="x.x") }}
```

### 3. Use exact=true for Co-Built Outputs

```yaml
outputs:
  - package:
      name: libfoo
  - package:
      name: foo
    requirements:
      run:
        - ${{ pin_subpackage("libfoo", exact=true) }}
```

### 4. Document Version Constraints

```yaml
requirements:
  run:
    # Requires numpy 2.0+ for new API
    - numpy >=2.0
    # Python 3.11+ for tomllib
    - python >=3.11
```

### 5. Test Pin Ranges

Before submission, read the versions conda-forge builds today from the pinning
(`python_min` is the oldest Python, the last `python` entry the newest; `numpy`
is the version builds compile against), then test both ends:
```bash
grep -A6 -E '^(python|python_min|numpy):' "$CONDA_PREFIX/conda_build_config.yaml"

# Oldest Python
mamba create -n test-floor python=<python_min> mypackage

# Newest
mamba create -n test-newest python=<newest python> mypackage
```

## Common Issues

### Pin Too Strict

```yaml
# Problem: exact pins break on updates
requirements:
  run:
    - numpy ==1.26.0

# Solution: use range
requirements:
  run:
    - numpy >=1.26,<2.0
```

### Pin Too Loose

```yaml
# Problem: ABI breaks on major versions
requirements:
  run:
    - libfoo

# Solution: add constraint
requirements:
  run:
    - libfoo >=1.0,<2.0
```

### Missing run_exports

```yaml
# Problem: downstream packages don't get runtime dep
requirements:
  # No run_exports

# Solution: add run_exports for libraries
requirements:
  run_exports:
    - ${{ pin_subpackage(name, upper_bound="x.x") }}
```

## References

- [conda-forge Pinning Policy](https://conda-forge.org/docs/maintainer/pinning_deps/)
- [conda-forge-pinning Feedstock](https://github.com/conda-forge/conda-forge-pinning-feedstock)
- [CFEP-25: python_min](https://github.com/conda-forge/cfep/blob/main/cfep-25.md)
- [rattler-build Pinning](https://rattler-build.prefix.dev/latest/variants/)

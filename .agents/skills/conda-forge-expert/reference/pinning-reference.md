# Version Pinning Reference

Comprehensive guide for dependency version pinning in conda recipes.

## Overview

Version pinning ensures:
- **Reproducible builds**: Same dependencies across builds
- **ABI compatibility**: Correct library versions at runtime
- **Solver performance**: Constrained solution space

## Pinning Hierarchy

```
Global Pins (conda-forge-pinning)
    ↓
feedstock conda_build_config.yaml
    ↓
recipe conda_build_config.yaml
    ↓
inline requirements
```

Higher levels override lower levels.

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
    - python >=3.10
    - click >=8.0,<9
```

## conda_build_config.yaml

### Global Pins (Root Level)

```yaml
# conda_build_config.yaml (root of repo)
# Current conda-forge build matrix (as of Apr 2026):
python:
  - "3.10"
  - "3.11"
  - "3.12"
  - "3.13"
  # "3.14" added for win-arm64; Python 3.9 dropped Aug 2025

# NumPy 2.x is the global default since Jun 2025; 1.26 no longer in the matrix
numpy:
  - "2"

python_min:
  - "3.10"   # conda-forge floor; use this for noarch:python (CFEP-25)
```

### Current Global Pins (Apr 2026)

Key pins from conda-forge-pinning feedstock — these are managed globally and propagate via migrators:

| Package | Current Pin | Notes |
|---------|-------------|-------|
| **Python** | 3.10, 3.11, 3.12, 3.13 | 3.14 for win-arm64; 3.9 dropped Aug 2025 |
| **NumPy** | 2 | 1.26 removed from matrix Jun 2025 |
| **GCC (Linux)** | 14 | Updated; do not pin compiler version manually |
| **Clang (macOS)** | 19 | Updated; use `${{ compiler("c") }}` macro |
| **MSVC (Windows)** | 2022 | VS2022; `compiler_stack` deprecated |
| **CUDA** | 12.9 | Latest stable |
| **OpenSSL** | 3.5 | |
| **Boost** | 1.88 | |
| **HDF5** | 1.14.6 | |
| **Arrow** | 20.0–23.0 | Multiple variants supported |
| **PyTorch** | 2.9 | |
| **Qt5** | 5.15 | Qt6: 6.10 |

> **Important**: Never pin compiler versions manually in recipes. Use `${{ compiler("c") }}` and let the global pin resolve the version. The `compiler_stack` config option is deprecated.

### Recipe-Specific Override

```yaml
# recipes/mypackage/conda_build_config.yaml
python_min:
  - "3.11"  # Override global 3.10 minimum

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
    # Default - pins to exact build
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

| Bound | Result |
|-------|--------|
| `x` | `>=1,<2` |
| `x.x` | `>=1.2,<1.3` |
| `x.x.x` | `>=1.2.3,<1.2.4` |
| `exact=true` | `==1.2.3` |

## pin_compatible

Pin to a package from host requirements.

### recipe.yaml Syntax

```yaml
requirements:
  host:
    - numpy
  run:
    - ${{ pin_compatible("numpy") }}
    - ${{ pin_compatible("numpy", upper_bound="x.x") }}
    - ${{ pin_compatible("numpy", lower_bound="x.x", upper_bound="x.x.x") }}
```

### meta.yaml Syntax

```yaml
requirements:
  host:
    - numpy
  run:
    - {{ pin_compatible('numpy') }}
    - {{ pin_compatible('numpy', max_pin='x.x') }}
```

## run_exports

Automatically add runtime dependencies when package is used.

### Strong vs Weak

| Type | When applied |
|------|--------------|
| `strong` | Always propagated to run |
| `weak` | Propagated to run unless overridden |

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

Required for `noarch: python` packages.

### recipe.yaml

```yaml
context:
  python_min: "3.10"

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
    - python {{ python_min }}
    - pip
  run:
    - python >={{ python_min }}
```

### Override python_min

```yaml
# recipes/mypackage/conda_build_config.yaml
python_min:
  - "3.11"  # Package requires Python 3.11+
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
    - ${{ pin_compatible("numpy") }}

# meta.yaml
requirements:
  host:
    - python
    - numpy
  run:
    - python
    - {{ pin_compatible('numpy') }}
```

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

## run_constrained

Optional/soft dependencies with version constraints.

### recipe.yaml

```yaml
requirements:
  run_constrained:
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
  - "3.10"
  - "3.11"
  - "3.12"

numpy:
  - "1.26"
  - "2.0"

# Creates 6 variants: 3 python x 2 numpy
```

### Zip Keys

Build specific combinations only:

```yaml
# conda_build_config.yaml
python:
  - "3.10"
  - "3.11"
  - "3.12"

numpy:
  - "1.26"
  - "1.26"
  - "2.0"

zip_keys:
  - [python, numpy]

# Creates 3 variants: (3.10, 1.26), (3.11, 1.26), (3.12, 2.0)
```

### Excluding Combinations

```yaml
# conda_build_config.yaml
python:
  - "3.10"
  - "3.11"
  - "3.12"

# Skip Python 3.10 on Windows
skip:
  - python == "3.10"  # [win]
```

## Platform-Specific Pins

```yaml
# conda_build_config.yaml
# CUDA — active variants are 12.9 and 13.0 as of May 2026.
# CUDA 11.8 was removed Jun 2025; the legacy opt-back via .ci_support/migrations/cuda118.yaml
# no longer works (the migrations entry was removed from staged-recipes upstream).
cuda_compiler_version:
  - "12.9"          # [linux or win]
  - "13.0"          # [linux or win]

# macOS SDK — minimum is 11.0 since Feb 2026.
MACOSX_SDK_VERSION:
  - "11.0"          # [osx]
```

### Active Variant Matrix (May 2026)

The conda-forge staged-recipes repo ships these `.ci_support/*.yaml` variant configs:

| Variant config | Platform | Purpose |
|---|---|---|
| `linux64.yaml` | linux-64 | Default Linux x86_64 build (no CUDA) |
| `linux64_cuda129.yaml` | linux-64 | Linux x86_64 with CUDA 12.9 |
| `linux64_cuda130.yaml` | linux-64 | Linux x86_64 with CUDA 13.0 |
| `linux_aarch64.yaml` | linux-aarch64 | Linux ARM64 (no CUDA, NVIDIA Tegra excepted) |
| `osx_64.yaml` | osx-64 | macOS Intel |
| `osx_arm64.yaml` | osx-arm64 | macOS Apple Silicon (added May 2026) |
| `win64.yaml` | win-64 | Windows x86_64 |

`linux64.yaml` and `linux_aarch64.yaml` no longer pin `python: 3.12.* *_cpython` or set `python_min: '3.10'` (May 2026 upstream change). Recipes are now responsible for declaring their own `python_min` and Python matrix expectations — see SKILL.md § Python Version Policy rule #6.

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

Platform-specific configs in `.ci_support/`:

```
.ci_support/
├── linux_64_.yaml
├── linux_aarch64_.yaml
├── osx_64_.yaml
├── osx_arm64_.yaml
├── win_64_.yaml
└── linux_64_python3.10.yaml
```

### Example ci_support file

```yaml
# .ci_support/linux_64_python3.12.yaml
c_compiler:
  - gcc
c_compiler_version:
  - "14"          # GCC 14 as of Apr 2026
cxx_compiler:
  - gxx
cxx_compiler_version:
  - "14"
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

Before submission:
```bash
# Test with oldest supported version
mamba create -n test python=3.10 numpy=1.26 mypackage

# Test with newest
mamba create -n test python=3.12 numpy=2.0 mypackage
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
- [rattler-build Pinning](https://rattler-build.prefix.dev/latest/reference/variants/)

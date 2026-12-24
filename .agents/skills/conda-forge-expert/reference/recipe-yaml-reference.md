# recipe.yaml Reference (v1 Format)

Curated reference for the modern rattler-build recipe format — the
opinionated subset with rationale and worked examples.

> **For exhaustive coverage** of every schema key (top-level + `$defs`),
> see [`recipe-yaml-reference-full.md`](recipe-yaml-reference-full.md).
> That file is auto-generated from
> <https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json>
> by `pixi run -e cfe gen-yml-reference`; re-run after the
> upstream schema changes.

## Overview

The `recipe.yaml` format (v1) is the modern recipe format for conda-forge, introduced with rattler-build. It uses:
- `schema_version: 1` declaration
- `${{ }}` variable substitution (instead of Jinja2 `{{ }}`)
- `if/then/else` conditionals (instead of `# [selector]` comments)
- Valid YAML syntax throughout

## Basic Structure

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json
schema_version: 1

context:
  # Variables for use throughout the recipe

package:
  # Package name and version

source:
  # Source code location(s)

build:
  # Build configuration

requirements:
  # Dependencies

tests:
  # Test definitions

about:
  # Metadata

extra:
  # Additional data (maintainers, etc.)
```

## Context Section

Define variables for use throughout the recipe.

```yaml
context:
  name: my-package
  version: "1.2.3"
  python_min: "3.10"

  # Computed values
  major_minor: ${{ version.split('.')[0:2] | join('.') }}

  # Platform-specific
  lib_ext: ${{ ".dylib" if osx else ".so" if linux else ".dll" }}
```

### Using Context Variables

```yaml
package:
  name: ${{ name | lower }}
  version: ${{ version }}

source:
  url: https://example.com/${{ name }}-${{ version }}.tar.gz
```

## Package Section

```yaml
package:
  name: ${{ name | lower }}        # Package name (lowercase recommended)
  version: ${{ version }}          # Package version
```

### Naming Rules
- Lowercase letters, numbers, hyphens, underscores
- Must start with a letter
- No spaces or special characters

## Source Section

### Single URL Source

```yaml
source:
  url: https://files.pythonhosted.org/packages/source/m/my-package/my-package-1.0.0.tar.gz
  sha256: abc123...
```

### Multiple Sources

```yaml
source:
  - url: https://example.com/main-1.0.0.tar.gz
    sha256: abc123...
    target_directory: main

  - url: https://example.com/extra-1.0.0.tar.gz
    sha256: def456...
    target_directory: extra
```

### Git Source

```yaml
source:
  git: https://github.com/org/repo.git
  tag: v${{ version }}
  # OR
  branch: main
  # OR
  rev: abc123def456

  depth: 1                         # Shallow clone
```

### Local Source

```yaml
source:
  path: ../my-local-source
  use_gitignore: true              # Respect .gitignore
```

### Source Options

```yaml
source:
  url: https://example.com/source.tar.gz
  sha256: abc123...

  # Extraction
  target_directory: src            # Extract to subdirectory

  # Patches
  patches:
    - fix-build.patch
    - 0001-add-feature.patch

  # File operations
  file_name: custom-name.tar.gz    # Rename downloaded file
```

### Checksum Types

```yaml
source:
  url: https://example.com/source.tar.gz
  sha256: abc123...                # Preferred
  # OR
  sha1: abc123...
  # OR
  md5: abc123...                   # Least preferred
```

## Build Section

### Basic Build

```yaml
build:
  number: 0
  script:
    - ${{ PYTHON }} -m pip install . -vv --no-deps --no-build-isolation
```

### Platform-Specific Scripts

```yaml
build:
  script:
    - if: unix
      then: bash ${{ RECIPE_DIR }}/build.sh
    - if: win
      then: call %RECIPE_DIR%\bld.bat
```

### Noarch Packages

```yaml
build:
  noarch: python                   # Pure Python
  # OR
  noarch: generic                  # Architecture-independent
```

### Skip Conditions

The conda-forge build matrix is `3.10, 3.11, 3.12, 3.13, 3.14` (3.9 dropped Aug 2025), so any `py < 310` skip would be a no-op. Use `match(python, "<X.Y")` for higher floors.

> ⚠ **`py < N` is meta.yaml (v0) syntax — silently ignored by rattler-build in v1 recipe.yaml.** rattler-build does not auto-inject a `py` integer variable from the `python` variant string in staged-recipes/local builds, so `py < 311` evaluates against an undefined symbol and never fires. Verified empirically in cocoindex PR #33231 (May 2026). Always use `match(python, ...)` in v1.

```yaml
build:
  skip:
    - win                          # Skip on Windows
    - match(python, "<3.11")       # Upstream requires Python >= 3.11 (e.g. uses tomllib)
    - linux and aarch64            # Skip Linux ARM64
```

### Build String

```yaml
build:
  string: py${{ python | version_to_buildstring }}h${{ hash }}_${{ number }}
```

### Python Entry Points

```yaml
build:
  python:
    entry_points:
      - mycli = mypackage.cli:main
      - myserver = mypackage.server:run
```

### Skip PyC Compilation

```yaml
build:
  python:
    skip_pyc_compilation:
      - "mypackage/templates/**"
      - "mypackage/data/**"
```

### Files Include/Exclude

```yaml
build:
  files:
    include:
      - bin/*
      - lib/*.so
      - include/**/*.h
    exclude:
      - lib/*.a                    # Exclude static libraries
      - include/**/private.h
```

### Dynamic Linking

```yaml
build:
  dynamic_linking:
    rpaths:
      - lib/
      - $ORIGIN/../lib/

    missing_dso_allowlist:
      - "*/libcuda.so*"            # CUDA libraries
      - "*/nvcuda.dll"             # Windows CUDA

    overlinking_behavior: error    # error, warn, ignore
    overdepending_behavior: ignore
```

### Run Exports

A key of `requirements`, not of `build`: under `build` rattler-build refuses the
recipe (`unknown field 'run_exports'`).

```yaml
requirements:
  run_exports:
    strong:
      - ${{ pin_subpackage(name, upper_bound="x.x") }}
    weak:
      - ${{ pin_subpackage(name, upper_bound="x") }}
```

### Variant Control

```yaml
build:
  variant:
    use_keys:
      - python
      - numpy
    ignore_keys:
      - build_platform
    down_prioritize_variant: 1     # Lower priority in solver
```

## Requirements Section

### Basic Requirements

```yaml
requirements:
  build:
    # Build tools (run on build machine)
    - ${{ compiler("c") }}
    - ${{ stdlib("c") }}
    - cmake
    - ninja

  host:
    # Libraries linked against (target platform)
    - python
    - numpy
    - zlib

  run:
    # Runtime dependencies
    - python
    - numpy

  run_constrained:
    # Optional constraints
    - scipy >=1.0
```

> **Required:** Every recipe that uses a compiler (`c`, `cxx`, `rust`, `fortran`, `cuda`, `go-cgo`) **must** include a matching `stdlib` entry in `requirements.build`. Omitting it causes automatic rejection by conda-forge CI. **Exception:** `go-nocgo` (pure Go, no CGO) and the legacy `compiler("go")` do not require `stdlib`. The same rule applies to `meta.yaml` recipes — use `{{ compiler('c') }}` + `{{ stdlib('c') }}`.

### Conditional Dependencies

```yaml
requirements:
  build:
    - if: unix
      then:
        - ${{ compiler("c") }}
        - ${{ stdlib("c") }}
    - if: win
      then:
        - ${{ compiler("m2w64_c") }}
        - ${{ stdlib("m2w64_c") }}

  run:
    - if: linux
      then: __linux
    - if: osx
      then: __osx
    - if: win
      then: __win
```

### Pin Functions

```yaml
requirements:
  host:
    - ${{ pin_subpackage("libfoo", exact=true) }}
    - ${{ pin_compatible("numpy", upper_bound="x.x") }}

  run:
    - ${{ pin_subpackage("libfoo", upper_bound="x.x.x") }}
```

### Run Exports (in requirements)

```yaml
requirements:
  run_exports:
    strong:
      - ${{ pin_subpackage(name, upper_bound="x.x") }}
    weak:
      - openssl
    noarch:
      - python-dateutil
```

### Ignore Run Exports

```yaml
requirements:
  ignore_run_exports:
    by_name:
      - libfoo                     # Ignore specific package
    from_package:
      - ${{ compiler("cuda") }}    # Ignore all from CUDA
```

## Tests Section

Tests is a **list** of test definitions.

### Python Import Test

```yaml
tests:
  - python:
      imports:
        - mypackage
        - mypackage.submodule
      pip_check: true
      python_version: ${{ python_min }}.*
```

### Script Test

```yaml
tests:
  - script:
      - mycommand --version
      - mycommand --help
      - pytest tests/ -v
    requirements:
      run:
        - pytest
        - if: win
          then: m2-grep
    files:
      source:
        - tests/
```

### Package Contents Test

```yaml
tests:
  - package_contents:
      lib:
        - mylib                    # libmylib.so, libmylib.dylib, mylib.dll
      include:
        - mylib/*.h
      bin:
        - mytool                   # mytool.exe on Windows
      site_packages:
        - mypackage/__init__.py
```

The keys are `files`, `lib`, `include`, `bin`, `site_packages` and `strict`. A file
elsewhere in the package goes under `files` with its path from the prefix
(`share/mypackage/mypackage.jar`).

### Downstream Test

```yaml
tests:
  - downstream:
      - dependent-package
```

### Multiple Tests

```yaml
tests:
  - python:
      imports:
        - mypackage
      pip_check: true

  - script:
      - mypackage --version

  - package_contents:
      bin:
        - mypackage
```

## Outputs Section (Multi-Output)

### Basic Multi-Output

```yaml
outputs:
  - package:
      name: libmypackage
    build:
      script: build-lib.sh
    requirements:
      build:
        - ${{ compiler("c") }}
        - ${{ stdlib("c") }}
      run_exports:
        - ${{ pin_subpackage("libmypackage", upper_bound="x.x") }}
    tests:
      - script:
          - test -f $PREFIX/lib/libmypackage${{ SHLIB_EXT }}

  - package:
      name: mypackage
    build:
      script: build-python.sh
    requirements:
      host:
        - ${{ pin_subpackage("libmypackage", exact=true) }}
        - python
        - pip
      run:
        - ${{ pin_subpackage("libmypackage", exact=true) }}
        - python
    tests:
      - python:
          imports:
            - mypackage
```

### Staging Output (Shared Build)

A staging output builds once; each package output that names it under `inherit:`
gets its files. It replaces the top-level `cache:` key, which rattler-build now
refuses; `rattler-build migrate-recipe` rewrites an old recipe. A recipe with
`outputs:` names itself under `recipe:`, not `package:`.

```yaml
recipe:
  name: mypackage-split
  version: ${{ version }}

outputs:
  - staging:
      name: build-cache
    requirements:
      build:
        - ${{ compiler("c") }}
        - ${{ stdlib("c") }}
        - cmake
      host:
        - zlib
    build:
      script:
        - cmake -B build .
        - cmake --build build
        - cmake --install build --prefix ${{ PREFIX }}

  - package:
      name: libmypackage
    inherit: build-cache
    build:
      files:
        include:
          - lib/libmypackage*
          - include/mypackage/

  - package:
      name: mypackage-dev
    inherit: build-cache
    build:
      files:
        include:
          - lib/cmake/
          - lib/pkgconfig/
```

## About Section

```yaml
about:
  homepage: https://github.com/org/mypackage
  license: MIT                     # SPDX expression
  license_file: LICENSE
  license_family: MIT              # DEPRECATED but still accepted; omit in new recipes

  summary: Short one-line description
  description: |
    Longer multi-line description
    of the package.

  documentation: https://mypackage.readthedocs.io
  repository: https://github.com/org/mypackage

  prelink_message: Shown to the user at prelink time   # rarely used
```

> **Complete field set.** The 9 fields above are the *entire* `about:` schema for
> v1 `recipe.yaml` (`prefix-dev/recipe-format`, `additionalProperties: false`):
> `homepage`, `repository`, `documentation`, `license`, `license_file`,
> `license_family`, `summary`, `description`, `prelink_message`. Anything else —
> the v0 names `home`/`dev_url`/`doc_url`, **and `identifiers`** — is schema-invalid
> under `about:` in v1 and silently dropped by rattler-build (see SKILL.md G2).
> `license_family` is deprecated (omit in new recipes) but still accepted; **if
> present** its value must be a recognized family (`AGPL`, `LGPL`, `GPL`, `GPL2`,
> `GPL3`, `BSD`, `MIT`, `APACHE`, `PSF`, `CC`, `MOZILLA`, `PUBLIC-DOMAIN`,
> `PROPRIETARY`, `OTHER`, `NONE`) or `conda-build` errors — conda-smithy never
> lints the field's *presence*.

### License File Options

```yaml
about:
  license_file: LICENSE            # Single file

  # OR multiple files
  license_file:
    - LICENSE
    - NOTICE
    - THIRDPARTY.yml               # Bundled licenses
```

## Extra Section

```yaml
extra:
  recipe-maintainers:              # REQUIRED — non-empty list of GitHub handles
    - github-username-1
    - github-username-2

  recipe-maintainers-emeritus:     # Optional — former maintainers
    - retired-username

  feedstock-name: mypackage        # Optional — only if feedstock name != package
                                   # name; must NOT end with "-feedstock"

  # Arbitrary custom data — free-form, passed through into the package manifest
  custom:
    key: value
```

> **`extra:` is a free-form object** in the v1 schema (`prefix-dev/recipe-format`:
> *"a set of arbitrary values that are included in the package manifest"* — no
> fixed key set, no `additionalProperties: false`). The only lint-enforced rules:
> `recipe-maintainers` is **required** and must be a non-empty list (conda-smithy
> `NoMaintainers` / `MaintainersMustBeList`, on both v0 and v1); and
> `feedstock-name`, if present, must not end with `-feedstock`. **v0 and v1
> differ on every other key:** on **v1** any other key is accepted and un-linted
> (the unexpected-subsection check is gated `if recipe_version == 0`); on **v0
> `meta.yaml`** conda-smithy knows only `recipe-maintainers` + `feedstock-name`,
> so any other key (including `recipe-maintainers-emeritus` and `custom:`) draws
> an `UnexpectedSubsection` lint warning. Recognized conda-forge keys:
> `recipe-maintainers`, `recipe-maintainers-emeritus`, `feedstock-name`.

## Built-in Variables

### Platform Variables

| Variable | Description |
|----------|-------------|
| `linux` | True on Linux |
| `osx` | True on macOS |
| `win` | True on Windows |
| `unix` | True on Linux or macOS |

### Architecture Variables

| Variable | Description |
|----------|-------------|
| `x86` | 32-bit x86 |
| `x86_64` | 64-bit x86 |
| `aarch64` / `arm64` | 64-bit ARM |
| `ppc64le` | PowerPC 64-bit LE |
| `s390x` | IBM Z |

### Build Variables

| Variable | Description |
|----------|-------------|
| `build_platform` | Platform of build machine |
| `target_platform` | Platform of target |
| `PYTHON` | Python interpreter path |
| `PREFIX` | Install prefix |
| `SRC_DIR` | Source directory |
| `RECIPE_DIR` | Recipe directory |

### Extension Variables

| Variable | Description |
|----------|-------------|
| `SHLIB_EXT` | Shared library extension (.so, .dylib, .dll) |

There is no variable for the executable suffix: under `package_contents.bin` the
bare name also matches `name.exe` on Windows.

## Filter Functions

### String Filters

```yaml
${{ name | lower }}                # Lowercase
${{ name | upper }}                # Uppercase
${{ version | replace(".", "_") }} # Replace characters
${{ name | default("unknown") }}   # Default value
```

### Version Filters

```yaml
${{ python | version_to_buildstring }}  # "312" for Python 3.12
${{ version.split('.')[0] }}            # Major version
```

### Hash Filter

```yaml
${{ hash }}                        # Short hash of variant
```

## Jinja Functions

### Compiler Functions

```yaml
${{ compiler("c") }}               # C compiler
${{ compiler("cxx") }}             # C++ compiler
${{ compiler("fortran") }}         # Fortran compiler
${{ compiler("rust") }}            # Rust compiler
${{ compiler("go") }}              # Go compiler (no CGO)
${{ compiler("go-cgo") }}          # Go compiler with CGO
${{ compiler("m2w64_c") }}         # MinGW-w64 C (Windows)
```

### Standard Library

```yaml
${{ stdlib("c") }}                 # C standard library
${{ stdlib("m2w64_c") }}           # MinGW-w64 stdlib (Windows)
```

### Pin Functions

```yaml
# Pin to current version
${{ pin_subpackage("pkg") }}

# Pin with bounds
${{ pin_subpackage("pkg", upper_bound="x.x.x") }}
${{ pin_subpackage("pkg", lower_bound="x.x", upper_bound="x.x.x") }}

# Exact pin
${{ pin_subpackage("pkg", exact=true) }}

# Compatible pin
${{ pin_compatible("pkg", upper_bound="x.x") }}
```

### CDT Function

```yaml
${{ cdt("mesa-libgl-devel") }}     # Core Development Toolkit package
```

### Environment Access

```yaml
${{ env.get("MY_VAR") }}           # Get env var (empty if not set)
${{ env.get("MY_VAR", "default") }} # With default
```

### Match Function

```yaml
${{ match(python, ">=3.9") }}      # Version matching
```

## Complete Example

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json
schema_version: 1

context:
  name: example-package
  version: "2.1.0"
  python_min: "3.10"

package:
  name: ${{ name | lower }}
  version: ${{ version }}

source:
  url: https://files.pythonhosted.org/packages/source/${{ name[0] }}/${{ name }}/${{ name }}-${{ version }}.tar.gz
  sha256: 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef

build:
  number: 0
  noarch: python
  script: ${{ PYTHON }} -m pip install . -vv --no-deps --no-build-isolation
  python:
    entry_points:
      - example-cli = example_package.cli:main

requirements:
  host:
    - python ${{ python_min }}.*
    - pip
    - hatchling
  run:
    - python >=${{ python_min }}
    - click >=8.0
    - rich >=12.0
  run_constrained:
    # If an upper bound is needed, place it here — not in run (see DEP-002).
    - optional-dep >=1.0

tests:
  - python:
      imports:
        - example_package
        - example_package.cli
      pip_check: true
  - script:
      - example-cli --version
      - example-cli --help

about:
  homepage: https://github.com/org/example-package
  license: MIT
  license_file: LICENSE
  summary: An example Python package
  description: |
    This is an example package demonstrating
    the recipe.yaml format for conda-forge.
  documentation: https://example-package.readthedocs.io

extra:
  recipe-maintainers:
    - maintainer1
    - maintainer2
```

## 2025–2026 Platform Updates

Key conda-forge infrastructure changes that affect recipe authoring:

### Compiler Defaults

| Platform | Compiler | Changed |
|----------|----------|---------|
| Linux | GCC 14 / GFortran 14 | July 2025 |
| macOS | Clang 19 / libc++ 19 | July 2025 |
| Windows | Visual Studio 2022 (MSVC 19.4x) | June 2025 |

No recipe changes are needed unless you hardcode a compiler version. The `${{ compiler("c") }}` Jinja function always resolves to the current default.

### macOS Minimum Deployment Target

conda-forge raised the macOS minimum to **11.0** in February 2026.

- Do **not** set `MACOSX_DEPLOYMENT_TARGET=10.x` in build scripts.
- The SDK directory moved to **`/opt/conda-sdks`** in conda-smithy 3.54.0 (Dec 2025) — replacing the previous system SDK location. Local builders must export `OSX_SDK_DIR=/opt/conda-sdks` (or the project-local equivalent). See the conda-forge macOS SDK news entry, Dec 18, 2025.
- If your package must express a macOS minimum, use `run_constrained`:
  ```yaml
  requirements:
    run_constrained:
      - __osx >=11.0
  ```

### macOS Accelerate BLAS/LAPACK (July 2025)

A shim library now provides Accelerate Framework support on macOS 13.3+ as an alternative BLAS/LAPACK provider:

```bash
# Switch a single environment to Accelerate
conda install libblas=*=*_newaccelerate
```

Recipes that depend on `libblas`, `libcblas`, or `liblapack` automatically work with the new provider; no recipe changes are needed. Source: conda-forge news, Jul 31, 2025.

### CUDA Matrix

- CUDA 11.8 was **removed** from the default matrix in June 2025. To opt back in, copy `cuda118.yaml` to `.ci_support/migrations/`.
- Current default CUDA version: **12.9**.

### Python Build Matrix (as of Apr 2026)

| Status | Versions |
|--------|----------|
| Active | 3.10, 3.11, 3.12, 3.13, 3.14 |
| Dropped | 3.9 (Aug 2025), 3.8 (Feb 2024), PyPy (Aug 2024) |
| `python_min` | `"3.10"` — global CFEP-25 floor |

### rattler-build Environment Isolation (v0.62.0 — Apr 2026)

`rattler-build` now cleans environment variables before executing the build script and exposes a three-mode `--env-isolation` flag:

| Mode | Behavior |
|------|----------|
| `strict` | **Default.** Remaps `$HOME` to the build working directory; only allow-listed env vars pass through. |
| `conda-build` | Matches conda-build's looser semantics; use during migration. |
| `none` | Inherits the full host environment (debug only — never ship). |

To make a recipe portable across both modes, declare every variable the build script needs in `build.env`:

```yaml
build:
  script:
    env:
      MY_BUILD_FLAG: "1"          # exposed inside the script
      PIP_NO_INDEX: "1"
```

### rattler-build Multi-Output Script Discovery (v0.63.0 — Apr 22, 2026)

**Breaking change.** Multi-output recipes no longer auto-discover `build.sh`/`build.bat` files for individual outputs — each output must declare its build script explicitly:

```yaml
outputs:
  - package:
      name: libfoo
    build:
      script: build_lib   # → run scripts/build_lib.sh / scripts/build_lib.bat
  - package:
      name: foo
    build:
      script: build_py
```

Top-level (single-output) recipes still discover `build.sh`/`build.bat` automatically. Source: [rattler-build v0.63.0 release notes](https://github.com/prefix-dev/rattler-build/releases).

### rattler-build Debug Subcommand (v0.61.0 — Mar 2026)

The `--debug` flag was **removed** from build/test/render subcommands. Use the dedicated `rattler-build debug` subcommand instead:

```bash
# Old (no longer works on v0.61+):
# rattler-build build -r recipe.yaml --debug

# New:
rattler-build debug -r recipe.yaml
```

## References

- [rattler-build Documentation](https://rattler-build.prefix.dev/latest/)
- [Recipe Format Schema](https://github.com/prefix-dev/recipe-format)
- [conda-forge v1 Announcement](https://conda-forge.org/blog/2025/02/27/conda-forge-v1-recipe-support/)
- [CFEP-25: python_min](https://github.com/conda-forge/cfep/blob/main/cfep-25.md)
- [stdlib Migration](https://conda-forge.org/news/2024/03/24/stdlib-migration/)
- [conda-forge Pinning](https://github.com/conda-forge/conda-forge-pinning-feedstock)

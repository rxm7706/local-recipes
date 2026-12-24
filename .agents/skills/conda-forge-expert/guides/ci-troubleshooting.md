# CI Troubleshooting Guide

Comprehensive guide for diagnosing and fixing conda-forge CI build failures.

## Systematic Debug Protocol

*From `debugging-and-error-recovery` + `shipping-and-launch`. Apply this before diving into specific error sections below.*

### Six-Step Triage

**Stop-the-Line Rule**: If the build behaves unexpectedly, stop. Do not add workarounds. Understand the root cause first.

| Step | Action | For conda-forge builds |
|------|--------|----------------------|
| **1. Reproduce** | Confirm the failure is deterministic | `python build-locally.py linux-64` — does it fail locally? |
| **2. Localize** | Narrow to the failing component | Is it a lint/solve/compile/test/packaging error? Read the log section headers. |
| **3. Reduce** | Find the minimal failing case | Comment out test sections; remove optional deps; try `--render-only` first. |
| **4. Fix Root Cause** | Address the actual problem | Don't mask errors (`2>/dev/null`, `|| true`). Fix the real failure. |
| **5. Guard** | Prevent regression | Add the fix to the recipe, not as a build-phase workaround. |
| **6. Verify** | Confirm fix, not just absence of error | `get_build_summary()` → all platforms green; `analyze_build_failure` reports no issues. |

### Failure Category Quick-Lookup

The first column is the category `analyze_build_failure` returns for a log line of that shape (each row was run
through the analyzer on 2026-12-23). `BAT_SILENT_EXIT` is this guide's name for a cause, not an analyzer category.

| Category | Typical Pattern | Likely Fix |
|----------|----------------|-----------|
| `MISSING_DEPENDENCY` | `Cannot solve the request because of`, `No candidates were found for` | `check_dependencies()` → add missing dep or loosen pin |
| `SOURCE` | `sha256 checksum validation failed` | Recalculate with `curl -sL \| sha256sum` |
| `COMPILER` | `gcc: command not found`, `No CMAKE_C_COMPILER could be found` | Add `${{ compiler("c") }}` to `build:` requirements |
| `COMPILER` | `missing stdlib('c')` | Add `${{ stdlib("c") }}` alongside every `compiler()` |
| `RATTLER_SCHEMA` | `Template rendering failed: undefined value: No stdlib found for language: c` | The recipe is right and the variant is missing: pass the platform file, `-m .ci_support/<platform>.yaml`, which sets `c_stdlib` |
| `LINKER` | `undefined reference to` | Add library to `host:` requirements |
| `PYTHON` | `ModuleNotFoundError: No module named '...'` | Missing `run:` dep; check `pip_check` output |
| `TEST_FAILURE` | `FAILED tests/test_x.py::test_y - AssertionError` | Run the tests locally; a test that needs the network is skipped in the recipe's test command |
| `ENV_ISOLATION` | `curl ... failed ... sandbox`, `Cannot fetch ... during build phase` | Build-time network is on by default; a test must not fetch |
| `BUILD_TOOLS` | `meson: command not found` | Add `meson`, `ninja`, or `autotools` to `build:` requirements |
| `SYSTEM` | `No space left on device` | Reduce `-j` parallelism; clean intermediate files |
| `PACKAGING` (cause: `BAT_SILENT_EXIT`) | win-64 only: `× No license files were copied` (or other "this never ran") despite seemingly clean log; script halts after `pnpm`/`npm`/`yarn` line | `.cmd` shim invoked from `.bat` without `call` — see Windows § "Silent build.bat Termination" |

### Max Iteration Rule

**Stop after 5 fix-rebuild cycles** without a green build. At that point:
1. Call `analyze_build_failure` with the full error log
2. Check if a similar package on conda-forge solves the same problem (`gh search repos`)
3. Ask in `#help-c-cpp` or `#help-python` on the conda-forge Zulip (`conda-forge.zulipchat.com`) before continuing

### Pre-Submit Quality Gate

Before opening any PR to staged-recipes, verify all of these:

| Gate | Check | Tool |
|------|-------|------|
| Correctness | License file present, SHA256 correct, version matches | `validate_recipe()` |
| Security | No CVEs in deps, no git URLs for releases | `scan_for_vulnerabilities()` |
| Build | All target platforms pass locally | `get_build_summary()` all green |
| Standards | `stdlib()` present with compilers, no format mixing, no `context.python_min` unless above conda-forge's floor (or `run` caps Python below it) | `optimize_recipe()` — no STD-001/STD-002/SEL-002 |
| Submission | `gh auth` ok, fork exists, branch clean | `submit_pr(dry_run=True)` |

---

## Quick Diagnosis

### Check Build Status

```bash
# View recent CI runs
gh run list --repo conda-forge/my-package-feedstock

# View specific run
gh run view <run-id> --log

# Watch running build
gh run watch
```

### CI Platform Assignment

By conda-smithy's defaults, Linux, Windows and osx-arm64 (once enabled) build on GitHub Actions, osx-64 builds on Azure Pipelines, and ppc64le and s390x are emulated on GitHub Actions. `provider:` in `conda-forge.yml` picks the service for a build platform. GitHub Actions also handles rerendering and automerge for every feedstock.

| Platform | Default CI Provider | Build limit | Notes |
|----------|---------------------|------------|-------|
| Linux x86_64 | GitHub Actions | 6 hours | |
| Linux aarch64 | GitHub Actions | 6 hours | Opt-in |
| Linux ppc64le | GitHub Actions (emulated) | 6 hours | Opt-in |
| macOS x86_64 | Azure Pipelines | 6 hours | |
| macOS arm64 | GitHub Actions | 6 hours | Opt-in |
| Windows x86_64 | GitHub Actions | 6 hours | |
| Windows ARM64 | GitHub Actions | 6 hours | Opt-in; Python 3.14 cross-builds |
| Rerendering / automerge | GitHub Actions | N/A | Always |

### Common Status Indicators

| Status | Meaning | Action |
|--------|---------|--------|
| 🔴 Failed | Build or test error | Check logs |
| 🟡 Pending | Waiting for resources | Wait or re-trigger |
| 🟢 Success | All platforms passed | Ready to merge |
| ⚪ Skipped | Platform not built | Check skip conditions |

## Build Failures

### Dependency Not Found

**Error:**
```
PackagesNotFoundError: The following packages are not available:
  - my-dependency
```

**Causes:**
1. Package doesn't exist on conda-forge
2. Typo in package name
3. Package only on PyPI, not conda

**Solutions:**
```yaml
# 1. Check package exists
mamba search -c conda-forge my-dependency

# 2. Check correct name (PyPI vs conda)
# PyPI: my-package → conda: my_package or my-package

# 3. Submit dependency to conda-forge first
```

### Hash Mismatch

**Error:**
```
× sha256 checksum validation failed for "<output-dir>/src_cache/<key>_<file>"
```

**Causes:**
1. Source file changed upstream
2. Wrong URL (redirect page)
3. Copy/paste error

**Solutions:**
```bash
# Recalculate hash
curl -sL "https://actual-url/file.tar.gz" | sha256sum

# Use -L to follow redirects
curl -sL -o /dev/null -w "%{url_effective}" "https://short-url"
```

### Compiler Errors

**Error:**
```
error: unknown type name 'uint64_t'
error: 'for' loop initial declarations are only allowed in C99 mode
```

**Solutions:**
```yaml
# Add C standard (recipe.yaml; in meta.yaml the key is build.script_env with CFLAGS=-std=c99)
build:
  script:
    env:
      CFLAGS: -std=c99

# Or in CMakeLists.txt
set(CMAKE_C_STANDARD 99)
```

### Missing stdlib

**Error:**
```
Error: Package has compiler but missing stdlib
```

**Solution:**
```yaml
# recipe.yaml
requirements:
  build:
    - ${{ compiler("c") }}
    - ${{ stdlib("c") }}      # ADD THIS

# meta.yaml
requirements:
  build:
    - {{ compiler('c') }}
    - {{ stdlib('c') }}       # ADD THIS
```

### Linker Errors

**Error:**
```
undefined reference to `function_name'
ld: library not found for -lmylib
```

**Solutions:**
```yaml
# Add missing library to host
requirements:
  host:
    - libmylib

# Or add pkg-config
requirements:
  build:
    - pkg-config
```

## Platform-Specific Issues

### Windows

#### CMake/MSBuild Issues

**Error:**
```
MSBuild.exe not found
error MSB4019: The imported project was not found
```

**Solution:**
```yaml
# Use Ninja instead of MSBuild
requirements:
  build:
    - cmake
    - ninja      # NOT msbuild

# In build script
cmake -G "Ninja" ..
```

#### Path Issues

**Error:**
```
The filename or extension is too long
```

**Solution:**
```yaml
# conda-forge.yml: a shorter build folder on the Windows agents. A variable under
# build.script.env does not move the build folder, and
# azure.settings_win.variables.CONDA_BLD_PATH is deprecated for this key.
workflow_settings:
  build_workspace_dir:
    - os: win
      value: C:\bld
```

For a local build pass a short `--output-dir`.

#### Line Ending Issues

**Error:**
```
/bin/bash^M: bad interpreter
```

**Solution:**
```bash
# Convert to Unix line endings
dos2unix build.sh
```

#### Fat-LTO on Windows for large Rust+PyO3 packages

A widespread piece of recipe folklore says `CARGO_PROFILE_RELEASE_LTO: fat` on Windows Azure runners "blows past the 6-hour build timeout" for Rust+PyO3 packages with deep dependency graphs (e.g. ~600 crates including tree-sitter × ~70 grammars + hyper + tower + rustls + heed). This warning has appeared as a recipe-comment "do not enable" guard on several feedstocks.

**Empirically it is false** — when paired with the abi3 matrix-collapse pattern (one variant per platform instead of four). Live measurement: cocoindex 1.0.10 win_64 leg in https://github.com/conda-forge/cocoindex-feedstock/pull/11 finished in **9 minutes 45 seconds** with fat LTO + STRIP + 600+ transitive crates. The original concern is the **4× multiplier** of building py3.11 / py3.12 / py3.13 / py3.14 as separate variants — not fat LTO itself. With the abi3 collapse one win_64 variant pays the LTO cost once.

**Action**: if you find a `# CARGO_PROFILE_RELEASE_LTO: fat is intentionally NOT set` comment on a Rust+PyO3 recipe, that recipe is a candidate for the abi3 collapse pattern (see `reference/abi3-matrix-collapse.md`). Enable fat LTO + STRIP per the conda-forge.org Rust recipe template, apply the collapse, and watch the matrix shrink 4× along with the per-platform cost. **Do not** enable fat LTO without the matrix collapse if you can't measure the per-variant Windows cost — the 4× multiplier may be real for your dep graph even if the per-variant cost isn't.

#### Silent `build.bat` Termination After Calling a `.cmd` Shim (pnpm/npm/yarn)

**Symptom:** `build.bat` prints output up to a `pnpm`/`npm`/`yarn` invocation, then **silently terminates with no error**. Rattler-build proceeds to packaging and may fail later with a misleading error like `× No license files were copied` (because subsequent build steps that generate THIRDPARTY-* files never ran).

**Example log:**
```
=== Build environment ===
v24.14.1          ← node --version (node.exe)
10.33.2           ← pnpm --version (pnpm.cmd)
[script ends with exit 0; rattler-build moves to "Packaging new files"]
Error: × No license files were copied
```

**Root cause:** When a `.bat` invokes a `.cmd` shim (like `pnpm.cmd`, `npm.cmd`, `yarn.cmd`) **without `call`**, cmd.exe **transfers control** to the shim instead of recursing. When the shim returns, the parent `.bat` terminates rather than continuing to the next line. This is a long-standing cmd.exe footgun, not a rattler-build bug.

**Wrong:**
```bat
node --version || exit /b 1
pnpm --version || exit /b 1   :: pnpm is pnpm.cmd → terminates the script here
cargo --version || exit /b 1  :: never runs
```

**Right:**
```bat
node --version
if errorlevel 1 exit /b 1
call pnpm --version
if errorlevel 1 exit /b 1
cargo --version
if errorlevel 1 exit /b 1
```

**Rule:** In `build.bat`, prefix **every** invocation of a CLI that ships as a `.cmd`/`.bat` wrapper with `call`. Common offenders on conda-forge win-64:
- `pnpm` (pnpm.cmd)
- `npm` (npm.cmd)
- `yarn` (yarn.cmd)
- `npx` (npx.cmd)
- Any third-party CLI installed via npm

`call` is harmless on real `.exe` binaries (`node.exe`, `cargo.exe`, `rustc.exe`, etc.), so when in doubt, add it.

### macOS

#### SDK Version Issues

**Error:**
```
error: 'TARGET_OS_OSX' is not defined
SDK does not support deployment target
```

**Solution:**
```yaml
# conda_build_config.yaml — 11.0 is conda-forge's macOS floor; set these only to raise it
c_stdlib_version:          # [osx]
  - "12.0"                 # [osx]
MACOSX_SDK_VERSION:        # [osx]
  - "12.0"                 # [osx]
```

#### Code Signing

**Error:**
```
error: the signature was invalid
codesign failed
```

**Solution:**
```yaml
# Disable signing for local builds (recipe.yaml; in meta.yaml the key is build.script_env)
build:
  script:
    env:
      CODESIGN_IDENTITY: "-"
```

### Linux

#### glibc Version

**Error:**
```
version `GLIBC_2.28' not found
```

**Solution:**
```yaml
# recipe/conda_build_config.yaml — raise the glibc floor (default 2.17)
c_stdlib_version:   # [linux]
  - "2.28"          # [linux]
```

Keep `${{ stdlib("c") }}` in `requirements.build`. `os_version` in `conda-forge.yml` only picks the build image (AlmaLinux by default, not cos7); it does not raise the glibc floor.

**`os_version` values** in conda-smithy's schema: `alma10`, `rocky10`, `alma9`, `alma8`, `ubi8`, `cos7`.

#### Missing Libraries

**Error:**
```
libGL.so.1: cannot open shared object file
```

**Solution:**
```yaml
requirements:
  host:
    - libgl-devel    # [linux]
    - xorg-libx11    # [linux]
```

#### Segfault (Exit Code 139)

**Error:**
```
Exit code: 139 (segmentation fault)
```

**Causes:**
- vsyscall emulation issue in old kernels
- Memory corruption

**Solutions:**
```yaml
# Skip problematic tests
tests:
  - script:
      - if: not (linux and aarch64)
        then: pytest tests/

# Or use newer base image
```

## Test Failures

### Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'mypackage'
```

**Solutions:**
```yaml
# 1. Check package installed correctly
tests:
  - script:
      - python -c "import sys; print(sys.path)"
      - pip list | grep mypackage

# 2. Check entry point name matches
build:
  python:
    entry_points:
      - mycommand = mypackage.cli:main  # Check module path
```

### pip check Failures

**Error:**
```
mypackage 1.0.0 requires missing-dep, which is not installed
```

**Solutions:**
```yaml
# Add missing runtime dependency
requirements:
  run:
    - missing-dep

# Or if optional, remove pip_check
tests:
  - python:
      imports:
        - mypackage
      pip_check: false  # Disable if deps are optional
```

### Test Timeouts

**Error:**
```
Test timed out after 600 seconds
```

**Solutions:**
```yaml
# Skip slow tests
tests:
  - script:
      - pytest -k "not slow" tests/
```

### Network-Dependent Tests

**Error:**
```
ConnectionError: Failed to establish connection
requests.exceptions.ConnectionError
```

**Solution:**
```yaml
# Skip network tests in CI
tests:
  - script:
      - pytest -k "not network" tests/
      # OR
      - pytest -m "not network" tests/
```

## Resource Issues

### Out of Memory

**Error:**
```
MemoryError
Killed (signal 9)
```

**Solutions:**
```yaml
# Reduce parallelism
build:
  script:
    - make -j2  # Instead of -j$CPU_COUNT
```

### Disk Space

**Error:**
```
No space left on device
OSError: [Errno 28]
```

**Solutions:**
```yaml
# Clean up during build
build:
  script:
    - make
    - rm -rf build/temp  # Clean intermediate files
    - make install
```

## CI Configuration Issues

### Rerender Needed

**Error:**
```
Recipe needs rerendering
CI files out of date
```

**Solution:**
```bash
# Locally
conda-smithy rerender

# Or via bot
# Comment on PR:
@conda-forge-admin, please rerender
```

### Azure Pipelines

**Error:**
```
No hosted parallelism has been purchased or granted
```

**Solution:**
Wait for conda-forge's shared pool, or use GitHub Actions.

### GitHub Actions

**Error:**
```
Resource not accessible by integration
```

**Solution:**
Check feedstock permissions and re-authenticate.

## Bot Commands

### Restart Failed CI

```
@conda-forge-admin, please restart ci
```

### Rerender

```
@conda-forge-admin, please rerender
```

### Re-run Linter

```
@conda-forge-admin, please lint
```

### Close Bad Bot PR

Close the PR with the GitHub button; no admin command does it.

## Debugging Strategies

### Reproduce Locally

```bash
# Using docker (Linux builds)
python build-locally.py linux64

# Native build
rattler-build build -r recipe.yaml -c conda-forge

# With debug output
rattler-build build -r recipe.yaml -c conda-forge -vvv
```

### Inspect Build Environment

```yaml
# Add debug commands to script
build:
  script:
    - echo "PATH=$PATH"
    - echo "PREFIX=$PREFIX"
    - which python
    - python --version
    - env | sort
    - ls -la $SRC_DIR
    # ... actual build commands
```

### Check Rendered Recipe

```bash
# See final recipe after variable substitution
rattler-build build -r recipe.yaml --render-only

# For meta.yaml
conda-render recipes/mypackage
```

### Compare with Working Feedstock

```bash
# Find similar package
gh search repos "feedstock similar-package" --owner conda-forge

# Clone and compare
git clone https://github.com/conda-forge/similar-package-feedstock
diff -r my-recipe similar-package-feedstock/recipe
```

## Preventive Measures

### Pre-Submit Checklist

1. ✅ Lint locally: `pixi run -e cfe validate recipes/<name>` (the pinned conda-smithy)
2. ✅ Build locally: `python build-locally.py`
3. ✅ Test all platforms if possible
4. ✅ Check dependencies exist on conda-forge
5. ✅ Verify hashes are correct

### CI Configuration Best Practices

```yaml
# conda-forge.yml
bot:
  automerge: true
  inspection: hint

workflow_settings:
  store_build_artifacts: true  # For debugging
```

## Getting Help

### Request Review

```
@conda-forge/help-python ready for review
@conda-forge/help-c-cpp ready for review
@conda-forge/help-rust ready for review
```

### Open Issue

For infrastructure problems:
https://github.com/conda-forge/conda-forge.github.io/issues

### Community

- [Zulip](https://conda-forge.zulipchat.com/) — primary real-time channel (replaces Gitter)
- [Discourse](https://conda.discourse.group/) — read-only archive since Oct 2025; do not post new threads
- [conda-forge Blog](https://conda-forge.org/news/) — announcements and migration notices
- [Status Dashboard](https://conda-forge.org/status/) — active migrations, infrastructure incidents

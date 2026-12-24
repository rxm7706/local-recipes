# Getting Started with conda-forge

A step-by-step guide to creating and submitting your first conda-forge recipe.

## Prerequisites

### Required Tools

Install these tools before starting:

```bash
# Using pixi (recommended)
pixi global install rattler-build
pixi global install conda-smithy
pixi global install grayskull

# OR using conda/mamba
mamba install -c conda-forge rattler-build conda-smithy grayskull
```

### Accounts Needed

1. **GitHub account** - Required for submitting recipes
2. **conda-forge membership** - Automatic after first merged PR

## Before You Start: Clarify the Package

*From `idea-refine` + `spec-driven-development`. Answer these before generating a recipe.*

**Three questions to answer first:**

1. **Does it already exist on conda-forge?**
   ```bash
   mamba search -c conda-forge my-package
   # or
   curl -s "https://anaconda.org/conda-forge/my-package" | grep -i "not found"
   ```
   If yes, the answer is an update, not a new recipe.

2. **Does it belong on conda-forge?** Check: is it a widely-used package? Does it have a stable release (not a pre-release)? Does it have a clear license? If uncertain, check the [conda-forge staged-recipes guidelines](https://github.com/conda-forge/staged-recipes#before-you-start).

3. **What are the dependencies?** Before generating, look at the upstream `pyproject.toml` or `setup.cfg` to understand `install_requires`. Run `check_dependencies()` early — missing conda-forge dependencies require separate recipes and can block your PR for weeks.

Once all three are answered, proceed.

## Quick Start Workflow

```
1. Generate recipe → 2. Customize → 3. Lint → 4. Build locally → 5. Submit PR
```

## Step 1: Generate a Recipe

### For Python Packages (PyPI)

```bash
# Using grayskull (generates recipe.yaml; review python_min and the source URL)
grayskull pypi --use-v1-format --strict-conda-forge my-package
grayskull pypi --use-v1-format --strict-conda-forge my-package==1.2.3  # Specific version

# Using rattler-build (generates recipe.yaml; -w writes it, else it prints to stdout)
rattler-build generate-recipe pypi -w my-package
```

### For R Packages (CRAN)

```bash
grayskull cran --use-v1-format my-package
rattler-build generate-recipe cran -w my-package
```

### From Templates

Copy a template from `templates/` and customize:

```bash
cp templates/python/noarch-recipe.yaml recipes/my-package/recipe.yaml
```

## Step 2: Customize the Recipe

### Essential Fields to Update

```yaml
# recipe.yaml (v1 format)
context:
  name: my-package           # Package name
  version: "1.2.3"           # Version
  # python_min: "3.12"       # noarch only, and only above conda-forge's floor

source:
  sha256: ACTUAL_HASH        # Get from PyPI or curl

about:
  license: MIT               # SPDX identifier
  license_file: LICENSE      # Must exist in source

extra:
  recipe-maintainers:
    - your-github-username   # Your GitHub username
```

### Get the SHA256 Hash

```bash
# From PyPI
curl -sL "https://files.pythonhosted.org/packages/source/m/my-package/my-package-1.2.3.tar.gz" | sha256sum

# From URL
curl -sL "https://github.com/org/repo/archive/v1.2.3.tar.gz" | sha256sum
```

### Check Dependencies Exist

All dependencies must already exist in conda-forge:

```bash
# Search for a package
mamba search -c conda-forge numpy

# Check if package exists
curl -s "https://conda.anaconda.org/conda-forge/noarch/repodata.json" | jq '.packages | keys | map(select(startswith("my-dep")))' | head
```

## Step 3: Lint the Recipe

**Always lint before building or submitting:**

```bash
# From the repository root: lints with the pinned conda-smithy
pixi run -e cfe validate recipes/my-package
```

### Common Lint Errors

| Error | Fix |
|-------|-----|
| `missing license_file` | Add `license_file: LICENSE` to about section |
| `missing recipe-maintainers` | Add your GitHub username to extra section |
| `should be noarch: python` | Add `noarch: python` for pure Python packages |
| `invalid license` | Use SPDX format (e.g., `MIT`, `Apache-2.0`) |

## Step 4: Build Locally

### Using rattler-build (Modern)

```bash
# Basic build
rattler-build build -r recipes/my-package/recipe.yaml -c conda-forge

# For specific platform
rattler-build build -r recipes/my-package/recipe.yaml \
  --target-platform linux-64 -c conda-forge
```

### Using conda-build (Legacy)

```bash
conda-build recipes/my-package -c conda-forge
```

### Using build-locally.py

```bash
# Interactive
python build-locally.py

# Specific platform
python build-locally.py linux64
python build-locally.py win64
python build-locally.py osx64
```

## Step 5: Submit to conda-forge

### Fork and Clone staged-recipes

```bash
# Fork https://github.com/conda-forge/staged-recipes on GitHub first
git clone https://github.com/YOUR-USERNAME/staged-recipes.git
cd staged-recipes
git remote add upstream https://github.com/conda-forge/staged-recipes.git
```

### Create a Branch

```bash
git checkout -b add-my-package
```

### Add Your Recipe

```bash
# Copy your recipe
cp -r /path/to/recipes/my-package recipes/

# Or create directly
mkdir -p recipes/my-package
# ... create recipe.yaml or meta.yaml
```

### Commit and Push

```bash
git add recipes/my-package
git commit -m "Add my-package recipe"
git push origin add-my-package
```

### Create Pull Request

1. Go to https://github.com/conda-forge/staged-recipes
2. Click "New pull request"
3. Select your branch
4. Fill in the template
5. Submit

### PR Checklist

Use the live template, never a hand-written list: fetch `.github/pull_request_template.md` from `conda-forge/staged-recipes` and tick its boxes ([G63](../SKILL.md)).

## Recipe Format Choice

### Use recipe.yaml (v1) When:
- Starting new packages
- Want cleaner YAML syntax
- Need complex conditionals
- Using rattler-build

### Use meta.yaml (legacy) When:
- Contributing to existing feedstock
- Need conda-build specific features
- More examples available online

## Complete Example: Python Package

### recipe.yaml (Modern)

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json
schema_version: 1

context:
  name: example-package
  version: "1.0.0"

package:
  name: ${{ name | lower }}
  version: ${{ version }}

source:
  url: https://files.pythonhosted.org/packages/source/${{ name[0] }}/${{ name }}/${{ name }}-${{ version }}.tar.gz
  sha256: abc123def456...

build:
  number: 0
  noarch: python
  script: ${{ PYTHON }} -m pip install . -vv --no-deps --no-build-isolation

requirements:
  host:
    - python ${{ python_min }}.*
    - pip
    - hatchling
  run:
    - python >=${{ python_min }}
    - click >=8.0
    - requests

tests:
  - python:
      imports:
        - example_package
      pip_check: true
      python_version:
        - ${{ python_min }}.*
        - "*"
  - script:
      - example-cli --version

about:
  homepage: https://github.com/org/example-package
  license: MIT
  license_file: LICENSE
  summary: An example Python package

extra:
  recipe-maintainers:
    - your-github-username
```

### meta.yaml (Legacy)

```yaml
{% set name = "example-package" %}
{% set version = "1.0.0" %}

package:
  name: {{ name|lower }}
  version: {{ version }}

source:
  url: https://files.pythonhosted.org/packages/source/{{ name[0] }}/{{ name }}/{{ name }}-{{ version }}.tar.gz
  sha256: abc123def456...

build:
  number: 0
  noarch: python
  script: {{ PYTHON }} -m pip install . -vv --no-deps --no-build-isolation

requirements:
  host:
    - python {{ python_min }}.*
    - pip
    - hatchling
  run:
    - python >={{ python_min }}
    - click >=8.0
    - requests

test:
  imports:
    - example_package
  commands:
    - pip check
    - example-cli --version
  requires:
    - pip
    - python {{ python_min }}.*

about:
  home: https://github.com/org/example-package
  license: MIT
  license_file: LICENSE
  summary: An example Python package

extra:
  recipe-maintainers:
    - your-github-username
```

## After Your PR is Merged

1. **Feedstock Created**: A new repo `my-package-feedstock` is created
2. **Team Added**: You're added to the maintainer team
3. **Package Available**: Within ~30 minutes on conda-forge
4. **Auto-Updates**: Bot will create PRs for new versions

### Install Your Package

```bash
mamba install -c conda-forge my-package
```

## Common Issues

### "Dependency not found"

All dependencies must exist on conda-forge. Submit dependencies first.

### "Hash mismatch"

Re-download and recalculate:
```bash
curl -sL "URL" | sha256sum
```

### "Build fails on Windows"

- Check path separators (`/` vs `\`)
- Use `ninja` instead of `make`
- Add Windows-specific dependencies

### "noarch: python not suitable"

Remove `noarch: python` if package has:
- Compiled extensions
- Platform-specific code
- Entry points with shebangs

## Next Steps

- Read [Migration Guide](migration.md) to convert between formats
- Read [CI Troubleshooting](ci-troubleshooting.md) for build failures
- Read [Feedstock Maintenance](feedstock-maintenance.md) for updates

## Resources

- [conda-forge Documentation](https://conda-forge.org/docs/)
- [staged-recipes Repository](https://github.com/conda-forge/staged-recipes)
- [rattler-build Documentation](https://rattler.build/latest/)
- [Example Feedstocks](https://github.com/conda-forge?q=feedstock&type=all)

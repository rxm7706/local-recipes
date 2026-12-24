#!/usr/bin/env python3
"""
Recipe validation script for conda-forge recipes.

Validates both meta.yaml and recipe.yaml formats against conda-forge best practices.
Designed to be portable and work in enterprise/air-gapped environments.

Usage:
    python validate_recipe.py recipes/my-package
    python validate_recipe.py recipes/my-package/recipe.yaml
    python validate_recipe.py --strict recipes/my-package
    python validate_recipe.py --json recipes/my-package
"""

from __future__ import annotations

import argparse
import json
import re
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from typing import Iterator, NamedTuple

try:
    import yaml
    YAML_AVAILABLE = True
except ImportError:
    yaml = None  # type: ignore[assignment]
    YAML_AVAILABLE = False


class ValidationResult(NamedTuple):
    """Result of recipe validation."""
    passed: bool
    errors: list[str]
    warnings: list[str]
    info: list[str]
    rattler_lint_ran: bool = False


def normalize_path(path: Path) -> Path:
    """Find the recipe file from a path (file or directory)."""
    if path.is_file():
        return path

    # Check for recipe files in order of preference
    for name in ["recipe.yaml", "meta.yaml"]:
        recipe_path = path / name
        if recipe_path.exists():
            return recipe_path

    raise FileNotFoundError(f"No recipe file found in {path}")


#: The pixi.toml ``[feature.cfe-tasks.activation.env]`` key that spells the conda-smithy the lint runs (steward
#: Story 159.3).
SMITHY_SPEC_ENV = "CFE_CONDA_SMITHY_SPEC"
#: A machine's first ``pixi exec`` solve downloads the linter's own environment; a timeout is then a reported
#: failure, never "not available".
LINT_TIMEOUT_S = 600


def conda_smithy_spec() -> str | None:
    """The one pinned spelling of the conda-smithy the lint runs (``conda-smithy==<version>``).

    ``pixi run`` exports it from pixi.toml's ``[feature.cfe-tasks.activation.env]``; a process pixi did not start
    reads the
    same key from the manifest. ``None`` when neither says.
    """
    spec = os.environ.get(SMITHY_SPEC_ENV)
    if spec:
        return spec
    from _paths import get_repo_root

    root = get_repo_root()
    if root is None:
        return None
    try:
        manifest = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return None
    tasks = manifest.get("feature", {}).get("cfe-tasks", {})
    value = tasks.get("activation", {}).get("env", {}).get(SMITHY_SPEC_ENV)
    return value if isinstance(value, str) and value else None


# pypi.io and pypi.org/packages/ only redirect to the host the files are on.
_LEGACY_PYPI_SOURCE = re.compile(r"https?://pypi\.(?:io|org)/packages/")
PYPI_SOURCE_HOST_RULE = (
    "a PyPI source URL is https://files.pythonhosted.org/packages/source/<letter>/<name>/<file>, "
    "not pypi.io or pypi.org/packages"
)


#: The files conda-smithy's linter looks for in a recipe folder, its parent and its grandparent
#: (`find_local_config_file`, conda-smithy 2026.12.22).
_LINT_CONTEXT_FILES = ("conda-forge.yml", "conda_build_config.yaml", "variants.yaml")


def run_external_lint(recipe_path: Path) -> tuple[list[str], list[str], bool]:
    """
    Run an external schema linter on the recipe.

    Uses ``conda-smithy recipe-lint --conda-forge <dir>`` — the same linter
    conda-forge runs in CI. ``conda-smithy`` calls into
    ``rattler-build-conda-compat`` for v1 ``recipe.yaml`` recipes and uses
    its native v0 linter for ``meta.yaml``. It runs through
    ``pixi exec --spec <pin>`` (steward Story 159.3): conda-smithy cannot
    join an environment, so no environment carries it.

    Returns (errors, warnings, ran).
    ``ran`` is False only when ``pixi`` is not on PATH or no pin is spelled;
    a timeout is a reported failure.

    A folder that holds both formats is linted as a temporary copy without the
    other format's file: conda-smithy stops at "contains both `meta.yaml` and
    `recipe.yaml`" and reports nothing about the recipe itself.
    The copy keeps the configuration files the linter reads from the two folders
    above the recipe; a copy that fails is reported as an error.
    """
    pixi = shutil.which("pixi")
    spec = conda_smithy_spec()
    if not pixi or not spec:
        return [], [], False

    recipe_dir = recipe_path.parent if recipe_path.is_file() else recipe_path
    other = {"recipe.yaml": "meta.yaml", "meta.yaml": "recipe.yaml"}.get(recipe_path.name)

    try:
        with tempfile.TemporaryDirectory() as tmp:
            lint_dir = recipe_dir
            if other and (recipe_dir / other).is_file():
                # conda-smithy also reads `_LINT_CONTEXT_FILES` from the recipe's parent and
                # grandparent. The copy sits two private folders deep, with the real ones'
                # files beside it: nothing is lost, and nothing is read from the shared
                # temporary folder, where another user could leave such a file.
                real = recipe_dir.resolve()
                lint_dir = Path(tmp) / real.parent.name / real.name
                try:
                    shutil.copytree(
                        recipe_dir, lint_dir, ignore=shutil.ignore_patterns(other), ignore_dangling_symlinks=True
                    )
                    for source_dir, target_dir in ((real.parent, lint_dir.parent), (real.parent.parent, Path(tmp))):
                        for name in _LINT_CONTEXT_FILES:
                            if (source_dir / name).is_file():
                                shutil.copy2(source_dir / name, target_dir / name)
                except (shutil.Error, OSError) as exc:
                    return [
                        f"conda-smithy: could not copy {recipe_dir} to lint it without {other}: {exc}"
                    ], [], True
            proc = subprocess.run(
                [pixi, "exec", "--spec", spec, "conda-smithy", "recipe-lint", "--conda-forge", str(lint_dir)],
                capture_output=True,
                text=True,
                timeout=LINT_TIMEOUT_S,
            )
    except subprocess.TimeoutExpired:
        return [
            f"conda-smithy: lint timed out after {LINT_TIMEOUT_S} s ({spec}; a machine's first `pixi exec` "
            "solve downloads the linter's own environment)"
        ], [], True
    except (FileNotFoundError, OSError):
        return [], [], False

    combined = proc.stdout + proc.stderr
    errors: list[str] = []
    warnings: list[str] = []

    _ERROR_RE = re.compile(r"^\[?error\]?:?\s*", re.IGNORECASE)
    _WARN_RE = re.compile(r"^\[?warning\]?:?\s*", re.IGNORECASE)
    _SKIP_RE = re.compile(r"^(linting|checking|info:|note:|$)", re.IGNORECASE)

    for line in combined.splitlines():
        line = line.strip()
        if not line or _SKIP_RE.match(line):
            continue
        ll = line.lower()
        if ll.startswith("[error]") or ll.startswith("error:"):
            errors.append("conda-smithy: " + _ERROR_RE.sub("", line))
        elif ll.startswith("[warning]") or ll.startswith("warning:"):
            warnings.append("conda-smithy: " + _WARN_RE.sub("", line))
        elif proc.returncode != 0:
            errors.append(f"conda-smithy: {line}")

    return errors, warnings, True


def flatten_sources(items: object) -> Iterator[dict]:
    """Every source mapping of a v1 ``source:`` value, those inside if/then/else included."""
    for item in items if isinstance(items, list) else [items]:
        if not isinstance(item, dict):
            continue
        if "if" in item:
            for key in ("then", "else"):
                yield from flatten_sources(item.get(key))
        else:
            yield item


_OBJECT_REPR_RE = re.compile(
    r"^<[A-Za-z_][\w.]* object at 0x[0-9a-fA-F]+>$"
)


def _child_path(parent: str, segment: str) -> str:
    if not parent:
        return segment
    if segment.startswith("["):
        return f"{parent}{segment}"
    return f"{parent}.{segment}"


def _find_bad_keys(tree: object, path: str = "") -> list[str]:
    """Find non-string mapping keys and Python object repr leaks in a parsed YAML tree."""
    errors: list[str] = []
    loc = path or "root"

    if isinstance(tree, dict):
        for key, value in tree.items():
            if not isinstance(key, str):
                errors.append(f"Non-string mapping key {key!r} at {loc}")
            elif _OBJECT_REPR_RE.match(key):
                errors.append(
                    f"Python object repr as a mapping key at {loc}: {key} "
                    "(a converter leak, e.g. conda-recipe-manager's SentinelType)"
                )
            errors.extend(_find_bad_keys(value, _child_path(path, str(key))))
    elif isinstance(tree, list):
        for i, item in enumerate(tree):
            errors.extend(_find_bad_keys(item, _child_path(path, f"[{i}]")))
    elif isinstance(tree, str) and path and _OBJECT_REPR_RE.match(tree):
        errors.append(f"Python object repr as a value at {path}")

    return errors


def validate_recipe_yaml(path: Path) -> ValidationResult:
    """Validate recipe.yaml against v1 format rules and best practices."""
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    if not YAML_AVAILABLE:
        return ValidationResult(False, ["PyYAML not installed - cannot validate"], [], [])
    assert yaml is not None

    try:
        content = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        return ValidationResult(False, [f"YAML parse error: {e}"], [], [])
    except Exception as e:
        return ValidationResult(False, [f"File read error: {e}"], [], [])

    if content is None:
        return ValidationResult(False, ["Empty recipe file"], [], [])

    errors.extend(_find_bad_keys(content))

    # Check schema_version
    schema_version = content.get("schema_version")
    if schema_version != 1:
        errors.append(f"Missing or incorrect schema_version (got {schema_version}, expected 1)")
    else:
        info.append("schema_version: 1 (v1 format)")

    # Check context section
    context = content.get("context", {})
    if not context:
        warnings.append("No context section - consider using variables for version, name")
    else:
        if "version" not in context:
            warnings.append("Consider adding 'version' to context section")

    # Check package / recipe section.
    # Single-output recipes use top-level `package:`; multi-output recipes
    # (with `outputs:`) use top-level `recipe:` and per-output `package:`.
    # The rattler-build schema accepts either form at the top level.
    package = content.get("package", {})
    recipe = content.get("recipe", {})
    outputs = content.get("outputs", [])

    if not package and not recipe:
        errors.append("Missing package or recipe section")
    elif recipe and not outputs:
        errors.append("Top-level 'recipe:' requires an 'outputs:' list (multi-output recipes only)")
    else:
        section = package or recipe
        section_name = "package" if package else "recipe"
        if "name" not in section:
            errors.append(f"Missing {section_name}.name")
        if "version" not in section:
            errors.append(f"Missing {section_name}.version")

    # Check source section
    for i, src in enumerate(flatten_sources(content.get("source"))):
        if "url" in src:
            url = src.get("url", "")
            if _LEGACY_PYPI_SOURCE.search(str(url)):
                warnings.append(f"Source {i}: {PYPI_SOURCE_HOST_RULE}")
            if "sha1" in src:
                errors.append(f"Source {i}: sha1 is not a recipe.yaml key (rattler-build refuses it); use sha256")
            if "sha256" not in src and "md5" not in src:
                errors.append(f"Source {i}: Missing checksum (sha256 recommended)")
        elif "git" in src or "git_url" in src:
            warnings.append(f"Source {i}: Using git source - prefer URL with checksum for reproducibility")

    # Check requirements section
    reqs = content.get("requirements", {})
    build_reqs = reqs.get("build", [])
    host_reqs = reqs.get("host", [])
    run_reqs = reqs.get("run", [])

    # Flatten requirements (handle if/then structures)
    def flatten_reqs(req_list):
        """Extract requirement strings from potentially nested structures."""
        result = []
        for item in req_list if req_list else []:
            if isinstance(item, str):
                result.append(item)
            elif isinstance(item, dict):
                # Handle if/then/else
                if "then" in item:
                    then_val = item["then"]
                    if isinstance(then_val, str):
                        result.append(then_val)
                    elif isinstance(then_val, list):
                        result.extend(flatten_reqs(then_val))
                if "else" in item:
                    else_val = item["else"]
                    if isinstance(else_val, str):
                        result.append(else_val)
                    elif isinstance(else_val, list):
                        result.extend(flatten_reqs(else_val))
        return result

    flat_build = flatten_reqs(build_reqs)
    flat_host = flatten_reqs(host_reqs)
    flat_run = flatten_reqs(run_reqs)

    # Check for compiler without stdlib. go-nocgo (pure Go, no CGO) and the
    # legacy compiler("go") do not link against the C stdlib -- excluded, same
    # exemption recipe_optimizer.py's STD-001 check uses (both were auditing
    # this independently; a go-nocgo recipe true-positived here as "missing
    # stdlib" until CFE retro G101 corrected it).
    _NO_STDLIB_COMPILERS = (
        'compiler("go-nocgo")', "compiler('go-nocgo')",
        'compiler("go")', "compiler('go')",
    )
    has_compiler = any(
        "compiler" in str(r) and not any(pat in str(r) for pat in _NO_STDLIB_COMPILERS)
        for r in flat_build
    )
    has_stdlib = any("stdlib" in str(r) for r in flat_build)
    if has_compiler and not has_stdlib:
        errors.append("Missing ${{ stdlib('c') }} - required for compiled packages with compilers")

    # Check for python_min in noarch packages
    build = content.get("build", {})
    if build.get("noarch") == "python":
        has_python_min_host = any("python_min" in str(r) for r in flat_host)
        has_python_min_run = any("python_min" in str(r) for r in flat_run)
        if not has_python_min_host:
            warnings.append("CFEP-25: noarch:python host should use python ${{ python_min }}.*")
        if not has_python_min_run:
            warnings.append("CFEP-25: noarch:python run should use python >=${{ python_min }}")
        info.append("noarch: python detected")

    # Check tests section
    tests = content.get("tests") or [
        test
        for output in outputs or []
        if isinstance(output, dict)
        for test in output.get("tests") or []
    ]
    if not tests:
        warnings.append("No tests section defined - add tests for quality assurance")
    else:
        # Only suggest `pip_check: true` when the recipe is actually a Python
        # package — checked by either `noarch: python` or `pip` in build/host
        # requirements. Skipping this for nodejs/lua/perl/generic recipes
        # avoids a spurious warning.
        is_python_package = (
            build.get("noarch") == "python"
            or any("pip" == str(r).split()[0] for r in flat_host if r)
            or any("pip" == str(r).split()[0] for r in flat_build if r)
        )
        if is_python_package:
            has_pip_check = any(
                isinstance(t, dict) and t.get("python", {}).get("pip_check") for t in tests
            )
            if not has_pip_check:
                warnings.append("Consider adding pip_check: true to python tests")
        info.append(f"{len(tests)} test(s) defined")

    # Check about section
    about = content.get("about", {})
    if "license" not in about:
        errors.append("Missing license in about section")
    else:
        license_val = about.get("license", "")
        # Check for common SPDX issues
        if license_val.upper() != license_val and not re.match(r"^[A-Z][a-z]", license_val):
            if license_val.lower() in ["apache 2.0", "apache2", "apache-2"]:
                warnings.append(f"License '{license_val}' should be 'Apache-2.0' (SPDX format)")

    if "license_file" not in about:
        errors.append("Missing license_file in about section")

    if "summary" not in about and "description" not in about:
        warnings.append("Missing summary/description in about section")

    # Check extra section
    extra = content.get("extra", {})
    maintainers = extra.get("recipe-maintainers", [])
    if not maintainers:
        errors.append("Missing recipe-maintainers in extra section")

    # ── external lint pass (conda-smithy recipe-lint) ────────────────────────
    rb_errors, rb_warnings, rb_ran = run_external_lint(path)
    errors.extend(rb_errors)
    warnings.extend(rb_warnings)
    if rb_ran:
        rb_status = "passed" if not rb_errors else f"{len(rb_errors)} error(s)"
        info.append(f"conda-smithy lint: {rb_status}")
    else:
        info.append("conda-smithy lint: not available (pixi is not on PATH, or pixi.toml spells no CFE_CONDA_SMITHY_SPEC)")

    return ValidationResult(
        passed=len(errors) == 0,
        errors=errors,
        warnings=warnings,
        info=info,
        rattler_lint_ran=rb_ran,
    )


def validate_meta_yaml(path: Path) -> ValidationResult:
    """Validate meta.yaml against conda-forge rules (basic checks)."""
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    try:
        content = path.read_text(encoding="utf-8")
    except Exception as e:
        return ValidationResult(False, [f"File read error: {e}"], [], [])

    info.append("meta.yaml (legacy format) detected")

    # Check for license_file
    if "license_file" not in content:
        errors.append("Missing license_file")

    # Check for an older route to a PyPI sdist
    if "pypi.io" in content:
        errors.append(PYPI_SOURCE_HOST_RULE)
    elif _LEGACY_PYPI_SOURCE.search(content):
        warnings.append(PYPI_SOURCE_HOST_RULE)

    # Check for git_url usage
    if "git_url" in content and "git_tag" in content:
        warnings.append("Prefer URL source with SHA256 over git_url for reproducibility")

    # Check for noarch:python and python_min
    if re.search(r"noarch:\s*python", content):
        info.append("noarch: python detected")
        if "python_min" not in content:
            warnings.append("CFEP-25: noarch:python should use python_min variable")

    # Check for compiler without stdlib (basic check). go-nocgo (pure Go, no
    # CGO) and the legacy compiler("go") do not link against the C stdlib --
    # same exemption as the v1 structured check above and recipe_optimizer.py's
    # STD-001 (CFE retro G101).
    compiler_names = re.findall(r"compiler\(\s*['\"]([^'\"]+)['\"]\s*\)", content)
    needs_stdlib_compiler = any(name not in ("go-nocgo", "go") for name in compiler_names)
    if needs_stdlib_compiler and "stdlib(" not in content:
        # Could be false positive due to comment selectors, so warn instead of error
        warnings.append("Compiled package may need stdlib('c') - verify requirements")

    # Check for recipe-maintainers
    if "recipe-maintainers" not in content:
        errors.append("Missing recipe-maintainers in extra section")

    # Check for common selector issues
    if "# [py>" in content or "# [py<" in content:
        info.append("Python version selectors detected - ensure syntax is correct")

    # Check for skip: True vs skip: true
    if "skip: True" in content:
        warnings.append("Use 'skip: true' (lowercase) for YAML boolean consistency")

    return ValidationResult(
        passed=len(errors) == 0,
        errors=errors,
        warnings=warnings,
        info=info
    )


def validate_recipe(path: Path) -> ValidationResult:
    """Validate a recipe file (auto-detect format)."""
    recipe_path = normalize_path(path)

    if recipe_path.name == "recipe.yaml":
        return validate_recipe_yaml(recipe_path)
    elif recipe_path.name == "meta.yaml":
        return validate_meta_yaml(recipe_path)
    else:
        return ValidationResult(
            False,
            [f"Unknown recipe format: {recipe_path.name}"],
            [],
            []
        )


def print_result(result: ValidationResult, use_json: bool = False) -> None:
    """Print validation result."""
    if use_json:
        print(json.dumps({
            "passed": result.passed,
            "errors": result.errors,
            "warnings": result.warnings,
            "info": result.info,
            "rattler_lint_ran": result.rattler_lint_ran,
        }, indent=2))
        return

    # Print info
    if result.info:
        print("INFO:")
        for item in result.info:
            print(f"  [i] {item}")

    # Print errors
    if result.errors:
        print("\nERRORS:")
        for error in result.errors:
            print(f"  [x] {error}")

    # Print warnings
    if result.warnings:
        print("\nWARNINGS:")
        for warning in result.warnings:
            print(f"  [!] {warning}")

    # Summary
    print()
    if result.passed and not result.warnings:
        print("[OK] Recipe validation passed")
    elif result.passed:
        print(f"[OK] Recipe validation passed with {len(result.warnings)} warning(s)")
    else:
        print(f"[FAIL] Recipe validation failed with {len(result.errors)} error(s)")


def main() -> int:
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Validate conda-forge recipes against best practices",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s recipes/my-package
  %(prog)s recipes/my-package/recipe.yaml
  %(prog)s --strict recipes/my-package
  %(prog)s --json recipes/my-package

This script checks for:
  - Schema version and structure (recipe.yaml)
  - License file presence and SPDX format
  - CFEP-25 compliance (python_min for noarch:python)
  - stdlib requirement for compiled packages
  - Source checksums and URL format
  - Tests and pip_check presence
  - Maintainer information
        """
    )
    parser.add_argument(
        "path",
        type=Path,
        help="Path to recipe file or directory"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Only show errors (suppress info and warnings)"
    )

    args = parser.parse_args()

    try:
        result = validate_recipe(args.path)
    except FileNotFoundError as e:
        if args.json:
            print(json.dumps({"passed": False, "errors": [str(e)], "warnings": [], "info": []}))
        else:
            print(f"[FAIL] {e}")
        return 1

    if args.quiet:
        # Only show if there are errors
        if not result.passed:
            result = ValidationResult(
                passed=result.passed,
                errors=result.errors,
                warnings=[],
                info=[]
            )

    print_result(result, use_json=args.json)

    # Exit code
    if args.strict and result.warnings:
        return 1
    return 0 if result.passed else 1


if __name__ == "__main__":
    sys.exit(main())

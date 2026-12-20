#!/usr/bin/env python3
"""
Build every **active** bmad-suite member into the local ``build_artifacts/``
channel (cheap → heavy), then ``recipes/bmad-suite``.

Members have no inter-package run dependencies; build order is fail-fast
(light skill payloads first, npm/dashboard compiles last) so an early failure
costs less time and the local channel accumulates artifacts for metapackage
test solvability (``native-build.sh`` auto-injects ``build_artifacts/<plat>/``).

Before the first build the chain compares each member recipe's version with
its range in ``recipes/bmad-suite/recipe.yaml``: the floor, and the cap the
generator writes beside it for a member the pin policy caps. A member below its
floor or not under its cap stops the chain: its local build would sit first in
the channel order, shadow the published build that meets the range, and the
metapackage's test environment would not solve. With ``--members-only`` there is
no such solve, so the chain builds and prints a note.

``--skip-existing`` skips a recipe only when a package of its own name, version
and build number sits in a channel subdir (``build_artifacts/<config>/noarch``
or ``<config>/<platform>-<arch>``). A package rattler-build moved to
``broken/`` after a failed test is not built. A recipe edited without moving
its version or build number (the metapackage's CalVer stamp stays put on the
day it was set) is still skipped: run without ``--skip-existing`` after such
an edit.

Usage:
    python build_bmad_suite.py
    python build_bmad_suite.py --dry-run
    python build_bmad_suite.py --skip-existing
    python build_bmad_suite.py --continue-on-error
    python build_bmad_suite.py --members-only
"""
from __future__ import annotations

import argparse
import platform
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required") from exc

try:
    from packaging.version import InvalidVersion
    from packaging.version import Version as PkgVersion
except ImportError:  # pragma: no cover
    PkgVersion = None  # type: ignore[assignment,misc]
    InvalidVersion = ValueError  # type: ignore[assignment,misc]

# Build-weight tiers — no inter-member deps; within-tier order matches manifest.
_TIER_LIGHT: tuple[str, ...] = (
    "bmad-builder",
    "bmad-creative-intelligence-suite",
    "bmad-method-wds-expansion",
    "bmad-utility-skills",
    "bmad-labs-skills",
    "bmad-module-template",
    "bmad-manticore",
)
_TIER_CORE: tuple[str, ...] = (
    "bmad-method",
    "bmad-loop",
)
_TIER_HEAVY: tuple[str, ...] = (
    "bmad-method-test-architecture-enterprise",
    "bmad-module-skill-forge",
    "bmad-dashboard",
    "mybmad-dashboard",
)

_METAPACKAGE = "bmad-suite"
# A channel subdir of an output dir: noarch, or <platform>-<arch>. rattler-build's
# other folders there (broken, bld, src_cache, test) hold no installable package.
_CHANNEL_SUBDIR = re.compile(r"noarch|[a-z]+-[a-z0-9_]+")
_MANIFEST = ("recipes", "bmad-suite", "suite-members.yaml")
_NATIVE_BUILD = (
    ".agents",
    "scripts",
    "conda-forge-expert",
    "native-build.sh",
)


def _repo_root(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit.resolve()
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / Path(*_MANIFEST)).is_file():
            return parent
    raise SystemExit("Could not locate repo root (pass --repo-root)")


def _load_active_members(manifest: Path) -> list[str]:
    data = yaml.safe_load(manifest.read_text(encoding="utf-8")) or {}
    members = data.get("members") or []
    active: list[str] = []
    for entry in members:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name")
        if not name or entry.get("deprecated"):
            continue
        active.append(str(name))
    if not active:
        raise SystemExit(f"No active members in {manifest}")
    return active


def _tier_rank(name: str) -> tuple[int, int]:
    for tier, names in enumerate((_TIER_LIGHT, _TIER_CORE, _TIER_HEAVY)):
        if name in names:
            return tier, names.index(name)
    return 0, 999


def _build_order(active: list[str]) -> list[str]:
    return sorted(active, key=_tier_rank)


def _host_is_windows() -> bool:
    return platform.system().lower() == "windows" or sys.platform in {
        "win32",
        "cygwin",
    }


def _load_recipe(repo_root: Path, name: str) -> dict[str, Any]:
    """The parsed ``recipes/<name>/recipe.yaml``, or {} when it is absent or not a mapping."""
    path = repo_root / "recipes" / name / "recipe.yaml"
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    return data if isinstance(data, dict) else {}


def _recipe_version(recipe: dict[str, Any]) -> str | None:
    """``context.version`` when it is a literal; None for a template or a missing key."""
    context = recipe.get("context")
    version = context.get("version") if isinstance(context, dict) else None
    if isinstance(version, bool) or not isinstance(version, (str, int, float)):
        return None
    text = str(version).strip()
    return text if text and "${{" not in text else None


def _recipe_build_number(recipe: dict[str, Any]) -> int | None:
    build = recipe.get("build")
    number = build.get("number", 0) if isinstance(build, dict) else 0
    if isinstance(number, bool) or not isinstance(number, int):
        return None
    return number


def _artifact_exists(repo_root: Path, package: str) -> bool:
    """True when the recipe's own name, version and build number are already built.

    A conda file is ``<name>-<version>-<build>.conda`` and neither the version nor
    the build string holds a dash, so the name is matched whole. The build string
    ends ``_<build number>``. A recipe whose version or build number cannot be
    read is not matched to any artifact, and so is built.
    """
    recipe = _load_recipe(repo_root, package)
    version = _recipe_version(recipe)
    number = _recipe_build_number(recipe)
    if version is None or number is None:
        return False
    artifacts = repo_root / "build_artifacts"
    if not artifacts.is_dir():
        return False
    for path in artifacts.glob("*/*/*.conda"):
        if not _CHANNEL_SUBDIR.fullmatch(path.parent.name):
            continue
        parts = path.name.removesuffix(".conda").rsplit("-", 2)
        if len(parts) != 3:
            continue
        name, built_version, build = parts
        if name == package and built_version == version and build.endswith(f"_{number}"):
            return True
    return False


def _run_specs(entries: Any) -> list[str]:
    """Every plain spec of a ``requirements.run`` list, with the ones under a selector."""
    specs: list[str] = []
    if not isinstance(entries, list):
        return specs
    for entry in entries:
        if isinstance(entry, str):
            specs.append(entry)
        elif isinstance(entry, dict):
            specs.extend(_run_specs(entry.get("then")))
            specs.extend(_run_specs(entry.get("else")))
    return specs


def _suite_ranges(repo_root: Path) -> dict[str, tuple[str, str]]:
    """``{member: (floor, cap)}`` from the metapackage's run block.

    The floor is read whatever follows it. ``cap`` is the one ``<N`` or ``<=N``
    clause after the floor, and ``""`` when there is none or more than one; a
    clause of another kind (``!=N``) is not read.
    """
    requirements = _load_recipe(repo_root, _METAPACKAGE).get("requirements")
    run = requirements.get("run") if isinstance(requirements, dict) else None
    ranges: dict[str, tuple[str, str]] = {}
    for spec in _run_specs(run):
        m = re.fullmatch(r"([\w.-]+)\s+>=\s*([^\s,]+)\s*(?:,(.*))?", spec.strip())
        if m:
            clauses = ("".join(c.split()) for c in (m.group(3) or "").split(","))
            caps = [c for c in clauses if c.startswith("<")]
            ranges[m.group(1)] = (m.group(2), caps[0] if len(caps) == 1 else "")
    return ranges


def _compare(version: str, bound: str) -> int | None:
    """-1, 0 or 1 as ``version`` is below, at or above ``bound``; None when either cannot be compared."""
    if PkgVersion is None:
        return None
    try:
        a, b = PkgVersion(version), PkgVersion(bound)
    except InvalidVersion:
        return None
    return (a > b) - (a < b)


def _outside(version: str, floor: str, cap: str) -> str | None:
    """Why ``version`` is outside ``>=floor,cap``, or None when it is inside or cannot be compared."""
    if _compare(version, floor) == -1:
        return f"below floor {floor}"
    if cap:
        inclusive = cap.startswith("<=")
        found = _compare(version, cap[2:] if inclusive else cap[1:])
        if found is not None and (found > 0 if inclusive else found >= 0):
            return f"not under cap {cap}"
    return None


def _members_outside_range(repo_root: Path, members: list[str]) -> list[tuple[str, str, str]]:
    """``(member, recipe version, why)`` for each member recipe below its suite floor or not under its cap."""
    ranges = _suite_ranges(repo_root)
    found: list[tuple[str, str, str]] = []
    for name in members:
        version = _recipe_version(_load_recipe(repo_root, name))
        if name not in ranges or version is None:
            continue
        why = _outside(version, *ranges[name])
        if why is not None:
            found.append((name, version, why))
    return found


def _run_build(
    repo_root: Path,
    recipe_rel: str,
    *,
    dry_run: bool,
) -> int:
    native = repo_root / Path(*_NATIVE_BUILD)
    if not native.is_file():
        raise SystemExit(f"native-build.sh not found: {native}")
    cmd = ["bash", str(native), recipe_rel]
    print(f"\n→ {' '.join(cmd)}", flush=True)
    if dry_run:
        return 0
    return subprocess.run(cmd, cwd=repo_root, check=False).returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build active bmad-suite members, then the metapackage.",
    )
    parser.add_argument("--repo-root", type=Path, default=None)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print build plan and commands without running rattler-build",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help=(
            "Skip a recipe whose own name, version and build number are already built "
            "into a channel subdir of build_artifacts/ (a package in broken/ is not)"
        ),
    )
    parser.add_argument(
        "--continue-on-error",
        action="store_true",
        help="Keep building after a member failure (metapackage still attempted)",
    )
    parser.add_argument(
        "--members-only",
        action="store_true",
        help="Build members only; skip the bmad-suite metapackage",
    )
    args = parser.parse_args(argv)

    repo_root = _repo_root(args.repo_root)
    manifest = repo_root / Path(*_MANIFEST)
    active = _load_active_members(manifest)
    ordered = _build_order(active)

    if _host_is_windows():
        ordered = [n for n in ordered if n != "mybmad-dashboard"]
        print(
            "note: skipping mybmad-dashboard on Windows (recipe skip: win)",
            flush=True,
        )

    plan: list[str] = list(ordered)
    if not args.members_only:
        plan.append(_METAPACKAGE)

    print("bmad-suite local build plan (active members → metapackage):", flush=True)
    for i, name in enumerate(plan, start=1):
        tag = "metapackage" if name == _METAPACKAGE else "member"
        print(f"  {i:2}. {name} ({tag})", flush=True)

    outside = _members_outside_range(repo_root, ordered)
    if outside:
        refuse = not args.members_only
        lead = "✗" if refuse else "note:"
        print(f"\n{lead} member recipe outside its {_METAPACKAGE} range:", flush=True)
        for name, version, why in outside:
            print(f"    {name}: recipe {version} is {why}", flush=True)
        if refuse:
            print(
                "  A local build of it would sit first in the channel order and shadow the\n"
                "  published build that meets the range, so the metapackage's test environment\n"
                "  would not solve. Bring the member recipe into its range, or pass --members-only.",
                flush=True,
            )
            return 1

    failures: list[str] = []
    for name in plan:
        if args.skip_existing and _artifact_exists(repo_root, name):
            print(f"\n⊘ skip-existing: {name}", flush=True)
            continue

        recipe_rel = f"recipes/{name}"
        recipe_dir = repo_root / recipe_rel
        if not (recipe_dir / "recipe.yaml").is_file():
            msg = f"missing recipe: {recipe_dir / 'recipe.yaml'}"
            print(f"\n✗ {name}: {msg}", flush=True)
            failures.append(name)
            if not args.continue_on_error:
                return 1
            continue

        rc = _run_build(repo_root, recipe_rel, dry_run=args.dry_run)
        if rc != 0:
            print(f"\n✗ {name}: build failed (exit {rc})", flush=True)
            failures.append(name)
            if not args.continue_on_error:
                return rc

    if failures:
        print(
            f"\n✗ finished with {len(failures)} failure(s): {', '.join(failures)}",
            flush=True,
        )
        return 1

    print("\n✓ bmad-suite build chain complete", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

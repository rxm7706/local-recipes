#!/usr/bin/env python3
"""Lock parity: inside a pixi solve-group, no package resolves to two versions on any platform.

steward Story 159.5 (spec-pyforge-steward CAP-189). `pixi.toml` puts the estate's environments in solve-groups
(`estate`, `platform`); a solve-group solves its members together, so a shared library is one version in every
member. This check reads the lock pixi wrote and fails, naming the package, the versions and the environments, on
any group member that resolved a package to another version than the rest -- a lock edited by hand, or a member that
left its group without the manifest saying so. It also fails when a platform it is asked to judge is absent from the
lock. Path-built source packages (the lock's `conda_source` entries, the estate's own `pyforge-*` packages) carry no
version in their locator and build from one path, so they are not compared.

Exit codes: 0 parity holds, 1 a finding, 2 the manifest or the lock could not be read.
"""

from __future__ import annotations

import argparse
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

DETECTOR = {"scope": "repo"}
#: The lock's own platform names (`osx-arm64-min` is the osx-arm64 subdir with a macOS floor).
DEFAULT_PLATFORMS = ("linux-64", "osx-arm64-min", "win-64")


def solve_groups(manifest: dict) -> dict[str, list[str]]:
    """``{group: [environment, ...]}`` from `[environments]`."""
    groups: dict[str, list[str]] = defaultdict(list)
    for env, spec in manifest.get("environments", {}).items():
        group = spec.get("solve-group") if isinstance(spec, dict) else None
        if group:
            groups[group].append(env)
    return {group: sorted(members) for group, members in sorted(groups.items())}


def _name_version_from_url(url: str) -> tuple[str, str] | None:
    """``(name, version)`` of a conda artifact URL (`<name>-<version>-<build>.conda` / `.tar.bz2`)."""
    filename = url.rsplit("/", 1)[-1]
    for suffix in (".conda", ".tar.bz2"):
        if filename.endswith(suffix):
            stem = filename[: -len(suffix)]
            parts = stem.rsplit("-", 2)
            if len(parts) == 3:
                return parts[0], parts[1]
    return None


def package_index(lock: dict) -> dict[tuple[str, str], tuple[str, str]]:
    """``{(kind, locator): (name, version)}`` for every package entry of the lock."""
    index: dict[tuple[str, str], tuple[str, str]] = {}
    for entry in lock.get("packages", []) or []:
        if not isinstance(entry, dict):
            continue
        for kind in ("conda", "pypi"):
            locator = entry.get(kind)
            if not isinstance(locator, str):
                continue
            name, version = entry.get("name"), entry.get("version")
            if not (isinstance(name, str) and isinstance(version, (str, int, float))):
                parsed = _name_version_from_url(locator) if kind == "conda" else None
                if parsed is None:
                    continue
                name, version = parsed
            index[(kind, locator)] = (str(name).lower(), str(version))
    return index


def parity_findings(manifest: dict, lock: dict, platforms: tuple[str, ...]) -> list[str]:
    """Every package a group's members resolved to two versions on a platform, and every absent platform."""
    findings: list[str] = []
    lock_platforms = {p.get("name") for p in lock.get("platforms", []) if isinstance(p, dict)}
    for platform in platforms:
        if platform not in lock_platforms:
            findings.append(f"platform {platform} is absent from the lock (it has {sorted(lock_platforms)})")
    index = package_index(lock)
    environments = lock.get("environments", {}) or {}
    for group, members in solve_groups(manifest).items():
        for platform in platforms:
            if platform not in lock_platforms:
                continue
            seen: dict[tuple[str, str], dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
            for env in members:
                entries = ((environments.get(env) or {}).get("packages") or {}).get(platform) or []
                for entry in entries:
                    for kind in ("conda", "pypi"):
                        locator = entry.get(kind) if isinstance(entry, dict) else None
                        if isinstance(locator, str) and (kind, locator) in index:
                            name, version = index[(kind, locator)]
                            seen[(kind, name)][version].append(env)
            for (kind, name), versions in sorted(seen.items()):
                if len(versions) > 1:
                    spelled = "; ".join(f"{v} in {', '.join(sorted(envs))}" for v, envs in sorted(versions.items()))
                    findings.append(f"{group} {platform}: {kind} {name} resolves to two versions: {spelled}")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", type=Path, default=REPO_ROOT / "pixi.toml")
    parser.add_argument("--lock", type=Path, default=REPO_ROOT / "pixi.lock")
    parser.add_argument("--platform", action="append", dest="platforms", help="a lock platform name (repeatable)")
    args = parser.parse_args(argv)
    try:
        import yaml

        manifest = tomllib.loads(args.manifest.read_text(encoding="utf-8"))
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        lock = yaml.load(args.lock.read_text(encoding="utf-8"), Loader=loader)  # noqa: S506 -- a safe loader
    except (OSError, ImportError, tomllib.TOMLDecodeError, ValueError) as exc:
        print(f"lock-parity: could not read the manifest or the lock: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001 -- yaml.YAMLError, whose module is imported inside the try
        print(f"lock-parity: could not parse the lock: {exc}", file=sys.stderr)
        return 2
    if not isinstance(lock, dict):
        print("lock-parity: the lock is not a mapping", file=sys.stderr)
        return 2
    platforms = tuple(args.platforms) if args.platforms else DEFAULT_PLATFORMS
    findings = parity_findings(manifest, lock, platforms)
    groups = solve_groups(manifest)
    if findings:
        for finding in findings:
            print(f"lock-parity: {finding}")
        return 1
    sizes = ", ".join(f"{group} ({len(members)})" for group, members in groups.items())
    print(f"lock-parity: ok -- no package at two versions inside {sizes} on {', '.join(platforms)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

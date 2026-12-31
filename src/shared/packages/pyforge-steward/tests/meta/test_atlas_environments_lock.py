"""Story 180.1 (STEWRD-REQ-88): every environment that carries atlas locks the newest Kedro and Vizro.

The operator ruled on 2026-12-24 that the estate starts from the newest versions conda-forge has, and that the
environments that carry atlas move as a separate effort. Until that day they locked ``kedro`` 1.6.0 and ``vizro``
0.1.60: the atlas member's own manifests floored both loosely, a lock keeps a record while it satisfies its spec, and
the estate refresh moves only the floors the root ``pixi.toml`` declares.

This module holds three things no other check reads:

* the manifests floor ``kedro``, ``vizro`` and ``kedro-telemetry`` at or above the requirement's versions: the first
  two in the atlas member's ``pixi.toml`` (its package's run requirements), the third in the root manifest's atlas
  feature, since the package reaches the environment through ``kedro-viz`` and atlas never imports it;
* every environment whose features include ``pyforge-atlas`` locks each of the three once on each platform it locks,
  at or above the requirement's version;
* the environments found that way include the four the requirement was written for, so a renamed feature cannot empty
  the check.

That the member's ``pixi.toml`` and ``pyproject.toml`` agree on each floor both declare is held for every package by
``tests/packaging/test_dependency_completeness.py``. The module reads the manifests and the lock, so it is a
live-tree test.
"""

from __future__ import annotations

import functools
import re
import tomllib
from pathlib import Path

import pytest
import yaml

from pyforge.steward.narrowed_gates import remaining_checks_narrowed

pytestmark = pytest.mark.live_tree

ATLAS_FEATURE = "pyforge-atlas"
ATLAS_MEMBER_MANIFEST = "src/shared/packages/pyforge-atlas/pixi.toml"
_FIXTURE = Path(__file__).resolve().parent.parent / "fixtures" / "cross_station"
#: STEWRD-REQ-88: the versions conda-forge held as its newest on 2026-12-24. A floor never lowers.
REQUIREMENT_FLOORS = {"kedro": (1, 9, 0), "vizro": (1, 0, 1), "kedro-telemetry": (0, 9, 0)}
#: The environments the requirement was written for; a later environment that carries atlas joins them by itself.
KNOWN_ENVIRONMENTS = frozenset(
    {"pyforge-atlas", "pyforge-container", "pyforge-foundry-full", "pyforge-foundry-full-stack"}
)

_FLOOR = re.compile(r">=(\d+(?:\.\d+)*)")


@functools.cache
def _repo_root() -> Path:
    if remaining_checks_narrowed():
        lock = _FIXTURE / "pixi.lock"
        manifest = _FIXTURE / "pixi.toml"
        assert manifest.is_file() and lock.is_file(), (
            "narrowed atlas lock meta-test reads the committed fixture pixi.toml and pixi.lock"
        )
        return _FIXTURE
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


@functools.cache
def _manifest() -> dict:
    return tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))


def _version(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in text.split("."))


def _floor(spec: object, where: str) -> tuple[int, ...]:
    """The floor of a plain ``>=x.y.z`` spec; fails on a spec that names none, so a cap alone cannot pass."""
    match = _FLOOR.match(spec) if isinstance(spec, str) else None
    assert match, f"{where} does not declare a floor: {spec!r}"
    return _version(match.group(1))


def _declared_floor(package: str) -> tuple[int, ...]:
    """The floor a library has in the manifest that declares it for atlas's environments."""
    member = tomllib.loads((_repo_root() / ATLAS_MEMBER_MANIFEST).read_text(encoding="utf-8"))["package"]
    run_requirements = dict(member["run-dependencies"])
    for group in member.get("extra-dependencies", {}).values():  # atlas Story 33.3: the engine is an extra
        run_requirements.update(group)
    if package in run_requirements:
        return _floor(run_requirements[package], f"{ATLAS_MEMBER_MANIFEST} ({package})")
    feature = _manifest()["feature"][ATLAS_FEATURE]["dependencies"]
    assert package in feature, (
        f"neither {ATLAS_MEMBER_MANIFEST} nor pixi.toml's {ATLAS_FEATURE} feature declares {package}"
    )
    return _floor(feature[package], f"pixi.toml [feature.{ATLAS_FEATURE}.dependencies] ({package})")


def _atlas_environments() -> list[str]:
    """Every environment of the manifest whose features include the atlas feature."""
    found = []
    for name, value in _manifest()["environments"].items():
        features = value if isinstance(value, list) else value.get("features", [])
        if ATLAS_FEATURE in features:
            found.append(name)
    return sorted(found)


@functools.cache
def _locked() -> dict[str, dict[str, dict[str, list[tuple[int, ...]]]]]:
    """``{environment: {platform: {package: [locked versions]}}}`` for the three libraries."""
    lock_root = _repo_root()
    lock_path = lock_root / "pixi.lock"
    assert lock_path.is_file(), f"missing lock at {lock_path}"
    head = lock_path.read_text(encoding="utf-8").split("\npackages:\n", 1)[0]
    records = {
        package: re.compile(rf"/{re.escape(package)}-(\d+(?:\.\d+)*)-[^-/]+\.conda$") for package in REQUIREMENT_FLOORS
    }
    locked: dict[str, dict[str, dict[str, list[tuple[int, ...]]]]] = {}
    for name, block in yaml.safe_load(head)["environments"].items():
        for platform, entries in block["packages"].items():
            versions: dict[str, list[tuple[int, ...]]] = {package: [] for package in REQUIREMENT_FLOORS}
            for entry in entries:
                url = str(entry.get("conda", ""))
                for package, record in records.items():
                    match = record.search(url)
                    if match:
                        versions[package].append(_version(match.group(1)))
            locked.setdefault(name, {})[platform] = versions
    return locked


def test_the_environments_that_carry_atlas_include_the_four_the_requirement_names() -> None:
    environments = set(_atlas_environments())
    assert environments >= KNOWN_ENVIRONMENTS, (
        f"environments whose features include {ATLAS_FEATURE}: {sorted(environments)}; "
        f"missing {sorted(KNOWN_ENVIRONMENTS - environments)}"
    )


@pytest.mark.parametrize("package", sorted(REQUIREMENT_FLOORS))
def test_the_manifests_floor_each_library_at_or_above_the_requirement(package: str) -> None:
    declared = _declared_floor(package)
    assert declared >= REQUIREMENT_FLOORS[package], (
        f"{package} is floored at {'.'.join(map(str, declared))}, below STEWRD-REQ-88's "
        f"{'.'.join(map(str, REQUIREMENT_FLOORS[package]))}"
    )


@pytest.mark.parametrize("package", sorted(REQUIREMENT_FLOORS))
def test_each_environment_that_carries_atlas_locks_each_library_at_or_above_its_floor(package: str) -> None:
    floor = REQUIREMENT_FLOORS[package]
    locked = _locked()
    problems = []
    for environment in _atlas_environments():
        assert environment in locked, f"pixi.lock holds no environment {environment}"
        for platform, versions in sorted(locked[environment].items()):
            found = versions[package]
            if len(found) != 1:
                problems.append(f"{environment} on {platform} locks {package} {len(found)} times")
            elif found[0] < floor:
                problems.append(f"{environment} on {platform} locks {package} {'.'.join(map(str, found[0]))}")
    assert not problems, f"below the floor {'.'.join(map(str, floor))} for {package}, or not locked once: {problems}"

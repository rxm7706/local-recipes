"""Story 164.5 (STEWRD-CAP-196): the ``bmad-method`` pin, its policy row and the lock name one v7 line.

The move to BMAD v7 lifts the cap below 7 that Story 100.8 set. ``pixi.toml`` declares the package at two sites, the
``python`` feature and the ``local-recipes`` feature; the pin policy holds it in those two features; and the lock
gives every environment that composes ``python`` one version. The operator ruled a ceiling below 8 after the lift
(2026-12-07 (ac), 'Yes, cap below 8 (Recommended)'), 7.2.1 as the move's target (2026-12-11 (by)), and conda-forge
``bmad-method`` 7.3.0 as the installer to lock (2026-12-23).

``pin_policy_check.py`` asks only that a capped declaration has a policy row. This module holds what it does not:

* the two declarations carry one clause, a floor of 7.2.1 or above under a ceiling below 8;
* the policy row is a ``cap`` hold with that same ceiling, for those two features, with this Story and ruling (ac)
  as its authority;
* every environment that composes ``python`` locks the package once on each platform it locks, at one version
  inside the declared range, and no environment locks another version.

The floor rises with each later move inside 7.x, so the tests read it from the declarations and hold it at or above
the Story's. The module reads the manifest, the policy and the lock, so it is a live-tree test.
"""

from __future__ import annotations

import functools
import re
import tomllib
from collections.abc import Iterator
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

PACKAGE = "bmad-method"
#: Operator 2026-12-23: conda-forge bmad-method 7.3.0 is the installer to lock. A floor never lowers.
STORY_FLOOR = (7, 3, 0)
#: Operator ruling 2026-12-07 (ac): 'Yes, cap below 8 (Recommended)'.
CEILING = "<8"
DECLARING_FEATURES = ("local-recipes", "python")
PLATFORMS = frozenset({"linux-64", "osx-arm64-min", "win-64"})

_CLAUSE = re.compile(r">=(\d+(?:\.\d+)*),(<\d+)")
_RECORD = re.compile(rf"/{re.escape(PACKAGE)}-(\d+(?:\.\d+)*)-[^-/]+\.conda$")


@functools.cache
def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


@functools.cache
def _manifest() -> dict:
    return tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))


def _version(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in text.split("."))


def _declarations(node: object, path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], object]]:
    """Every ``(table path, spec)`` that declares the package in a dependency table of the manifest."""
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        if str(key).endswith("dependencies") and isinstance(value, dict):
            if PACKAGE in value:
                yield (*path, str(key)), value[PACKAGE]
        else:
            yield from _declarations(value, (*path, str(key)))


def _declared_clause() -> tuple[tuple[int, ...], str]:
    """The floor and the ceiling the declarations share; fails when they are not one plain ``>=floor,<major``."""
    specs = {spec if isinstance(spec, str) else repr(spec) for _path, spec in _declarations(_manifest())}
    assert len(specs) == 1, f"the {PACKAGE} declarations do not carry one clause: {sorted(specs)}"
    match = _CLAUSE.fullmatch(next(iter(specs)))
    assert match, f"the {PACKAGE} clause is not a floor under a major ceiling: {sorted(specs)}"
    return _version(match.group(1)), match.group(2)


def _policy_rows() -> list[dict]:
    policy = yaml.safe_load((_repo_root() / "docs/governance/pin-policy.yaml").read_text(encoding="utf-8"))
    return [row for row in policy["holds"] if row.get("package") == PACKAGE]


@functools.cache
def _locked() -> dict[str, dict[str, list[str]]]:
    """``{environment: {platform: [locked version of the package, ...]}}`` from the lock's environments block."""
    head = (_repo_root() / "pixi.lock").read_text(encoding="utf-8").split("\npackages:\n", 1)[0]
    environments = yaml.safe_load(head)["environments"]
    return {
        name: {
            platform: [m.group(1) for m in (_RECORD.search(str(entry.get("conda", ""))) for entry in entries) if m]
            for platform, entries in block["packages"].items()
        }
        for name, block in environments.items()
    }


def _python_environments() -> list[str]:
    environments = _manifest()["environments"]
    return sorted(
        name for name, env in environments.items() if "python" in (env["features"] if isinstance(env, dict) else env)
    )


def test_the_package_is_declared_at_two_sites_with_one_v7_clause() -> None:
    sites = sorted(path for path, _spec in _declarations(_manifest()))
    assert sites == [("feature", feature, "dependencies") for feature in DECLARING_FEATURES], sites
    floor, ceiling = _declared_clause()
    assert ceiling == CEILING, f"the declarations' ceiling is {ceiling}, not {CEILING} (operator ruling (ac))"
    assert floor >= STORY_FLOOR, f"the declared floor {floor} is below 7.3.0 (operator 2026-12-23)"


def test_the_policy_row_is_a_cap_below_8_with_this_story_as_its_authority() -> None:
    rows = _policy_rows()
    assert len(rows) == 1, f"the pin policy holds {PACKAGE} in {len(rows)} rows, not one"
    row = rows[0]
    assert row["hold"] == "cap"
    assert row["cap"] == CEILING
    assert row["cap"] == _declared_clause()[1], "the policy row's clause is not the declarations' ceiling"
    assert sorted(row["features"]) == list(DECLARING_FEATURES)
    assert "Story 164.5" in row["authority"]
    assert "(ac)" in row["authority"]
    assert "Yes, cap below 8 (Recommended)" in row["authority"]
    assert "core 8" in row["until"], f"the row's `until` does not name the next major: {row['until']!r}"


def test_every_environment_that_composes_python_locks_one_version_inside_the_range() -> None:
    floor, _ceiling = _declared_clause()
    locked = _locked()
    wanted = _python_environments()
    assert wanted, "no environment composes the python feature"
    problems: list[str] = []
    platforms: set[str] = set()
    for name in wanted:
        if name not in locked:
            problems.append(f"{name}: not in the lock")
            continue
        for platform, versions in sorted(locked[name].items()):
            platforms.add(platform)
            if len(versions) != 1:
                problems.append(f"{name}/{platform}: locks {PACKAGE} {len(versions)} times ({versions})")
    assert not problems, problems
    assert platforms == PLATFORMS, f"the python environments lock {sorted(platforms)}, not {sorted(PLATFORMS)}"

    everywhere = {
        version: f"{name}/{platform}"
        for name, by_platform in sorted(locked.items())
        for platform, versions in sorted(by_platform.items())
        for version in versions
    }
    assert len(everywhere) == 1, f"the lock holds more than one {PACKAGE} version: {everywhere}"
    version = _version(next(iter(everywhere)))
    assert version >= STORY_FLOOR, f"the locked {PACKAGE} {version} is below 7.3.0 (operator 2026-12-23)"
    assert floor <= version < (int(CEILING.removeprefix("<")),), (
        f"the locked {PACKAGE} {version} is outside the declared range >={floor},{CEILING}"
    )

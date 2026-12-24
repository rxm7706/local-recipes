"""Meta-test: the estate's pins have not moved past the versions the upstream snapshot was read against.

``.claude/docs/cfe-upstream-knowledge-base.md`` records what rattler-build, pixi, conda-smithy and the conda-forge
docs said on one day, and its frontmatter names the versions under ``verified-against:``. On 2026-12-23 an audit
found the skill behind the tools the estate already ran, because nothing went red when a pin moved. This test does
(scribe Story 48.2, SCRIBE-CAP-45): a pin that differs from the record fails and names the pin and both versions.

It reads tracked files only, so it needs no network and no rattler-build, and runs in every environment that runs
this folder:

- ``rattler-build``: the highest version among the packages of ``pixi.lock``;
- ``conda-smithy``: the version ``CFE_CONDA_SMITHY_SPEC`` pins in ``pixi.toml``;
- ``pixi``: the ``requires-pixi`` floor of ``pixi.toml``, which may be below the recorded version and not above it;
- ``conda-forge-pinning``: the highest version of that package in ``pixi.lock``. It is the pinning a build
  reads, installed as ``<env>/conda_build_config.yaml``; a lock refresh that moves it moves every global pin;
- ``python-min``: the first ``python_min`` of the repository's ``conda_build_config.yaml``, the tracked copy of
  that pinning, which is re-synced by hand and can lag the installed one.
"""
from __future__ import annotations

import functools
import tomllib
from pathlib import Path

import pytest
import yaml
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.version import Version

_REPO_ROOT = Path(__file__).resolve().parents[5]
_SNAPSHOT = _REPO_ROOT / ".claude" / "docs" / "cfe-upstream-knowledge-base.md"
_CARD = "docs/reference/cfe-upstream-agent-card.md"
_PINS = ("rattler-build", "conda-smithy", "pixi", "conda-forge-pinning", "python-min")
_NEXT_STEP = (
    "A pin moved and the snapshot has not. Read what changed upstream between the two versions, correct "
    f"{_SNAPSHOT.relative_to(_REPO_ROOT)} (a dated addendum) and {_CARD}, then move the recorded version. "
    "Do not move the record alone."
)


def _recorded(snapshot: Path) -> dict[str, str]:
    """The snapshot's ``verified-against:`` record, every value a quoted string."""
    parts = snapshot.read_text(encoding="utf-8").split("---\n", 2)
    front = yaml.safe_load(parts[1]) if len(parts) == 3 and parts[0] == "" else None
    record = front.get("verified-against") if isinstance(front, dict) else None
    assert isinstance(record, dict), f"{snapshot.name} has no `verified-against:` record in its frontmatter"
    missing = [pin for pin in _PINS if pin not in record]
    assert not missing, f"{snapshot.name} records no version under `verified-against:` for {', '.join(missing)}"
    # Unquoted, YAML reads 3.10 as the number 3.1.
    unquoted = [pin for pin in _PINS if not isinstance(record[pin], str)]
    assert not unquoted, f"quote the version of {', '.join(unquoted)} under `verified-against:` in {snapshot.name}"
    return {pin: record[pin] for pin in _PINS}


def _highest_locked(lock: Path, name: str) -> str:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    packages = yaml.load(lock.read_text(encoding="utf-8"), Loader=loader)["packages"]
    versions = set()
    for package in packages:
        # <channel>/<subdir>/<name>-<version>-<build>.conda
        parts = str(package.get("conda", "")).rsplit("/", 1)[-1].rsplit("-", 2)
        if len(parts) == 3 and parts[0] == name:
            versions.add(parts[1])
    assert versions, f"{lock.name} holds no {name} package"
    return max(versions, key=Version)


def _exact(spec: str) -> str:
    specifiers = list(Requirement(spec).specifier)
    assert [s.operator for s in specifiers] == ["=="], f"CFE_CONDA_SMITHY_SPEC is not one exact version: {spec!r}"
    return specifiers[0].version


def _floor(requires: str) -> str:
    lower = [s.version for s in SpecifierSet(requires) if s.operator in (">=", "==", "~=", ">")]
    assert lower, f"requires-pixi names no floor: {requires!r}"
    return max(lower, key=Version)


@functools.lru_cache(maxsize=1)
def _estate() -> dict[str, tuple[str, str]]:
    """Each pin's version in this checkout, with the file and key it was read from."""
    manifest = tomllib.loads((_REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    spec = manifest["feature"]["cfe-tasks"]["activation"]["env"]["CFE_CONDA_SMITHY_SPEC"]
    pinning = yaml.safe_load((_REPO_ROOT / "conda_build_config.yaml").read_text(encoding="utf-8"))
    return {
        "rattler-build": (_highest_locked(_REPO_ROOT / "pixi.lock", "rattler-build"), "pixi.lock"),
        "conda-smithy": (_exact(spec), "CFE_CONDA_SMITHY_SPEC in pixi.toml"),
        "pixi": (_floor(manifest["workspace"]["requires-pixi"]), "requires-pixi in pixi.toml"),
        "conda-forge-pinning": (_highest_locked(_REPO_ROOT / "pixi.lock", "conda-forge-pinning"), "pixi.lock"),
        "python-min": (str(pinning["python_min"][0]), "python_min in conda_build_config.yaml"),
    }


def _moved(snapshot: Path) -> list[str]:
    """One line for each pin the estate has moved past the snapshot's record."""
    recorded = _recorded(snapshot)
    lines = []
    for pin, (version, source) in _estate().items():
        have, read = Version(version), Version(recorded[pin])
        # pixi's pin is a floor: below the version that was read it is covered, above it is not.
        if have > read if pin == "pixi" else have != read:
            lines.append(f"{pin}: {source} has {version}, the snapshot was verified against {recorded[pin]}")
    return lines


def _copy_with(folder: Path, pin: str, version: str) -> Path:
    """A snapshot whose record is this one's, with one pin changed."""
    copy = folder / _SNAPSHOT.name
    front = yaml.safe_dump({"verified-against": {**_recorded(_SNAPSHOT), pin: version}})
    copy.write_text(f"---\n{front}---\n\n# a copy\n", encoding="utf-8")
    return copy


def test_the_estates_pins_match_the_snapshots_record():
    moved = _moved(_SNAPSHOT)
    assert not moved, "\n".join([*moved, _NEXT_STEP])


@pytest.mark.parametrize("pin", _PINS)
def test_a_record_one_version_behind_is_reported_with_both_versions(tmp_path, pin):
    """The comparison itself is held, for each pin, on a copy whose record is behind the estate."""
    version, source = _estate()[pin]
    line = f"{pin}: {source} has {version}, the snapshot was verified against 0.0.1"
    assert line in _moved(_copy_with(tmp_path, pin, "0.0.1"))


def test_a_pixi_floor_below_the_record_is_covered(tmp_path):
    moved = _moved(_copy_with(tmp_path, "pixi", "999.0.0"))
    assert not [line for line in moved if line.startswith("pixi:")]


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("# no frontmatter\n", "no `verified-against:` record"),
        ("---\nverified: 2026-12-23\n---\n", "no `verified-against:` record"),
        (
            "---\nverified-against:\n  pixi: '0.87.0'\n---\n",
            "rattler-build, conda-smithy, conda-forge-pinning, python-min",
        ),
        (
            "---\nverified-against: {rattler-build: '1', conda-smithy: '1', pixi: '1', "
            "conda-forge-pinning: '1', python-min: 3.10}\n---\n",
            "quote the version of python-min",
        ),
    ],
)
def test_a_snapshot_with_no_readable_record_fails(tmp_path, text, message):
    copy = tmp_path / _SNAPSHOT.name
    copy.write_text(text, encoding="utf-8")
    with pytest.raises(AssertionError, match=message):
        _recorded(copy)


def test_the_lock_reader_takes_the_highest_version_of_that_exact_name(tmp_path):
    lock = tmp_path / "pixi.lock"
    lock.write_text(
        "packages:\n"
        "- conda: https://conda.anaconda.org/conda-forge/linux-64/rattler-build-0.9.0-h1_0.conda\n"
        "- conda: https://conda.anaconda.org/conda-forge/linux-64/rattler-build-0.10.0-h1_0.conda\n"
        "- conda: https://conda.anaconda.org/conda-forge/noarch/rattler-build-conda-compat-9.9.9-pyh1_0.conda\n"
        "- conda_source: pyforge-core[0f] @ src/shared/packages/pyforge-core\n",
        encoding="utf-8",
    )
    assert _highest_locked(lock, "rattler-build") == "0.10.0"

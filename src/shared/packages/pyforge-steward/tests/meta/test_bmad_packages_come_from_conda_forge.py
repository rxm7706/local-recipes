"""Story 173.2 (STEWRD-CAP-214, STEWRD-REQ-82): the lock takes every bmad package from conda-forge.

Until 2026-12-24 ``pixi.lock`` took ten bmad packages from the channel SelfExplainML: TEA's command-line package,
``bmad-manticore``, ``bmad-suite`` and seven that the suite's roster marks deprecated. The operator ruled that day that
all four groups leave the lock. This module holds what stays true after they left:

* no ``bmad-*`` or ``mybmad-*`` record of the lock comes from another channel than conda-forge, in the environments'
  lists or in the packages' list;
* every bmad package a dependency table of ``pixi.toml`` names is one of the lock's conda-forge records, so a package
  that no channel of an unlocked feature holds cannot return unseen;
* no pixi task runs a command that left with those packages;
* the review lens ``tea-test-review`` runs the skill ``bmad-tea-test-review``, which the tree holds, and its file names
  no command that left. The lens keeps its code, which is also the name of the command that left.

The module reads the manifest, the lock and the lens file, so it is a live-tree test.
"""

from __future__ import annotations

import functools
import re
import shlex
import tomllib
from collections.abc import Iterator
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

CONDA_FORGE = "https://conda.anaconda.org/conda-forge/"
LENS_FILE = "_bmad/custom/bmad-review.toml"
LENS_CODE = "tea-test-review"
LENS_SKILL = "bmad-tea-test-review"

#: The commands of the ten packages, read from each package's own record of its files (``conda-meta``) on 2026-12-24.
DEPARTED_COMMANDS = frozenset(
    {
        "bmad-builder-install",
        "bmad-cis-install",
        "bmad-dashboard-install",
        "bmad-labs-skills-install",
        "bmad-manticore-install",
        "bmad-module-template-init",
        "bmad-tea-install",
        "bmad-utility-skills-install",
        "mybmad",
        "tea-atdd-red-check",
        "tea-atdd-runner",
        "tea-ci-runner",
        "tea-fragment-selection-runner",
        "tea-nfr-runner",
        "tea-routing-runner",
        "tea-test-design-runner",
        "tea-test-review",
        "tea-trace-runner",
        "tea-transcript-runner",
    }
)

#: A conda record's channel and package name: ``<channel>/<subdir>/<name>-<version>-<build>.<extension>``.
_RECORD = re.compile(r"(?P<channel>\S+/)[^/\s]+/(?P<name>[^/\s]+)-[^-/\s]+-[^-/\s]+\.(?:conda|tar\.bz2)")


@functools.cache
def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


@functools.cache
def _manifest() -> dict:
    return tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))


def _is_bmad(name: str) -> bool:
    return name.startswith(("bmad-", "mybmad-"))


def _bmad_records(lock_text: str) -> dict[str, tuple[str, str]]:
    """``{url: (package name, channel)}`` for every bmad conda record a lock names, wherever it names it."""
    records: dict[str, tuple[str, str]] = {}
    for url in re.findall(r"^\s*-\s+conda:\s+(\S+)\s*$", lock_text, re.MULTILINE):
        match = _RECORD.fullmatch(url)
        if match and _is_bmad(match["name"]):
            records[url] = (match["name"], match["channel"])
    return records


def _foreign(lock_text: str) -> list[str]:
    return sorted(url for url, (_name, channel) in _bmad_records(lock_text).items() if channel != CONDA_FORGE)


def _dependency_tables(node: object, path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], dict]]:
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        if str(key).endswith("dependencies") and isinstance(value, dict):
            yield (*path, str(key)), value
        else:
            yield from _dependency_tables(value, (*path, str(key)))


def _task_commands(node: object, path: tuple[str, ...] = ()) -> Iterator[tuple[str, str]]:
    """``(task path, command text)`` of every task table of the manifest."""
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        if key != "tasks" or not isinstance(value, dict):
            yield from _task_commands(value, (*path, str(key)))
            continue
        for name, task in value.items():
            command = task.get("cmd", "") if isinstance(task, dict) else task
            yield ".".join((*path, name)), " ".join(command) if isinstance(command, list) else str(command)


def test_every_bmad_record_of_the_lock_comes_from_conda_forge() -> None:
    text = (_repo_root() / "pixi.lock").read_text(encoding="utf-8")
    assert _bmad_records(text), "the lock names no bmad record at all, so this test reads nothing"
    foreign = _foreign(text)
    assert not foreign, f"{len(foreign)} bmad records come from another channel than conda-forge: {foreign}"


def test_the_check_sees_a_foreign_record_and_ignores_a_package_that_is_no_bmad_package() -> None:
    lock = (
        "environments:\n  one:\n    packages:\n      linux-64:\n"
        "      - conda: https://conda.anaconda.org/conda-forge/noarch/bmad-method-7.3.0-hb68f8a3_1.conda\n"
        "      - conda: https://conda.anaconda.org/SelfExplainML/noarch/ppt-master-5.1.0-hc364b38_0.conda\n"
        "      - conda: https://conda.anaconda.org/SelfExplainML/noarch/bmad-suite-2026.9.26-h86027da_0.conda\n"
        "packages:\n"
        "- conda: https://conda.anaconda.org/SelfExplainML/linux-64/mybmad-dashboard-0.1.0.dev0-py311h7371cdb_1.conda\n"
        "  sha256: 0\n"
    )
    assert _foreign(lock) == [
        "https://conda.anaconda.org/SelfExplainML/linux-64/mybmad-dashboard-0.1.0.dev0-py311h7371cdb_1.conda",
        "https://conda.anaconda.org/SelfExplainML/noarch/bmad-suite-2026.9.26-h86027da_0.conda",
    ]


def test_every_bmad_package_the_manifest_names_is_a_conda_forge_record_of_the_lock() -> None:
    text = (_repo_root() / "pixi.lock").read_text(encoding="utf-8")
    locked = {name for name, channel in _bmad_records(text).values() if channel == CONDA_FORGE}
    unlocked = sorted(
        f"{'.'.join(path)}: {name}"
        for path, table in _dependency_tables(_manifest())
        for name in table
        if _is_bmad(name) and name not in locked
    )
    assert not unlocked, f"pixi.toml names bmad packages the lock does not hold from conda-forge: {unlocked}"


def test_no_pixi_task_runs_a_command_that_left_the_lock() -> None:
    commands = list(_task_commands(_manifest()))
    assert commands, "no pixi task was read, so this test reads nothing"
    dead = sorted(
        f"{name}: {command}"
        for name, command in commands
        if DEPARTED_COMMANDS & set(shlex.split(command, comments=False, posix=True))
    )
    assert not dead, f"pixi tasks run commands no locked package carries: {dead}"


def _lens() -> dict:
    document = tomllib.loads((_repo_root() / LENS_FILE).read_text(encoding="utf-8"))
    lenses = [lens for lens in document["workflow"]["lenses"] if lens.get("code") == LENS_CODE]
    assert len(lenses) == 1, f"{LENS_FILE} holds {len(lenses)} lenses with the code {LENS_CODE}, not one"
    return lenses[0]


def test_the_lens_runs_the_review_skill_the_tree_holds() -> None:
    instruction = _lens()["instruction"]
    assert LENS_SKILL in instruction, f"the lens {LENS_CODE} does not name the skill {LENS_SKILL}"
    skill = _repo_root() / ".agents" / "skills" / LENS_SKILL / "SKILL.md"
    assert yaml.safe_load(skill.read_text(encoding="utf-8").split("---\n")[1])["name"] == LENS_SKILL
    assert "[modules.tea]" in instruction, "the lens lost its refusal on a tree without [modules.tea]"
    assert "min_score" in instruction, "the lens lost its score floor"


def test_the_lens_file_names_no_command_the_lock_no_longer_carries() -> None:
    text = (_repo_root() / LENS_FILE).read_text(encoding="utf-8")
    # The lens's own code is a name the reviews carry, not a command: its key, and the `lens` field of a finding.
    named = re.sub(rf'^code = "{LENS_CODE}"$|`?lens: "{LENS_CODE}"`?', "", text, flags=re.MULTILINE)
    left = sorted(command for command in DEPARTED_COMMANDS if re.search(rf"(?<![\w-]){command}(?![\w-])", named))
    assert not left, f"{LENS_FILE} names commands no locked package carries: {left}"

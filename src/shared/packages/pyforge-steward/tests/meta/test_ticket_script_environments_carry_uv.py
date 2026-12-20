"""Story 164.16 (STEWRD-CAP-151): each environment that runs the ticket tree's script through ``uv`` carries ``uv``.

``pyforge.core.ticket_tree`` runs v7's ``_bmad/method/scripts/tickets.py`` as ``uv run <script>`` (``status``,
``next``, ``find``, ``trace``, ``mark`` and the program's ``status``). A CI runner carries only an environment's own
tools, so an environment that runs the script without ``uv`` of its own fails there with ``executable not found:
'uv'``, while a workstation with ``uv`` in ``~/.local/bin`` passes (PR #2553's four red jobs, 2026-12-17).

Measured on 2026-12-17, the environments whose tests or code run the script through ``uv``:

* ``pyforge-core``: its live half reads the tracked store (``test_ticket_tree_reads_the_tracked_store.py``);
* ``pyforge-testing-kit``: its live half runs the script on kit-built stores (``test_ticket_store_runs_the_script.py``);
* ``pyforge-marshal``: ``dispatch land`` marks a plan done through ``ticket_tree.mark``;
* ``pyforge-steward``: ``upgrade``'s landed-tree proof reads the store through ``ticket_tree.status``.

Doctor's ``ticket_trace`` runs the script with its own interpreter, not ``uv``, and an environment that only reads
the store through ``ticket_tree.read_statuses`` spawns nothing, so neither needs ``uv``. The module reads the
manifest and the lock, so it is a live-tree test.
"""

from __future__ import annotations

import functools
import re
import tomllib
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

PACKAGE = "uv"
#: The environments measured on 2026-12-17 (the module docstring says why each is here).
ENVIRONMENTS = ("pyforge-core", "pyforge-testing-kit", "pyforge-marshal", "pyforge-steward")
#: The CI runners that run these environments' suites are linux-64.
PLATFORM = "linux-64"
_RECORD = re.compile(r"/uv-(\d[^-]*)-[^/]+\.conda$")


def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


@functools.cache
def _manifest() -> dict:
    return tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))


@functools.cache
def _locked_on_platform() -> dict[str, list[str]]:
    """``{environment: [locked uv version, ...]}`` on ``PLATFORM``, from the lock's environments block."""
    head = (_repo_root() / "pixi.lock").read_text(encoding="utf-8").split("\npackages:\n", 1)[0]
    environments = yaml.safe_load(head)["environments"]
    return {
        name: [
            m.group(1)
            for m in (_RECORD.search(str(entry.get("conda", ""))) for entry in block["packages"].get(PLATFORM, []))
            if m
        ]
        for name, block in environments.items()
    }


def _declaring_features(environment: str) -> list[str]:
    """The features of ``environment`` whose own dependency table declares the package."""
    manifest = _manifest()
    env = manifest["environments"][environment]
    features = list(env["features"] if isinstance(env, dict) else env)
    if not (isinstance(env, dict) and env.get("no-default-feature")):
        features.append("<default>")
    declaring = []
    for feature in features:
        table = manifest if feature == "<default>" else manifest.get("feature", {}).get(feature, {})
        if PACKAGE in table.get("dependencies", {}):
            declaring.append(feature)
    return declaring


@pytest.mark.parametrize("environment", ENVIRONMENTS)
def test_the_environment_declares_uv_through_one_of_its_features(environment: str) -> None:
    assert _declaring_features(environment), (
        f"{environment} runs the ticket tree's script through `uv run` but none of its features declares {PACKAGE}"
    )


@pytest.mark.parametrize("environment", ENVIRONMENTS)
def test_the_lock_gives_the_environment_one_uv_on_linux_64(environment: str) -> None:
    locked = _locked_on_platform()
    assert environment in locked, f"the lock has no environment {environment}"
    assert len(locked[environment]) == 1, f"{environment} locks {locked[environment]} for {PACKAGE} on {PLATFORM}"

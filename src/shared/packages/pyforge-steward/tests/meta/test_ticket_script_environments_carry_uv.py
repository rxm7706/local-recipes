"""Each environment that runs the ticket tree's script carries what both of its runners need (STEWRD-CAP-151).

``pyforge.core.ticket_tree`` runs v7's ``_bmad/method/scripts/tickets.py`` (``status``, ``next``, ``find``, ``trace``,
``mark`` and the program's ``status``) in one of two ways. By default it runs the script with the environment's own
Python, so the environment carries PyYAML, which the script imports, from conda-forge. With
``PYFORGE_TICKETS_RUNNER=uv`` it runs ``uv run <script>``, the way BMAD ships the script, so the environment carries
``uv`` too (Story 164.16). A CI runner carries only an environment's own tools, so an environment that runs the script
without either fails there, while a workstation with ``uv`` or PyYAML of its own passes (PR #2553's four red jobs,
2026-12-17).

Which environments run the script is not a hand list (``DW-steward-164-16-2``): every station package whose source or
tests refer to one of the six script-running verbs of ``pyforge.core.ticket_tree`` runs it, and its environment is the
pixi environment of the package's own name. On 2026-12-21 that is ``pyforge-core`` (its live half reads the tracked
store), ``pyforge-testing-kit`` (its live half runs the script on kit-built stores), ``pyforge-marshal`` (``dispatch
land`` marks a plan done) and ``pyforge-steward`` (``upgrade``'s landed-tree proof). A package that only reads the store
through ``ticket_tree.read_statuses`` spawns nothing, and doctor's ``ticket_trace`` runs the script through its own
bridge, so neither is found. The module reads the packages, the manifest and the lock, so it is a live-tree test.
"""

from __future__ import annotations

import ast
import functools
import re
import tomllib
from collections.abc import Mapping
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

#: What each runner needs in the environment: PyYAML for the default runner, ``uv`` for the BMAD-native one.
PACKAGES = ("pyyaml", "uv")
#: The script-running verbs of ``pyforge.core.ticket_tree``; ``read_statuses`` and ``ledger_keys`` start no process.
VERBS = frozenset({"status", "next_tickets", "find", "trace", "mark", "program_status"})
#: The CI runners that run these environments' suites are linux-64.
PLATFORM = "linux-64"
#: The module that defines the verbs is not a caller of them.
DEFINER = Path("pyforge-core/src/pyforge/core/ticket_tree.py")
#: The environments the scan found on 2026-12-21; the scan must still find each (a floor, not the list).
FOUND_ON_2026_12_21 = frozenset({"pyforge-core", "pyforge-testing-kit", "pyforge-marshal", "pyforge-steward"})


def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "pixi.lock").is_file():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside pixi.lock)")


def _refers_to_a_verb(source: str) -> bool:
    """Whether ``source`` refers to one of ``VERBS`` of ``ticket_tree``: ``ticket_tree.<verb>`` on any name or
    attribute chain ending in ``ticket_tree`` (a call or a reference, as ``functools.partial`` takes), or a verb
    imported by name from ``pyforge.core.ticket_tree``."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr in VERBS:
            owner = node.value
            if (isinstance(owner, ast.Name) and owner.id == "ticket_tree") or (
                isinstance(owner, ast.Attribute) and owner.attr == "ticket_tree"
            ):
                return True
        if isinstance(node, ast.ImportFrom) and node.module == "pyforge.core.ticket_tree":
            if any(alias.name in VERBS for alias in node.names):
                return True
    return False


def script_running_environments(packages_dir: Path) -> set[str]:
    """The pixi environment (the package's own name) of every package under ``packages_dir`` that has a ``.py`` file
    referring to a script-running verb of ``pyforge.core.ticket_tree``."""
    found: set[str] = set()
    for package in sorted(p for p in packages_dir.iterdir() if p.is_dir() and p.name.startswith("pyforge-")):
        for path in sorted(package.rglob("*.py")):
            if path.relative_to(packages_dir) == DEFINER:
                continue
            if _refers_to_a_verb(path.read_text(encoding="utf-8", errors="replace")):
                found.add(package.name)
                break
    return found


def declaring_features(manifest: Mapping, environment: str, package: str) -> list[str]:
    """The features of ``environment`` whose own dependency table declares ``package``."""
    env = manifest["environments"][environment]
    features = list(env["features"] if isinstance(env, dict) else env)
    if not (isinstance(env, dict) and env.get("no-default-feature")):
        features.append("<default>")
    declaring = []
    for feature in features:
        table = manifest if feature == "<default>" else manifest.get("feature", {}).get(feature, {})
        if package in table.get("dependencies", {}):
            declaring.append(feature)
    return declaring


def missing_declarations(manifest: Mapping, environments: set[str]) -> list[str]:
    """One line for each environment that is not in the manifest or declares none of a package in ``PACKAGES``."""
    problems = []
    for environment in sorted(environments):
        if environment not in manifest.get("environments", {}):
            problems.append(f"{environment}: runs the ticket tree's script but is no pixi environment")
            continue
        for package in PACKAGES:
            if not declaring_features(manifest, environment, package):
                problems.append(
                    f"{environment}: runs the ticket tree's script but none of its features declares {package}"
                )
    return problems


@functools.cache
def _manifest() -> dict:
    return tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))


@functools.cache
def _found() -> frozenset[str]:
    return frozenset(script_running_environments(_repo_root() / "src" / "shared" / "packages"))


@functools.cache
def _locked_on_platform(package: str) -> dict[str, list[str]]:
    """``{environment: [locked version of package, ...]}`` on ``PLATFORM``, from the lock's environments block."""
    record = re.compile(rf"/{re.escape(package)}-(\d[^-]*)-[^/]+\.conda$")
    head = (_repo_root() / "pixi.lock").read_text(encoding="utf-8").split("\npackages:\n", 1)[0]
    environments = yaml.safe_load(head)["environments"]
    return {
        name: [
            m.group(1)
            for m in (record.search(str(entry.get("conda", ""))) for entry in block["packages"].get(PLATFORM, []))
            if m
        ]
        for name, block in environments.items()
    }


# -- the scan, on planted packages ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "source",
    [
        "from pyforge.core import ticket_tree\nticket_tree.status(root, 'x')\n",
        "import pyforge.core.ticket_tree\npyforge.core.ticket_tree.mark(root, 'x', '1.1', 'done')\n",
        "import functools\nfrom pyforge.core import ticket_tree\nf = functools.partial(ticket_tree.program_status, r)\n",
        "from pyforge.core.ticket_tree import next_tickets\n",
    ],
    ids=["call", "dotted", "partial", "imported-by-name"],
)
def test_a_planted_caller_in_an_environment_with_neither_package_is_found_and_reported(
    tmp_path: Path, source: str
) -> None:
    packages = tmp_path / "packages"
    (packages / "pyforge-planted" / "src").mkdir(parents=True)
    (packages / "pyforge-planted" / "src" / "caller.py").write_text(source, encoding="utf-8")
    (packages / "pyforge-reader" / "src").mkdir(parents=True)
    (packages / "pyforge-reader" / "src" / "reader.py").write_text(
        "from pyforge.core import ticket_tree\nrows = ticket_tree.read_statuses(root, 'x')\nticket_tree.TicketRow\n",
        encoding="utf-8",
    )
    found = script_running_environments(packages)
    assert found == {"pyforge-planted"}
    manifest = {
        "environments": {"pyforge-planted": {"features": ["pyforge-planted"], "no-default-feature": True}},
        "feature": {"pyforge-planted": {"dependencies": {"python": "*"}}},
    }
    assert missing_declarations(manifest, found) == [
        "pyforge-planted: runs the ticket tree's script but none of its features declares pyyaml",
        "pyforge-planted: runs the ticket tree's script but none of its features declares uv",
    ]
    manifest["feature"]["pyforge-planted"]["dependencies"].update({"pyyaml": "*", "uv": "*"})
    assert missing_declarations(manifest, found) == []


def test_a_caller_with_no_environment_of_its_name_is_reported() -> None:
    assert missing_declarations({"environments": {}}, {"pyforge-nowhere"}) == [
        "pyforge-nowhere: runs the ticket tree's script but is no pixi environment"
    ]


# -- the scan, on the tree -----------------------------------------------------------------------------------------


def test_the_scan_still_finds_each_environment_it_found_on_2026_12_21() -> None:
    assert FOUND_ON_2026_12_21 <= _found(), f"the scan found {sorted(_found())}"


def test_each_environment_the_scan_finds_declares_pyyaml_and_uv() -> None:
    assert missing_declarations(_manifest(), set(_found())) == []


@pytest.mark.parametrize("package", PACKAGES)
def test_the_lock_gives_each_environment_the_scan_finds_one_of_the_package_on_linux_64(package: str) -> None:
    locked = _locked_on_platform(package)
    problems = [
        f"{environment} locks {locked.get(environment)} for {package} on {PLATFORM}"
        for environment in sorted(_found())
        if len(locked.get(environment, [])) != 1
    ]
    assert problems == []

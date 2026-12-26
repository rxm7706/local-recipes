"""Doctor's code spells no path that one module of it owns (DOCTOR-CAP-104; doctor Story 83.14 for the skill tree:
DOCTOR-CAP-84, DOCTOR-CAP-17, DOCTOR-CAP-11, DOCTOR-CAP-62).

Two paths have one owner each:

* **the planning store and Tier 3**: ``sources/store.py`` hands a source every folder and file of the store, and each
  station's Tier-3 folder, by the names ``pyforge.core.planning_store`` gives. A module that spells one of them
  (``STORE_NAMES``), the adapter included, reads the store past its resolver;
* **the skill tree**: ``.agents/skills/`` is the one real tree, and ``.claude/skills/`` (like ``.devin/skills/``) holds
  only relative links to it (operator ruling 2026-12-07 (bd): 'One real tree for everything'). Git matches no path below
  a link, and ``rglob``, ``os.walk`` and a ``**`` glob do not enter one, so a reader that names the harness folder sees
  nothing, or reports a path no tool can date. A reader takes the root from ``pyforge.doctor.skill_tree.SKILLS_ROOT``.

The guard reads the package's ``src/`` and the scripts Doctor's Spec governs or its Stories built (``SCRIPTS``), as
Python: a string constant, the text of an f-string, and what a ``+`` or ``/`` chain, ``Path(...)``, ``os.path.join`` or
``.joinpath`` builds from constants. A docstring and a comment read nothing, so they are not judged, and a part held in
a name is not read. There is no baseline and no exemption.

The module carries ``live_tree``: it reads the scripts outside the package.
"""

from __future__ import annotations

import ast
import itertools
import re
from collections.abc import Iterator, Mapping
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_PACKAGE_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = _PACKAGE_DIR.parents[3]

#: The scripts this Spec governs or Doctor's Stories built, beside the package's ``src/``: the ``scripts/`` entries
#: of the Spec's ``surface:``, the scripts its contract's "Scripts outside the package" table gives Doctor's chain,
#: and the ``scripts/spec_surface_allowlist.txt`` entries whose reason names a Doctor Story. Two of them are also
#: written by marshal Stories (``scripts/bmad_drift_check.py``, 139.15; ``scripts/fleet_picture.py``, 139.18).
SCRIPTS: tuple[str, ...] = (
    "scripts/_docs_gen_common.py",
    "scripts/apply_verification_verdicts.py",
    "scripts/bmad_drift_check.py",
    "scripts/chain_currency_sweep_check.py",
    "scripts/chain_sprawl_baseline.py",
    "scripts/coverage_gate.py",
    "scripts/coverage_gates_ci.py",
    "scripts/deferred_work_baseline.py",
    "scripts/deferred_work_check.py",
    "scripts/deferred_work_intake.py",
    "scripts/deferred_work_promote.py",
    "scripts/detectors.py",
    "scripts/docs_bmad_estate.py",
    "scripts/docs_detectors.py",
    "scripts/docs_environments.py",
    "scripts/docs_github_workflows.py",
    "scripts/docs_map_render.py",
    "scripts/docs_pixi_tasks.py",
    "scripts/docs_skills_catalog.py",
    "scripts/docs_station_cli.py",
    "scripts/docs_station_verify.py",
    "scripts/flag_gate_check.py",
    "scripts/flag_inventory.py",
    "scripts/flag_rule.py",
    "scripts/flag_rule_baseline.py",
    "scripts/fleet_picture.py",
    "scripts/fr_baseline.py",
    "scripts/run_station_coverage_gate.py",
    "scripts/spec_surface_check.py",
)

#: The names only ``pyforge.core.planning_store`` spells: the store's folder, an initiative's and a station's Tier-3 folder.
STORE_NAMES: tuple[str, ...] = ("program-pyforge", "initiative-pyforge-", "implementation-artifacts")
_STORE = "a path of the planning store or Tier 3; take it from pyforge.doctor.sources.store"
_SKILL = "a skill read through a harness folder; use pyforge.doctor.skill_tree.SKILLS_ROOT"
_HARNESS = frozenset({".claude", ".devin"})
_HARNESS_SKILLS = re.compile(r"\.(?:claude|devin)/skills(?![\w.-])")
#: The calls that join their string arguments into one path, as ``/`` does.
_JOIN_CALLS = frozenset({"joinpath", "join", "Path", "PurePath", "PurePosixPath"})
#: The harness folder's name, held in a name so that this file spells no skill path of its own.
_H = "claude"


def _parts(node: ast.AST) -> list[str]:
    """The path parts an expression builds, in order: a constant or an f-string as text, ``a / b`` and a join call part
    by part, ``a + b`` as the two run together, anything else a placeholder."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return ["".join(v.value if isinstance(v, ast.Constant) else "{}" for v in node.values)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return [*_parts(node.left), *_parts(node.right)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return ["/".join(_parts(node.left)) + "/".join(_parts(node.right))]
    if isinstance(node, ast.Call):
        func = node.func
        name = func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else ""
        if name in _JOIN_CALLS:
            receiver = _parts(func.value) if name == "joinpath" and isinstance(func, ast.Attribute) else []
            return [*receiver, *(part for arg in node.args for part in _parts(arg))]
    if isinstance(node, ast.Tuple | ast.List):
        return [part for element in node.elts for part in _parts(element)]
    return ["{}"]


def _kinds(parts: list[str]) -> Iterator[str]:
    text = "/".join(parts)
    if any(name in text for name in STORE_NAMES):
        yield _STORE
    pairs = ((first.strip("/"), second.strip("/")) for first, second in itertools.pairwise(parts))
    if _HARNESS_SKILLS.search(text) or any(a in _HARNESS and b == "skills" for a, b in pairs):
        yield _SKILL


def spelled(text: str) -> list[tuple[int, str]]:
    """``(line, what)`` for each path of an owned kind the Python source ``text`` spells."""
    tree = ast.parse(text)
    silent = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Expr)}  # docstrings, bare strings
    found: set[tuple[int, str]] = set()
    for node in ast.walk(tree):
        if id(node) in silent or not isinstance(
            node, ast.Constant | ast.JoinedStr | ast.BinOp | ast.Call | ast.Tuple | ast.List
        ):
            continue
        found.update((node.lineno, kind) for kind in _kinds(_parts(node)))
    return sorted(found)


def offenders(files: Mapping[str, Path]) -> list[str]:
    """One line per offender among ``files`` (relative path to file)."""
    return [
        f"{rel}:{line}: {kind}"
        for rel, path in sorted(files.items())
        for line, kind in spelled(path.read_text(encoding="utf-8"))
    ]


def _live_files() -> dict[str, Path]:
    files = {
        path.relative_to(REPO_ROOT).as_posix(): path for path in sorted(_PACKAGE_DIR.joinpath("src").rglob("*.py"))
    }
    files.update({rel: REPO_ROOT / rel for rel in SCRIPTS})
    return files


def test_doctors_code_spells_no_path_another_module_owns() -> None:
    findings = offenders(_live_files())
    assert not findings, "\n".join(findings)


def test_the_scope_holds_the_package_and_its_scripts() -> None:
    files = _live_files()
    assert "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py" in files
    assert "scripts/docs_skills_catalog.py" in files
    missing = [rel for rel, path in files.items() if not path.is_file()]
    assert not missing, f"SCRIPTS names a script that is not there; remove it: {missing}"


# -- planted text ----------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("line", "kind"),
    [
        (f'ROOT = ".{_H}/skills"', _SKILL),
        ('skills = target / ".claude" / "skills" / name', _SKILL),
        ('skills = Path(".claude") / "skills"', _SKILL),
        ('parts = (".claude", "skills", name)', _SKILL),
        ('skills = target / ".devin" / "skills"', _SKILL),
        (f'x = f".{_H}/skills/{{name}}/SKILL.md"', _SKILL),
        ('STORE = "_bmad-output/program-pyforge/tickets"', _STORE),
        ('ticket = target / "initiative-pyforge-doctor" / "x.md"', _STORE),
        ('folder = f"tickets/initiative-pyforge-{station}/"', _STORE),
        ('feed = project / "implementation-artifacts" / "deferred-work.md"', _STORE),
        ('feed = project / ("implementation-" + "artifacts")', _STORE),
        ('folder = os.path.join(root, "implementation-artifacts")', _STORE),
    ],
)
def test_a_planted_path_fails_naming_the_line(tmp_path: Path, line: str, kind: str) -> None:
    planted = tmp_path / "source.py"
    planted.write_text(f"import pathlib\n\n{line}\n", encoding="utf-8")

    assert offenders({"src/planted.py": planted}) == [f"src/planted.py:3: {kind}"]


@pytest.mark.parametrize(
    "text",
    [
        'ROOT = ".agents/skills"\n',
        'skills = target / ".agents" / "skills" / name\n',
        f'"""Reads .{_H}/skills/x through a link, and implementation-artifacts/."""\nx = 1\n',
        f"x = 1  # .{_H}/skills/x and program-pyforge/\n",
        'tools = target / ".claude" / "tools" / "server.py"\n',
        'project = target / "_bmad-output" / "projects"\n',
    ],
)
def test_an_owned_root_a_docstring_and_a_comment_pass(tmp_path: Path, text: str) -> None:
    planted = tmp_path / "source.py"
    planted.write_text(text, encoding="utf-8")

    assert offenders({"src/planted.py": planted}) == []

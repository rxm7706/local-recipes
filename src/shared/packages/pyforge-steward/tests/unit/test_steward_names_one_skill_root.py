"""Story 165.5 (STEWRD-CAP-197): no steward module names a skill path under a harness folder.

The skill root is named once, in ``skill_tree`` (``CANONICAL``, the real tree, and ``HARNESS_FOLDERS``, the folders of
links its writers keep); every other module takes it from there. A module is read with ``ast``: a string constant or an
f-string that holds the path, and a path built from string constants by ``/``, ``+``, ``Path(...)``, ``os.path.join``,
``.joinpath`` or a tuple. A comment or a docstring that names a harness folder is prose, not a path.
"""

from __future__ import annotations

import ast
import itertools
import re
from pathlib import Path

import pytest

import pyforge.steward
from pyforge.steward import skill_tree

#: The one module that names the harness folders (steward Story 164.13): the writers keep links there.
THE_ONE_PLACE = "skill_tree.py"
_HARNESS = frozenset({".claude", ".devin"})
_WRITTEN = re.compile(r"\.(?:claude|devin)/skills(?![\w.-])")
_JOIN_CALLS = frozenset({"Path", "PurePath", "PurePosixPath", "join", "joinpath"})


def _parts(node: ast.AST) -> list[str]:
    """The path parts an expression builds, in order: a constant or an f-string as text, ``a / b``, a join call and a
    tuple part by part, ``a + b`` as the two run together, anything else a placeholder."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return ["".join(v.value if isinstance(v, ast.Constant) else "{}" for v in node.values)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return [*_parts(node.left), *_parts(node.right)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return ["/".join(_parts(node.left)) + "/".join(_parts(node.right))]
    if isinstance(node, ast.Tuple | ast.List):
        return [part for element in node.elts for part in _parts(element)]
    if isinstance(node, ast.Call):
        func = node.func
        name = func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else ""
        if name in _JOIN_CALLS:
            receiver = _parts(func.value) if name == "joinpath" and isinstance(func, ast.Attribute) else []
            return [*receiver, *(part for arg in node.args for part in _parts(arg))]
    return ["{}"]


def harness_lines(text: str) -> list[int]:
    """The lines of the Python source ``text`` that spell a skill's path through a harness folder."""
    tree = ast.parse(text)
    prose = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Expr)}  # docstrings, bare strings
    found: set[int] = set()
    for node in ast.walk(tree):
        if id(node) in prose or not isinstance(node, ast.expr):
            continue
        parts = _parts(node)
        pairs = itertools.pairwise(part.strip("/") for part in parts)
        if _WRITTEN.search("/".join(parts)) or any(a in _HARNESS and b == "skills" for a, b in pairs):
            found.add(node.lineno)
    return sorted(found)


def harness_paths(source: Path) -> list[str]:
    """Each ``<module>:<line>`` under *source* that names a harness skill path, but the one place."""
    return [
        f"{path.relative_to(source).as_posix()}:{line}"
        for path in sorted(source.rglob("*.py"))
        if path.relative_to(source).as_posix() != THE_ONE_PLACE
        for line in harness_lines(path.read_text(encoding="utf-8"))
    ]


def test_no_steward_module_but_skill_tree_names_a_harness_skill_path() -> None:
    source = Path(pyforge.steward.__file__).resolve().parent
    assert harness_paths(source) == [], "take the skill root from pyforge.steward.skill_tree"


def test_the_one_place_names_the_real_tree() -> None:
    assert skill_tree.CANONICAL == Path(".agents/skills")
    assert harness_lines(Path(skill_tree.__file__).read_text(encoding="utf-8"))


def test_fires_on_a_module_that_builds_a_harness_skill_path(tmp_path: Path) -> None:
    (tmp_path / "planted.py").write_text('ROOT = repo / ".claude" / "skills"\n', encoding="utf-8")
    (tmp_path / THE_ONE_PLACE).write_text('HARNESS = repo / ".devin" / "skills"\n', encoding="utf-8")
    assert harness_paths(tmp_path) == ["planted.py:1"]


@pytest.mark.parametrize(
    "line",
    [
        'P = ".claude/skills/x"',
        'P = f".claude/skills/{name}/SKILL.md"',
        'P = Path(".claude") / "skills"',
        'P = Path(".devin").joinpath("skills", "x")',
        'P = os.path.join(".devin", "skills")',
        'P = ".claude" + "/skills/x"',
        'P = (".claude", "skills", "x")',
    ],
)
def test_fires_on_each_way_to_spell_the_path(line: str) -> None:
    assert harness_lines(f"import os\n\n{line}\n") == [3]


@pytest.mark.parametrize(
    "text",
    [
        'P = ".agents/skills/x"\n',
        'P = Path(".claude") / "settings.json"\n',
        '"""Reads .claude/skills/x through a link."""\n# .claude/skills/x\n',
    ],
)
def test_the_real_tree_another_harness_file_and_prose_are_not_named(text: str) -> None:
    assert harness_lines(text) == []

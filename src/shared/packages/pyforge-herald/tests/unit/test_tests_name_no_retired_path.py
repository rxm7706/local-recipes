"""Story 74.5 (HERALD-CAP-62): herald's tests name no path the BMAD v7 move retired.

After the move the planning store is one program tree reached through ``pyforge.core.planning_store`` (steward Story
164.3), and every skill is a real folder under ``.agents/skills/`` (steward Story 164.9, operator ruling (bd), "One real
tree for everything"). A test that still named a v6 planning folder or a skill under ``.claude/skills`` would judge a
file that is gone or a link. This module reads every Python file under herald's ``tests/`` with ``ast`` and names, by
file and line, a string constant (a docstring is prose, not read) that names ``planning-artifacts`` or a path under
``.claude/skills``, and a path built from string constants whose parts run ``.claude`` then ``skills`` (``/``,
``Path(...)``, ``joinpath`` or a tuple).
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path

TESTS = Path(__file__).resolve().parents[1]
#: The retired names, built from parts held in names, so neither this check nor steward Story 165.4's guard reads this
#: module as naming them.
_PLANNING, _CLAUDE = "planning", ".claude"
V6_FOLDER = f"{_PLANNING}-artifacts"
HARNESS = (_CLAUDE, "skills")
HARNESS_PATH = "/".join(HARNESS)
#: ``(file relative to tests/, name)`` a file may hold, each with its reason.
PINS: dict[tuple[str, str], str] = {
    ("meta/test_roadmap.py", V6_FOLDER): "the v6 names the roadmap generator must not hold (herald Story 74.1)",
}


def _parts(node: ast.AST) -> list[str]:
    """The string parts a path expression joins, in order; anything that is not a string constant is ``""``."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return [*_parts(node.left), *_parts(node.right)]
    if isinstance(node, ast.Call):
        func = node.func
        receiver = _parts(func.value) if isinstance(func, ast.Attribute) and func.attr == "joinpath" else []
        return [*receiver, *(p for arg in node.args for p in _parts(arg))]
    if isinstance(node, (ast.Tuple, ast.List)):
        return [p for elt in node.elts for p in _parts(elt)]
    return [""]


def _builds_harness_path(parts: list[str]) -> bool:
    return any((a.strip("/"), b.strip("/")) == HARNESS for a, b in itertools.pairwise(parts))


def findings(text: str, rel: str) -> list[str]:
    """One line per retired name the Python source ``text`` holds outside ``PINS``: ``<rel>:<line>: ...``."""
    tree = ast.parse(text)
    docstrings = {
        id(node.body[0].value)
        for node in ast.walk(tree)
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
        and node.body
        and isinstance(node.body[0], ast.Expr)
        and isinstance(node.body[0].value, ast.Constant)
    }
    out: set[tuple[int, str]] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            for name in (V6_FOLDER, HARNESS_PATH):
                if name in node.value and (rel, name) not in PINS:
                    out.add((node.lineno, f"names {name!r}"))
        elif isinstance(node, (ast.BinOp, ast.Call, ast.Tuple, ast.List)) and _builds_harness_path(_parts(node)):
            out.add((node.lineno, f"builds a path under {HARNESS_PATH!r}"))
    return [f"{rel}:{line}: {what}" for line, what in sorted(out)]


def test_no_test_names_a_v6_planning_folder_or_a_skill_under_the_claude_folder() -> None:
    problems = [
        line
        for path in sorted(TESTS.rglob("*.py"))
        for line in findings(path.read_text(encoding="utf-8"), path.relative_to(TESTS).as_posix())
    ]
    assert problems == [], "\n".join(problems)


def test_planted_constants_and_joins_are_named_with_their_line() -> None:
    planted = "\n".join(
        [
            f'"""A docstring may name {V6_FOLDER} and {HARNESS_PATH}: it is prose."""',
            f"A = '_bmad-output/projects/x/{V6_FOLDER}/specs'",
            f"B = '{HARNESS_PATH}/pyforge-herald/SKILL.md'",
            "C = ROOT / '.claude' / 'skills' / 'x'",
            "D = Path('.claude', 'skills')",
            "E = Path('.claude').joinpath('skills')",
            "F = ('.claude', 'skills')",
            "G = ROOT / '.agents' / 'skills' / 'x'",
        ]
    )
    assert findings(planted, "unit/test_planted.py") == [
        f"unit/test_planted.py:2: names {V6_FOLDER!r}",
        f"unit/test_planted.py:3: names {HARNESS_PATH!r}",
        f"unit/test_planted.py:4: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:5: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:6: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:7: builds a path under {HARNESS_PATH!r}",
    ]


def test_a_pinned_name_is_not_named() -> None:
    assert findings(f"V6 = ('{V6_FOLDER}',)", "meta/test_roadmap.py") == []

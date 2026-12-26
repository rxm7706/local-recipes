"""Story 74.5 (HERALD-CAP-62): herald's tests name no path below a harness folder's link.

Every skill is a real folder under ``.agents/skills/`` (steward Story 164.9, operator ruling (bd), "One real tree for
everything"). A test that named a skill under ``.claude/skills`` would judge a link. This module reads every Python
file under herald's ``tests/`` with ``ast`` and names, by file and line, a string constant (a docstring is prose, not
read) that names a path under ``.claude/skills``, and a path built from string constants whose parts run ``.claude``
then ``skills`` (``/``, ``Path(...)``, ``joinpath`` or a tuple).
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path

TESTS = Path(__file__).resolve().parents[1]
#: The harness folder, held in a name, so this check does not read this module as naming a path below it.
_CLAUDE = ".claude"
HARNESS = (_CLAUDE, "skills")
HARNESS_PATH = "/".join(HARNESS)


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
    """One line per path below the harness folder the Python source ``text`` names or builds: ``<rel>:<line>: ...``."""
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
            if HARNESS_PATH in node.value:
                out.add((node.lineno, f"names {HARNESS_PATH!r}"))
        elif isinstance(node, (ast.BinOp, ast.Call, ast.Tuple, ast.List)) and _builds_harness_path(_parts(node)):
            out.add((node.lineno, f"builds a path under {HARNESS_PATH!r}"))
    return [f"{rel}:{line}: {what}" for line, what in sorted(out)]


def test_no_test_names_a_skill_under_the_harness_folder() -> None:
    problems = [
        line
        for path in sorted(TESTS.rglob("*.py"))
        for line in findings(path.read_text(encoding="utf-8"), path.relative_to(TESTS).as_posix())
    ]
    assert problems == [], "\n".join(problems)


def test_planted_constants_and_joins_are_named_with_their_line() -> None:
    planted = "\n".join(
        [
            f'"""A docstring may name {HARNESS_PATH}: it is prose."""',
            "A = '_bmad-output/projects/x/specs'",
            f"B = '{HARNESS_PATH}/pyforge-herald/SKILL.md'",
            "C = ROOT / '.claude' / 'skills' / 'x'",
            "D = Path('.claude', 'skills')",
            "E = Path('.claude').joinpath('skills')",
            "F = ('.claude', 'skills')",
            "G = ROOT / '.agents' / 'skills' / 'x'",
        ]
    )
    assert findings(planted, "unit/test_planted.py") == [
        f"unit/test_planted.py:3: names {HARNESS_PATH!r}",
        f"unit/test_planted.py:4: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:5: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:6: builds a path under {HARNESS_PATH!r}",
        f"unit/test_planted.py:7: builds a path under {HARNESS_PATH!r}",
    ]

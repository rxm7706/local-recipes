"""Meta test -- the landing is marshal's one caller of ``pyforge.core.ticket_tree.mark`` with ``done`` (marshal
Story 139.6, MARSHL-CAP-229).

A ticket reaches ``done`` in one place: ``dispatch_land.mark_plan_done_on_origin_main``, after the landing's merge is on
``origin/main``. An AST scan of the installed package finds every call of ``ticket_tree.mark`` -- through ``from
pyforge.core import ticket_tree`` (any alias), ``import pyforge.core.ticket_tree`` (any alias) or ``from
pyforge.core.ticket_tree import mark`` (any alias) -- whose status argument (the fourth positional, or ``status=``) is
the literal ``"done"``, a name or attribute spelled ``DONE``, or anything a scan cannot read as another status (a
variable may hold ``done``). A call with another literal status or another ``ticket_status`` name is not one. Any
module but ``dispatch_land.py`` holding such a call reds, named. The scanner is proved on planted modules first, so a
hollow scan cannot pass.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pyforge.marshal

_PACKAGE_FILE = pyforge.marshal.__file__
assert _PACKAGE_FILE is not None
PACKAGE_DIR = Path(_PACKAGE_FILE).resolve().parent
THE_CALLER = "dispatch_land.py"
_MODULE = "pyforge.core.ticket_tree"
_DONE = "done"
_STATUS_INDEX = 3


def _status_is_done(argument: ast.expr | None) -> bool:
    if argument is None:
        return False
    if isinstance(argument, ast.Constant):
        return argument.value == _DONE
    if isinstance(argument, ast.Attribute):
        return argument.attr == _DONE.upper() or argument.attr.islower()
    if isinstance(argument, ast.Name):
        return argument.id == _DONE.upper() or not argument.id.isupper()
    return True


def mark_done_calls(source: str) -> list[int]:
    """The line of every call of ``ticket_tree.mark`` in ``source`` whose status may be ``done``."""
    tree = ast.parse(source)
    modules: set[str] = set()
    functions: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module is not None:
            if node.module == "pyforge.core":
                modules |= {alias.asname or alias.name for alias in node.names if alias.name == "ticket_tree"}
            elif node.module == _MODULE:
                functions |= {alias.asname or alias.name for alias in node.names if alias.name == "mark"}
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == _MODULE:
                    modules.add(alias.asname or _MODULE)
    lines: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        is_mark = (isinstance(func, ast.Name) and func.id in functions) or (
            isinstance(func, ast.Attribute) and func.attr == "mark" and ast.unparse(func.value) in modules
        )
        if not is_mark:
            continue
        keyword = next((kw.value for kw in node.keywords if kw.arg == "status"), None)
        argument = node.args[_STATUS_INDEX] if len(node.args) > _STATUS_INDEX else keyword
        if _status_is_done(argument):
            lines.append(node.lineno)
    return lines


def callers(sources: dict[str, str]) -> list[str]:
    """``module:line`` for every call ``mark_done_calls`` finds outside ``THE_CALLER``."""
    return [
        f"{module}:{line}"
        for module, source in sorted(sources.items())
        if module != THE_CALLER
        for line in mark_done_calls(source)
    ]


def _package_sources() -> dict[str, str]:
    return {
        path.relative_to(PACKAGE_DIR).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(PACKAGE_DIR.rglob("*.py"))
    }


def test_the_scan_finds_each_spelling_of_a_done_mark():
    planted = {
        "cli/one.py": 'from pyforge.core import ticket_tree\nticket_tree.mark(root, "marshal", "1.1", "done")\n',
        "cli/two.py": (
            "from pyforge.core import ticket_tree as tt\nfrom pyforge.marshal.core import ticket_status\n"
            'tt.mark(root, "marshal", ref, status=ticket_status.DONE)\n'
        ),
        "cli/three.py": "import pyforge.core.ticket_tree\npyforge.core.ticket_tree.mark(root, s, ref, wanted)\n",
        "cli/four.py": "from pyforge.core.ticket_tree import mark as put\nput(root, s, ref, DONE)\n",
    }
    assert callers(planted) == ["cli/four.py:2", "cli/one.py:2", "cli/three.py:2", "cli/two.py:3"]


def test_the_scan_passes_another_status_and_the_landing_itself():
    planted = {
        "cli/blocked.py": (
            "from pyforge.core import ticket_tree\nfrom pyforge.marshal.core import ticket_status\n"
            'ticket_tree.mark(root, "marshal", ref, "blocked")\nticket_tree.mark(root, s, ref, ticket_status.BLOCKED)\n'
        ),
        "cli/other_mark.py": "from x import ticket_tree\nticket_tree.mark(root, s, ref, 'done')\nmark(a, b, c, 'done')\n",
        THE_CALLER: 'from pyforge.core import ticket_tree\nticket_tree.mark(tree, s, ref, "done")\n',
    }
    assert callers(planted) == []


def test_a_planted_second_caller_is_named():
    sources = _package_sources()
    sources["cli/planted.py"] = (
        'from pyforge.core import ticket_tree\nticket_tree.mark(root, "marshal", "1.1", "done")\n'
    )
    assert callers(sources) == ["cli/planted.py:2"]


def test_the_landing_is_the_one_caller_and_it_calls():
    sources = _package_sources()
    assert mark_done_calls(sources[THE_CALLER]), f"{THE_CALLER} no longer marks a plan done -- the scan is hollow"
    found = callers(sources)
    assert found == [], (
        f"marshal module(s) {found} call pyforge.core.ticket_tree.mark with done; only {THE_CALLER} "
        "(mark_plan_done_on_origin_main, after the landing's merge is on origin/main) may (Story 139.6)"
    )

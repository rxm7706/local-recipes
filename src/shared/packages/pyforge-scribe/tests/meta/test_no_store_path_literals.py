"""Scribe names no planning-store path of its own (scribe Story 44.1, SCRIBE-CAP-2).

After the move to BMAD v7 the planning store's place is answered by ``pyforge.core.planning_store`` alone (marshal
Story 139.1), and its guard, ``tests/scripts/test_planning_store_has_one_resolver.py``, reads only Python sources
outside ``tests/``. This check holds the rest of scribe's package: it fails, naming the file and the line, when any
file under the package's ``src/`` or ``tests/`` (a source, a test, a fixture file of any kind) holds the program's
folder name, the initiative prefix or the ticket-tree script's relative path, outside ``PINS``; the package's
``README.md`` and its ``ops/`` folder are read too, and a name a Python source splits across strings (``"a" + "b"``,
or two literals side by side) is found by the line that starts it. A pin is a file that may hold a name, with its
reason; a pin whose file no longer holds one is stale and fails too, so the pins only shrink. The one pin is this
module, which spells each name in two pieces to search for it: a scribe test builds its ticket tree with the testing
kit's builder, which takes its paths from the resolver. It reads only scribe's own package.
"""

from __future__ import annotations

import ast
from collections.abc import Iterable, Mapping
from pathlib import Path

import pytest

#: The program's folder, the initiative prefix and the script's relative path, each spelled in two pieces.
NAMES = ("program" + "-pyforge", "initiative" + "-pyforge-", "method/scripts/" + "tickets.py")
SCANNED = ("src", "tests", "ops")
SCANNED_FILES = ("README.md",)
SKIPPED_DIRS = frozenset({"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"})

#: The files under the package that may hold a name, each with its reason. A pin whose file holds none is stale. The one
#: pin is this module: it spells the three names to search for, so the scan finds them in it. Add none; remove one when it goes.
PINS: Mapping[str, str] = {
    "tests/meta/test_no_store_path_literals.py": "spells the three names it searches for, each in two pieces",
}


def package_root() -> Path:
    return Path(__file__).resolve().parents[2]


def files_under(root: Path) -> list[str]:
    """Every file under ``root``'s ``src/``, ``tests/`` and ``ops/`` and its ``README.md``, relative to ``root``."""
    found: list[str] = [name for name in SCANNED_FILES if (root / name).is_file()]
    for top in SCANNED:
        base = root / top
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            rel = path.relative_to(root)
            if path.is_file() and not SKIPPED_DIRS.intersection(rel.parts[:-1]):
                found.append(rel.as_posix())
    return found


def hits(root: Path, rels: Iterable[str]) -> dict[str, list[int]]:
    """Each file that holds a name, with the lines that hold one."""
    found: dict[str, list[int]] = {}
    for rel in rels:
        text = (root / rel).read_bytes().decode("utf-8", errors="replace")
        lines = {n for n, line in enumerate(text.splitlines(), start=1) if any(name in line for name in NAMES)}
        if rel.endswith(".py"):
            lines |= split_name_lines(text)
        if lines:
            found[rel] = sorted(lines)
    return found


def _folded(node: ast.expr) -> str | None:
    """The string a constant, or a sum of constants, spells; ``None`` for any other expression."""
    if isinstance(node, ast.Constant):
        return node.value if isinstance(node.value, str) else None
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = _folded(node.left), _folded(node.right)
        return None if left is None or right is None else left + right
    return None


def split_name_lines(source: str) -> set[int]:
    """The line that starts each string of a Python source that spells a name once its pieces are joined."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return set()
    return {
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, (ast.Constant, ast.BinOp)) and any(name in (_folded(node) or "") for name in NAMES)
    }


def findings(found: Mapping[str, list[int]], pins: Mapping[str, str] = {}) -> list[str]:  # noqa: B006 -- read only
    """``<file>:<line>`` for each line outside the pins that holds a name, then each stale pin."""
    out = [
        f"{rel}:{line} names the planning store's path: reach it through pyforge.core.planning_store"
        for rel, lines in sorted(found.items())
        if rel not in pins
        for line in lines
    ]
    out += [
        f"{rel}: stale pin, the file holds no name; remove it from PINS" for rel in sorted(pins) if rel not in found
    ]
    return out


def test_scribe_package_names_no_store_path() -> None:
    root = package_root()
    assert findings(hits(root, files_under(root)), PINS) == []


def test_the_check_reads_this_package() -> None:
    rels = files_under(package_root())
    assert "src/pyforge/scribe/compile.py" in rels
    assert "tests/unit/test_compile.py" in rels
    assert "tests/meta/test_no_store_path_literals.py" in rels


def _planted(tmp_path: Path, rel: str, line: str) -> Path:
    path = tmp_path / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"first line\n{line}\nlast line\n", encoding="utf-8")
    return path


_PLACES = {
    "a source": "src/pyforge/scribe/planted.py",
    "a test": "tests/unit/test_planted.py",
    "a fixture file": "tests/fixtures/planted.json",
}


@pytest.mark.parametrize("name", NAMES)
@pytest.mark.parametrize("place", sorted(_PLACES))
def test_a_planted_name_is_named_by_file_and_line(tmp_path: Path, place: str, name: str) -> None:
    rel = _PLACES[place]
    _planted(tmp_path, rel, f'X = "_bmad-output/{name}/somewhere"')
    _planted(tmp_path, "src/pyforge/scribe/clean.py", 'Y = "nothing of the store"')

    assert findings(hits(tmp_path, files_under(tmp_path))) == [
        f"{rel}:2 names the planning store's path: reach it through pyforge.core.planning_store"
    ]


@pytest.mark.parametrize("rel", ["README.md", "ops/systemd/planted.service"])
def test_a_planted_name_in_the_readme_or_the_ops_folder_is_named(tmp_path: Path, rel: str) -> None:
    _planted(tmp_path, rel, f"See _bmad-output/{NAMES[0]}/ for the store.")
    _planted(tmp_path, "src/pyforge/scribe/clean.py", 'Y = "nothing of the store"')

    assert findings(hits(tmp_path, files_under(tmp_path))) == [
        f"{rel}:2 names the planning store's path: reach it through pyforge.core.planning_store"
    ]


@pytest.mark.parametrize(
    "line",
    [
        'X = "_bmad-output/" + "program" + "-pyforge" + "/somewhere"',
        'X = ("initiative"\n     "-pyforge-scribe")',
        'X = "method/scripts/" + "tickets.py"',
    ],
    ids=["a-sum-of-strings", "implicit-concatenation", "a-pair-of-strings"],
)
def test_a_name_split_across_two_strings_is_named_by_the_line_that_starts_it(tmp_path: Path, line: str) -> None:
    rel = _PLACES["a source"]
    (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / rel).write_text(f"{line}\n", encoding="utf-8")  # a Python source, so no `_planted` filler lines

    assert findings(hits(tmp_path, files_under(tmp_path))) == [
        f"{rel}:1 names the planning store's path: reach it through pyforge.core.planning_store"
    ]


def test_a_pinned_file_passes_and_a_stale_pin_is_named(tmp_path: Path) -> None:
    rel = _PLACES["a fixture file"]
    _planted(tmp_path, rel, NAMES[0])
    pins = {rel: "a reason", "tests/unit/gone.py": "a file that holds no name"}

    assert findings(hits(tmp_path, files_under(tmp_path)), pins) == [
        "tests/unit/gone.py: stale pin, the file holds no name; remove it from PINS"
    ]


def test_caches_and_files_outside_the_scanned_places_are_not_read(tmp_path: Path) -> None:
    _planted(tmp_path, "src/pyforge/scribe/__pycache__/planted.pyc", NAMES[0])
    _planted(tmp_path, "pixi.toml", NAMES[1])

    assert files_under(tmp_path) == []

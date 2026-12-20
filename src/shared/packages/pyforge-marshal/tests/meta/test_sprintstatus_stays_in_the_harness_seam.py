"""Meta test -- no marshal module outside the harness seam imports ``bmad_loop.sprintstatus`` (marshal Story 139.4,
MARSHL-CAP-307).

After the move a drain's story feed is the ticket tree, read through ``pyforge.core.ticket_tree``; the v6 sprint
feed parser stays behind the one bmad-loop adapter, ``adapters/harness_bmadloop.py``, which the loop homes still
use. An AST scan of the installed package: an ``import bmad_loop.sprintstatus`` (any alias), a
``from bmad_loop import sprintstatus`` or a ``from bmad_loop.sprintstatus import ...`` anywhere in another module,
a function body's lazy import among them, reds. The scanner is proved on planted modules first, so a hollow scan
cannot pass.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pyforge.marshal

_PACKAGE_FILE = pyforge.marshal.__file__
assert _PACKAGE_FILE is not None
PACKAGE_DIR = Path(_PACKAGE_FILE).resolve().parent
SEAM = PACKAGE_DIR / "adapters" / "harness_bmadloop.py"
_MODULE = "bmad_loop.sprintstatus"


def sprintstatus_imports(source: str) -> list[int]:
    """The line of every import of ``bmad_loop.sprintstatus`` in ``source``."""
    lines: list[int] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            if any(alias.name == _MODULE or alias.name.startswith(f"{_MODULE}.") for alias in node.names):
                lines.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module is not None:
            if node.module == _MODULE or node.module.startswith(f"{_MODULE}."):
                lines.append(node.lineno)
            elif node.module == "bmad_loop" and any(alias.name == "sprintstatus" for alias in node.names):
                lines.append(node.lineno)
    return lines


def offenders(package_dir: Path, seam: Path) -> list[str]:
    found: list[str] = []
    for path in sorted(package_dir.rglob("*.py")):
        if path.resolve() == seam.resolve():
            continue
        for line in sprintstatus_imports(path.read_text(encoding="utf-8")):
            found.append(f"{path.relative_to(package_dir)}:{line}")
    return found


def test_the_scanner_finds_every_import_form(tmp_path: Path) -> None:
    planted = {
        "a.py": "import bmad_loop.sprintstatus\n",
        "b.py": "import bmad_loop.sprintstatus as feed\n",
        "c.py": "from bmad_loop import bmadconfig, sprintstatus\n",
        "d.py": "def load():\n    from bmad_loop.sprintstatus import load as _load\n    return _load\n",
        "e.py": "from bmad_loop import bmadconfig\nimport sprintstatus\n",
    }
    for name, source in planted.items():
        (tmp_path / name).write_text(source, encoding="utf-8")
    seam = tmp_path / "seam.py"
    seam.write_text("from bmad_loop import sprintstatus\n", encoding="utf-8")
    assert offenders(tmp_path, seam) == ["a.py:1", "b.py:1", "c.py:1", "d.py:2"]


def test_the_seam_is_the_one_module_that_imports_the_v6_sprint_feed() -> None:
    assert SEAM.is_file()
    assert sprintstatus_imports(SEAM.read_text(encoding="utf-8")), "the seam itself no longer reads the v6 feed"
    assert offenders(PACKAGE_DIR, SEAM) == []

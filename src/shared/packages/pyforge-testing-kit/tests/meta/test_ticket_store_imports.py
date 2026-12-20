"""The ticket-store family imports nothing but the standard library and ``pyforge-core`` (marshal Story 139.3,
TEST-CAP-8).

The builder and its package-half tests run where only the kit and ``pyforge-core`` are installed, and the ticket
tree's script is never imported, only run: this test reads each file's imports with ``ast`` and fails naming the
file, the line and the module when one reaches past the standard library, ``pytest`` (a test's only), the kit and
``pyforge.core``. It reads only the kit's own files, so it is in the package half.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import pytest

_KIT = Path(__file__).resolve().parents[2]
BUILDER = _KIT / "src" / "pyforge" / "testing_kit" / "ticket_store.py"
TESTS = (
    _KIT / "tests" / "unit" / "test_ticket_store.py",
    _KIT / "tests" / "unit" / "test_ticket_store_runs_the_script.py",
    _KIT / "tests" / "unit" / "test_ticket_store_reader_fields.py",
    _KIT / "tests" / "unit" / "_ticket_store_at_139_3.py",
)
BYTES = _KIT / "tests" / "unit" / "test_ticket_store_writes_what_139_3_wrote.py"


def _package_of(path: Path) -> list[str] | None:
    """The dotted package ``path`` sits in, read below the last ``src`` folder that sits directly under a ``pyforge-*``
    package folder; ``None`` outside one, a kit test under the repository's top ``src/`` among them (Story 140.3's
    review, L2)."""
    parts = path.resolve().parts
    roots = [i for i, part in enumerate(parts[:-1]) if part == "src" and i > 0 and parts[i - 1].startswith("pyforge-")]
    return list(parts[roots[-1] + 1 : -1]) if roots else None


def _relative_names(path: Path, node: ast.ImportFrom) -> tuple[list[str], str | None]:
    """A relative import read against ``path``'s package (DW-marshal-139-23): the absolute names it reaches, or the
    reason it cannot be read as one."""
    dots = "." * node.level
    package = _package_of(path)
    if package is None:
        written = [f"{dots}{node.module}"] if node.module else [f"{dots}{alias.name}" for alias in node.names]
        return written, "relative, outside a src package"
    if node.level - 1 >= len(package):
        written = [f"{dots}{node.module}"] if node.module else [f"{dots}{alias.name}" for alias in node.names]
        return written, "relative, past the top package"
    base = package[: len(package) - (node.level - 1)]
    if node.module:
        return [".".join([*base, node.module])], None
    return [".".join([*base, alias.name]) for alias in node.names], None


def _offenders(path: Path, *, extra: frozenset[str] = frozenset(), kit: bool = True) -> list[str]:
    allowed = set(sys.stdlib_module_names) | {"__future__"} | extra
    packages = ("pyforge.core", "pyforge.testing_kit") if kit else ("pyforge.core",)
    found = []
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"), filename=str(path))):
        if isinstance(node, ast.ImportFrom) and node.level > 0:
            names, unreadable = _relative_names(path, node)
            if unreadable is not None:
                found.extend(f"{path.name}:{node.lineno} imports {name} ({unreadable})" for name in names)
                continue
        elif isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module == "pyforge":
            names = [f"pyforge.{alias.name}" for alias in node.names]  # `from pyforge import marshal` reaches marshal
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names = [node.module]
        else:
            continue
        for name in names:
            top = name.split(".")[0]
            if top in allowed or name == "pyforge" or name.split(".")[:2] in [p.split(".") for p in packages]:
                continue
            found.append(f"{path.name}:{node.lineno} imports {name}")
    return found


def test_the_builder_imports_only_the_standard_library_and_pyforge_core():
    assert not _offenders(BUILDER, kit=False)


@pytest.mark.parametrize("path", TESTS, ids=lambda p: p.name)
def test_the_tests_import_only_the_standard_library_pytest_the_kit_and_pyforge_core(path):
    assert not _offenders(path, extra=frozenset({"pytest"}))


def test_the_check_names_a_module_past_the_allowed_ones(tmp_path):
    planted = tmp_path / "planted.py"
    planted.write_text(
        "import yaml\nfrom pyforge.marshal import cli\nimport tomllib\nfrom pyforge.testing_kit import flags\n",
        encoding="utf-8",
    )
    assert _offenders(planted) == ["planted.py:1 imports yaml", "planted.py:2 imports pyforge.marshal"]
    assert _offenders(planted, kit=False)[-1] == "planted.py:4 imports pyforge.testing_kit"


def test_the_check_names_a_station_imported_from_the_namespace(tmp_path):
    """The review of Story 139.3 (finding D6): ``from pyforge import marshal`` is the same reach as
    ``import pyforge.marshal`` and is named as one; ``from pyforge import core`` is not."""
    planted = tmp_path / "planted.py"
    planted.write_text(
        "import pyforge\nfrom pyforge import core\nfrom pyforge import marshal, testing_kit\n", encoding="utf-8"
    )
    assert _offenders(planted) == ["planted.py:3 imports pyforge.marshal"]
    assert _offenders(planted, kit=False) == [
        "planted.py:3 imports pyforge.marshal",
        "planted.py:3 imports pyforge.testing_kit",
    ]


def test_the_byte_comparison_imports_only_the_kit_pyforge_core_and_its_oracle():
    """Story 139.23: the comparison with Story 139.3's builder imports that builder's copy beside it, and nothing else
    past the standard library, ``pytest``, the kit and ``pyforge-core``."""
    assert not _offenders(BYTES, extra=frozenset({"pytest", "_ticket_store_at_139_3"}))
    (finding,) = _offenders(BYTES, extra=frozenset({"pytest"}))
    assert finding.endswith(" imports _ticket_store_at_139_3"), finding


def test_the_check_names_a_station_reached_by_a_relative_import(tmp_path):
    """DW-marshal-139-23: a relative import is read against the file's own package under ``src/``, so
    ``from ..marshal import cli`` in the kit is named as ``pyforge.marshal`` and ``from .flags import x`` is the kit's
    own; a relative import in a file outside any ``src/`` package is named as relative."""
    package = tmp_path / "pyforge-testing-kit" / "src" / "pyforge" / "testing_kit"
    package.mkdir(parents=True)
    planted = package / "planted.py"
    planted.write_text(
        "from ..marshal import cli\nfrom .flags import x\nfrom .. import core, marshal\nfrom ... import outside\n",
        encoding="utf-8",
    )
    assert _offenders(planted) == [
        "planted.py:1 imports pyforge.marshal",
        "planted.py:3 imports pyforge.marshal",
        "planted.py:4 imports ...outside (relative, past the top package)",
    ]
    assert _offenders(planted, kit=False)[1] == "planted.py:2 imports pyforge.testing_kit.flags"
    loose = tmp_path / "tests" / "planted_test.py"
    loose.parent.mkdir()
    loose.write_text("from . import helper\n", encoding="utf-8")
    assert _offenders(loose) == ["planted_test.py:1 imports .helper (relative, outside a src package)"]


def test_a_relative_import_in_a_kit_test_is_named_relative_never_by_the_repository_s_top_src(tmp_path):
    """The review of Story 140.3 (L2): a ``src`` is a package root only directly under a ``pyforge-*`` package folder,
    so a kit test file, whose nearest ``src`` above is the repository's top folder, reads as outside a src package."""
    tests = tmp_path / "src" / "shared" / "packages" / "pyforge-testing-kit" / "tests" / "unit"
    tests.mkdir(parents=True)
    planted = tests / "planted_test.py"
    planted.write_text("from . import _ticket_store_at_139_3\n", encoding="utf-8")
    assert _offenders(planted) == [
        "planted_test.py:1 imports ._ticket_store_at_139_3 (relative, outside a src package)"
    ]

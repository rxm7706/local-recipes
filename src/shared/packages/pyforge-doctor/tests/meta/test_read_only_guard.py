"""Meta test — NFR-1 read-only guard (Story 1.1; exemption added Story 4.2).

Nothing under the installed ``pyforge.doctor`` package may write outside a
``tempfile``-scoped path (architecture spine Consistency Conventions: "v1 is
read-only everywhere — no module under pyforge.doctor may write outside a
tempfile-scoped path or mutate scanned trees", mirroring warden's own
NFR-S4 discipline) -- EXCEPT two sanctioned write sites this v1.x
deliberately introduces (mirrors ``sources/atlas.py``'s own sole-``mcp``-
import-site exemption pattern, applied to the filesystem-write surface
instead): ``fleet_surface.py`` (Story 4.2, FR-11, AD-8 -- strictly derived
from already-gathered findings, no independent gather, idempotent,
schema-versioned) and ``actuators/flag_kill_switch.py`` (Story 48.5, R-21 --
opt-in only via the explicit ``doctor flags kill-switch`` CLI subcommand,
never invoked during ordinary ``check``/``monitor``, and scoped to patching
a single named flag's state in a caller-supplied flags-tree file). Both
predate this file's own NFR-1 blanket rule as named, bounded exceptions,
never a general license to write. This is a best-effort STATIC AST scan for
filesystem-write call sites: ``open(..., "w"/"a"/"x"/...)``, ``Path.write_text``/
``Path.write_bytes``, the common ``os``/``shutil`` mutation calls
(``remove``/``unlink``/``rename``/``mkdir``/``makedirs``/``chmod``/
``copy*``/``move``/``rmtree``), and the kernel's atomic write
(``pyforge.core.atomic_write``'s ``atomic_write``/``atomic_write_bytes``/
``atomic_write_text``, Story 62.1 -- the kill switch's one write).

Positively proves the detector fires on synthetic violations — the guard is
alive, not vacuous — mirroring the sole-ownership meta-test's own style.

Bounds (stated, not aspirational): this is a best-effort STATIC check, same
class as the sole-ownership guard's own stated bounds — dynamic dispatch
(``getattr``) or an indirection through a helper function is out of scope.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pyforge.doctor

_PACKAGE_FILE = pyforge.doctor.__file__
if _PACKAGE_FILE is None:
    raise ValueError("installed package has no __file__")
PACKAGE_DIR = Path(_PACKAGE_FILE).resolve().parent

# The two sanctioned filesystem-write sites (Stories 4.2, 48.5) -- exempted
# from this scan, mirroring `test_atlas_sole_mcp_import.py`'s identical
# `_EXEMPT_RELATIVE_PATHS` pattern for the mcp-import surface.
_EXEMPT_RELATIVE_PATHS = frozenset(
    {
        Path("fleet_surface.py"),
        Path("actuators/flag_kill_switch.py"),
        Path("sources/writer_lock.py"),
    }
)
_OS_WRITE_FLAGS = frozenset({"O_WRONLY", "O_RDWR", "O_APPEND", "O_CREAT"})

_WRITE_METHOD_NAMES = frozenset(
    {
        "write_text",
        "write_bytes",
        "copy",
        "copy2",
        "copytree",
        "move",
        "rmtree",
        "remove",
        "unlink",
        "rename",
        "mkdir",
        "makedirs",
        "chmod",
    }
)

# Story 62.1: the kernel's one atomic-write primitive and its two wrappers (``pyforge.core.atomic_write``) -- a
# write call site like ``Path.write_text``, in the exempt modules and in every other.
_KERNEL_ATOMIC_WRITE_NAMES = frozenset({"atomic_write", "atomic_write_bytes", "atomic_write_text"})


def _package_modules() -> list[Path]:
    return sorted(
        path for path in PACKAGE_DIR.rglob("*.py") if path.relative_to(PACKAGE_DIR) not in _EXEMPT_RELATIVE_PATHS
    )


def _parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _open_call_violations(tree: ast.Module) -> list[int]:
    """A bare ``open(path)`` (or explicit ``mode="r"``/``"rb"``) is
    read-only and not a violation; any mode containing ``w``/``a``/``x`` or
    a ``+`` (update mode) is a write call site. Catches both the builtin
    ``open(...)`` Name form and the attribute form (``Path(...).open(...)``,
    ``some_file.open(...)``)."""
    violations: list[int] = []
    for node in ast.walk(tree):
        is_builtin_open = isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open"
        is_attribute_open = (
            isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "open"
        )
        if not (isinstance(node, ast.Call) and (is_builtin_open or is_attribute_open)):
            continue
        # Builtin open(path, mode) carries mode as the 2nd positional arg;
        # the attribute form Path(...).open(mode) has no explicit `path`
        # (self is implicit), so mode is the 1st positional arg there.
        mode_index = 1 if is_builtin_open else 0
        mode_arg = None
        if len(node.args) > mode_index:
            mode_arg = node.args[mode_index]
        else:
            for keyword in node.keywords:
                if keyword.arg == "mode":
                    mode_arg = keyword.value
        if mode_arg is None:
            # bare open(path) defaults to "r" -- read-only.
            continue
        if isinstance(mode_arg, ast.Constant) and isinstance(mode_arg.value, str):
            if any(flag in mode_arg.value for flag in ("w", "a", "x", "+")):
                violations.append(node.lineno)
    return violations


def _write_method_violations(tree: ast.Module) -> list[int]:
    violations: list[int] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in _WRITE_METHOD_NAMES
        ):
            violations.append(node.lineno)
    return violations


def _kernel_atomic_write_violations(tree: ast.Module) -> list[int]:
    """Story 62.1: a call of the kernel's atomic write (``pyforge.core.atomic_write``) is a write call site,
    by name (``atomic_write_text(...)``) or through a module (``aw.atomic_write_text(...)``)."""
    violations: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = (
            node.func.id
            if isinstance(node.func, ast.Name)
            else node.func.attr
            if isinstance(node.func, ast.Attribute)
            else None
        )
        if name in _KERNEL_ATOMIC_WRITE_NAMES:
            violations.append(node.lineno)
    return violations


def _os_write_violations(tree: ast.Module) -> list[int]:
    """``os.open`` with a write flag, and ``os.fdopen`` in a write mode (DW-doctor-56-5-1)."""
    violations: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        if not (isinstance(node.func.value, ast.Name) and node.func.value.id == "os"):
            continue
        if node.func.attr == "open":
            path = node.args[0] if node.args else None
            if (
                isinstance(path, ast.Attribute)
                and path.attr == "devnull"
                and isinstance(path.value, ast.Name)
                and path.value.id == "os"
            ):
                continue
            names = {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}
            names.update(child.attr for child in ast.walk(node) if isinstance(child, ast.Attribute))
            if names & _OS_WRITE_FLAGS:
                violations.append(node.lineno)
        elif node.func.attr == "fdopen":
            mode = node.args[1] if len(node.args) > 1 else None
            if isinstance(mode, ast.Constant) and isinstance(mode.value, str):
                if any(flag in mode.value for flag in ("w", "a", "x", "+")):
                    violations.append(node.lineno)
    return violations


def _read_only_violations(tree: ast.Module) -> list[int]:
    return sorted(
        _open_call_violations(tree)
        + _write_method_violations(tree)
        + _kernel_atomic_write_violations(tree)
        + _os_write_violations(tree)
    )


def test_package_scan_surface_is_not_empty():
    modules = _package_modules()
    assert modules, "read-only guard found no modules to scan"


def test_fleet_surface_module_exists():
    fleet_surface_path = PACKAGE_DIR / "fleet_surface.py"
    assert fleet_surface_path.is_file(), (
        f"expected {fleet_surface_path} -- the Story 4.2 sanctioned write site is missing"
    )


def test_fleet_surface_is_exempted_from_this_scan():
    modules = {path.relative_to(PACKAGE_DIR) for path in _package_modules()}
    assert Path("fleet_surface.py") not in modules


def test_fleet_surface_itself_writes_somewhere():
    """Non-vacuous proof: the sanctioned site actually contains a
    filesystem-write call site -- so this exemption is narrowing a real
    permission, not an accidentally-unused one."""
    violations = _read_only_violations(_parse(PACKAGE_DIR / "fleet_surface.py"))
    assert violations, "fleet_surface.py does not write to the filesystem at all"


def test_flag_kill_switch_module_exists():
    kill_switch_path = PACKAGE_DIR / "actuators" / "flag_kill_switch.py"
    assert kill_switch_path.is_file(), f"expected {kill_switch_path} -- the Story 48.5 sanctioned write site is missing"


def test_flag_kill_switch_is_exempted_from_this_scan():
    modules = {path.relative_to(PACKAGE_DIR) for path in _package_modules()}
    assert Path("actuators/flag_kill_switch.py") not in modules


def test_flag_kill_switch_itself_writes_somewhere():
    """Non-vacuous proof: the sanctioned site actually contains a
    filesystem-write call site -- so this exemption is narrowing a real
    permission, not an accidentally-unused one."""
    violations = _read_only_violations(_parse(PACKAGE_DIR / "actuators" / "flag_kill_switch.py"))
    assert violations, "flag_kill_switch.py does not write to the filesystem at all"


def test_no_filesystem_write_call_sites_in_package():
    for module_path in _package_modules():
        violations = _read_only_violations(_parse(module_path))
        assert not violations, (
            f"{module_path.name} contains a filesystem-write call site at "
            f"line(s) {violations} -- pyforge.doctor must stay read-only "
            "(NFR-1) outside a tempfile-scoped path"
        )


def test_guard_fires_on_synthetic_open_write_violation():
    synthetic = 'open("somefile", "w").write("x")\n'
    assert _open_call_violations(ast.parse(synthetic)) == [1]


def test_guard_fires_on_synthetic_path_open_attribute_form_violation():
    synthetic = "from pathlib import Path\nPath('x').open('w').write('y')\n"
    assert _open_call_violations(ast.parse(synthetic)) == [2]


def test_guard_fires_on_synthetic_path_write_text_violation():
    synthetic = "from pathlib import Path\nPath('x').write_text('y')\n"
    assert _write_method_violations(ast.parse(synthetic)) == [2]


def test_guard_fires_on_synthetic_shutil_copy_violation():
    synthetic = "import shutil\nshutil.copy('a', 'b')\n"
    assert _write_method_violations(ast.parse(synthetic)) == [2]


def test_guard_does_not_fire_on_benign_read_only_calls():
    benign = (
        "open('a.txt')\n"
        "open('a.txt', 'r')\n"
        "open('a.txt', mode='rb')\n"
        "from pathlib import Path\n"
        "Path('a.txt').read_text()\n"
        "Path('a.txt').open('r')\n"
        "Path('a.txt').open()\n"
    )
    assert _read_only_violations(ast.parse(benign)) == []


def test_guard_fires_on_synthetic_kernel_atomic_write_violation():
    """Story 62.1: the kernel's atomic write (``pyforge.core.atomic_write``) is a write call site under any of its
    three names, called by name or through the module -- so the kill switch's exemption still narrows a real
    permission, and a third module that writes through the kernel is still a violation."""
    synthetic = (
        "from pyforge.core import atomic_write as aw\n"
        "from pyforge.core.atomic_write import atomic_write, atomic_write_bytes, atomic_write_text\n"
        "atomic_write_text(path, 'y')\n"
        "atomic_write_bytes(path, b'y')\n"
        "atomic_write(path, fn)\n"
        "aw.atomic_write_text(path, 'y')\n"
    )
    assert _read_only_violations(ast.parse(synthetic)) == [3, 4, 5, 6]


def test_guard_fires_on_os_open_write_and_writer_lock_is_exempt() -> None:
    """DW-doctor-56-5-1: os.open with a write flag is a write, and writer_lock stays a named exemption."""
    synthetic = "import os\nos.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)\n"
    assert _os_write_violations(ast.parse(synthetic)) == [2]
    tree = _parse(PACKAGE_DIR / "sources" / "writer_lock.py")
    assert _os_write_violations(tree), "writer_lock.py no longer writes with os.open"
    assert Path("sources/writer_lock.py") in _EXEMPT_RELATIVE_PATHS
    copy_calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "_copy_out"
    ]
    assert copy_calls
    for call in copy_calls:
        parent = next(item for item in ast.walk(tree) if isinstance(item, ast.With) and call in ast.walk(item))
        context = parent.items[0].context_expr
        assert isinstance(context, ast.Call)
        assert isinstance(context.func, ast.Attribute)
        assert context.func.attr == "TemporaryDirectory"


def test_flag_kill_switch_writes_only_through_the_kernel_atomic_write():
    """Story 62.1 (DW-doctor-61-1-2): the actuator's one write is the kernel's atomic replace, never a
    truncate-then-write (``Path.write_text``, a write-mode ``open``) a concurrent reader could see half of."""
    tree = _parse(PACKAGE_DIR / "actuators" / "flag_kill_switch.py")
    assert _kernel_atomic_write_violations(tree), "flag_kill_switch.py does not write through pyforge.core.atomic_write"
    assert _read_only_violations(tree) == sorted(_kernel_atomic_write_violations(tree))

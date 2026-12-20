"""Every conda-forge-expert resolver names the one data directory (steward Story 164.12).

Since steward Story 164.9 the skill is a real folder under ``.agents/skills/conda-forge-expert`` and
``.claude/skills/conda-forge-expert`` is a relative link to it. A script that counted parents from its
own file then named ``.claude/data/conda-forge-expert`` when it was reached through the link and
``.agents/data/conda-forge-expert`` when it was reached by its real path. ``scripts/_paths.py`` is the one
source now: it resolves its own file, finds the repository root by a marker walk, and names the data
directory from that root. The data directory is ``.claude/data/conda-forge-expert``; it is not a skill and
did not move.

Each check below is a function that returns finding lines. The live-tree tests hold the skill to no
findings; the planted-tree test runs the same functions on a scratch tree whose one script counts
parents, and holds each check to the line it must print.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.meta

#: Where the skill's real folder sits, relative to the repository root (steward Story 164.9).
LAYOUT = (".agents", "skills", "conda-forge-expert")
#: Where the harness link sits, relative to the repository root.
LINK_LAYOUT = (".claude", "skills", "conda-forge-expert")
#: The one data directory, relative to the repository root.
DATA_LAYOUT = (".claude", "data", "conda-forge-expert")

SKILL = next(p for p in Path(__file__).resolve().parents if (p / "SKILL.md").is_file())
# The root is named from the layout the test asserts below, not from a count of parents.
ROOT = Path(*SKILL.parts[: -len(LAYOUT)]) if SKILL.parts[-len(LAYOUT):] == LAYOUT else None
WRAPPERS = None if ROOT is None else ROOT / ".agents" / "scripts" / "conda-forge-expert"

# A script resolves the data directory when its source calls `_paths` for it or builds the path itself.
_RESOLVER = re.compile(r"\b(?:get_data_dir|data_dir_or_cwd)\b|[\"']data[\"']\s*/\s*[\"']conda-forge-expert[\"']")

# Run in a fresh interpreter for each route: import each named script from the given scripts folder, as given
# (never resolved), with every way of making a folder replaced by a no-op, and print every path the module
# binds or its resolver functions return.
_OBSERVE = r"""
import importlib.util, json, os, pathlib, sys
scripts, names = pathlib.Path(sys.argv[1]), sys.argv[2:]
pathlib.Path.mkdir = lambda self, *a, **k: None
os.makedirs = lambda *a, **k: None
os.mkdir = lambda *a, **k: None
sys.path.insert(0, str(scripts))
out = {}
for name in names:
    mod_name = "_cfe_observed_" + name[:-3].replace("-", "_")
    spec = importlib.util.spec_from_file_location(mod_name, scripts / name)
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    seen = set()
    try:
        spec.loader.exec_module(module)
        for value in list(vars(module).values()):
            if isinstance(value, pathlib.PurePath):
                seen.add(str(value))
        for fn in ("_get_data_dir", "_data_dir", "get_data_dir", "data_dir_or_cwd", "cache_dir",
                   "get_repo_root", "repo_root_or_cwd", "get_skill_root"):
            if callable(vars(module).get(fn)):
                seen.add(fn + "()=" + str(vars(module)[fn]()))
    except BaseException as exc:
        out[name] = {"error": f"{type(exc).__name__}: {exc}"}
        continue
    out[name] = {"paths": sorted(seen)}
print(json.dumps(out))
"""


def resolvers(scripts: Path) -> list[str]:
    """Every script under ``scripts`` that resolves the data directory, by its source."""
    return sorted(p.name for p in scripts.glob("*.py") if _RESOLVER.search(p.read_text(encoding="utf-8")))


def observe(scripts: Path, names: list[str]) -> dict[str, dict]:
    """What each named script binds and returns, imported from ``scripts`` as given."""
    proc = subprocess.run(
        [sys.executable, "-I", "-c", _OBSERVE, str(scripts), *names],
        capture_output=True, text=True, timeout=300, cwd=str(scripts),
    )
    assert proc.returncode == 0, f"observer exited {proc.returncode}: {proc.stderr[-2000:]}"
    return json.loads(proc.stdout.strip().splitlines()[-1])


def _data_paths(entries: list[str]) -> list[str]:
    """The observed paths that name some ``data/conda-forge-expert`` folder."""
    found = []
    for entry in entries:
        path = entry.split("()=", 1)[-1]
        parts = Path(path).parts
        if any(parts[i:i + 2] == ("data", "conda-forge-expert") for i in range(len(parts) - 1)):
            found.append(path)
    return found


def data_dir_findings(root: Path, names: list[str]) -> list[str]:
    """One line for each resolver that, through the link or the real path, names another data directory."""
    expected = root.joinpath(*DATA_LAYOUT)
    findings = []
    for label, layout in (("through the link", LINK_LAYOUT), ("through the real path", LAYOUT)):
        seen = observe(root.joinpath(*layout, "scripts"), names)
        for name in names:
            entry = seen.get(name, {"error": "not observed"})
            if "error" in entry:
                findings.append(f"{name} {label}: import failed: {entry['error']}")
                continue
            paths = _data_paths(entry["paths"])
            if not paths:
                findings.append(f"{name} {label}: names no data directory")
            for path in paths:
                if not Path(path).is_relative_to(expected):
                    findings.append(f"{name} {label}: {Path(path).relative_to(root) if Path(path).is_relative_to(root) else path}"
                                    f" is not under {expected.relative_to(root)}")
    return findings


def _file_depth(node: ast.AST, names: dict[str, int]) -> int | None:
    """How many folders ``node`` climbs from its own file's path, or None when it is not that path."""
    if isinstance(node, ast.Name):
        return 0 if node.id == "__file__" else names.get(node.id)
    if isinstance(node, ast.Attribute):
        inner = _file_depth(node.value, names)
        if inner is None:
            return None
        if node.attr == "parent":
            return inner + 1
        return inner if node.attr in ("resolve", "absolute") else None
    if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Attribute) and node.value.attr == "parents":
        inner = _file_depth(node.value.value, names)
        index = node.slice.value if isinstance(node.slice, ast.Constant) else None
        return None if inner is None or not isinstance(index, int) else inner + index + 1
    if isinstance(node, ast.Call):
        func, args = node.func, node.args
        name = func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else ""
        if isinstance(func, ast.Attribute) and func.attr in ("resolve", "absolute") and not args:
            return _file_depth(func.value, names)
        if name == "dirname" and args:
            inner = _file_depth(args[0], names)
            return None if inner is None else inner + 1
        if name in ("Path", "PurePath", "str", "abspath", "realpath", "fspath") and len(args) == 1:
            return _file_depth(args[0], names)
    return None


def counted_parents(path: Path) -> list[str]:
    """One line for each line of ``path`` that climbs two or more folders from the file's own path."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    names: dict[str, int] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            depth = _file_depth(node.value, names)
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Name) and depth is not None:
                    names[target.id] = max(depth, names.get(target.id, 0))
    lines = sorted({
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.expr) and (_file_depth(node, names) or 0) >= 2
    })
    return [f"{path.name}:{line}: counts parents from its own file" for line in lines]


def names_the_data_dir(path: Path) -> list[str]:
    """One line for each ``/`` chain in ``path`` that builds ``data`` / ``conda-forge-expert`` itself."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            consts, cur = [], node
            while isinstance(cur, ast.BinOp) and isinstance(cur.op, ast.Div):
                if isinstance(cur.right, ast.Constant):
                    consts.append(cur.right.value)
                cur = cur.left
            if "data" in consts and "conda-forge-expert" in consts:
                lines.add(node.lineno)
    return [f"{path.name}:{line}: builds the data directory itself" for line in sorted(lines)]


def _skill_python(skill: Path) -> list[Path]:
    files = sorted(skill.joinpath("scripts").rglob("*.py")) + [skill / "install.py"]
    return [p for p in files if p.is_file() and p.name != "_paths.py" and "__pycache__" not in p.parts]


def test_the_layout_the_checks_read():
    assert ROOT is not None, f"the skill's real folder {SKILL} does not end in {'/'.join(LAYOUT)}"
    link = ROOT.joinpath(*LINK_LAYOUT)
    assert link.is_symlink(), f"{link} is not a link"
    assert link.resolve() == SKILL


def test_paths_names_one_root_one_skill_and_one_data_directory():
    for layout in (LINK_LAYOUT, LAYOUT):
        entry = observe(ROOT.joinpath(*layout, "scripts"), ["_paths.py"])["_paths.py"]
        assert "error" not in entry, entry
        assert set(entry["paths"]) >= {
            f"get_repo_root()={ROOT}",
            f"repo_root_or_cwd()={ROOT}",
            f"get_skill_root()={SKILL}",
            f"get_data_dir()={ROOT.joinpath(*DATA_LAYOUT)}",
            f"data_dir_or_cwd()={ROOT.joinpath(*DATA_LAYOUT)}",
        }, ("/".join(layout), entry)


def test_the_resolvers_are_found():
    # A ratchet on discovery, not a list to keep: these resolved the data directory before the Story.
    found = set(resolvers(SKILL / "scripts"))
    assert found >= {"_paths.py", "_parquet_cache.py", "cve_manager.py", "bootstrap_data.py", "env_inspect.py",
                     "pypi_intelligence.py", "whodepends.py"}, sorted(found)


def test_every_resolver_names_the_one_data_directory():
    names = [n for n in resolvers(SKILL / "scripts") if n != "_paths.py"]
    assert data_dir_findings(ROOT, names) == []


def test_no_script_counts_parents_from_its_own_file():
    findings = [line for path in _skill_python(SKILL) for line in counted_parents(path)]
    assert findings == []


def test_no_script_builds_the_data_directory_itself():
    findings = [line for path in _skill_python(SKILL) for line in names_the_data_dir(path)]
    assert findings == []


def wrapper_targets(wrappers: Path) -> dict[str, Path]:
    """The script each ``*.py`` wrapper in ``wrappers`` runs: its ``_SKILL_SCRIPT``, read by importing it."""
    targets = {}
    for wrapper in sorted(wrappers.glob("*.py")):
        spec = importlib.util.spec_from_file_location(f"_cfe_wrapper_{wrapper.stem}", wrapper)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        targets[wrapper.name] = Path(module._SKILL_SCRIPT)
    return targets


def wrapper_findings(wrappers: Path, skill: Path) -> list[str]:
    """One line for each wrapper whose ``_SKILL_SCRIPT`` is not a real file of the skill's own ``scripts/``."""
    findings = []
    for name, target in wrapper_targets(wrappers).items():
        if target.parent != skill / "scripts" or not target.is_file() or target.is_symlink():
            findings.append(f"{name}: runs {target}, not a file of {skill / 'scripts'}")
    return findings


def test_every_wrapper_runs_its_script_by_the_real_path():
    assert len(wrapper_targets(WRAPPERS)) >= 59
    assert wrapper_findings(WRAPPERS, SKILL) == []


def _install():
    spec = importlib.util.spec_from_file_location("_cfe_install", SKILL / "install.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_install_writes_wrappers_that_run_the_real_path(tmp_path):
    install = _install()
    assert install.MCP_SOURCE == ROOT / ".agents" / "mcp" / "conda_forge_server.py"
    assert install.MCP_SOURCE.is_file()
    wrappers = tmp_path.joinpath(".agents", "scripts", "conda-forge-expert")
    created, _skipped = install.materialize_wrappers(SKILL / "scripts", wrappers)
    targets = wrapper_targets(wrappers)
    assert created == len(targets) > 0
    assert {name: target for name, target in targets.items()
            if target != tmp_path.joinpath(*LAYOUT, "scripts", name)} == {}


PLANTED = '''from pathlib import Path

DATA_DIR = Path(__file__).parent.parent.parent.parent / "data" / "conda-forge-expert"
'''

# A wrapper in ``.agents/scripts/conda-forge-expert/`` (steward Story 168.5) that runs the script through the
# harness link, ``.claude/skills/conda-forge-expert``, and not by its real path under ``.agents/skills``.
PLANTED_WRAPPER = '''from pathlib import Path

_SKILL_SCRIPT = Path(__file__).resolve().parents[3] / ".claude" / "skills" / "conda-forge-expert" / "scripts" / "planted.py"
'''


def test_the_checks_fail_on_a_planted_script_that_counts_parents(tmp_path):
    (tmp_path / "pixi.toml").touch()
    skill = tmp_path.joinpath(*LAYOUT)
    (skill / "scripts").mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: conda-forge-expert\n---\n", encoding="utf-8")
    shutil.copy2(SKILL / "scripts" / "_paths.py", skill / "scripts" / "_paths.py")
    planted = skill / "scripts" / "planted.py"
    planted.write_text(PLANTED, encoding="utf-8")
    link = tmp_path.joinpath(*LINK_LAYOUT)
    link.parent.mkdir(parents=True)
    link.symlink_to(Path("..", "..", *LAYOUT))
    wrappers = tmp_path / ".agents" / "scripts" / "conda-forge-expert"
    wrappers.mkdir(parents=True)
    (wrappers / "planted.py").write_text(PLANTED_WRAPPER, encoding="utf-8")

    assert resolvers(skill / "scripts") == ["_paths.py", "planted.py"]
    assert counted_parents(planted) == ["planted.py:3: counts parents from its own file"]
    assert names_the_data_dir(planted) == ["planted.py:3: builds the data directory itself"]
    assert data_dir_findings(tmp_path, ["planted.py"]) == [
        "planted.py through the real path: .agents/data/conda-forge-expert is not under .claude/data/conda-forge-expert",
    ]
    assert wrapper_findings(wrappers, skill) == [
        f"planted.py: runs {link / 'scripts' / 'planted.py'}, not a file of {skill / 'scripts'}",
    ]

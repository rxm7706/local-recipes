"""Story 153.1 (spec-pyforge-steward CAP-153, amended 2026-11-29): the ruff legs of ``lint-types`` cover ``src/platform``.

Herald's pull request #2458 passed a full ``pr-preflight``, then Platform CI's ``checks`` job went red at ``ruff check .``
on a 107-character comment in ``src/platform/tests/``: the platform's ``[tool.ruff]`` keeps ruff's 88-column default,
and ``lint-types`` left ``src/platform`` out. ``scripts/lint_types.py``'s ``ruff`` and ``ruff-format`` verbs now also run
Platform CI's own two steps, ``ruff check .`` and ``ruff format --check .``, from inside ``src/platform`` so ruff reads
that tree's own ``[tool.ruff]``. Its mypy, system checks and policy suite stay with Platform CI and its local twin.

The three tests that run ruff itself need it on ``PATH``. The ``pyforge-steward`` environment carries no ruff, so there
they skip, naming the missing tool; ``steward-share-tree-test`` runs them by node id in ``pyforge-guild``, a step of
the lint-types job and a lane of ``pr-preflight``, where a skip fails the run (``scripts/run_named_tests.py``).
"""

from __future__ import annotations

import importlib.util
import shutil
import sys
import tomllib
from pathlib import Path
from types import SimpleNamespace

import pytest

# This module reads the live tree outside its package (scripts/, src/platform/, the workflow), so it runs in the
# station's live-tree half (pyforge-steward-live-test) and fires on what it reads (Story 117.4).
pytestmark = pytest.mark.live_tree

ROOT = Path(__file__).resolve().parents[6]
GUILD_TASK = "it runs in `pixi run -e pyforge-guild steward-share-tree-test`, where a skip fails"

#: The planted tree's configuration: the platform's line length (ruff's default, which src/platform keeps) and the
#: rules that judge a long line.
PLANTED_PYPROJECT = '[project]\nname = "planted-platform"\n\n[tool.ruff]\nline-length = 88\n\n[tool.ruff.lint]\nselect = ["E", "F", "W"]\n'
LONG_COMMENT = "# " + "x" * 105  # 107 characters, the shape of the comment that redded Platform CI
CLEAN_MODULE = 'VALUE = "clean"\n'
UNFORMATTED_MODULE = "VALUE = {'a':1}\n"


def _lint_types():
    name = "_lint_types_platform_under_test"
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / "lint_types.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def _planted(tmp_path: Path, module: str) -> Path:
    platform = tmp_path / "platform"
    platform.mkdir()
    (platform / "pyproject.toml").write_text(PLANTED_PYPROJECT, encoding="utf-8")
    (platform / "planted.py").write_text(module, encoding="utf-8")
    return platform


def _needs_ruff() -> None:
    if shutil.which("ruff") is None:
        pytest.skip(f"ruff is not on PATH; {GUILD_TASK}")


# ---- AC1, AC2: the platform run reds on a slip and names the file (real ruff) ----------------------------------------


def test_a_long_line_reds_the_platform_ruff_leg_naming_the_file(
    tmp_path: Path, capfd: pytest.CaptureFixture[str]
) -> None:
    _needs_ruff()
    platform = _planted(tmp_path, f"{LONG_COMMENT}\n{CLEAN_MODULE}")
    assert len(LONG_COMMENT) == 107
    rc = _lint_types().run_platform("ruff", platform_dir=platform)
    out = capfd.readouterr()
    assert rc != 0
    assert "planted.py" in out.out + out.err
    assert "E501" in out.out + out.err


def test_a_format_slip_reds_the_platform_ruff_format_leg_naming_the_file(
    tmp_path: Path, capfd: pytest.CaptureFixture[str]
) -> None:
    _needs_ruff()
    platform = _planted(tmp_path, UNFORMATTED_MODULE)
    rc = _lint_types().run_platform("ruff-format", platform_dir=platform)
    out = capfd.readouterr()
    assert rc != 0
    assert "planted.py" in out.out + out.err
    assert (platform / "planted.py").read_text(encoding="utf-8") == UNFORMATTED_MODULE  # --check rewrites nothing


def test_a_clean_platform_tree_passes_both_ruff_legs(tmp_path: Path) -> None:
    _needs_ruff()
    platform = _planted(tmp_path, CLEAN_MODULE)
    mod = _lint_types()
    assert mod.run_platform("ruff", platform_dir=platform) == 0
    assert mod.run_platform("ruff-format", platform_dir=platform) == 0


# ---- the leg is Platform CI's own step, from inside src/platform (stubbed runner) -------------------------------------


@pytest.fixture
def lt(monkeypatch: pytest.MonkeyPatch):
    """``lint_types`` with its tool lookup finding the tool and every run recorded (exit 0 unless told otherwise)."""
    mod = _lint_types()
    monkeypatch.setattr(mod, "shutil", SimpleNamespace(which=lambda tool: f"/stub/bin/{tool}"))
    monkeypatch.setattr(mod, "NOT_YET_CLEAN", {})
    mod.calls = []
    mod.red_cwd = None

    def fake_run(argv: list[str], *, cwd: Path) -> int:
        mod.calls.append((list(argv), cwd))
        return 1 if cwd == mod.red_cwd else 0

    monkeypatch.setattr(mod, "_run", fake_run)
    return mod


@pytest.mark.parametrize(
    ("argv", "step"),
    [
        (["ruff"], ["ruff", "check", "."]),
        (["ruff-format"], ["ruff", "format", "--check", "."]),
        (["ruff-format", "--fix"], ["ruff", "format", "."]),
    ],
)
def test_each_ruff_verb_runs_platform_ci_s_own_step_inside_src_platform(
    lt, argv: list[str], step: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    """Mutation: drop the platform leg, or run it from the repository root (the pyforge rules) -- this test fails."""
    assert lt.main(argv) == 0
    assert (step, lt.PLATFORM_DIR) in lt.calls
    assert lt.PLATFORM_DIR == ROOT / "src" / "platform"
    verb = argv[0]
    assert f"[lint-types] {verb:<11} src/platform" in capsys.readouterr().out


@pytest.mark.parametrize("verb", ["ruff", "ruff-format"])
def test_a_red_platform_run_reds_the_verb(lt, verb: str, capsys: pytest.CaptureFixture[str]) -> None:
    """Mutation: record the platform leg's exit code nowhere -- this test fails."""
    lt.red_cwd = lt.PLATFORM_DIR
    assert lt.main([verb]) == 1
    assert "src/platform" in capsys.readouterr().out


def test_mypy_never_runs_over_src_platform(lt) -> None:
    """Platform mypy needs the platform environments' stubs; Platform CI and its twin keep it."""
    assert lt.main(["mypy"]) == 0
    assert lt.calls
    assert all(cwd != lt.PLATFORM_DIR and "src/platform" not in argv for argv, cwd in lt.calls)


def test_a_platform_tree_without_its_ruff_table_could_not_run(
    lt, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Without its own [tool.ruff], ruff would walk up to another configuration: never a silent pass."""
    bare = tmp_path / "platform"
    bare.mkdir()
    (bare / "pyproject.toml").write_text('[project]\nname = "x"\n', encoding="utf-8")
    monkeypatch.setattr(lt, "PLATFORM_DIR", bare)
    assert lt.main(["ruff"]) == 2
    assert lt.calls == []
    assert "could-not-run" in capsys.readouterr().out


def test_the_real_platform_tree_carries_its_own_ruff_table_at_88_columns() -> None:
    data = tomllib.loads((ROOT / "src" / "platform" / "pyproject.toml").read_text(encoding="utf-8"))
    ruff = data["tool"]["ruff"]
    assert ruff.get("line-length", 88) == 88  # ruff's default, which Platform CI's `ruff check .` reads


def test_the_lint_and_types_workflow_fires_on_src_platform() -> None:
    assert "src/platform" in _lint_types_changes_pathspecs(ROOT)


def _lint_types_changes_pathspecs(root: Path) -> list[str]:
    """steward Story 155.5: lint-types.yml reports on every pull request; its `changes` job carries the paths the lint
    gate reads, as the git pathspecs of one `git diff --quiet` (the list `on.pull_request.paths` held before)."""
    import yaml  # noqa: PLC0415

    workflow = yaml.safe_load((root / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    run = next(step["run"] for step in workflow["jobs"]["changes"]["steps"] if "run" in step)
    return run.replace("\\\n", " ").split()

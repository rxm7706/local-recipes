"""Story 71.8: preflight scratch lives outside the checkout."""

from __future__ import annotations

import os
import re
import shutil
import signal
import subprocess
import sys
import textwrap
import threading
from pathlib import Path
from unittest import mock

import pytest

from pyforge.steward import preflight

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

_NOOP_INSTALL = lambda _env: 0  # noqa: E731


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _mini_pixi(*tasks: str) -> str:
    body = "[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = [\n"
    body += ",\n".join(f'  "{name}"' for name in tasks)
    body += "\n]\n\n"
    for name in tasks:
        body += f'[feature.guild-tasks.tasks.{name}]\ncmd = "true"\n\n'
    return body


def _parse_pytest_addopts(addopts: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for match in re.finditer(r"--basetemp=(\S+)", addopts):
        out["basetemp"] = match.group(1)
    for match in re.finditer(r"cache_dir=(\S+)", addopts):
        out["cache_dir"] = match.group(1)
    return out


def _paths_outside_repo(repo: Path, ctx: preflight.LaneRunContext) -> list[Path]:
    repo_resolved = repo.resolve()
    addopts = _parse_pytest_addopts(ctx.env["PYTEST_ADDOPTS"])
    candidates = [
        Path(ctx.env["TMPDIR"]),
        Path(ctx.env["COVERAGE_FILE"]),
        Path(addopts["basetemp"]),
        Path(addopts["cache_dir"]),
        ctx.log_path,
    ]
    resolved = [p.resolve() for p in candidates]
    assert all(not p.is_relative_to(repo_resolved) for p in resolved)
    return resolved


def test_lane_scratch_paths_are_outside_repo_and_distinct(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a", "b"))
    scratch_parent = tmp_path / "scratch"
    contexts: list[preflight.LaneRunContext] = []

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        contexts.append(ctx)
        _paths_outside_repo(repo, ctx)
        return 0

    assert (
        preflight.run_preflight(
            repo,
            jobs=2,
            install_environment=_NOOP_INSTALL,
            run_lane_ctx=run_ctx,
            scratch_parent=scratch_parent,
        )
        == preflight.EXIT_OK
    )
    assert len(contexts) == 2
    paths_a = _paths_outside_repo(repo, contexts[0])
    paths_b = _paths_outside_repo(repo, contexts[1])
    assert paths_a[0] != paths_b[0]
    assert paths_a[1] != paths_b[1]


def test_pytest_sees_no_git_work_tree_outside_checkout(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("lane"))
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    test_file = repo / "test_outside_tree.py"
    _write(
        test_file,
        textwrap.dedent(
            """
            import subprocess

            def test_git_not_inside_work_tree(tmp_path):
                r = subprocess.run(
                    ["git", "rev-parse", "--is-inside-work-tree"],
                    cwd=tmp_path,
                    capture_output=True,
                    text=True,
                )
                assert r.returncode != 0
            """
        ),
    )

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_file), "-q", "-p", "no:cacheprovider"],
            env=ctx.env,
            cwd=repo,
        )
        return int(proc.returncode)

    assert (
        preflight.run_preflight(
            repo,
            jobs=1,
            install_environment=_NOOP_INSTALL,
            run_lane_ctx=run_ctx,
            scratch_parent=tmp_path / "scratch",
        )
        == preflight.EXIT_OK
    )


def test_pytest_fails_when_scratch_lives_inside_checkout_mutation(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    test_file = repo / "test_outside_tree.py"
    _write(
        test_file,
        textwrap.dedent(
            """
            import subprocess

            def test_git_not_inside_work_tree(tmp_path):
                r = subprocess.run(
                    ["git", "rev-parse", "--is-inside-work-tree"],
                    cwd=tmp_path,
                    capture_output=True,
                    text=True,
                )
                assert r.returncode != 0
            """
        ),
    )
    inside_lane = repo / ".steward" / "preflight" / "old-run" / "lane"
    env = preflight._lane_scratch_env(inside_lane)  # noqa: SLF001 — mutation of pre-71.8 layout
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", str(test_file), "-q", "-p", "no:cacheprovider"],
        env=env,
        cwd=repo,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    combined = proc.stdout + proc.stderr
    assert "assert r.returncode != 0" in combined or "AssertionError" in combined


def test_green_run_removes_scratch_root(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a"))
    scratch_parent = tmp_path / "scratch"
    seen_root: list[Path] = []

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        seen_root.append(Path(ctx.env["TMPDIR"]).resolve().parent)
        return 0

    assert (
        preflight.run_preflight(
            repo,
            jobs=1,
            install_environment=_NOOP_INSTALL,
            run_lane_ctx=run_ctx,
            scratch_parent=scratch_parent,
        )
        == preflight.EXIT_OK
    )
    assert len(seen_root) == 1
    assert not seen_root[0].exists()
    assert not (repo / ".steward" / "preflight").exists()


def test_red_run_keeps_scratch_and_names_logs(tmp_path: Path, capsys) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a"))
    scratch_parent = tmp_path / "scratch"
    kept: list[Path] = []

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        kept.append(Path(ctx.env["TMPDIR"]).resolve().parent)
        ctx.log_path.write_text("lane log\n", encoding="utf-8")
        return 1

    code = preflight.run_preflight(
        repo,
        jobs=1,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
        scratch_parent=scratch_parent,
    )
    assert code == preflight.EXIT_LANE_RED
    root = kept[0]
    assert root.is_dir()
    # A lane's log is named by its task and its environment (Story 103.5).
    log_name = f"{preflight.lane_label('a', preflight._invoking_environment())}.log"  # noqa: SLF001
    assert (root / log_name).is_file()
    err = capsys.readouterr().err
    assert "lane logs and scratch kept at" in err
    assert str(root / log_name) in err


def test_scratch_inside_checkout_exits_2_before_lanes(tmp_path: Path, capsys) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a"))
    ran = {"lane": False}

    def run_ctx(_ctx: preflight.LaneRunContext) -> int:
        ran["lane"] = True
        return 0

    code = preflight.run_preflight(
        repo,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
        scratch_parent=repo / "inside",
    )
    assert code == preflight.EXIT_CONFIG
    assert not ran["lane"]
    assert not list(repo.rglob("pyforge-preflight-*"))
    err = capsys.readouterr().err
    assert "inside the checkout" in err


def test_removal_failure_on_green_run_still_exits_0(tmp_path: Path, capsys) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a"))
    scratch_parent = tmp_path / "scratch"

    with mock.patch.object(shutil, "rmtree", side_effect=OSError("busy")):
        code = preflight.run_preflight(
            repo,
            jobs=1,
            install_environment=_NOOP_INSTALL,
            run_lane_ctx=lambda _ctx: 0,
            scratch_parent=scratch_parent,
        )
    assert code == preflight.EXIT_OK
    assert "could not remove scratch" in capsys.readouterr().err


def test_gitignore_covers_legacy_steward_preflight_tree() -> None:
    repo_root = Path(__file__).resolve().parents[6]
    probe = repo_root / ".steward" / "preflight" / "x" / "lane" / "pytest-basetemp" / "t0" / "f.txt"
    proc = subprocess.run(
        ["git", "check-ignore", "-q", str(probe)],
        cwd=repo_root,
        capture_output=True,
    )
    assert proc.returncode == 0


@pytest.mark.skipif(not hasattr(signal, "SIGINT"), reason="SIGINT required")
def test_sigint_keeps_scratch_root(tmp_path: Path, capsys) -> None:
    """Bug 117.61: the interrupt timer starts only after the run installed its SIGINT handler."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(repo / "pixi.toml", _mini_pixi("a", "b"))
    scratch_parent = tmp_path / "scratch"
    release = threading.Event()
    timer_lock = threading.Lock()
    roots: list[Path] = []
    timers: list[threading.Timer] = []

    def interrupt() -> None:
        release.set()
        os.kill(os.getpid(), signal.SIGINT)

    def start_timer_after_handler_is_ready() -> None:
        with timer_lock:
            if timers:
                return
            handler = signal.getsignal(signal.SIGINT)
            assert callable(handler) and handler.__qualname__.endswith("_on_sigint"), (
                "the interrupt timer starts after the run installed its SIGINT handler"
            )
            timer = threading.Timer(0.3, interrupt)
            timers.append(timer)
            timer.start()

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        roots.append(Path(ctx.env["TMPDIR"]).resolve().parent)
        # Lanes start only after run_preflight installs _on_sigint.
        start_timer_after_handler_is_ready()
        if ctx.lane.task == "a":
            release.wait(timeout=2)
        return 0

    try:
        code = preflight.run_preflight(
            repo,
            jobs=2,
            install_environment=_NOOP_INSTALL,
            run_lane_ctx=run_ctx,
            scratch_parent=scratch_parent,
        )
    finally:
        for timer in timers:
            timer.cancel()
    assert code == preflight.EXIT_INTERRUPT
    assert roots and roots[0].is_dir()
    assert "lane logs and scratch kept at" in capsys.readouterr().err


def test_a_lane_writes_bytecode_whatever_its_caller_says(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 117.19: ``PYTHONDONTWRITEBYTECODE`` never reaches a lane, and nothing else the caller set is dropped."""
    monkeypatch.setenv(preflight.NO_BYTECODE_ENV, "1")
    monkeypatch.setenv("PYFORGE_SOME_SETTING", "kept")
    env = preflight._lane_scratch_env(tmp_path / "lane")  # noqa: SLF001
    assert preflight.NO_BYTECODE_ENV not in env
    assert env["PYFORGE_SOME_SETTING"] == "kept"
    assert preflight.NO_BYTECODE_ENV in os.environ, "the caller's own environment is left as it was"


def test_a_lane_s_python_writes_and_then_reads_its_bytecode(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Observable, not only a missing key: a module a lane imports is compiled once, and the next import reads it."""
    monkeypatch.setenv(preflight.NO_BYTECODE_ENV, "1")
    pkg = tmp_path / "src"
    _write(pkg / "probe_mod.py", "VALUE = 1\n")
    env = preflight._lane_scratch_env(tmp_path / "lane")  # noqa: SLF001
    env["PYTHONPATH"] = str(pkg)
    for _ in range(2):
        done = subprocess.run([sys.executable, "-c", "import probe_mod"], env=env, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
    assert list((pkg / "__pycache__").glob("probe_mod.*.pyc")), "the lane wrote the module's bytecode"

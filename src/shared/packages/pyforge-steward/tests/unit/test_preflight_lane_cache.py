"""Story 248.1 (STEWRD-CAP-218): after a red run, rerun only the lanes that were not green.

WHEN a red run is repeated on an unchanged tree, ``pr-preflight`` reruns only the lanes that were not
green. WHEN the tree changed since that red run, every selected lane runs. WHEN
``pyforge.steward.lane_cache`` is off, every selected lane runs. A red lane is never skipped.
Story 117.17 whole-run green reuse stays in ``test_preflight_verdict_reuse.py``.
"""

from __future__ import annotations

import json
import subprocess
import threading
from pathlib import Path

import pytest

from pyforge.steward import preflight

INV = "pyforge-guild"
_NOOP_INSTALL = lambda _env: 0  # noqa: E731
LANES = {"alpha": "pytest a -q", "beta": "pytest b -q"}
LANE_CACHE_FLAG = "pyforge.steward.lane_cache"


@pytest.fixture(autouse=True)
def _one_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTEST_XDIST_AUTO_NUM_WORKERS", raising=False)
    monkeypatch.delenv(preflight.REUSE_ENV, raising=False)


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)
    return done.stdout.strip()


def _pixi(lanes: dict[str, str]) -> str:
    body = "\n".join(f'[feature.guild-tasks.tasks.{name}]\ncmd = "{cmd}"\n' for name, cmd in lanes.items())
    deps = ", ".join(f'"{name}"' for name in lanes)
    return f"[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = [{deps}]\n\n{body}"


def _commit(repo: Path, message: str) -> None:
    _git(repo, "add", "-A")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", message)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A committed checkout with two lanes, the journal ignored, and the base ref the selection reads."""
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "work")
    (root / "pixi.toml").write_text(_pixi(LANES), encoding="utf-8")
    (root / ".gitignore").write_text(".steward/\n", encoding="utf-8")
    (root / "tracked.txt").write_text("one\n", encoding="utf-8")
    _commit(root, "first")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


class Runs:
    """Counts the lanes a run starts; ``red`` names lanes that fail."""

    def __init__(self) -> None:
        self.started: list[str] = []
        self.red: set[str] = set()
        self._lock = threading.Lock()

    def __call__(self, ctx: preflight.LaneRunContext) -> int:
        with self._lock:
            self.started.append(ctx.lane.task)
        return 1 if ctx.lane.task in self.red else 0


def _run(repo: Path, runs: Runs, *, reuse: bool = True, keep_going: bool = False) -> int:
    return preflight.run_preflight(
        repo,
        invoking_env=INV,
        jobs=2,
        logical_cores=2,
        critical_path=False,
        keep_going=keep_going,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=runs,
        scratch_parent=repo.parent / "scratch",
        reuse=reuse,
    )


def _journal(repo: Path) -> list[dict]:
    path = repo / preflight.JOURNAL_RELATIVE
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _judged(repo: Path) -> list[dict]:
    return [record for record in _journal(repo) if "lanes" in record]


def _patch_lane_cache(monkeypatch: pytest.MonkeyPatch, on: bool) -> None:
    real = preflight.read_boolean

    def fake(key: str, default: bool = False, **kwargs: object) -> bool:
        if key == LANE_CACHE_FLAG:
            return on
        return real(key, default=default, **kwargs)

    monkeypatch.setattr(preflight, "read_boolean", fake)


def test_a_red_run_repeated_on_an_unchanged_tree_reruns_only_lanes_that_were_not_green(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert sorted(runs.started) == ["alpha", "beta"]
    first = _judged(repo)[-1]
    assert first["verdict"] == "red"
    by_task = {lane["task"]: lane["status"] for lane in first["lanes"]}
    assert by_task == {"alpha": "ok", "beta": "red"}

    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert runs.started == ["alpha", "beta", "beta"], "alpha was green; only beta reruns"
    second = _judged(repo)[-1]
    assert second["verdict"] == "ok"
    second_status = {lane["task"]: lane["status"] for lane in second["lanes"]}
    assert second_status == {"alpha": "ok", "beta": "ok"}


def test_a_planted_red_lane_and_a_green_lane_repeat_on_the_same_tree(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Beyond the criteria: plant one red lane and one green lane, then repeat the run on the same tree."""
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    started_after_red = list(runs.started)
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert runs.started == started_after_red + ["beta"], "the red lane runs again; the green lane does not"
    assert "alpha" not in runs.started[len(started_after_red) :]


def test_a_tree_that_changed_since_the_red_run_runs_every_selected_lane(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    (repo / "tracked.txt").write_text("two\n", encoding="utf-8")
    _commit(repo, "second")
    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert runs.started == ["alpha", "beta", "alpha", "beta"]


def test_the_flag_off_runs_every_selected_lane(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch_lane_cache(monkeypatch, False)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert runs.started == ["alpha", "beta", "alpha", "beta"]


def test_a_red_lane_is_never_skipped(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"alpha", "beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert runs.started == ["alpha", "beta", "alpha", "beta"], "both lanes were red, so both rerun"


def test_whole_run_green_reuse_still_starts_no_lane(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 117.17: a green run of this state still starts no lane."""
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"]
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"]
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["verdict"] == "ok"

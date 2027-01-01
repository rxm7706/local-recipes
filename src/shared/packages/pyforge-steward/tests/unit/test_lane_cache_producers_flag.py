"""Story 248.1 (STEWRD-CAP-218): pyforge.steward.lane_cache_producers in each of its states.

WHILE ``pyforge.steward.lane_cache`` is on and ``pyforge.steward.lane_cache_producers`` is off, a
repeated red run on an unchanged tree reruns only the lanes that were not green; a green producer is
skipped like any other green lane. WHILE both flags are on, it also reruns each green *selected*
producer a not-green selected lane depends on, walking the preflight lane graph's depends-on edges
(producers of producers that themselves rerun included); a producer that is not selected stays out.

The new flag key and reader are referenced through the ``preflight`` module by attribute, never imported
at module top, so a prove-row revert of the fix reaches the behaviour through ``run_preflight`` (an entry
point that exists in both states) rather than erroring on a missing name at import.
"""

from __future__ import annotations

import json
import subprocess
import threading
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward import preflight

flag_provider = make_flag_provider_fixture()

_PRODUCERS_FLAG = "pyforge.steward.lane_cache_producers"
_LANE_CACHE_FLAG = "pyforge.steward.lane_cache"
_INV = "pyforge-guild"


@flag_states("pyforge.steward.lane_cache_producers")
def test_lane_cache_producers_flag_states(flag_provider: dict[str, bool], monkeypatch) -> None:
    flag_on = flag_provider[_PRODUCERS_FLAG]
    assert preflight.LANE_CACHE_PRODUCERS_FLAG_KEY == _PRODUCERS_FLAG
    monkeypatch.setattr(
        "pyforge.steward.preflight.read_boolean",
        lambda key, default=False, **_: flag_on if key == _PRODUCERS_FLAG else default,
    )
    assert preflight.lane_cache_producers_enabled() is flag_on


@pytest.mark.parametrize("make", ["malformed", "no_tree_in_reach", "missing_key"])
def test_producers_flag_falls_back_to_off_on_an_unreadable_or_incomplete_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, make: str
) -> None:
    """Shipped off, so a malformed tree, no tree in reach, or a missing key reads OFF, never ON by accident."""
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    if make == "malformed":
        path = tmp_path / "flags.json"
        path.write_text("{ this is not json", encoding="utf-8")
        monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(path))
    elif make == "no_tree_in_reach":
        monkeypatch.delenv("PYFORGE_FLAGS_PATH", raising=False)
        monkeypatch.chdir(tmp_path)
    else:  # missing_key: a valid tree that does not define the producer-refresh key
        path = tmp_path / "flags.json"
        path.write_text(json.dumps({"flags": {}}), encoding="utf-8")
        monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(path))
    assert preflight.lane_cache_producers_enabled() is False


# --------------------------------------------------------------------------- cached_ok_lanes unit cases


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)


def _lane_row(task: str, status: str, **extra: object) -> dict:
    return {"task": task, "environment": _INV, "status": status, **extra}


def _red_run(state: preflight.TreeState, lanes: list[dict], *, now: datetime, age_s: float = 30.0) -> dict:
    return {
        "run_id": "r1",
        "verdict": "red",
        "tree": state.to_journal(),
        "started_at": (now - timedelta(seconds=age_s + 5.0)).isoformat(),
        "total_seconds": 5.0,
        "lanes": lanes,
    }


def _write_journal(repo: Path, records: list[dict]) -> None:
    path = repo / preflight.JOURNAL_RELATIVE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A committed checkout whose journal is ignored, so ``tree_state`` reads a clean, hashable tree."""
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "work")
    (root / ".gitignore").write_text(".steward/\n", encoding="utf-8")
    (root / "tracked.txt").write_text("one\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "first")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


def _cached(
    repo: Path, state: preflight.TreeState, lanes: list[preflight.Lane], *, now: datetime, rerun_producers: bool
) -> tuple[dict | None, dict]:
    return preflight.cached_ok_lanes(
        repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now, rerun_producers=rerun_producers
    )


def test_producers_off_skips_a_green_producer_of_a_not_green_selected_lane(repo: Path) -> None:
    """WHILE the producer-refresh flag is off, a green producer of a not-green lane is skipped."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    _write_journal(
        repo,
        [
            _red_run(
                state, [_lane_row("producer", "ok"), _lane_row("consumer", "red"), _lane_row("solo", "ok")], now=now
            )
        ],
    )
    lanes = [
        preflight.Lane("producer", _INV),
        preflight.Lane("consumer", _INV, depends_on=(("producer", _INV),)),
        preflight.Lane("solo", _INV),
    ]
    found, keep = _cached(repo, state, lanes, now=now, rerun_producers=False)
    assert found is not None
    assert ("producer", _INV) in keep, "producers off: a green producer is skipped like any other green lane"
    assert ("solo", _INV) in keep
    assert ("consumer", _INV) not in keep


def test_producers_on_reruns_a_green_producer_of_a_not_green_selected_lane(repo: Path) -> None:
    """WHILE the producer-refresh flag is on, a green producer of a not-green selected lane reruns."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    _write_journal(
        repo,
        [
            _red_run(
                state, [_lane_row("producer", "ok"), _lane_row("consumer", "red"), _lane_row("solo", "ok")], now=now
            )
        ],
    )
    lanes = [
        preflight.Lane("producer", _INV),
        preflight.Lane("consumer", _INV, depends_on=(("producer", _INV),)),
        preflight.Lane("solo", _INV),
    ]
    found, keep = _cached(repo, state, lanes, now=now, rerun_producers=True)
    assert found is not None
    assert ("producer", _INV) not in keep, "producers on: a green producer of a not-green lane reruns"
    assert ("consumer", _INV) not in keep
    assert ("solo", _INV) in keep, "an independent green lane is still skipped"


def test_producers_on_reruns_producers_of_producers(repo: Path) -> None:
    """The walk follows depends-on edges transitively: a producer of a producer that reruns also reruns."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    _write_journal(
        repo,
        [
            _red_run(
                state,
                [
                    _lane_row("base", "ok"),
                    _lane_row("mid", "ok"),
                    _lane_row("top", "red"),
                    _lane_row("solo", "ok"),
                ],
                now=now,
            )
        ],
    )
    lanes = [
        preflight.Lane("base", _INV),
        preflight.Lane("mid", _INV, depends_on=(("base", _INV),)),
        preflight.Lane("top", _INV, depends_on=(("mid", _INV),)),
        preflight.Lane("solo", _INV),
    ]
    found, keep = _cached(repo, state, lanes, now=now, rerun_producers=True)
    assert found is not None
    assert ("mid", _INV) not in keep, "mid is a green producer of the not-green top lane, so it reruns"
    assert ("base", _INV) not in keep, "base is a green producer of mid, which itself reruns, so it reruns too"
    assert ("solo", _INV) in keep, "an independent green lane is still skipped"


def test_producers_on_leaves_an_unselected_producer_out_of_the_run(repo: Path) -> None:
    """A depends-on edge to a lane this run did not select adds nothing: the producer stays out of the run."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    _write_journal(
        repo,
        [_red_run(state, [_lane_row("consumer", "red"), _lane_row("solo", "ok")], now=now)],
    )
    lanes = [
        preflight.Lane("consumer", _INV, depends_on=(("ghost", _INV),)),  # ghost is not selected
        preflight.Lane("solo", _INV),
    ]
    found, keep = _cached(repo, state, lanes, now=now, rerun_producers=True)
    assert found is not None
    assert ("ghost", _INV) not in keep, "an unselected producer never enters the skip set"
    assert ("solo", _INV) in keep, "an independent green lane is still skipped"


# --------------------------------------------------------------------------- run_preflight end-to-end proof

_NOOP_INSTALL = lambda _env: 0  # noqa: E731


def _pixi() -> str:
    """A pixi.toml with a producer, a consumer that depends on the producer, and an independent lane."""
    return (
        '[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = ["producer", "consumer", "solo"]\n\n'
        '[feature.guild-tasks.tasks.producer]\ncmd = "pytest p -q"\n\n'
        '[feature.guild-tasks.tasks.consumer]\ncmd = "pytest c -q"\ndepends-on = ["producer"]\n\n'
        '[feature.guild-tasks.tasks.solo]\ncmd = "pytest s -q"\n'
    )


@pytest.fixture
def run_repo(tmp_path: Path) -> Path:
    root = tmp_path / "runrepo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "work")
    (root / "pixi.toml").write_text(_pixi(), encoding="utf-8")
    (root / ".gitignore").write_text(".steward/\n", encoding="utf-8")
    (root / "tracked.txt").write_text("one\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "first")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


class _Runs:
    """Counts the lanes a run starts; ``red`` names lanes that fail."""

    def __init__(self) -> None:
        self.started: list[str] = []
        self.red: set[str] = set()
        self._lock = threading.Lock()

    def __call__(self, ctx: preflight.LaneRunContext) -> int:
        with self._lock:
            self.started.append(ctx.lane.task)
        return 1 if ctx.lane.task in self.red else 0


def _run(repo: Path, runs: _Runs, *, keep_going: bool = False) -> int:
    return preflight.run_preflight(
        repo,
        invoking_env=_INV,
        jobs=2,
        logical_cores=2,
        critical_path=False,
        keep_going=keep_going,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=runs,
        scratch_parent=repo.parent / "scratch",
        reuse=True,
    )


def _patch_flags(monkeypatch: pytest.MonkeyPatch, *, producers_on: bool) -> None:
    """Lane cache on; producer refresh as given; everything else its real value."""
    real = preflight.read_boolean

    def fake(key: str, default: bool = False, **kwargs: object) -> bool:
        if key == _LANE_CACHE_FLAG:
            return True
        if key == _PRODUCERS_FLAG:
            return producers_on
        return real(key, default=default, **kwargs)

    monkeypatch.setattr(preflight, "read_boolean", fake)
    monkeypatch.delenv(preflight.REUSE_ENV, raising=False)
    monkeypatch.delenv("PYTEST_XDIST_AUTO_NUM_WORKERS", raising=False)


def test_run_preflight_reruns_the_green_producer_when_the_flag_is_on(
    run_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """End-to-end through ``run_preflight``: with both flags on, a repeated red run reruns the green producer.

    This reaches the producer-refresh code through a stable entry point, so a prove-row revert of the fix leaves
    ``run_preflight`` to skip the green producer and the assertion fails behaviourally (not on a missing name).
    """
    _patch_flags(monkeypatch, producers_on=True)
    runs = _Runs()
    runs.red = {"consumer"}
    assert _run(run_repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert sorted(runs.started) == ["consumer", "producer", "solo"]
    runs.red = set()
    before = len(runs.started)
    _run(run_repo, runs)
    reran = sorted(runs.started[before:])
    assert reran == ["consumer", "producer"], (
        "producer is a green producer of the not-green consumer, so both rerun while the flag is on; solo is skipped"
    )


def test_run_preflight_skips_the_green_producer_when_the_flag_is_off(
    run_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """With the producer-refresh flag off (the default), the green producer is skipped and only the consumer reruns."""
    _patch_flags(monkeypatch, producers_on=False)
    runs = _Runs()
    runs.red = {"consumer"}
    assert _run(run_repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert sorted(runs.started) == ["consumer", "producer", "solo"]
    runs.red = set()
    before = len(runs.started)
    _run(run_repo, runs)
    reran = sorted(runs.started[before:])
    assert reran == ["consumer"], "producers off: the green producer is skipped like any other green lane"

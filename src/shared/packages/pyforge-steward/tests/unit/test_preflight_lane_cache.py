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
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from pyforge.steward import preflight, preflight_receipt

INV = "pyforge-guild"
_NOOP_INSTALL = lambda _env: 0  # noqa: E731
LANES = {"alpha": "pytest a -q", "beta": "pytest b -q"}
THREE_LANES = {"alpha": "pytest a -q", "beta": "pytest b -q", "gamma": "pytest g -q"}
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
    # jobs=2 runs alpha and beta on their own threads, so the first run's start order is not fixed; assert the set
    # of the first run and that only beta reruns, never an exact interleaving (F1).
    assert sorted(runs.started[:2]) == ["alpha", "beta"]
    assert runs.started[2:] == ["beta"], "alpha was green; only beta reruns"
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
    # every selected lane runs in both runs; jobs=2 leaves each run's start order free, so assert per-run sets (F1).
    assert sorted(runs.started[:2]) == ["alpha", "beta"]
    assert sorted(runs.started[2:]) == ["alpha", "beta"]


def test_the_flag_off_runs_every_selected_lane(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch_lane_cache(monkeypatch, False)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    # flag off reruns every selected lane in both runs; jobs=2 leaves each run's start order free (F1).
    assert sorted(runs.started[:2]) == ["alpha", "beta"]
    assert sorted(runs.started[2:]) == ["alpha", "beta"]


def test_a_red_lane_is_never_skipped(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """F7: at least three lanes, so a skipped red lane shows (a two-lane all-red run hides it behind the
    all-skip guard)."""
    (repo / "pixi.toml").write_text(_pixi(THREE_LANES), encoding="utf-8")
    _commit(repo, "three lanes")
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta", "gamma"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    assert sorted(runs.started) == ["alpha", "beta", "gamma"]
    before = len(runs.started)
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    reran = sorted(runs.started[before:])
    assert reran == ["beta", "gamma"], "both red lanes rerun; the one green lane is skipped"
    assert "alpha" not in reran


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


# --- F1/F3/F4/F6/F7 send-back (review 1 NOT CLEAR) ---------------------------------------------------------------

_INV = INV


def _write_journal(repo: Path, records: list[dict]) -> None:
    path = repo / preflight.JOURNAL_RELATIVE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")


def _lane_row(task: str, status: str, **extra: object) -> dict:
    return {"task": task, "environment": _INV, "status": status, **extra}


def _red_run(state: preflight.TreeState, lanes: list[dict], *, now: datetime, age_s: float = 30.0) -> dict:
    """A journaled non-ok run of ``state`` that finished ``age_s`` seconds before ``now``."""
    return {
        "run_id": "r1",
        "verdict": "red",
        "tree": state.to_journal(),
        "started_at": (now - timedelta(seconds=age_s + 5.0)).isoformat(),
        "total_seconds": 5.0,
        "lanes": lanes,
    }


class ArtifactRuns(Runs):
    """alpha builds an ignored artifact from the tracked file; beta judges the artifact (F1 false-green).

    beta waits for alpha to (re)write the artifact before it reads, so the test is not a lane race: when alpha runs
    it rebuilds the artifact from the current tree; when alpha is skipped the stale artifact is what beta sees.
    """

    root: Path

    def __call__(self, ctx: preflight.LaneRunContext) -> int:
        super().__call__(ctx)
        out = self.root / ".steward" / "artifact.txt"
        if ctx.lane.task == "alpha":
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text((self.root / "tracked.txt").read_text(encoding="utf-8"), encoding="utf-8")
            return 0
        deadline = time.monotonic() + 5.0
        while not out.is_file() and time.monotonic() < deadline:
            time.sleep(0.01)
        time.sleep(0.2)  # let a running alpha overwrite a stale artifact before beta judges it
        return 0 if out.is_file() and out.read_text(encoding="utf-8") == "good\n" else 1


@pytest.mark.parametrize("how", ["commit_then_reset", "dirty_edit_then_checkout"])
def test_a_tree_that_changed_and_came_back_reruns_every_lane(
    repo: Path, monkeypatch: pytest.MonkeyPatch, how: str
) -> None:
    """F1: a later judged run on another tree (or a null tree) means the cache is not this run's source."""
    _patch_lane_cache(monkeypatch, True)
    runs = ArtifactRuns()
    runs.root = repo
    head_a = _git(repo, "rev-parse", "HEAD")
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED  # tracked.txt == "one": beta red
    (repo / "tracked.txt").write_text("good\n", encoding="utf-8")
    if how == "commit_then_reset":
        _commit(repo, "try a fix")
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_OK  # tree B (clean) or dirty (null tree)
    if how == "commit_then_reset":
        _git(repo, "reset", "-q", "--hard", head_a)
    else:
        _git(repo, "checkout", "-q", "--", "tracked.txt")
    assert (repo / "tracked.txt").read_text(encoding="utf-8") == "one\n"
    before = len(runs.started)
    code = _run(repo, runs, keep_going=True)
    reran = runs.started[before:]
    assert "alpha" in reran, "alpha must rerun on tree A; a later run on another/null tree is not a cache source"
    assert code == preflight.EXIT_LANE_RED, "tree A holds 'one', which beta rejects, so the run is red"


def test_a_later_run_with_a_null_tree_reruns_every_lane(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """F1: a ``PYFORGE_PREFLIGHT_REUSE=0`` run left a red lane under a null tree; the next run reruns every lane."""
    _patch_lane_cache(monkeypatch, True)

    class Residue(Runs):
        leave = False

        def __call__(self, ctx: preflight.LaneRunContext) -> int:
            code = super().__call__(ctx)
            if self.leave and ctx.lane.task == "alpha":
                (repo / "residue.txt").write_text("x\n", encoding="utf-8")
            return code

    runs = Residue()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red, runs.leave = {"alpha"}, True
    assert _run(repo, runs, keep_going=True, reuse=False) == preflight.EXIT_LANE_RED
    assert _judged(repo)[-1]["tree"] is None, "the reuse-off run's untracked residue made the tree dirty (null)"
    (repo / "residue.txt").unlink()
    runs.red, runs.leave = set(), False
    before = len(runs.started)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started[before:]) == ["alpha", "beta"], "alpha's newest run was red under a null tree"


def test_cached_ok_lanes_reruns_a_lane_whose_execution_is_older_than_the_window(repo: Path) -> None:
    """F3: a cached lane's age is measured from the run that executed it, not from the chain of reruns."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    stale = (now - timedelta(seconds=preflight.REUSE_MAX_AGE_SECONDS + 300.0)).isoformat()
    run = _red_run(
        state,
        [
            _lane_row("alpha", "ok", seconds=0.0, cached=True, cached_from="r0", executed_at=stale),
            _lane_row("beta", "red"),
        ],
        now=now,
    )
    _write_journal(repo, [run])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert (("alpha", _INV)) not in keep, "a lane executed over the window ago must rerun, not be skipped again"


def test_reusable_run_rejects_a_green_run_whose_cached_lane_is_stale(repo: Path) -> None:
    """F3: a whole-run reuse must not treat a cached lane as fresh when its execution is older than the window."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    run = {
        "run_id": "g1",
        "verdict": "ok",
        "tree": state.to_journal(),
        "started_at": (now - timedelta(seconds=60.0)).isoformat(),
        "total_seconds": 5.0,
        "lanes": [
            _lane_row(
                "alpha",
                "ok",
                seconds=0.0,
                cached=True,
                cached_from="r0",
                executed_at=(now - timedelta(seconds=preflight.REUSE_MAX_AGE_SECONDS + 300.0)).isoformat(),
            ),
            _lane_row("beta", "ok", seconds=1.0),
        ],
    }
    _write_journal(repo, [run])
    assert preflight.reusable_run(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now) is None
    run["lanes"][0]["executed_at"] = (now - timedelta(seconds=60.0)).isoformat()  # a fresh cached execution
    _write_journal(repo, [run])
    assert preflight.reusable_run(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now) is not None


def test_a_partial_rerun_keeps_a_readable_preflight_receipt(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """F4: the receipt reads the report of the run that executed ``preflight-prove-rows``."""
    _patch_lane_cache(monkeypatch, True)
    (repo / "pixi.toml").write_text(_pixi({**LANES, "preflight-prove-rows": "true"}), encoding="utf-8")
    _commit(repo, "with prove rows")

    class Prove(Runs):
        def __call__(self, ctx: preflight.LaneRunContext) -> int:
            if ctx.lane.task == "preflight-prove-rows":
                out = repo / ".steward" / "preflight" / "prove-rows" / f"{ctx.env['PYFORGE_PREFLIGHT_RUN_ID']}.json"
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(json.dumps({"rows": [], "not_judged": 0, "exit_code": 0}), encoding="utf-8")
            return super().__call__(ctx)

    runs = Prove()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    last = preflight_receipt._last_journal_record(repo)
    assert preflight_receipt._prove_rows_counts(repo, last) == (0, 0), "the partial rerun executed prove-rows"
    assert _run(repo, runs) == preflight.EXIT_OK  # whole-run reuse of the partial rerun
    again = preflight_receipt._prove_rows_counts(repo, preflight_receipt._last_journal_record(repo))
    assert again == (0, 0), "the reuse of the partial run keeps a readable report too"


def test_cached_rows_do_not_poison_lane_medians(repo: Path) -> None:
    """F6: a cached ``ok`` row (seconds 0.0) must not count toward a lane's median."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)

    def green_run(run_id: str, lane: dict) -> dict:
        return {
            "run_id": run_id,
            "verdict": "ok",
            "tree": state.to_journal(),
            "started_at": (now - timedelta(seconds=60.0)).isoformat(),
            "total_seconds": 1.0,
            "lanes": [lane],
        }

    records = [green_run("r0", _lane_row("alpha", "ok", seconds=0.4))]
    records += [
        green_run(
            f"r{i}", _lane_row("alpha", "ok", seconds=0.0, cached=True, cached_from="r0", executed_at=now.isoformat())
        )
        for i in range(1, 4)
    ]
    _write_journal(repo, records)
    medians = preflight.lane_medians(repo / preflight.JOURNAL_RELATIVE)
    assert medians[("alpha", _INV)] == 0.4, "cached rows (seconds 0.0) must not drag the median to 0"


def test_a_red_lane_with_a_green_stand_in_is_not_skipped(repo: Path) -> None:
    """F7 (own-status guard): gamma's own last status is red, so a green stand-in must not skip it."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    run = _red_run(
        state,
        [_lane_row("alpha", "ok"), _lane_row("beta", "ok"), _lane_row("gamma", "red"), _lane_row("delta", "red")],
        now=now,
    )
    _write_journal(repo, [run])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("gamma", _INV), preflight.Lane("delta", _INV)]
    stands_for = {("gamma", _INV): ("beta", _INV)}
    _found, keep = preflight.cached_ok_lanes(
        repo / preflight.JOURNAL_RELATIVE, state, lanes, stands_for=stands_for, now=now
    )
    assert ("gamma", _INV) not in keep, "a lane whose own last status is red is never skipped via a stand-in"
    assert ("alpha", _INV) in keep


@pytest.mark.parametrize("status", ["cancelled", "not-run"])
def test_a_lane_that_was_not_green_is_not_counted_green_for_a_stand_in(repo: Path, status: str) -> None:
    """F7 (green set): a cancelled or not-run lane must not stand in as green for another lane."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    run = _red_run(
        state,
        [_lane_row("alpha", "ok"), _lane_row("beta", status), _lane_row("gamma", "red")],
        now=now,
    )
    _write_journal(repo, [run])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("ss", _INV), preflight.Lane("gamma", _INV)]
    stands_for = {("ss", _INV): ("beta", _INV)}
    _found, keep = preflight.cached_ok_lanes(
        repo / preflight.JOURNAL_RELATIVE, state, lanes, stands_for=stands_for, now=now
    )
    assert ("ss", _INV) not in keep, f"a {status} stand-in must not skip the lane it stands for"


def test_a_cached_stand_in_lane_is_skipped(repo: Path) -> None:
    """F7 (stand-ins): a green stand-in lets the lane it stands for be skipped."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    run = _red_run(
        state,
        [_lane_row("alpha", "ok"), _lane_row("beta", "ok"), _lane_row("gamma", "red")],
        now=now,
    )
    _write_journal(repo, [run])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("ss", _INV), preflight.Lane("gamma", _INV)]
    stands_for = {("ss", _INV): ("beta", _INV)}
    _found, keep = preflight.cached_ok_lanes(
        repo / preflight.JOURNAL_RELATIVE, state, lanes, stands_for=stands_for, now=now
    )
    assert ("ss", _INV) in keep, "a green stand-in (beta) covers ss"


def test_a_non_ok_run_with_all_selected_lanes_green_is_not_a_whole_run_reuse(repo: Path) -> None:
    """F7 (all-skip guard): a non-ok run is never treated as a whole-run reuse, even when every selected lane is ok."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    run = _red_run(
        state,
        [_lane_row("alpha", "ok"), _lane_row("beta", "ok"), _lane_row("gamma", "red")],
        now=now,
    )
    _write_journal(repo, [run])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]  # gamma (the red lane) is not selected
    found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert found is None and not keep, "when every selected lane would be skipped, nothing is skipped"


def test_reuse_disabled_runs_every_selected_lane(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """F7 (reuse gate): ``PYFORGE_PREFLIGHT_REUSE=0`` never consults the lane cache."""
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    before = len(runs.started)
    runs.red = set()
    assert _run(repo, runs, reuse=False) == preflight.EXIT_OK
    assert sorted(runs.started[before:]) == ["alpha", "beta"], "reuse off reruns every selected lane"


# --- G1 send-back 2: a run killed after its install record, before its run record ---------------------------------


def _ok_install(run_id: str, *, now: datetime, age_s: float) -> dict:
    """An ``ok`` install record (``preflight.py`` writes one before any lane starts), with no tree and no lanes."""
    return {
        "phase": "install",
        "run_id": run_id,
        "started_at": (now - timedelta(seconds=age_s)).isoformat(),
        "seconds": 1.0,
        "environments": [_INV],
        "verdict": "ok",
    }


def test_a_dangling_ok_install_after_the_red_run_reruns_every_lane(repo: Path) -> None:
    """G1: a run writes an ``ok`` install record before its lanes start, and only SIGINT journals a run record on
    the way out; SIGTERM, SIGHUP or SIGKILL leave none. An ``ok`` install newer than the cache source with no run
    record (one carrying ``lanes``) for its ``run_id`` is a run that ran lanes — maybe on another tree — then died
    before it journaled a verdict. Its lanes are invisible, so every selected lane runs, not the older red greens.

    Equivalent to the killed-run false green: tree A red, a run on tree B rewrote an artifact then was killed, the
    tree reset to A; without this rule the next run skips ``alpha`` and a consumer reads tree B's artifact (exit 0
    on a tree that fails)."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    red = _red_run(state, [_lane_row("alpha", "ok"), _lane_row("beta", "red")], now=now)
    dangling = _ok_install("killed-run", now=now, age_s=10.0)
    _write_journal(repo, [red, dangling])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert found is None and not keep, "a dangling ok install newer than the red run makes every selected lane run"


def test_a_lane_gone_red_in_a_killed_reuse_off_run_is_not_skipped(repo: Path) -> None:
    """G1: after a red run, a ``PYFORGE_PREFLIGHT_REUSE=0`` run in which ``alpha`` went red is killed before it
    journals a run record. The next run must not skip ``alpha`` on the strength of the older red run's green."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    red = _red_run(state, [_lane_row("alpha", "ok"), _lane_row("beta", "red")], now=now)
    killed = _ok_install("reuse-off-killed", now=now, age_s=8.0)
    _write_journal(repo, [red, killed])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    _found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert ("alpha", _INV) not in keep, "alpha may have gone red in the killed run; it is never skipped"


def test_an_ok_install_older_than_the_cache_source_does_not_block_reuse(repo: Path) -> None:
    """G1 boundary: an ``ok`` install of a run that died *before* the cache source is not newer than it, so the
    later red run re-established this tree's verdict and its green lanes may still be skipped."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    older_killed = _ok_install("earlier-killed", now=now, age_s=120.0)
    red = _red_run(state, [_lane_row("alpha", "ok"), _lane_row("beta", "red")], now=now, age_s=30.0)
    _write_journal(repo, [older_killed, red])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert found is not None and ("alpha", _INV) in keep, "a dangling install older than the cache source is moot"


def _red_install(run_id: str, *, now: datetime, age_s: float) -> dict:
    """A failed-install record (``preflight.py`` writes ``verdict: red`` when the install step fails): no lane ever
    started, no tree, no ``lanes`` key."""
    return {
        "phase": "install",
        "run_id": run_id,
        "started_at": (now - timedelta(seconds=age_s)).isoformat(),
        "seconds": 1.0,
        "environments": [_INV],
        "verdict": "red",
    }


def test_a_red_install_after_the_red_run_does_not_block_reuse(repo: Path) -> None:
    """G1 (F3): only an ``ok`` install newer than the cache source forces every lane to run. A *red* install started
    no lane — the install step failed before any lane ran — so it is not the signal of a killed run that ran lanes
    and must be ignored. The older red run stays the newest word on this tree and its green ``alpha`` is still
    skipped. The ``verdict == "ok"`` gate (``preflight.py:812``) is what keeps a red install from invalidating the
    cache; revert it and this test goes red (``alpha`` would rerun)."""
    state = preflight.tree_state(repo)
    assert state is not None
    now = datetime.now(tz=UTC)
    red = _red_run(state, [_lane_row("alpha", "ok"), _lane_row("beta", "red")], now=now, age_s=30.0)
    later_red_install = _red_install("failed-install", now=now, age_s=8.0)
    _write_journal(repo, [red, later_red_install])
    lanes = [preflight.Lane("alpha", _INV), preflight.Lane("beta", _INV)]
    found, keep = preflight.cached_ok_lanes(repo / preflight.JOURNAL_RELATIVE, state, lanes, now=now)
    assert found is not None, "a red install started no lane; it does not invalidate the cache source"
    assert ("alpha", _INV) in keep, "alpha was green in the red run and no later ok install ran; it is still skipped"
    assert ("beta", _INV) not in keep, "beta was red; it always reruns"


# --- G2 send-back 2: a cached lane's executed_at and cached_from propagate across a chain of partial reruns -------


def _alpha_row(record: dict) -> dict:
    return next(lane for lane in record["lanes"] if lane["task"] == "alpha")


def test_a_chain_of_partial_reruns_propagates_the_run_that_executed_a_lane(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """G2 (F3 write path): a cached lane carries the ``run_id`` and finish time of the run that really executed it,
    propagated unchanged across a chain of partial reruns. A partial rerun must never restart the 30-minute clock
    (``executed_at``) or re-attribute the lane to itself (``cached_from``).

    This exercises the journal-*write* path (``cached_ok_lanes`` building a cached ``LaneResult``), which the
    hand-written ``executed_at`` F3 tests do not: run1 executes ``alpha``; run2 caches it from run1; run3 caches it
    again, now from run2's cached row, where a non-propagating write would point back to run2 instead of run1."""
    _patch_lane_cache(monkeypatch, True)
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED  # run1 executes alpha (beta red)
    run1_id = _judged(repo)[-1]["run_id"]
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED  # run2: alpha cached from run1
    run2_alpha = _alpha_row(_judged(repo)[-1])
    assert run2_alpha.get("cached") is True and run2_alpha["cached_from"] == run1_id
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED  # run3: alpha cached from run2's cached row
    run3_alpha = _alpha_row(_judged(repo)[-1])
    assert run3_alpha.get("cached") is True
    assert run3_alpha["cached_from"] == run1_id, "cached_from names the run that really executed alpha, not run2"
    assert run3_alpha["executed_at"] == run2_alpha["executed_at"], "a partial rerun must not refresh alpha's clock"

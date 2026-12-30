"""Unit tests for pyforge.steward.preflight (Story 71.1)."""

from __future__ import annotations

import json
import threading
import time
import tomllib
from pathlib import Path

import pytest

from pyforge.steward import preflight

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

_NOOP_INSTALL = lambda _env: 0  # noqa: E731
_SERIAL = {"jobs": 1, "install_environment": _NOOP_INSTALL}


def _run_journal_record(repo: Path) -> dict:
    lines = (repo / preflight.JOURNAL_RELATIVE).read_text(encoding="utf-8").strip().splitlines()
    records = [json.loads(line) for line in lines if line.strip()]
    return next(record for record in reversed(records) if "lanes" in record)


FIXTURE_TOML = """
[feature.guild-tasks.tasks.pr-preflight-lanes]
depends-on = ["outer-aggregate"]

[feature.guild-tasks.tasks.outer-aggregate]
depends-on = ["inner-a", { task = "pinned", environment = "other-env" }, "combo"]

[feature.guild-tasks.tasks.inner-a]
depends-on = ["leaf-bare"]
cmd = "true"

[feature.guild-tasks.tasks.leaf-bare]
cmd = "echo bare"

[feature.guild-tasks.tasks.pinned]
cmd = "echo pinned"

[feature.guild-tasks.tasks.combo-dep]
cmd = "echo dep"

[feature.guild-tasks.tasks.combo]
depends-on = ["combo-dep"]
cmd = "echo combo"
"""


def _pixi(text: str) -> dict:
    return tomllib.loads(text)


def test_fixture_lists_leaves_in_declaration_order() -> None:
    lanes = preflight.list_preflight_lanes(_pixi(FIXTURE_TOML), invoking_env="pyforge-guild")
    assert [(lane.task, lane.environment) for lane in lanes] == [
        ("leaf-bare", "pyforge-guild"),
        ("inner-a", "pyforge-guild"),
        ("pinned", "other-env"),
        ("combo-dep", "pyforge-guild"),
        ("combo", "pyforge-guild"),
    ]


def _lane_map(pixi: dict) -> dict[str, preflight.Lane]:
    lanes = preflight.list_preflight_lanes(pixi, invoking_env="pyforge-guild")
    return {lane.task: lane for lane in lanes}


def test_real_pixi_lists_every_leaf_once() -> None:
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    lanes = preflight.list_preflight_lanes(pixi, invoking_env="pyforge-guild")
    keys = [(lane.task, lane.environment) for lane in lanes]
    assert len(keys) == len(set(keys))
    assert "pyforge-station-tests" not in {k[0] for k in keys}
    # steward Story 124.1: pyforge-core-test is the cmd-less aggregate of core's two halves, so its leaves are the lanes
    assert ("pyforge-core-package-test", "pyforge-core") in keys
    assert ("pyforge-core-live-test", "pyforge-core") in keys
    assert ("detectors-ci", "pyforge-guild") in keys
    assert ("ruff", "pyforge-guild") in keys
    by_task = _lane_map(pixi)
    assert by_task["pages-check"].depends_on == (("pages-build", "site"),)
    # herald Story 43.7: the sidebar is computed at build from docs/map.yaml (no docs-site-sidebar task), and the map
    # check reads YAML with docs-site's npm packages.
    assert set(by_task["pages-build"].depends_on) == {("docs-site-install", "site")}
    assert set(by_task["docs-site-validate-sidebar"].depends_on) == {
        ("docs-site-install", "site"),
        ("docs-site-validate-sidebar-order", "site"),
    }


def test_missing_aggregate_exits_2(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text("[feature.guild-tasks.tasks.other]\ncmd = 'true'\n", encoding="utf-8")
    assert preflight.run_preflight(tmp_path, pixi_path=pixi_path, **_SERIAL) == preflight.EXIT_CONFIG


def test_unknown_task_exits_2(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        '[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = ["missing-task"]\n',
        encoding="utf-8",
    )
    assert preflight.run_preflight(tmp_path, pixi_path=pixi_path, **_SERIAL) == preflight.EXIT_CONFIG


def test_third_lane_red_stops_and_journals(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a", "b", "c", "d"]\n'
        "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n"
        "[feature.guild-tasks.tasks.b]\ncmd = 'true'\n"
        "[feature.guild-tasks.tasks.c]\ncmd = 'true'\n"
        "[feature.guild-tasks.tasks.d]\ncmd = 'true'\n",
        encoding="utf-8",
    )
    calls: list[str] = []

    def fake_run(lane: preflight.Lane) -> int:
        calls.append(lane.task)
        return 1 if lane.task == "c" else 0

    code = preflight.run_preflight(tmp_path, pixi_path=pixi_path, run_lane=fake_run, **_SERIAL)
    assert code == preflight.EXIT_LANE_RED
    assert calls == ["a", "b", "c"]
    record = _run_journal_record(tmp_path)
    assert record["verdict"] == "red"
    statuses = [entry["status"] for entry in record["lanes"]]
    assert statuses == ["ok", "ok", "red", "cancelled"]


def test_all_green_journals_ok(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a", "b"]\n'
        "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n"
        "[feature.guild-tasks.tasks.b]\ncmd = 'true'\n",
        encoding="utf-8",
    )
    code = preflight.run_preflight(
        tmp_path,
        pixi_path=pixi_path,
        run_lane=lambda _lane: 0,
        **_SERIAL,
    )
    assert code == preflight.EXIT_OK
    record = _run_journal_record(tmp_path)
    assert record["verdict"] == "ok"
    assert record["logical_cores"] >= 1
    assert record["total_seconds"] >= 0
    assert all(entry["status"] == "ok" for entry in record["lanes"])


def test_cycle_is_config_error() -> None:
    text = """
[feature.guild-tasks.tasks.pr-preflight-lanes]
depends-on = ["a"]

[feature.guild-tasks.tasks.a]
depends-on = ["b"]
cmd = "true"

[feature.guild-tasks.tasks.b]
depends-on = ["a"]
cmd = "true"
"""
    with pytest.raises(preflight.PreflightConfigError, match="cycle"):
        preflight.list_preflight_lanes(_pixi(text))


def test_dependency_graph_runs_each_task_once_in_order(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a", "e"]\n'
        "[feature.guild-tasks.tasks.a]\n"
        'depends-on = ["b", "c"]\n'
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.b]\n"
        'depends-on = ["d"]\n'
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.c]\n"
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.d]\n"
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.e]\n"
        'cmd = "true"\n',
        encoding="utf-8",
    )
    order: list[str] = []
    finish_times: dict[str, float] = {}
    start_times: dict[str, float] = {}
    lock = threading.Lock()

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        with lock:
            start_times[ctx.lane.task] = time.monotonic()
        time.sleep(0.05)
        with lock:
            finish_times[ctx.lane.task] = time.monotonic()
            order.append(ctx.lane.task)
        return 0

    code = preflight.run_preflight(
        tmp_path,
        pixi_path=pixi_path,
        jobs=4,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
    )
    assert code == preflight.EXIT_OK
    assert set(order) == {"a", "b", "c", "d", "e"}
    assert len(order) == len(set(order))
    assert finish_times["d"] <= start_times["b"]
    assert finish_times["b"] <= start_times["a"]
    assert finish_times["c"] <= start_times["a"]
    record = _run_journal_record(tmp_path)
    assert {entry["task"] for entry in record["lanes"]} == set(order)
    assert len(record["lanes"]) == 5


# Story 88.1's fixture: ``a`` depends on ``b`` and ``c``, ``b`` on ``d``; ``e`` stands alone; ``d`` goes red.
RED_DEPENDENCY_TOML = (
    "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
    'depends-on = ["a", "e"]\n'
    "[feature.guild-tasks.tasks.a]\n"
    'depends-on = ["b", "c"]\n'
    'cmd = "true"\n'
    "[feature.guild-tasks.tasks.b]\n"
    'depends-on = ["d"]\n'
    'cmd = "true"\n'
    "[feature.guild-tasks.tasks.c]\n"
    'cmd = "true"\n'
    "[feature.guild-tasks.tasks.d]\n"
    'cmd = "true"\n'
    "[feature.guild-tasks.tasks.e]\n"
    'cmd = "true"\n'
)


def _assert_cancelled_by_d(by_task: dict[str, dict], task: str) -> None:
    entry = by_task[task]
    assert entry["status"] == "cancelled", task
    assert entry["cancelled_by"] == "d", task
    assert entry["cancelled_by_environment"] == by_task["d"]["environment"], task


def test_red_dependency_cancels_dependents(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(RED_DEPENDENCY_TOML, encoding="utf-8")
    started: set[str] = set()

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        started.add(ctx.lane.task)
        return 1 if ctx.lane.task == "d" else 0

    code = preflight.run_preflight(
        tmp_path,
        pixi_path=pixi_path,
        jobs=4,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
    )
    assert code == preflight.EXIT_LANE_RED
    # d's dependents never start. c and e have no dependencies, so with jobs=4 they may
    # start before d's failure registers, or be cancelled by the stop; either is correct.
    assert "d" in started
    assert started.isdisjoint({"a", "b"})
    record = _run_journal_record(tmp_path)
    by_task = {entry["task"]: entry for entry in record["lanes"]}
    assert by_task["d"]["status"] == "red"
    assert "cancelled_by" not in by_task["d"]
    _assert_cancelled_by_d(by_task, "b")
    _assert_cancelled_by_d(by_task, "a")
    for independent in ("c", "e"):
        if independent in started:
            assert by_task[independent]["status"] == "ok"
        else:
            # Story 71.12: cancelled whether the pool turned it away or the scheduler never submitted it.
            _assert_cancelled_by_d(by_task, independent)


def test_a_lane_the_stop_kept_from_being_submitted_names_the_red_lane(tmp_path: Path) -> None:
    """Story 71.12 AC (1): with one worker the stop always comes before ``c``, ``a`` and ``e`` are submitted.

    ``d`` runs first and goes red; ``c`` is never offered, so ``a`` keeps a dependency with no result and only the
    result assembly journals it. Each of them still names ``d``. On ``9fc4cb1c2b`` they carried no ``cancelled_by``.
    """
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(RED_DEPENDENCY_TOML, encoding="utf-8")
    started: list[str] = []

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        started.append(ctx.lane.task)
        return 1 if ctx.lane.task == "d" else 0

    code = preflight.run_preflight(tmp_path, pixi_path=pixi_path, run_lane_ctx=run_ctx, **_SERIAL)
    assert code == preflight.EXIT_LANE_RED
    assert started == ["d"]
    by_task = {entry["task"]: entry for entry in _run_journal_record(tmp_path)["lanes"]}
    assert set(by_task) == {"a", "b", "c", "d", "e"}
    assert by_task["d"]["status"] == "red"
    assert "cancelled_by" not in by_task["d"]
    for task in ("b", "c", "a", "e"):
        _assert_cancelled_by_d(by_task, task)
        assert by_task[task]["exit_code"] == 0
        assert by_task[task]["seconds"] == 0.0


def test_red_dependency_keep_going_blocks_dependents_only(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a", "e"]\n'
        "[feature.guild-tasks.tasks.a]\n"
        'depends-on = ["b", "c"]\n'
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.b]\n"
        'depends-on = ["d"]\n'
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.c]\n"
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.d]\n"
        'cmd = "true"\n'
        "[feature.guild-tasks.tasks.e]\n"
        'cmd = "true"\n',
        encoding="utf-8",
    )

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        return 1 if ctx.lane.task == "d" else 0

    code = preflight.run_preflight(
        tmp_path,
        pixi_path=pixi_path,
        jobs=4,
        keep_going=True,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
    )
    assert code == preflight.EXIT_LANE_RED
    record = _run_journal_record(tmp_path)
    by_task = {entry["task"]: entry for entry in record["lanes"]}
    assert by_task["d"]["status"] == "red"
    assert by_task["b"]["status"] == "not-run"
    assert by_task["b"]["blocked_by"] == "d"
    assert by_task["a"]["status"] == "not-run"
    assert by_task["a"]["blocked_by"] == "d"
    assert by_task["c"]["status"] == "ok"
    assert by_task["e"]["status"] == "ok"


def test_default_subprocess_argv_includes_skip_deps(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a"]\n'
        "[feature.guild-tasks.tasks.a]\n"
        'cmd = "true"\n',
        encoding="utf-8",
    )
    captured: list[list[str]] = []
    real_run = preflight._run_pixi_argv  # noqa: SLF001

    def capture_argv(coord: object, ctx: preflight.LaneRunContext, argv: list[str], log_handle: object) -> int:
        captured.append(list(argv))
        return real_run(coord, ctx, ["true"], log_handle)

    monkeypatch.setattr(preflight, "_run_pixi_argv", capture_argv)
    assert (
        preflight.run_preflight(tmp_path, pixi_path=pixi_path, jobs=1, install_environment=_NOOP_INSTALL)
        == preflight.EXIT_OK
    )
    assert captured
    assert captured[0][:4] == ["pixi", "run", "--frozen", "--skip-deps"]
    assert captured[0][4] == "-e"
    assert captured[0][6] == "a"


def test_pages_lanes_with_dependency_scheduler_avoid_write_overlap(tmp_path: Path) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = [{ task = "pages-check", environment = "site" }]\n'
        "[feature.site.tasks.docs-site-install]\n"
        'cmd = "true"\n'
        "[feature.site.tasks.docs-site-sidebar]\n"
        'cmd = "true"\n'
        "[feature.site.tasks.pages-build]\n"
        'depends-on = ["docs-site-install", "docs-site-sidebar"]\n'
        'cmd = "true"\n'
        "[feature.site.tasks.pages-check]\n"
        'depends-on = ["pages-build"]\n'
        'cmd = "true"\n',
        encoding="utf-8",
    )
    active: set[str] = set()
    peak = 0
    lock = threading.Lock()

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        nonlocal peak
        with lock:
            active.add(ctx.lane.task)
            peak = max(peak, len(active))
            if len(active) >= 3:
                return 1
        time.sleep(0.03)
        with lock:
            active.discard(ctx.lane.task)
        return 0

    code = preflight.run_preflight(
        tmp_path,
        pixi_path=pixi_path,
        invoking_env="pyforge-guild",
        jobs=4,
        install_environment=_NOOP_INSTALL,
        run_lane_ctx=run_ctx,
    )
    assert code == preflight.EXIT_OK
    assert peak <= 2


# ---- Story 99.8: the red-main banner is advisory ----------------------------------------------------


def _red_main_snapshot(root: Path, raw: bytes | None = None) -> None:
    from datetime import UTC, datetime

    path = root / ".steward" / "ci-status.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    if raw is not None:
        path.write_bytes(raw)
        return
    doc = {
        "fetched_at": datetime.now(tz=UTC).isoformat(),
        "rows": [
            {
                "id": "kedro-viz-publish.vizro",
                "latest_main_run": {"conclusion": "failure", "created_at": None, "run_id": 5},
            }
        ],
    }
    path.write_text(json.dumps(doc), encoding="utf-8")


@pytest.mark.parametrize(
    ("flag_on", "snapshot"),
    [
        (True, None),
        (False, None),
        (True, b"\xff not json"),
        (True, b'{"fetched_at": "2026-10-25T00:00:00", "rows": [{"id": []}]}'),
    ],
)
def test_the_red_main_banner_never_changes_the_run(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    flag_on: bool,
    snapshot: bytes | None,
) -> None:
    from pyforge.steward import preflight_ci

    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
        'depends-on = ["a", "b"]\n'
        "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n"
        "[feature.guild-tasks.tasks.b]\ncmd = 'true'\n",
        encoding="utf-8",
    )
    _red_main_snapshot(tmp_path, snapshot)
    monkeypatch.setattr(preflight_ci, "_flag_on", lambda _root: flag_on)
    calls: list[str] = []

    def fake_run(lane: preflight.Lane) -> int:
        calls.append(lane.task)
        return 1 if lane.task == "b" else 0

    code = preflight.run_preflight(tmp_path, pixi_path=pixi_path, run_lane=fake_run, **_SERIAL)
    err = capsys.readouterr().err
    assert code == preflight.EXIT_LANE_RED
    assert calls == ["a", "b"]
    assert ("preflight: main is red on kedro-viz-publish.vizro: failure, run 5" in err) is (
        flag_on and snapshot is None
    )
    assert ("main CI state unknown" in err) is (flag_on and snapshot is not None)
    if not flag_on:
        assert "main is red" not in err and "main CI state" not in err


def test_the_tracked_budgets_seed_real_lanes() -> None:
    """Story 117.15: the live budgets file names lanes the way the journal does (``task@environment``), every row
    seeds one lane, and the longest lanes of a full run are among them, so a fresh worktree can rank them."""
    seeds = preflight.budget_seed_seconds(REPO_ROOT)
    raw = tomllib.loads((REPO_ROOT / preflight.BUDGETS_RELATIVE).read_text(encoding="utf-8"))["lanes"]
    assert len(seeds) == len(raw)
    # Every row names a task pixi.toml defines, in an environment it declares. That alone lets a dead row stand (a
    # task and an environment that both exist, but no lane of a full run); Story 117.54's
    # tests/meta/test_preflight_budget_keys.py holds every row to a lane and every lane to a row.
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = {name for feature in pixi["feature"].values() for name in feature.get("tasks", {})}
    assert sorted(key for key in seeds if key[0] not in tasks or key[1] not in pixi["environments"]) == []
    # The work table sizes lanes the seconds table ranks: no work row without its seconds row.
    work = preflight.budget_seed_work(REPO_ROOT)
    assert work and set(work) <= set(seeds)
    assert ("pyforge-steward-live-test", "pyforge-steward") in seeds
    assert ("pyforge-herald-live-test", "pyforge-herald") in seeds


# --- Story 157.2: the prove-rows lane's environments install first, each lane knows the run's id, a crash says its class


def _guarded(call):  # type: ignore[no-untyped-def]
    """Run ``call``; any exception it raises becomes ``AssertionError("crash: <its exception line>")`` (D49), so a
    node's result reads the crash, never a bare traceback."""
    import traceback

    try:
        return call()
    except Exception as exc:  # noqa: BLE001 -- the guard is the point
        raise AssertionError(f"crash: {traceback.format_exception_only(exc)[0].strip()}") from None


def _branch_with_a_fixed_row(tmp_path: Path, *, prove_rows: str | None = None) -> Path:
    import subprocess

    repo = tmp_path / "repo"
    # Story 165.5: an initiative's deferred-work ledger in the program tree, as the row prover matches it.
    ledger = repo / "_bmad-output/program-pyforge/tickets/initiative-pyforge-alpha/deferred-work-ledger.md"
    ledger.parent.mkdir(parents=True)

    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout

    git("init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        git("config", key, value)
    git("config", "core.hooksPath", "/dev/null")
    ledger.write_text("# Deferred work\n\n## DW-a-1: a finding\n  status: open\n", encoding="utf-8")
    if prove_rows is not None:
        flags = repo / "src/platform/config/flags.json"
        flags.parent.mkdir(parents=True)
        flags.write_text(
            json.dumps(
                {
                    "flags": {
                        "pyforge.steward.gate.prove_rows": {
                            "state": "ENABLED",
                            "variants": {"on": True, "off": False},
                            "defaultVariant": prove_rows,
                        }
                    }
                }
            ),
            encoding="utf-8",
        )
    git("add", "-A")
    git("commit", "-q", "-m", "seed")
    git("update-ref", "refs/remotes/origin/main", git("rev-parse", "HEAD").strip())
    git("checkout", "-q", "-b", "burn-down")
    ledger.write_text(
        "# Deferred work\n\n## DW-a-1: a finding\n  status: resolved\n"
        "  resolution: 2026-12-01 — fixed: `core.py:1`; `tests/test_core.py::test_a`\n",
        encoding="utf-8",
    )
    git("add", "-A")
    git("commit", "-q", "-m", "close a row")
    return repo


_PROVE_ROWS_TOML = (
    "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
    'depends-on = ["a", "preflight-prove-rows"]\n'
    "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n"
    "[feature.guild-tasks.tasks.preflight-prove-rows]\ncmd = 'true'\n"
)


def test_a_run_with_the_prove_rows_lane_installs_the_rows_environments_and_hands_each_lane_its_run_id(
    tmp_path: Path,
) -> None:
    repo = _branch_with_a_fixed_row(tmp_path)
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(_PROVE_ROWS_TOML, encoding="utf-8")
    installed: list[str] = []
    run_ids: dict[str, str] = {}

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        run_ids[ctx.lane.task] = ctx.env.get("PYFORGE_PREFLIGHT_RUN_ID", "")
        return 0

    code = _guarded(
        lambda: preflight.run_preflight(
            repo,
            pixi_path=pixi_path,
            run_lane_ctx=run_ctx,
            jobs=1,
            install_environment=lambda env: installed.append(env) or 0,
            scratch_parent=tmp_path / "scratch",
        )
    )

    assert code == preflight.EXIT_OK
    assert "pyforge-alpha" in installed and installed.index("pyforge-alpha") >= 0
    record = _run_journal_record(repo)
    assert run_ids == {"a": record["run_id"], "preflight-prove-rows": record["run_id"]}


def test_the_prove_rows_lane_skips_and_records_when_its_switch_is_off(tmp_path: Path) -> None:
    """STEWRD-CAP-218 flag: pr-preflight skips prove-rows and records the skip."""
    repo = _branch_with_a_fixed_row(tmp_path, prove_rows="off")
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(_PROVE_ROWS_TOML, encoding="utf-8")
    ran: list[str] = []

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        ran.append(ctx.lane.task)
        return 0

    code = _guarded(
        lambda: preflight.run_preflight(
            repo,
            pixi_path=pixi_path,
            run_lane_ctx=run_ctx,
            jobs=1,
            install_environment=lambda _env: 0,
            scratch_parent=tmp_path / "scratch",
        )
    )

    assert code == preflight.EXIT_OK
    assert "preflight-prove-rows" not in ran
    record = _run_journal_record(repo)
    lane = next(item for item in record["lanes"] if item["task"] == "preflight-prove-rows")
    assert "skip" in str(lane).lower()


def test_a_lane_that_crashes_is_red_and_said_with_its_class(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = [\"a\"]\n[feature.guild-tasks.tasks.a]\ncmd = 'true'\n",
        encoding="utf-8",
    )

    def crash(_lane: preflight.Lane) -> int:
        raise NameError("name 'gone' is not defined")

    code = _guarded(lambda: preflight.run_preflight(tmp_path, pixi_path=pixi_path, run_lane=crash, **_SERIAL))

    assert code == preflight.EXIT_LANE_RED
    err = capsys.readouterr().err
    assert "preflight: lane a@" in err and "crashed: NameError: name 'gone' is not defined" in err, err

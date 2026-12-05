"""Story 117.49 (spec-pyforge-steward CAP-159, CAP-175): a full preflight reuses a lane's green verdict from the run its
commit descends from.

``run_preflight(scope="full", reuse=True)`` skips a lane when an earlier green full run of a commit ``HEAD`` descends
from ran it green, CI's own rules (``preflight_ci.select_lanes_since``) do not select it for the change since, and
nothing else doubts it: another day, base, lock or gate variable, a dirty tree, a later red, a lane that reads past the
tree. Each test builds its own git repository, with its own workflows and lanes, so nothing here reads the checkout.

The fixture's lanes, and what CI's rules (the fixture's workflows' ``paths``) say about each:

* ``alpha`` -- selected by ``alpha/**``; ``beta`` -- by ``beta/**``; ``dream`` -- by ``docs/dreams/**``;
* ``rpt`` -- by ``rpt/**``, and a lane that reads past the tree (the test declares it so);
* ``gamma`` -- no workflow runs it, so it has no CI counterpart and is selected for every diff;
* ``prove`` -- stands in for ``preflight-prove-rows``, which always runs.
"""

from __future__ import annotations

import json
import subprocess
import threading
from pathlib import Path

import pytest

from pyforge.steward import preflight, preflight_ci

INV = "pyforge-guild"
_NOOP_INSTALL = lambda _env: 0  # noqa: E731
LANES = ("alpha", "beta", "dream", "rpt", "gamma", "prove")
WORKFLOWS = {  # lane -> the path its workflow's pull_request trigger filters on
    "alpha": "alpha/**",
    "beta": "beta/**",
    "dream": "docs/dreams/**",
    "rpt": "rpt/**",
}


@pytest.fixture(autouse=True)
def _one_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    # The suite itself runs inside a preflight lane, whose variables must not reach the digest under test unevenly.
    monkeypatch.delenv("PYTEST_XDIST_AUTO_NUM_WORKERS", raising=False)
    monkeypatch.delenv(preflight.REUSE_ENV, raising=False)
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
    monkeypatch.setattr(preflight, "PROVE_ROWS_TASK", "prove")  # the real lane installs station environments
    monkeypatch.setattr(preflight, "READS_PAST_THE_TREE_TASKS", frozenset({"rpt"}))


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)
    return done.stdout.strip()


def _commit(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD")


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _pixi() -> str:
    body = "\n".join(f'[feature.guild-tasks.tasks.{name}]\ncmd = "pytest {name} -q"\n' for name in LANES)
    deps = ", ".join(f'"{name}"' for name in LANES)
    return f"[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = [{deps}]\n\n{body}"


def _workflow(lane: str, path: str) -> str:
    return (
        f"name: {lane}\n"
        "on:\n"
        "  pull_request:\n"
        f"    paths: ['{path}']\n"
        "jobs:\n"
        f"  {lane}:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        f"      - run: pixi run -e {INV} {lane}\n"
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Commit 0 is ``origin/main``; commit 1, the branch's first, touches every lane's path, so a full run selects all
    six lanes; the working tree is clean."""
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "work")
    _write(root, "pixi.toml", _pixi())
    _write(root, "pixi.lock", "lock one\n")
    _write(root, ".gitignore", ".steward/\n")
    for lane, path in WORKFLOWS.items():
        _write(root, f".github/workflows/{lane}.yml", _workflow(lane, path))
        _write(root, path.removesuffix("/**") + "/seed.txt", "seed\n")
    _commit(root, "base")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    for lane, path in WORKFLOWS.items():
        _write(root, path.removesuffix("/**") + "/seed.txt", "branch\n")
    _commit(root, "branch: touch every lane's path")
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

    def since(self, mark: int) -> list[str]:
        return sorted(self.started[mark:])


def _run(repo: Path, runs: Runs, *, reuse: bool = True, scope: str = preflight.SCOPE_FULL, keep_going: bool = False) -> int:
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
        scope=scope,
        reuse=reuse,
    )


def _journal(repo: Path) -> list[dict]:
    path = repo / preflight.JOURNAL_RELATIVE
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _runs_with_lanes(repo: Path) -> list[dict]:
    return [record for record in _journal(repo) if "lanes" in record]


def _statuses(record: dict) -> dict[str, str]:
    return {lane["task"]: lane["status"] for lane in record["lanes"]}


def _follow_up(repo: Path, rel: str, text: str = "edit\n") -> str:
    _write(repo, rel, text)
    return _commit(repo, f"edit {rel}")


def _first_full_run(repo: Path, runs: Runs) -> dict:
    assert _run(repo, runs) == preflight.EXIT_OK
    assert runs.since(0) == sorted(LANES), "the first run has nothing to reuse: every lane runs"
    return _runs_with_lanes(repo)[-1]


# --- AC1: a lane the change since cannot reach is reused ---------------------------------------------------------------


def test_a_follow_up_that_touches_only_a_dream_reuses_the_lanes_ci_leaves_out(repo: Path, capsys) -> None:
    runs = Runs()
    first = _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    capsys.readouterr()
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    # The dream lane (its path changed), gamma (no CI counterpart), prove (always) and rpt (reads past the tree) run.
    assert runs.since(mark) == ["dream", "gamma", "prove", "rpt"]
    record = _runs_with_lanes(repo)[-1]
    assert _statuses(record) == {
        "alpha": "reused",
        "beta": "reused",
        "dream": "ok",
        "rpt": "ok",
        "gamma": "ok",
        "prove": "ok",
    }
    reused = [lane for lane in record["lanes"] if lane["status"] == "reused"]
    assert {lane["task"] for lane in reused} == {"alpha", "beta"}
    assert all(lane["reused_from"] == first["run_id"] for lane in reused), "each reused lane names the run that ran it"
    assert record["verdict"] == "ok" and record["mode"] == preflight.SCOPE_FULL
    err = capsys.readouterr().err
    assert first["run_id"] in err and "reusing 2 of 6 lane(s)" in err


def test_a_reused_lane_is_not_installed_or_started(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    installed: list[str] = []

    def install(environment: str) -> int:
        installed.append(environment)
        return 0

    preflight.run_preflight(
        repo,
        invoking_env=INV,
        jobs=2,
        logical_cores=2,
        critical_path=False,
        install_environment=install,
        run_lane_ctx=runs,
        scratch_parent=repo.parent / "scratch",
        reuse=True,
    )

    assert "alpha" not in runs.started[len(LANES) :] and "beta" not in runs.started[len(LANES) :]
    assert installed == [INV]


# --- AC2: a lane the change since reaches runs --------------------------------------------------------------------------


def test_a_follow_up_inside_one_lanes_paths_runs_that_lane_and_reuses_the_others(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "alpha/seed.txt")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    assert runs.since(mark) == ["alpha", "gamma", "prove", "rpt"]
    assert _statuses(_runs_with_lanes(repo)[-1])["beta"] == "reused"
    assert _statuses(_runs_with_lanes(repo)[-1])["dream"] == "reused"
    assert _statuses(_runs_with_lanes(repo)[-1])["alpha"] == "ok"


def test_a_follow_up_in_every_lanes_paths_runs_every_lane(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    for rel in ("alpha/seed.txt", "beta/seed.txt", "docs/dreams/seed.txt", "rpt/seed.txt"):
        _write(repo, rel, "edit\n")
    _commit(repo, "edit everything")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    assert runs.since(mark) == sorted(LANES)
    assert "reused" not in set(_statuses(_runs_with_lanes(repo)[-1]).values())


# --- AC3: any doubt runs every lane ---------------------------------------------------------------------------------------


def _assert_runs_every_lane(repo: Path, runs: Runs, **kwargs) -> None:
    mark = len(runs.started)
    assert _run(repo, runs, **kwargs) == preflight.EXIT_OK
    assert runs.since(mark) == sorted(LANES)
    assert "reused" not in set(_statuses(_runs_with_lanes(repo)[-1]).values())


def test_the_opt_out_reuses_nothing(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    monkeypatch.setenv(preflight.REUSE_ENV, "0")
    assert preflight.reuse_enabled() is False
    _assert_runs_every_lane(repo, runs, reuse=False)


def test_a_dirty_tree_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    _write(repo, "untracked.txt", "x\n")
    _assert_runs_every_lane(repo, runs)


def test_another_local_day_reuses_nothing(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runs = Runs()
    monkeypatch.setattr(preflight, "_today", lambda: "2026-12-03")
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    monkeypatch.setattr(preflight, "_today", lambda: "2026-12-04")
    _assert_runs_every_lane(repo, runs)


def test_another_origin_main_commit_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    # Another base commit, one the branch shares no history with: the full run reads its diff as unreadable and selects
    # every lane, and the source run was judged against another base.
    empty = subprocess.run(
        ["git", "mktree"], cwd=repo, input="", check=True, capture_output=True, text=True
    ).stdout.strip()
    other = _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit-tree", empty, "-m", "other")
    _git(repo, "update-ref", "refs/remotes/origin/main", other)
    _assert_runs_every_lane(repo, runs)


def test_another_lock_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _write(repo, "pixi.lock", "lock two\n")
    _follow_up(repo, "docs/dreams/seed.txt")
    _assert_runs_every_lane(repo, runs)


def test_a_missing_lock_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _git(repo, "rm", "-q", "pixi.lock")
    _commit(repo, "no lock")
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    _assert_runs_every_lane(repo, runs)


def test_another_gate_variable_reuses_nothing(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/somewhere/else.json")
    _assert_runs_every_lane(repo, runs)


def test_a_red_newest_run_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "alpha/seed.txt")
    runs.red = {"alpha"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    # The newest full run on this history is red: its green neighbours are not taken either.
    _follow_up(repo, "docs/dreams/seed.txt")
    _assert_runs_every_lane(repo, runs)


def test_an_interrupted_newest_run_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    path = repo / preflight.JOURNAL_RELATIVE
    records = _journal(repo)
    records[-1]["verdict"] = "interrupted"
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    _follow_up(repo, "docs/dreams/seed.txt")
    _assert_runs_every_lane(repo, runs)


def test_a_run_of_a_commit_head_does_not_descend_from_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _git(repo, "reset", "-q", "--hard", "HEAD~1")  # a sibling of the first run's commit, not its descendant
    for lane, path in WORKFLOWS.items():
        _write(repo, path.removesuffix("/**") + "/seed.txt", "sibling\n")
    _commit(repo, "sibling: touch every lane's path")
    _assert_runs_every_lane(repo, runs)


def test_the_source_run_must_be_a_commit_head_descends_from_and_a_lock_head_still_has(tmp_path: Path) -> None:
    """The two git questions, alone: the same journal serves a descendant and refuses a sibling or another lock."""
    head = "a" * 40
    state = preflight.TreeState("t" * 40, "c" * 40, "b" * 40, "digest", "2026-12-04", clean=True)
    record = {
        "run_id": "r1",
        "mode": "full",
        "verdict": "ok",
        "head_sha": head,
        "tree": {**state.to_journal(), "head_sha": head},
        "lanes": [],
    }
    journal = tmp_path / "journal.jsonl"
    journal.write_text(json.dumps(record) + "\n", encoding="utf-8")
    yes, no = (lambda _commit: True), (lambda _commit: False)

    found = preflight.lane_reuse_source(journal, state, tmp_path, ancestor=yes, lock_same=yes)
    assert found is not None and found.record["run_id"] == "r1"
    assert preflight.lane_reuse_source(journal, state, tmp_path, ancestor=no, lock_same=yes) is None
    assert preflight.lane_reuse_source(journal, state, tmp_path, ancestor=yes, lock_same=no) is None


def test_a_dirty_source_run_reuses_nothing(repo: Path) -> None:
    runs = Runs()
    _write(repo, "untracked.txt", "x\n")
    _first_full_run(repo, runs)
    (repo / "untracked.txt").unlink()
    _follow_up(repo, "docs/dreams/seed.txt")
    _assert_runs_every_lane(repo, runs)


def test_a_selection_that_cannot_be_evaluated_reuses_nothing(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    capsys.readouterr()

    def cannot(repo_root: Path, lanes, pixi_data, since_sha: str, **_kw) -> preflight_ci.Selection:
        return preflight_ci._select_all(lanes, "the change since cannot be read")  # noqa: SLF001

    monkeypatch.setattr(preflight_ci, "select_lanes_since", cannot)
    _assert_runs_every_lane(repo, runs)
    assert "the change since cannot be read" in capsys.readouterr().err


def test_a_commit_the_repository_does_not_have_reads_as_a_selection_that_cannot_be_evaluated(repo: Path) -> None:
    lanes = preflight.list_preflight_lanes(preflight_toml(repo), invoking_env=INV)

    selection = preflight_ci.select_lanes_since(repo, lanes, preflight_toml(repo), "0" * 40)

    assert selection.all_reason and all(selection.is_selected(lane) for lane in lanes)


def preflight_toml(repo: Path) -> dict:
    import tomllib

    return tomllib.loads((repo / "pixi.toml").read_text(encoding="utf-8"))


# --- AC4: reuse never chains, and a red withdraws a green --------------------------------------------------------------------


def test_prove_rows_always_runs(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    mark = len(runs.started)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert "prove" in runs.since(mark) and "gamma" in runs.since(mark)
    assert _statuses(_runs_with_lanes(repo)[-1])["prove"] == "ok"


def test_a_lane_the_source_run_itself_reused_runs_again(repo: Path) -> None:
    runs = Runs()
    first = _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    assert _run(repo, runs) == preflight.EXIT_OK
    second = _runs_with_lanes(repo)[-1]
    assert _statuses(second)["alpha"] == "reused" and second["run_id"] != first["run_id"]
    _follow_up(repo, "docs/dreams/seed.txt", "edit again\n")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    third = _runs_with_lanes(repo)[-1]
    assert runs.since(mark) == sorted(LANES), "the newest full run reused alpha and beta: neither is a source"
    assert "reused" not in set(_statuses(third).values())


def test_a_lane_a_later_run_ran_red_or_left_unfinished_runs(repo: Path) -> None:
    runs = Runs()
    first = _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    path = repo / preflight.JOURNAL_RELATIVE
    # A touched run after the full one: alpha went red there, beta was cancelled by it.
    later = {
        "run_id": "22222222-2222-4222-8222-222222222222",
        "mode": preflight.SCOPE_TOUCHED,
        "verdict": "red",
        "head_sha": _git(repo, "rev-parse", "HEAD"),
        "lanes": [
            {"task": "alpha", "environment": INV, "status": "red"},
            {"task": "beta", "environment": INV, "status": "cancelled"},
        ],
    }
    path.write_text(path.read_text(encoding="utf-8") + json.dumps(later) + "\n", encoding="utf-8")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    assert runs.since(mark) == sorted(LANES), "a red or unfinished lane in a later run withdraws the earlier green"
    assert first["run_id"] not in json.dumps(_runs_with_lanes(repo)[-1])


def test_a_dependency_of_a_lane_that_runs_runs_too(repo: Path) -> None:
    """A lane that waits on a reused lane would never start (``--skip-deps``); the dependency runs."""
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    lanes = preflight.list_preflight_lanes(preflight_toml(repo), invoking_env=INV)
    source = _runs_with_lanes(repo)[-1]
    selection = preflight_ci.select_lanes_since(
        repo, lanes, preflight_toml(repo), source["head_sha"]
    )
    dependent = [
        preflight.Lane(lane.task, lane.environment, (("alpha", INV),) if lane.task == "dream" else ())
        for lane in lanes
    ]

    plan = preflight.plan_lane_reuse(dependent, source, selection, withdrawn=frozenset())

    assert ("alpha", INV) not in plan, "dream runs and waits on alpha, so alpha runs"
    assert ("beta", INV) in plan


# --- AC5: a lane that reads past the tree always runs --------------------------------------------------------------------------


def test_a_lane_that_reads_past_the_tree_runs_though_its_path_filter_did_not_fire(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    assert "rpt" in runs.since(mark)
    assert _statuses(_runs_with_lanes(repo)[-1])["rpt"] == "ok"


def test_the_same_lane_is_reused_when_it_reads_nothing_past_the_tree(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Non-vacuity of the one above: the lane's own path filter did not fire either."""
    runs = Runs()
    monkeypatch.setattr(preflight, "READS_PAST_THE_TREE_TASKS", frozenset())
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK

    assert "rpt" not in runs.since(mark)
    assert _statuses(_runs_with_lanes(repo)[-1])["rpt"] == "reused"


# --- AC6: the journal says what was reused ------------------------------------------------------------------------------------------


def test_a_whole_tree_reuse_counts_a_reused_lane_as_passed(repo: Path) -> None:
    runs = Runs()
    first = _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    assert _run(repo, runs) == preflight.EXIT_OK
    second = _runs_with_lanes(repo)[-1]
    mark = len(runs.started)

    assert _run(repo, runs) == preflight.EXIT_OK  # the pre-push run: the same tree again

    assert runs.since(mark) == [], "the lane-reusing run covers its own tree: no lane starts"
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["reused_run_id"] == second["run_id"] != first["run_id"]
    assert "lanes" not in reuse


def test_reused_lanes_are_left_out_of_the_lane_medians(repo: Path) -> None:
    runs = Runs()
    _first_full_run(repo, runs)
    _follow_up(repo, "docs/dreams/seed.txt")
    assert _run(repo, runs) == preflight.EXIT_OK

    medians = preflight.lane_medians(repo / preflight.JOURNAL_RELATIVE)

    assert ("alpha", INV) in medians, "alpha's own green run counts"
    record = _runs_with_lanes(repo)[-1]
    assert next(lane for lane in record["lanes"] if lane["task"] == "alpha")["seconds"] == 0.0


# --- the scratch git dir ---------------------------------------------------------------------------------------------------------------


def test_select_lanes_since_reads_the_change_since_a_commit_and_leaves_the_refs_alone(repo: Path) -> None:
    pixi = preflight_toml(repo)
    lanes = preflight.list_preflight_lanes(pixi, invoking_env=INV)
    since = _git(repo, "rev-parse", "HEAD")
    _follow_up(repo, "docs/dreams/seed.txt")
    refs_before = _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")
    head_before = _git(repo, "rev-parse", "HEAD")

    from_base = preflight_ci.select_lanes(repo, lanes, pixi)
    since_commit = preflight_ci.select_lanes_since(repo, lanes, pixi, since)

    chosen = {lane.task for lane in lanes if since_commit.is_selected(lane)}
    assert chosen == {"dream", "gamma", "prove"}, "the dream path changed since; the rest has no rule that fires"
    assert since_commit.changed_paths == ("docs/dreams/seed.txt",)
    assert {lane.task for lane in lanes if from_base.is_selected(lane)} == set(LANES), "origin/main is still commit 0"
    assert _git(repo, "for-each-ref", "--format=%(refname) %(objectname)") == refs_before
    assert _git(repo, "rev-parse", "HEAD") == head_before
    assert _git(repo, "status", "--porcelain") == ""

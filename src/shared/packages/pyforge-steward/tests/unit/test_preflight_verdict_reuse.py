"""Story 117.17 (STEWRD-CAP-154, STEWRD-CAP-175): a push reuses the green verdict its tree already has.

``run_preflight(reuse=True)`` starts no lane when the journal holds a run with verdict ``ok`` that recorded this same
clean tree, base and environment and in which every lane this run selects passed. Anything else runs the lanes: a
dirty or untracked file, another tree, another base, a lane the earlier run did not pass, a red run, the opt-out.
Each test builds its own git repository, so nothing here reads the checkout.

Story 117.58 (STEWRD-CAP-154): a push after a green run paid a second full run on 2026-12-17 (14:32Z) because its
environment digest differed. The digest takes in every ``PYFORGE_``, ``HERALD_`` and ``CI`` variable; the ones that steer
the hook or the runner reach no lane, so a run that differs in them alone is the same state, and the journal names the
inputs of the digest and the one that made a run miss. Those tests are at the end of this file.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import signal
import stat
import subprocess
import threading
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from pyforge.steward import preflight

INV = "pyforge-guild"
_NOOP_INSTALL = lambda _env: 0  # noqa: E731
LANES = {"alpha": "pytest a -q", "beta": "pytest b -q"}


@pytest.fixture(autouse=True)
def _one_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    # The suite itself runs inside a preflight lane, whose variables must not reach the digest under test unevenly.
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


def test_a_second_run_of_the_same_clean_tree_starts_no_lane(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"]
    first = [r for r in _journal(repo) if "lanes" in r][-1]
    assert first["tree"]["clean"] is True and first["tree"]["tree_sha"] == _git(repo, "rev-parse", "HEAD^{tree}")
    capsys.readouterr()

    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"], "the second run must start no lane"
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["verdict"] == "ok"
    assert reuse["reused_run_id"] == first["run_id"]
    assert reuse["lanes_covered"] == [f"alpha@{INV}", f"beta@{INV}"]
    assert "lanes" not in reuse, "a reuse record must never read as a run that judged lanes"
    err = capsys.readouterr().err
    assert first["run_id"] in err and f"{preflight.REUSE_ENV}=0" in err


def test_reuse_is_off_unless_the_caller_asks(repo: Path) -> None:
    runs = Runs()
    assert _run(repo, runs, reuse=False) == preflight.EXIT_OK
    assert _run(repo, runs, reuse=False) == preflight.EXIT_OK
    assert len(runs.started) == 4


@pytest.mark.parametrize("change", ["tracked-edit", "staged-edit", "untracked-file"])
def test_a_tree_that_is_not_clean_runs_its_lanes(repo: Path, change: str) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    if change == "untracked-file":
        (repo / "new.txt").write_text("x\n", encoding="utf-8")
    else:
        (repo / "tracked.txt").write_text("two\n", encoding="utf-8")
        if change == "staged-edit":
            _git(repo, "add", "tracked.txt")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    assert [r for r in _journal(repo) if "lanes" in r][-1]["tree"] is None, "a dirty tree journals no state to reuse"
    # ...and a third run cannot reuse the dirty run either.
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 6


def test_another_commit_runs_its_lanes(repo: Path) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    (repo / "tracked.txt").write_text("two\n", encoding="utf-8")
    _commit(repo, "second")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4


def test_a_base_that_moved_runs_its_lanes(repo: Path) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _git(repo, "rev-parse", "HEAD")
    (repo / "tracked.txt").write_text("two\n", encoding="utf-8")
    _commit(repo, "second")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    assert _run(repo, runs) == preflight.EXIT_OK  # green on the new tree against the new base
    assert len(runs.started) == 4
    _git(repo, "update-ref", "refs/remotes/origin/main", first)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 6, "the same tree against another base was never judged"


def test_a_red_run_is_never_reused(repo: Path) -> None:
    runs = Runs()
    runs.red = {"beta"}
    assert _run(repo, runs, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert runs.started.count("alpha") == 1 and runs.started.count("beta") == 2, (
        "a red run is never reused whole; the green lane may be skipped, the red lane reruns"
    )


def test_a_run_that_did_not_pass_every_selected_lane_is_not_enough(repo: Path) -> None:
    """A narrower earlier run (here: one lane of two) covers nothing wider; the wider run then covers the narrower."""
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    path = repo / preflight.JOURNAL_RELATIVE
    records = _journal(repo)
    for record in records:
        if "lanes" in record:
            record["lanes"] = [lane for lane in record["lanes"] if lane["task"] == "alpha"]
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4, "beta was not judged by the earlier run"

    state = preflight.tree_state(repo)
    one_lane = [preflight.Lane("alpha", INV)]
    assert preflight.reusable_run(path, state, one_lane) is not None, "a run of both lanes covers a run of one"


def test_a_reuse_record_is_never_the_proof_of_another_reuse(repo: Path) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert _run(repo, runs) == preflight.EXIT_OK  # reused
    path = repo / preflight.JOURNAL_RELATIVE
    only_reuse = [r for r in _journal(repo) if r.get("phase") == "reuse"]
    assert len(only_reuse) == 1
    path.write_text("\n".join(json.dumps(r) for r in only_reuse) + "\n", encoding="utf-8")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4, "with only a reuse record left, the lanes run"


def test_an_environment_variable_a_lane_can_read_is_part_of_the_state(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/somewhere/else.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    # Every pytest lane inherits PYTEST_ADDOPTS, and it can deselect tests: a run under other options is another state.
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4, "the same variables: the second run of this state is reused"
    monkeypatch.setenv("PYTEST_ADDOPTS", "--splits 2 --group 1")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 6
    # The scope and the opt-out choose which lanes run, not what a lane sees: they are not part of the state.
    before = preflight.tree_state(repo)
    monkeypatch.setenv(preflight.SCOPE_ENV, "touched")
    monkeypatch.setenv(preflight.REUSE_ENV, "1")
    assert preflight.tree_state(repo) == before


def test_a_tree_that_moves_while_the_lanes_run_journals_no_state(repo: Path) -> None:
    class Editing(Runs):
        def __call__(self, ctx: preflight.LaneRunContext) -> int:
            (repo / "tracked.txt").write_text("edited during the run\n", encoding="utf-8")
            return super().__call__(ctx)

    runs = Editing()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert [r for r in _journal(repo) if "lanes" in r][-1]["tree"] is None


def test_outside_a_git_checkout_nothing_is_reused(tmp_path: Path) -> None:
    plain = tmp_path / "plain"
    plain.mkdir()
    (plain / "pixi.toml").write_text(_pixi(LANES), encoding="utf-8")
    assert preflight.tree_state(plain) is None
    runs = Runs()
    assert _run(plain, runs) == preflight.EXIT_OK
    assert _run(plain, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    assert all(r["tree"] is None for r in _journal(plain) if "lanes" in r)


def test_the_opt_out_reads_zero_only(monkeypatch: pytest.MonkeyPatch) -> None:
    assert preflight.reuse_enabled() is True
    monkeypatch.setenv(preflight.REUSE_ENV, "0")
    assert preflight.reuse_enabled() is False
    monkeypatch.setenv(preflight.REUSE_ENV, " 0 ")
    assert preflight.reuse_enabled() is False
    monkeypatch.setenv(preflight.REUSE_ENV, "1")
    assert preflight.reuse_enabled() is True


def test_main_passes_the_opt_out_to_the_run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    seen: dict[str, object] = {}

    def fake_run(repo_root: Path, **kwargs: object) -> int:
        seen.update(kwargs)
        return preflight.EXIT_OK

    monkeypatch.setattr(preflight, "run_preflight", fake_run)
    monkeypatch.setenv("PIXI_PROJECT_ROOT", str(tmp_path))
    monkeypatch.setenv(preflight.SCOPE_ENV, "full")
    assert preflight.main([]) == preflight.EXIT_OK
    assert seen["reuse"] is True
    monkeypatch.setenv(preflight.REUSE_ENV, "0")
    assert preflight.main([]) == preflight.EXIT_OK
    assert seen["reuse"] is False


def test_another_commit_of_the_same_tree_runs_its_lanes(repo: Path) -> None:
    """Some detectors judge history (commit subjects, per-commit diffs): a reworded commit keeps the tree and is
    another state."""
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    tree = _git(repo, "rev-parse", "HEAD^{tree}")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--amend", "-m", "reworded")
    assert _git(repo, "rev-parse", "HEAD^{tree}") == tree
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4


def test_another_day_runs_its_lanes(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Some detectors judge a date (a flag past its clock): yesterday's green is not today's."""
    runs = Runs()
    monkeypatch.setattr(preflight, "_today", lambda: "2026-11-26")
    assert _run(repo, runs) == preflight.EXIT_OK
    monkeypatch.setattr(preflight, "_today", lambda: "2026-11-27")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4


def test_a_later_red_run_of_the_same_state_takes_the_green_back(repo: Path) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    runs.red = {"beta"}
    assert _run(repo, runs, reuse=False, keep_going=True) == preflight.EXIT_LANE_RED
    runs.red = set()
    started = len(runs.started)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == started + 1, "the newest word on this state was red, so the red lane reruns"
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == started + 1, "and that green run is reused again"


def test_a_green_run_older_than_the_limit_is_not_reused(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from datetime import UTC, datetime, timedelta

    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    state = preflight.tree_state(repo)
    lanes = [preflight.Lane("alpha", INV), preflight.Lane("beta", INV)]
    path = repo / preflight.JOURNAL_RELATIVE
    now = datetime.now(tz=UTC)
    assert preflight.reusable_run(path, state, lanes, now=now) is not None
    late = now + timedelta(seconds=preflight.REUSE_MAX_AGE_SECONDS + 120)
    assert preflight.reusable_run(path, state, lanes, now=late) is None
    # A record whose start cannot be read has no age and is never reused.
    records = _journal(repo)
    for record in records:
        record["started_at"] = "not a time"
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    assert preflight.reusable_run(path, state, lanes, now=now) is None
    monkeypatch.setattr(preflight, "REUSE_MAX_AGE_SECONDS", 1800.0)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4


def test_a_lane_that_another_lane_judges_in_full_is_covered_by_it(repo: Path) -> None:
    """A touched run's fast-core detectors each run inside detectors-ci: a green full run covers them, and only when
    the caller names that lane as their stand-in."""
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    state = preflight.tree_state(repo)
    path = repo / preflight.JOURNAL_RELATIVE
    wanted = [preflight.Lane("alpha", INV), preflight.Lane("spec-surface-check", INV)]
    assert preflight.reusable_run(path, state, wanted) is None
    stands_for = {("spec-surface-check", INV): ("beta", INV)}
    assert preflight.reusable_run(path, state, wanted, stands_for=stands_for) is not None
    assert preflight.reusable_run(path, state, wanted, stands_for={("spec-surface-check", INV): ("gone", INV)}) is None


def test_whether_a_github_token_is_set_is_part_of_the_state_and_its_value_is_not(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("GH_TOKEN", raising=False)
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    without = preflight.tree_state(repo)
    monkeypatch.setenv("GH_TOKEN", "one")
    with_one = preflight.tree_state(repo)
    monkeypatch.setenv("GH_TOKEN", "two")
    assert preflight.tree_state(repo) == with_one
    assert without is not None and with_one is not None and without.env_digest != with_one.env_digest
    assert "one" not in json.dumps(with_one.to_journal())


def test_a_reuse_record_lists_what_the_run_leaves_to_ci(repo: Path) -> None:
    from pyforge.steward import preflight_verify

    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert _run(repo, runs) == preflight.EXIT_OK
    path = repo / preflight.JOURNAL_RELATIVE
    records = _journal(repo)
    reuse = records[-1]
    assert reuse["phase"] == "reuse" and reuse["deferred"] == []
    # A touched run that reused a verdict still owes its deferred lanes: verify-deferred lists it.
    reuse["deferred"] = [{"lane": "left", "environment": INV, "reason": "CI arbitrates"}]
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    owed, warnings = preflight_verify.deferred_runs(path, None)
    assert [entry.lanes for entry in owed] == [f"left@{INV}"]
    assert warnings == []


# --- Story 117.58: the inputs of the environment digest -------------------------------------------------------------


@pytest.fixture
def _no_digest_inputs(monkeypatch: pytest.MonkeyPatch) -> None:
    """A run that sets none of the variables the digest reads, so a test names the ones it plants."""
    for name in list(os.environ):
        if name.startswith(preflight._REUSE_ENV_PREFIXES) or name in ("GH_TOKEN", "GITHUB_TOKEN"):  # noqa: SLF001
            monkeypatch.delenv(name, raising=False)


def _judged(repo: Path) -> list[dict]:
    """The journal's runs that judged lanes (a reuse record carries none)."""
    return [record for record in _journal(repo) if "lanes" in record]


# The variables the hook and the runner steer by; none of them reaches a lane's command.
STEERING = {
    "PYFORGE_PREFLIGHT_PRESERVE_TAGS_PROOF": "1",  # set around a preserve-tag push, which the hook skips
    "PYFORGE_PREFLIGHT_RUN_ID": "a-run-that-is-not-this-one",  # every lane's own environment gets this run's id
    "PYFORGE_PREFLIGHT_SKIP": "0",
    "PYFORGE_PREFLIGHT_SKIP_REASON": "a reason",
    preflight.SCOPE_ENV: "full",
    preflight.REUSE_ENV: "1",
}


@pytest.mark.usefixtures("_no_digest_inputs")
def test_two_runs_that_differ_only_in_an_input_no_lane_reads_share_a_verdict(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _judged(repo)[-1]
    assert sorted(runs.started) == ["alpha", "beta"]

    for name, value in STEERING.items():
        monkeypatch.setenv(name, value)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"], "the second run must start no lane"
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["reused_run_id"] == first["run_id"]


@pytest.mark.usefixtures("_no_digest_inputs")
def test_naming_main_as_the_base_reuses_a_run_that_left_the_base_unset(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Steward 117.58 x 71.15: the base's commit is already in the key and no lane sees PYFORGE_PREFLIGHT_BASE (71.15
    strips it from every lane), so `PYFORGE_PREFLIGHT_BASE=main` against unset is the same state, never a miss."""
    runs = Runs()
    monkeypatch.delenv("PYFORGE_PREFLIGHT_BASE", raising=False)
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _judged(repo)[-1]

    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", "main")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert sorted(runs.started) == ["alpha", "beta"], "the second run must start no lane"
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["reused_run_id"] == first["run_id"]
    assert "PYFORGE_PREFLIGHT_BASE" not in preflight.reuse_env_inputs()


@pytest.mark.usefixtures("_no_digest_inputs")
@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("PYFORGE_FLAGS_PATH", "/somewhere/else.json"),
        ("HERALD_REPO_ROOT", "/another/checkout"),
        ("CI", "true"),
        ("PYTEST_ADDOPTS", "--splits 2 --group 1"),
        ("PYFORGE_ENVIRONMENT", "staging"),
    ],
)
def test_a_real_difference_in_an_input_a_lane_can_read_still_forces_a_run(
    repo: Path, monkeypatch: pytest.MonkeyPatch, name: str, value: str
) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    monkeypatch.setenv(name, value)
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4, f"a run under another {name} was never judged"
    assert _journal(repo)[-1].get("phase") != "reuse"


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_miss_names_the_differing_input_in_the_journal(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    runs = Runs()
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    monkeypatch.setenv("PYTEST_ADDOPTS", "-x")
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _judged(repo)[-1]
    assert "reuse_miss" not in first, "the first run on a tree has no earlier run to miss"
    capsys.readouterr()

    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    monkeypatch.setenv("HERALD_REPO_ROOT", "/added")
    monkeypatch.delenv("PYTEST_ADDOPTS")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    second = _judged(repo)[-1]
    miss = second["reuse_miss"]
    assert miss["against_run_id"] == first["run_id"]
    assert set(miss["differing_inputs"]) == {"PYFORGE_FLAGS_PATH", "HERALD_REPO_ROOT", "PYTEST_ADDOPTS"}
    assert miss["differing_inputs"]["HERALD_REPO_ROOT"]["earlier"] == "absent"
    assert miss["differing_inputs"]["PYTEST_ADDOPTS"]["now"] == "absent"
    assert (
        miss["differing_inputs"]["PYFORGE_FLAGS_PATH"]["earlier"]
        != miss["differing_inputs"]["PYFORGE_FLAGS_PATH"]["now"]
    )
    err = capsys.readouterr().err
    assert "PYFORGE_FLAGS_PATH" in err and first["run_id"] in err


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_miss_for_another_reason_names_no_input(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A new commit is a miss too, and not one the environment explains: the record carries no ``reuse_miss``."""
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    (repo / "tracked.txt").write_text("two\n", encoding="utf-8")
    _commit(repo, "second")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    assert "reuse_miss" not in _judged(repo)[-1]


@pytest.mark.usefixtures("_no_digest_inputs")
def test_every_run_names_the_inputs_of_its_digest_by_name_and_hash(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    monkeypatch.setenv("GH_TOKEN", "a-token-value")
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    record = _judged(repo)[-1]
    inputs = record["env_inputs"]
    assert set(inputs) == {"PYFORGE_FLAGS_PATH", "GH_TOKEN", "GITHUB_TOKEN"}
    assert inputs["GH_TOKEN"] == "set" and inputs["GITHUB_TOKEN"] == "unset"
    assert inputs["PYFORGE_FLAGS_PATH"] not in ("/one.json", "")
    text = json.dumps(record)
    assert "/one.json" not in text and "a-token-value" not in text, "a value is journaled as a hash, never itself"
    # The reuse record names them too, and they are the inputs the journaled digest is made of.
    assert _run(repo, runs) == preflight.EXIT_OK
    reuse = _journal(repo)[-1]
    assert reuse["phase"] == "reuse" and reuse["env_inputs"] == inputs
    assert preflight.reuse_env_inputs() == inputs


@pytest.mark.usefixtures("_no_digest_inputs")
def test_the_journaled_inputs_leave_out_what_the_digest_leaves_out(monkeypatch: pytest.MonkeyPatch) -> None:
    before = preflight.reuse_env_inputs()
    for name, value in STEERING.items():
        monkeypatch.setenv(name, value)
    assert preflight.reuse_env_inputs() == before
    assert not set(STEERING) & set(before)


@pytest.mark.usefixtures("_no_digest_inputs")
def test_the_digest_is_a_function_of_the_inputs_the_journal_names(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    before = preflight._reuse_env_digest(repo)  # noqa: SLF001
    inputs_before = preflight.reuse_env_inputs()
    monkeypatch.setenv("HERALD_REPO_ROOT", "/x")
    assert preflight._reuse_env_digest(repo) != before  # noqa: SLF001
    assert preflight.reuse_env_inputs() != inputs_before
    monkeypatch.delenv("HERALD_REPO_ROOT")
    assert preflight._reuse_env_digest(repo) == before  # noqa: SLF001
    assert preflight.reuse_env_inputs() == inputs_before


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_run_journaled_before_the_inputs_were_recorded_still_gets_its_miss_named_without_inputs(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    path = repo / preflight.JOURNAL_RELATIVE
    records = _journal(repo)
    for record in records:
        record.pop("env_inputs", None)
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    miss = _judged(repo)[-1]["reuse_miss"]
    assert miss["against_run_id"] == [r for r in records if "lanes" in r][-1]["run_id"]
    assert miss["differing_inputs"] is None


# Names that may hold a secret: the journal says whether such an input is set, never a hash of its value, because a hash
# of a low-entropy value (a placeholder token, a dev password) is recovered by a dictionary.
SECRET_LIKE = {
    "HERALD_TOKEN": "operator:x",
    "HERALD_WEBHOOK_SECRET": "whsec-9f3a",
    "PYFORGE_ASSERTION_PRIVATE_KEY": "pem-body-7c1d",
    "PYFORGE_SYNTHETIC_KEY": "synthetic-4b2e",
    "HERALD_DESIGN_CREDENTIALS": "user:pw-5d8a",
    "PYFORGE_ATLAS_BASILISK_TOKEN": "basilisk-1e6f",
    "CI_JOB_TOKEN": "ci-token",
    "CI_REGISTRY_PASSWORD": "hunter2",
    "PYFORGE_DB_PASSWD": "dbpass-8a0c",
    "PYFORGE_AUTH_HEADER": "Bearer x",
    "PYFORGE_basilisk_Token": "mixed-case",
}


@pytest.mark.usefixtures("_no_digest_inputs")
@pytest.mark.parametrize(("name", "value"), sorted(SECRET_LIKE.items()))
def test_a_secret_like_input_is_journaled_as_set_never_as_a_hash_of_its_value(
    repo: Path, monkeypatch: pytest.MonkeyPatch, name: str, value: str
) -> None:
    monkeypatch.setenv(name, value)
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    assert _run(repo, runs) == preflight.EXIT_OK  # reused: the reuse record names the inputs too
    records = _journal(repo)
    named = [record["env_inputs"] for record in records if "env_inputs" in record]
    assert len(named) == 2
    for inputs in named:
        assert inputs[name] == "set"
        assert not re.fullmatch("[0-9a-f]{16}", inputs[name])
    text = json.dumps(records)
    assert value not in text
    assert hashlib.sha256(f"{name}={value}".encode()).hexdigest()[:16] not in text, "a dictionary would recover it"
    assert preflight.reuse_env_inputs()[name] == "set"


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_name_that_holds_no_secret_still_journals_its_hash(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    monkeypatch.setenv("HERALD_REPO_ROOT", "/two")
    inputs = preflight.reuse_env_inputs()
    for name, value in (("PYFORGE_FLAGS_PATH", "/one.json"), ("HERALD_REPO_ROOT", "/two")):
        assert inputs[name] == hashlib.sha256(f"{name}={value}".encode()).hexdigest()[:16]


SALT = Path(".steward") / "preflight-digest.salt"


def _old_form(pairs: list) -> str:
    return hashlib.sha256(json.dumps(pairs).encode("utf-8")).hexdigest()[:16]


@pytest.mark.usefixtures("_no_digest_inputs")
def test_the_digest_keeps_its_old_form_while_no_input_is_secret_like(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The keyed form is for secret-like names only: with none set, the digest is the hash it always was, so records
    journaled before this Story still compare, and no salt file is made."""
    state = preflight.tree_state(repo)
    assert state is not None and state.env_digest == "612827cfbdce973f"
    monkeypatch.setenv("GH_TOKEN", "tok")
    state = preflight.tree_state(repo)
    assert state is not None and state.env_digest == "519c6649006bcf44"
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    state = preflight.tree_state(repo)
    pairs = [["PYFORGE_FLAGS_PATH", "/one.json"], ["GH_TOKEN", True], ["GITHUB_TOKEN", False]]
    assert state is not None and state.env_digest == _old_form(pairs)
    assert not (repo / SALT).exists(), "no secret-like input is set, so nothing needs a salt"


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_secret_like_value_is_keyed_in_the_digest_and_a_changed_one_still_changes_it(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    pairs = [["HERALD_TOKEN", "operator:x"], ["GH_TOKEN", False], ["GITHUB_TOKEN", False]]
    state = preflight.tree_state(repo)
    assert state is not None and state.env_digest != _old_form(pairs), "the raw value must not be what is hashed"
    again = preflight.tree_state(repo)
    assert again is not None and again.env_digest == state.env_digest
    monkeypatch.setenv("HERALD_TOKEN", "operator:y")
    other = preflight.tree_state(repo)
    assert other is not None and other.env_digest != state.env_digest, "another secret is another state"


def _digest_of(items: list) -> str:
    return _old_form(items)


@pytest.mark.usefixtures("_no_digest_inputs")
def test_the_journaled_digest_of_a_low_entropy_secret_cannot_be_rebuilt_without_the_salt(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The journal names the inputs and holds the digest of their values. An attacker rebuilds the list from
    ``env_inputs`` and tries a dictionary for the secret-like input: without the salt file, no guess matches."""
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    runs = Runs()
    assert _run(repo, runs) == preflight.EXIT_OK
    record = _judged(repo)[-1]
    journaled = record["tree"]["env_digest"]
    assert set(record["env_inputs"]) == {"HERALD_TOKEN", "PYFORGE_FLAGS_PATH", "GH_TOKEN", "GITHUB_TOKEN"}
    dictionary = [f"word{i}" for i in range(99)] + ["operator:x"]
    assert len(dictionary) == 100

    def rebuilt(guess_for_secret) -> str:  # noqa: ANN001
        items: list = []
        for name in sorted(n for n in record["env_inputs"] if n not in ("GH_TOKEN", "GITHUB_TOKEN")):
            # The attacker is given the non-secret value outright, the most the journal's hashes could ever give.
            items.append([name, guess_for_secret(name) if name == "HERALD_TOKEN" else "/one.json"])
        items += [["GH_TOKEN", False], ["GITHUB_TOKEN", False]]
        return _digest_of(items)

    unsalted = (
        lambda guess: guess,  # noqa: E731
        lambda guess: "hmac:" + hmac.new(b"", f"HERALD_TOKEN={guess}".encode(), hashlib.sha256).hexdigest()[:32],
        lambda guess: "hmac:" + hashlib.sha256(f"HERALD_TOKEN={guess}".encode()).hexdigest()[:32],
    )
    found = [
        guess
        for guess in dictionary
        for form in unsalted
        if rebuilt(lambda _name, guess=guess, form=form: form(guess)) == journaled
    ]
    assert found == [], "a dictionary recovers the secret from the journal"

    # The attack is built right: with the salt (which only the checkout holds) the same list reproduces the digest.
    salt = (repo / SALT).read_bytes()
    keyed = lambda guess: "hmac:" + hmac.new(salt, f"HERALD_TOKEN={guess}".encode(), hashlib.sha256).hexdigest()[:32]  # noqa: E731
    assert rebuilt(lambda _name: keyed("operator:x")) == journaled
    assert "operator:x" not in json.dumps(_journal(repo))


@pytest.mark.usefixtures("_no_digest_inputs")
def test_the_digest_salt_is_a_private_file_made_on_first_use_and_reused(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    first = preflight.tree_state(repo)
    path = repo / SALT
    assert path.is_file() and len(path.read_bytes()) == 32
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    salt = path.read_bytes()
    second = preflight.tree_state(repo)
    assert path.read_bytes() == salt and second == first, "the salt is reused, not remade"
    assert [p.name for p in path.parent.iterdir()] == [path.name], "no temporary file is left beside it"
    path.unlink()
    third = preflight.tree_state(repo)
    assert third is not None and first is not None and third.env_digest != first.env_digest
    assert path.read_bytes() != salt, "a lost salt is made again, and no digest of the old one is reproduced"


@pytest.mark.usefixtures("_no_digest_inputs")
def test_an_unwritable_salt_location_never_gives_a_digest_another_process_can_match(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (repo / ".steward").write_text("a file where the folder should be\n", encoding="utf-8")
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    first = preflight.tree_state(repo)
    assert first is not None and preflight.tree_state(repo) == first, "stable inside one process"
    monkeypatch.setattr(preflight, "_EPHEMERAL_SALTS", {})
    other = preflight.tree_state(repo)
    assert other is not None and other.env_digest != first.env_digest, "and never the same in another"


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_changed_secret_like_value_forces_a_run_and_the_miss_says_it_may_differ(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    runs = Runs()
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _judged(repo)[-1]
    capsys.readouterr()
    monkeypatch.setenv("HERALD_TOKEN", "operator:y")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4, "another token value is another state"
    miss = _judged(repo)[-1]["reuse_miss"]
    assert miss["against_run_id"] == first["run_id"]
    assert miss["differing_inputs"] == {}, "set in both runs: nothing the journal holds tells them apart"
    assert miss["values_not_journaled"] == ["HERALD_TOKEN"]
    err = capsys.readouterr().err
    assert "a secret-like input may differ" in err and "HERALD_TOKEN" in err
    assert "operator" not in err and "operator" not in json.dumps(_journal(repo))


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_named_difference_and_a_hidden_one_are_both_said(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    runs = Runs()
    monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    monkeypatch.setenv("GH_TOKEN", "one")
    assert _run(repo, runs) == preflight.EXIT_OK
    capsys.readouterr()
    monkeypatch.setenv("HERALD_TOKEN", "operator:y")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    monkeypatch.delenv("GH_TOKEN")
    assert _run(repo, runs) == preflight.EXIT_OK
    miss = _judged(repo)[-1]["reuse_miss"]
    assert set(miss["differing_inputs"]) == {"GH_TOKEN", "PYFORGE_FLAGS_PATH"}
    assert miss["differing_inputs"]["GH_TOKEN"] == {"earlier": "set", "now": "unset"}
    assert miss["values_not_journaled"] == ["HERALD_TOKEN"], "a token's presence is named, never listed as hidden"
    err = capsys.readouterr().err
    assert "GH_TOKEN differs" in err and "PYFORGE_FLAGS_PATH differs" in err and "a secret-like input may differ" in err


# A miss is named only when the environment alone is the reason: an earlier run that covers fewer lanes, ended outside the
# window or was red says nothing about the environment, and the run records no ``reuse_miss``.


def _rewrite_journal(repo: Path, change) -> None:  # noqa: ANN001
    path = repo / preflight.JOURNAL_RELATIVE
    records = _journal(repo)
    for record in records:
        if "lanes" in record:
            change(record)
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")


@pytest.mark.usefixtures("_no_digest_inputs")
@pytest.mark.parametrize("why", ["fewer-lanes", "outside-the-window", "red-run"])
def test_a_run_that_is_no_candidate_for_reuse_is_not_named_as_a_miss(
    repo: Path, monkeypatch: pytest.MonkeyPatch, why: str
) -> None:
    runs = Runs()
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    assert _run(repo, runs) == preflight.EXIT_OK

    def change(record: dict) -> None:
        if why == "fewer-lanes":
            record["lanes"] = [lane for lane in record["lanes"] if lane["task"] == "alpha"]
        elif why == "outside-the-window":
            long_ago = datetime.now(tz=UTC) - timedelta(seconds=preflight.REUSE_MAX_AGE_SECONDS + 600)
            record["started_at"] = long_ago.isoformat()
        else:
            record["verdict"] = "red"

    _rewrite_journal(repo, change)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    assert len(runs.started) == 4
    assert "reuse_miss" not in _judged(repo)[-1]


@pytest.mark.usefixtures("_no_digest_inputs")
def test_a_token_whose_presence_is_all_that_counts_is_never_listed_as_hidden(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """``GH_TOKEN`` is secret-like by name, but the digest reads only whether it is set: a run whose token has another
    value is the same state, and the token is no candidate for a difference the journal cannot see."""
    runs = Runs()
    monkeypatch.setenv("GH_TOKEN", "one")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    monkeypatch.setenv("GH_TOKEN", "another-value")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    miss = _judged(repo)[-1]["reuse_miss"]
    assert set(miss["differing_inputs"]) == {"PYFORGE_FLAGS_PATH"}
    assert miss["values_not_journaled"] == []


@pytest.mark.usefixtures("_no_digest_inputs")
@pytest.mark.parametrize("direction", ["set-then-absent", "absent-then-set"])
def test_a_secret_like_input_that_appears_or_goes_is_named_and_not_listed_as_hidden(
    repo: Path, monkeypatch: pytest.MonkeyPatch, direction: str
) -> None:
    runs = Runs()
    if direction == "set-then-absent":
        monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    assert _run(repo, runs) == preflight.EXIT_OK
    if direction == "set-then-absent":
        monkeypatch.delenv("HERALD_TOKEN")
    else:
        monkeypatch.setenv("HERALD_TOKEN", "operator:x")
    assert _run(repo, runs) == preflight.EXIT_OK
    miss = _judged(repo)[-1]["reuse_miss"]
    earlier, now = ("set", "absent") if direction == "set-then-absent" else ("absent", "set")
    assert miss["differing_inputs"] == {"HERALD_TOKEN": {"earlier": earlier, "now": now}}
    assert miss["values_not_journaled"] == [], "it is set in one run only: the journal shows the difference"


class Interrupting(Runs):
    """A lane that runs the SIGINT handler the run installed, as a real signal would, without sending one."""

    def __call__(self, ctx: preflight.LaneRunContext) -> int:
        super().__call__(ctx)
        handler = signal.getsignal(signal.SIGINT)
        assert callable(handler), "the run installs its own SIGINT handler"
        handler(signal.SIGINT, None)
        return 0


@pytest.mark.usefixtures("_no_digest_inputs")
def test_an_interrupted_run_journals_its_inputs_and_the_miss_it_met(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    runs = Runs()
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/one.json")
    assert _run(repo, runs) == preflight.EXIT_OK
    first = _judged(repo)[-1]
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", "/two.json")
    capsys.readouterr()
    assert _run(repo, Interrupting()) == preflight.EXIT_INTERRUPT
    interrupted = _judged(repo)[-1]
    assert interrupted["verdict"] == "interrupted"
    assert interrupted["env_inputs"] == preflight.reuse_env_inputs()
    assert interrupted["reuse_miss"]["against_run_id"] == first["run_id"]
    assert set(interrupted["reuse_miss"]["differing_inputs"]) == {"PYFORGE_FLAGS_PATH"}


@pytest.mark.usefixtures("_no_digest_inputs")
def test_an_interrupted_run_with_no_miss_journals_its_inputs_and_no_miss(repo: Path) -> None:
    assert _run(repo, Interrupting()) == preflight.EXIT_INTERRUPT
    interrupted = _judged(repo)[-1]
    assert interrupted["verdict"] == "interrupted"
    assert interrupted["env_inputs"] == preflight.reuse_env_inputs()
    assert "reuse_miss" not in interrupted

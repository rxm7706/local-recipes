"""steward Story 156.2 (spec-pyforge-steward CAP-159, amended 2026-11-29; ruling D3): a full green preflight posts its
receipt, the commit status ``pyforge/preflight-full`` on the exact HEAD it ran.

``gh`` is a fake that records every call and answers by the API path; the clock is fake, so the waiter's polling runs
instantly. The receipts directory is under ``tmp_path``. Nothing here talks to GitHub.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pytest

from pyforge.steward import preflight, preflight_receipt
from pyforge.steward.preflight_verify import PreflightDuty

SHA = "0123456789abcdef0123456789abcdef01234567"
RUN = "3f2b8c4e-9d1a-4c6b-8e7f-0a1b2c3d4e5f"


class FakeGh:
    """Answers ``gh api`` calls: ``commits/<sha>`` 404/422 until ``pushed_after`` polls, a status POST with ``post``."""

    def __init__(self, *, pushed_after: int = 0, post: int = 0) -> None:
        self.calls: list[list[str]] = []
        self.pushed_after = pushed_after
        self.post = post

    def __call__(self, argv: list[str]) -> tuple[int, str]:
        self.calls.append(argv)
        joined = " ".join(argv)
        if "/commits/" in joined:
            polls = sum(1 for call in self.calls if "/commits/" in " ".join(call))
            return (0, "{}") if polls > self.pushed_after else (1, "HTTP 422: No commit found for SHA")
        if "/statuses/" in joined:
            return self.post, "{}"
        return 1, "unexpected call"

    def posts(self) -> list[list[str]]:
        return [call for call in self.calls if "/statuses/" in " ".join(call)]


class FakeClock:
    def __init__(self) -> None:
        self.now = 1000.0

    def time(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.now += seconds


def _deps(tmp_path: Path, gh: FakeGh, spawned: list[list[str]] | None = None) -> preflight_receipt.ReceiptDeps:
    clock = FakeClock()
    return preflight_receipt.ReceiptDeps(
        receipts=tmp_path / "receipts",
        gh=gh,
        clock=clock.time,
        sleep=clock.sleep,
        spawn=(spawned.append if spawned is not None else lambda argv: None),
    )


def test_receipt_posts_once_on_the_exact_head_when_it_is_on_origin(tmp_path: Path) -> None:
    gh = FakeGh(pushed_after=0)
    deps = _deps(tmp_path, gh)

    outcome = preflight_receipt.on_green_full_run(deps, SHA, run_id=RUN, repo_root=tmp_path, lanes=42)

    assert outcome == "posted"
    (post,) = gh.posts()
    assert f"repos/rxm7706/local-recipes/statuses/{SHA}" in post
    assert "state=success" in post and "context=pyforge/preflight-full" in post
    assert any(arg.endswith(" lanes 42 reused 0 proved 0 unjudged 0") for arg in post)
    recorded = json.loads((tmp_path / "receipts" / f"{SHA}.json").read_text(encoding="utf-8"))
    assert recorded["sha"] == SHA and recorded["lanes"] == 42 and recorded["posted"] is True


def test_receipt_hands_a_head_not_yet_on_origin_to_a_detached_waiter(tmp_path: Path) -> None:
    gh = FakeGh(pushed_after=10)
    spawned: list[list[str]] = []
    deps = _deps(tmp_path, gh, spawned)

    outcome = preflight_receipt.on_green_full_run(deps, SHA, run_id=RUN, repo_root=tmp_path, lanes=7)

    assert outcome == "waiting"
    assert gh.posts() == []
    (argv,) = spawned
    assert argv[-7:-1] == ["preflight", "receipt", "post", "--sha", SHA, "--wait"]
    assert int(argv[-1]) > 0
    assert (tmp_path / "receipts" / f"{SHA}.json").is_file()


def test_receipt_waiter_posts_once_after_the_push_lands(tmp_path: Path) -> None:
    gh = FakeGh(pushed_after=3)
    deps = _deps(tmp_path, gh)
    preflight_receipt.record(deps, SHA, run_id=RUN, repo_root=_run_worktree(tmp_path, SHA), lanes=7)

    code = preflight_receipt.post_recorded(deps, SHA, wait_s=600)

    assert code == preflight_receipt.EXIT_POSTED
    assert len(gh.posts()) == 1
    assert sum(1 for call in gh.calls if "/commits/" in " ".join(call)) == 4


def test_receipt_waiter_writes_a_timeout_and_posts_nothing_past_its_bound(tmp_path: Path) -> None:
    gh = FakeGh(pushed_after=10_000)
    deps = _deps(tmp_path, gh)
    preflight_receipt.record(deps, SHA, run_id=RUN, repo_root=_run_worktree(tmp_path, SHA), lanes=7)

    code = preflight_receipt.post_recorded(deps, SHA, wait_s=120)

    assert code == preflight_receipt.EXIT_NOT_POSTED
    assert gh.posts() == []
    assert (tmp_path / "receipts" / f"{SHA}.timeout").is_file()


def test_receipt_post_refuses_a_sha_no_green_full_run_recorded(tmp_path: Path) -> None:
    gh = FakeGh()

    code = preflight_receipt.post_recorded(_deps(tmp_path, gh), SHA, wait_s=0)

    assert code == preflight_receipt.EXIT_NO_RECEIPT
    assert gh.calls == []


def test_receipt_failed_post_is_a_warning_and_never_raises(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    gh = FakeGh(pushed_after=0, post=1)

    outcome = preflight_receipt.on_green_full_run(_deps(tmp_path, gh), SHA, run_id=RUN, repo_root=tmp_path, lanes=3)

    assert outcome == "post-failed"
    assert "warning" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("scope", "code", "porcelain", "environ", "reason"),
    [
        (preflight.SCOPE_TOUCHED, 0, "", {}, "touched"),
        (preflight.SCOPE_FULL, 1, "", {}, "red"),
        (preflight.SCOPE_FULL, 0, " M x.py\n", {}, "dirty"),
        (preflight.SCOPE_FULL, 0, "", {"PYFORGE_PREFLIGHT_SKIP": "1"}, "skip"),
    ],
)
def test_receipt_is_never_posted_for_a_touched_red_dirty_or_skipped_run(
    scope: str, code: int, porcelain: str, environ: dict[str, str], reason: str
) -> None:
    why = preflight_receipt.why_not(scope=scope, exit_code=code, porcelain=porcelain, environ=environ)

    assert why is not None and reason in why


def test_receipt_is_due_for_a_full_green_run_on_a_clean_tree() -> None:
    assert preflight_receipt.why_not(scope=preflight.SCOPE_FULL, exit_code=0, porcelain="", environ={}) is None


def test_receipt_main_posts_after_a_full_green_run_and_not_after_a_touched_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: list[tuple[str, int]] = []
    monkeypatch.setattr(preflight, "run_preflight", lambda *a, **k: 0)
    monkeypatch.setattr(preflight_receipt, "after_run", lambda root, scope, code: seen.append((scope, code)) or None)
    monkeypatch.setenv("PIXI_PROJECT_ROOT", str(tmp_path))
    for scope in (preflight.SCOPE_FULL, preflight.SCOPE_TOUCHED):
        monkeypatch.setenv(preflight.SCOPE_ENV, scope)
        assert preflight.main([]) == 0

    assert seen == [(preflight.SCOPE_FULL, 0), (preflight.SCOPE_TOUCHED, 0)]


def test_receipt_post_is_a_verb_of_the_preflight_duty(tmp_path: Path) -> None:
    deps = _deps(tmp_path, FakeGh())
    ns = argparse.Namespace(preflight_verb="receipt", receipt_verb="post", sha=SHA, wait=0, _receipt_deps=deps)

    result = PreflightDuty().run(ns)

    assert result.ok is False
    assert result.details["exit_code"] == preflight_receipt.EXIT_NO_RECEIPT
    assert "no green full run" in result.summary


def test_receipt_post_is_on_the_parser() -> None:
    from pyforge.steward.cli import build_parser

    ns = build_parser().parse_args(["preflight", "receipt", "post", "--sha", SHA, "--wait", "60"])

    assert (ns.preflight_verb, ns.receipt_verb, ns.sha, ns.wait) == ("receipt", "post", SHA, 60)


# --- after_run, the journal and the default adapters --------------------------------------------------------------


def _git_repo(tmp_path: Path) -> tuple[Path, str]:
    import subprocess

    repo = tmp_path / "repo"
    repo.mkdir()
    for args in (
        ["init", "-q", "--initial-branch=main"],
        ["config", "user.email", "t@example.com"],
        ["config", "user.name", "T"],
        ["config", "commit.gpgsign", "false"],
        ["config", "core.hooksPath", "/dev/null"],
    ):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
    (repo / ".gitignore").write_text(".steward/\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", "seed"], cwd=repo, check=True, capture_output=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, check=True, capture_output=True, text=True)
    return repo, head.stdout.strip()


def _journal(repo: Path, *records: dict[str, object]) -> None:
    path = repo / preflight.JOURNAL_RELATIVE
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["not json", *(json.dumps(r) for r in records)]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


_PROVE_ROWS_LANE = {"task": "preflight-prove-rows", "environment": "pyforge-guild", "status": "ok"}


def _green(head: str, **extra: object) -> dict[str, object]:
    return {"head_sha": head, "verdict": "ok", "mode": preflight.SCOPE_FULL, "tree": {"head": head}, "run_id": "run-1",
            "lanes": [{"task": "a"}, _PROVE_ROWS_LANE], **extra}  # fmt: skip


def _prove_rows_report(repo: Path, run_id: str, rows: int = 2, not_judged: int = 3, exit_code: int = 0) -> None:
    path = repo / ".steward" / "preflight" / "prove-rows" / f"{run_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    report = {"rows": [{"row": f"DW-x-{n}"} for n in range(rows)], "not_judged": not_judged, "exit_code": exit_code}
    path.write_text(json.dumps(report), encoding="utf-8")


def test_receipt_after_run_posts_for_the_journal_s_green_full_run_on_head(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, {"phase": "install", "verdict": "ok"}, _green(head))
    _prove_rows_report(repo, "run-1")
    gh = FakeGh(pushed_after=0)

    outcome = preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, _deps(tmp_path, gh))

    assert outcome == "posted"
    (post,) = gh.posts()
    assert f"repos/rxm7706/local-recipes/statuses/{head}" in post and any(" lanes 2 " in a for a in post)


@pytest.mark.parametrize(
    "record",
    [
        {"verdict": "red"},
        {"mode": preflight.SCOPE_TOUCHED},
        {"tree": None},
        {"head_sha": "f" * 40},
    ],
    ids=["red", "touched", "tree-moved", "other-head"],
)
def test_receipt_after_run_posts_nothing_unless_the_journal_s_last_run_is_this_green_full_head(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, record: dict[str, object]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, {**_green(head), **record})
    gh = FakeGh(pushed_after=0)

    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, _deps(tmp_path, gh)) is None
    assert gh.calls == []


def test_receipt_after_run_posts_nothing_for_a_dirty_tree_or_a_missing_journal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    gh = FakeGh(pushed_after=0)

    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, _deps(tmp_path, gh)) is None  # no journal
    _journal(repo, _green(head))
    (repo / "dirty.txt").write_text("x", encoding="utf-8")
    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, _deps(tmp_path, gh)) is None
    assert gh.calls == []


def test_receipt_after_run_never_raises(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    # Story 117.49 (AC9): a lane run under PYFORGE_PREFLIGHT_SKIP=1 would inherit it, and `after_run` would return
    # before the failing `gh` this test needs; its siblings clear it, and so does this.
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)

    class Boom:
        def __call__(self, argv: list[str]) -> tuple[int, str]:
            raise RuntimeError("gh exploded")

    repo, head = _git_repo(tmp_path)
    _journal(repo, _green(head))
    _prove_rows_report(repo, "run-1")
    deps = preflight_receipt.ReceiptDeps(receipts=tmp_path / "r", gh=Boom(), spawn=lambda argv: None)

    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, deps) is None
    assert "warning" in capsys.readouterr().err


def test_receipt_default_adapters_go_through_pyforge_core_process(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from pyforge.core.process import ProcessError, ProcessResult

    calls: dict[str, object] = {}

    class FakeProcess:
        def run(self, argv, *, cwd, timeout_s=None, env=None, inherit_stdio=False):
            calls["run"] = list(argv)
            if argv[1:2] == ["fail"]:
                raise ProcessError("no gh")
            return ProcessResult(returncode=0, stdout="ok", stderr="")

        def spawn_detached(self, argv, *, cwd, log_path):
            calls["spawn"] = (list(argv), log_path)
            return 4242

    monkeypatch.setattr(preflight_receipt, "PosixProcess", FakeProcess)
    monkeypatch.setenv("HOME", str(tmp_path))

    assert preflight_receipt._default_gh(["api", "x"]) == (0, "ok")
    assert calls["run"] == ["gh", "api", "x"]
    assert preflight_receipt._default_gh(["fail"])[0] == 127
    preflight_receipt._default_spawn(["python", "-m", "pyforge.steward"])
    argv, log = calls["spawn"]
    assert argv[-1] == "pyforge.steward" and log == tmp_path / preflight_receipt.RECEIPTS_RELATIVE / "waiter.log"


# --- Story 157.2 (ruling D35): no receipt unless the full run proved the branch's fixed rows ---------------------


def _after_run_guarded(
    repo: Path, deps: preflight_receipt.ReceiptDeps, capsys: pytest.CaptureFixture[str]
) -> str | None:
    """``after_run``, asserting first that its catch-all printed no crash (``crash: <the exception line>``, D49)."""
    outcome = preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, deps)
    err = capsys.readouterr().err
    crashed = [line for line in err.splitlines() if "receipt was not handled: " in line]
    assert not crashed, f"crash: {crashed[0].split('receipt was not handled: ', 1)[1]}"
    return outcome


def test_receipt_after_run_records_the_proved_rows_and_the_not_judged_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, _green(head))
    _prove_rows_report(repo, "run-1", rows=2, not_judged=3)
    deps = _deps(tmp_path, FakeGh(pushed_after=0))

    assert _after_run_guarded(repo, deps, capsys) == "posted"
    receipt = json.loads((tmp_path / "receipts" / f"{head}.json").read_text(encoding="utf-8"))
    assert (receipt["proved"], receipt["unjudged"]) == (2, 3)


@pytest.mark.parametrize(
    ("lanes", "report"),
    [
        pytest.param([{"task": "a", "status": "ok"}], True, id="lane-absent"),
        pytest.param([{**_PROVE_ROWS_LANE, "status": "red"}], True, id="lane-red"),
        pytest.param([_PROVE_ROWS_LANE], False, id="report-missing"),
    ],
)
def test_receipt_after_run_posts_nothing_without_the_prove_rows_lane_green_and_its_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], lanes: list, report: bool
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, _green(head, lanes=lanes))
    if report:
        _prove_rows_report(repo, "run-1")
    gh = FakeGh(pushed_after=0)

    assert _after_run_guarded(repo, _deps(tmp_path, gh), capsys) is None
    assert gh.calls == []


def test_receipt_after_run_reads_a_reuse_records_reused_run_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    reuse = {"head_sha": head, "verdict": "ok", "mode": preflight.SCOPE_FULL, "tree": {"head": head},
             "run_id": "run-2", "reused_run_id": "run-1",
             "lanes_covered": ["a@pyforge-guild", "preflight-prove-rows@pyforge-guild"]}  # fmt: skip
    _journal(repo, reuse)
    _prove_rows_report(repo, "run-1", rows=1, not_judged=0)

    assert _after_run_guarded(repo, _deps(tmp_path, FakeGh(pushed_after=0)), capsys) == "posted"
    receipt = json.loads((tmp_path / "receipts" / f"{head}.json").read_text(encoding="utf-8"))
    assert (receipt["proved"], receipt["unjudged"]) == (1, 0)


def test_receipt_after_run_says_a_crash_with_its_class(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, _green(head))
    _prove_rows_report(repo, "run-1")

    def boom(_root: Path, _last: object) -> object:
        raise NameError("name 'missing' is not defined")

    monkeypatch.setattr(preflight_receipt, "_prove_rows_counts", boom)

    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, _deps(tmp_path, FakeGh())) is None
    assert "not handled: NameError: name 'missing' is not defined" in capsys.readouterr().err


# --- Story 157.3 (CAP-159, DW-steward-cursor-pilot-2026-11-30-3): the receipt names its run, and only a real run posts
# it. Each node reaches the module through steward's `main(["preflight", "receipt", ...])` and asserts first that
# `main` did not return 70 (`crash: <the exception line>`, ruling D49). ------------------------------------------------


def _run_worktree(tmp_path: Path, sha: str, *, name: str = "wt", run_id: str = RUN, **run: object) -> Path:
    """A worktree directory whose journal holds one green full run on ``sha`` (``run`` overrides its fields) and whose
    prove-rows report for it is green: what ``after_run`` leaves behind for a record to name."""
    root = tmp_path / name
    root.mkdir(parents=True, exist_ok=True)
    _journal(root, _green(sha, run_id=run_id, **run))
    _prove_rows_report(root, run_id, rows=2, not_judged=1)
    return root


def _write_record(tmp_path: Path, sha: str, **fields: object) -> None:
    path = tmp_path / "receipts" / f"{sha}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    record = {"sha": sha, "lanes": 2, "proved": 2, "unjudged": 1, "recorded_at": "2026-12-02T00:00:00+00:00",
              "posted": False, **fields}  # fmt: skip
    path.write_text(json.dumps(record), encoding="utf-8")


def _exception_line(stderr: str) -> str:
    lines = stderr.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("Traceback (most recent call last)")]
    tail = [line for line in lines[starts[-1] :] if line.strip()] if starts else []
    return tail[-1] if tail else "(no traceback)"


def _receipt_main(
    sha: str, deps: preflight_receipt.ReceiptDeps, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> tuple[int, str]:
    """``steward preflight receipt post --sha <sha> --wait 0`` through ``main``, its deps the given fakes."""
    from pyforge.steward.cli import main

    with monkeypatch.context() as patch:
        patch.setattr(preflight_receipt, "ReceiptDeps", lambda: deps)
        code = main(["preflight", "receipt", "post", "--sha", sha, "--wait", "0"])
    _out, err = capsys.readouterr()
    assert code != 70, f"crash: {_exception_line(err)}"
    return code, err


def _description(post: list[str]) -> str:
    (arg,) = [a for a in post if a.startswith("description=")]
    return arg.removeprefix("description=")


def test_157_3_the_waiter_posts_a_receipt_naming_the_journal_run_through_main(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _git_repo(tmp_path)
    _journal(repo, _green(head, run_id=RUN))
    _prove_rows_report(repo, RUN, rows=2, not_judged=1)
    spawned: list[list[str]] = []
    gh = FakeGh(pushed_after=1)
    deps = _deps(tmp_path, gh, spawned)

    assert _after_run_guarded(repo, deps, capsys) == "waiting"
    assert spawned and spawned[0][-7:-2] == ["preflight", "receipt", "post", "--sha", head]
    recorded = json.loads((tmp_path / "receipts" / f"{head}.json").read_text(encoding="utf-8"))
    assert (recorded["run_id"], recorded["repo_root"]) == (RUN, str(repo.resolve()))

    code, _err = _receipt_main(head, deps, monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_POSTED
    (post,) = gh.posts()
    assert _description(post) == f"full run {RUN} head {head} lanes 2 reused 0 proved 2 unjudged 1"


def test_157_3_the_longest_receipt_description_fits_githubs_140_characters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    lanes = [{"task": f"lane-{n}"} for n in range(998)] + [_PROVE_ROWS_LANE]
    root = _run_worktree(tmp_path, SHA, lanes=lanes)
    _prove_rows_report(root, RUN, rows=999, not_judged=999)
    _write_record(tmp_path, SHA, run_id=RUN, repo_root=str(root))
    gh = FakeGh(pushed_after=0)

    code, _err = _receipt_main(SHA, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_POSTED
    (post,) = gh.posts()
    description = _description(post)
    assert description == f"full run {RUN} head {SHA} lanes 999 reused 0 proved 999 unjudged 999"
    assert len(description) == 134 <= 140


def test_157_3_receipt_post_refuses_an_old_shape_record_and_posts_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _run_worktree(tmp_path, SHA)
    monkeypatch.chdir(tmp_path / "wt")  # even beside a green journal, a record that names no run is refused
    _write_record(tmp_path, SHA)  # the 2026-11-29 shape: no run_id, no repo_root
    gh = FakeGh(pushed_after=0)

    code, err = _receipt_main(SHA, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_NO_RECEIPT
    assert gh.calls == []
    assert "names no preflight run" in err
    assert "PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight" in err


def test_157_3_receipt_post_refuses_a_forged_record_the_journal_does_not_show_green_full_on_that_sha(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    forged = {
        "no-such-run": ({}, {"run_id": "0" * 8 + RUN[8:]}),
        "red": ({"verdict": "red"}, {}),
        "touched": ({"mode": preflight.SCOPE_TOUCHED}, {}),
        "other-sha": ({"head_sha": "f" * 40}, {}),
        "prove-rows-red": ({"lanes": [{"task": "a"}, {**_PROVE_ROWS_LANE, "status": "red"}]}, {}),
        "prove-rows-absent": ({"lanes": [{"task": "a"}]}, {}),
        "dirty-tree": ({"tree": None}, {}),  # a dirty tree, or one that moved while it ran (the 157.3 review's M2)
    }
    for case, (run, record) in forged.items():
        base = tmp_path / case
        root = _run_worktree(base, SHA, **run)
        _write_record(base, SHA, **{"run_id": RUN, "repo_root": str(root), **record})
        gh = FakeGh(pushed_after=0)

        code, _err = _receipt_main(SHA, _deps(base, gh), monkeypatch, capsys)

        assert code == preflight_receipt.EXIT_NO_RECEIPT, case
        assert gh.calls == [], case

    gone = tmp_path / "gone"
    root = _run_worktree(gone, SHA)
    (root / ".steward" / "preflight" / "prove-rows" / f"{RUN}.json").unlink()
    _write_record(gone, SHA, run_id=RUN, repo_root=str(root))
    gh = FakeGh(pushed_after=0)
    assert _receipt_main(SHA, _deps(gone, gh), monkeypatch, capsys)[0] == preflight_receipt.EXIT_NO_RECEIPT
    assert gh.calls == []


def test_157_3_receipt_post_refuses_a_record_whose_worktree_is_gone(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _write_record(tmp_path, SHA, run_id=RUN, repo_root=str(tmp_path / "removed-worktree"))
    gh = FakeGh(pushed_after=0)

    code, err = _receipt_main(SHA, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_NO_RECEIPT
    assert gh.calls == []
    assert "no preflight journal" in err


def test_157_3_a_genuine_record_posted_from_another_worktree_is_judged_by_its_own_journal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    recorder = _run_worktree(tmp_path, SHA, name="recorder")
    caller = _run_worktree(tmp_path, SHA, name="caller", verdict="red")  # the caller's own journal shows it red
    monkeypatch.chdir(caller)
    _write_record(tmp_path, SHA, run_id=RUN, repo_root=str(recorder))
    gh = FakeGh(pushed_after=0)

    code, _err = _receipt_main(SHA, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_POSTED
    (post,) = gh.posts()
    assert _description(post) == f"full run {RUN} head {SHA} lanes 2 reused 0 proved 2 unjudged 1"


# --- Story 117.49 (CAP-159): the receipt counts the lanes a run reused, and only a journal-backed reuse posts --------

SOURCE_RUN = "7a1c9e2b-4d3f-4a5b-9c6d-1e2f3a4b5c6d"


def _reusing_worktree(
    tmp_path: Path,
    *,
    reused: int = 3,
    source: dict[str, object] | None = None,
    lane_extra: dict[str, object] | None = None,
    name: str = "wt",
) -> tuple[Path, str]:
    """A git worktree whose journal holds a green full run (``SOURCE_RUN``) and, after it, a green full run (``RUN``) on
    ``HEAD`` that reused ``reused`` lanes from it; the prove-rows report for ``RUN`` is green."""
    import subprocess

    base = tmp_path / name
    base.mkdir(parents=True, exist_ok=True)
    repo, head = _git_repo(base)
    names = [f"lane-{n}" for n in range(reused)]
    earlier = {
        **_green(head, run_id=SOURCE_RUN),
        "lanes": [{"task": task, "environment": "pyforge-guild", "status": "ok"} for task in names],
        **(source or {}),
    }
    later = {
        **_green(head, run_id=RUN),
        "lanes": [
            *(
                {
                    "task": task,
                    "environment": "pyforge-guild",
                    "status": "reused",
                    "reused_from": SOURCE_RUN,
                    **(lane_extra or {}),
                }
                for task in names
            ),  # fmt: skip
            _PROVE_ROWS_LANE,
        ],
    }
    _journal(repo, earlier, later)
    _prove_rows_report(repo, RUN, rows=2, not_judged=1)
    del subprocess
    return repo, head


def test_117_49_the_receipt_counts_the_reused_lanes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _reusing_worktree(tmp_path)
    gh = FakeGh(pushed_after=0)

    assert _after_run_guarded(repo, _deps(tmp_path, gh), capsys) == "posted"

    (post,) = gh.posts()
    assert _description(post) == f"full run {RUN} head {head} lanes 4 reused 3 proved 2 unjudged 1"
    recorded = json.loads((tmp_path / "receipts" / f"{head}.json").read_text(encoding="utf-8"))
    assert recorded["reused"] == 3


def test_117_49_the_longest_receipt_description_with_reused_lanes_fits_githubs_140_characters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _reusing_worktree(tmp_path, reused=998)
    _prove_rows_report(repo, RUN, rows=999, not_judged=999)
    gh = FakeGh(pushed_after=0)

    assert _after_run_guarded(repo, _deps(tmp_path, gh), capsys) == "posted"

    description = _description(gh.posts()[0])
    assert description == f"full run {RUN} head {head} lanes 999 reused 998 proved 999 unjudged 999"
    assert len(description) <= 136 < 140


@pytest.mark.parametrize(
    ("source", "lane_extra", "why"),
    [
        pytest.param({"verdict": "red"}, {}, "a red source", id="red-source"),
        pytest.param({"mode": preflight.SCOPE_TOUCHED}, {}, "a touched source", id="touched-source"),
        pytest.param({"run_id": "someone-else"}, {}, "a source that is not the named run", id="no-such-run"),
        pytest.param({}, {"reused_from": "0" * 8 + RUN[8:]}, "a lane that names no run", id="unknown-run"),
        pytest.param({}, {"reused_from": None}, "a lane that names no source", id="no-source"),
        pytest.param({"head_sha": "f" * 40}, {}, "a source on a commit HEAD does not descend from", id="not-ancestor"),
        pytest.param(
            {"lanes": [{"task": f"lane-{n}", "environment": "pyforge-guild", "status": "reused"} for n in range(3)]},
            {},
            "a source that itself reused the lane: reuse never chains",
            id="chain",
        ),
        pytest.param({"lanes": []}, {}, "a source that never ran the lane", id="lane-missing"),
    ],
)
def test_117_49_receipt_post_refuses_a_record_whose_reused_lane_no_green_full_run_ran(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    source: dict[str, object],
    lane_extra: dict[str, object],
    why: str,
) -> None:
    repo, head = _reusing_worktree(tmp_path, source=source, lane_extra=lane_extra)
    _write_record(tmp_path, head, run_id=RUN, repo_root=str(repo), reused=3)
    gh = FakeGh(pushed_after=0)

    code, err = _receipt_main(head, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_NO_RECEIPT, why
    assert gh.calls == [], why
    assert "was reused from run" in err, why


def test_117_49_receipt_post_posts_a_record_whose_reused_lanes_the_journal_backs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, head = _reusing_worktree(tmp_path)
    # The record's own `reused` is not trusted: the description is rebuilt from the journal.
    _write_record(tmp_path, head, run_id=RUN, repo_root=str(repo), reused=0)
    gh = FakeGh(pushed_after=0)

    code, _err = _receipt_main(head, _deps(tmp_path, gh), monkeypatch, capsys)

    assert code == preflight_receipt.EXIT_POSTED
    assert _description(gh.posts()[0]) == f"full run {RUN} head {head} lanes 4 reused 3 proved 2 unjudged 1"


def test_117_49_a_reuse_record_counts_only_the_reused_lanes_it_covers(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    repo, head = _reusing_worktree(tmp_path)
    covered = ["lane-0@pyforge-guild", "lane-1@pyforge-guild", "preflight-prove-rows@pyforge-guild"]
    path = repo / preflight.JOURNAL_RELATIVE
    path.write_text(
        path.read_text(encoding="utf-8")
        + json.dumps(
            {
                "phase": "reuse",
                "run_id": "run-3",
                "reused_run_id": RUN,
                "head_sha": head,
                "verdict": "ok",
                "mode": preflight.SCOPE_FULL,
                "tree": {"head": head},
                "lanes_covered": covered,
            }  # fmt: skip
        )
        + "\n",
        encoding="utf-8",
    )
    gh = FakeGh(pushed_after=0)

    assert _after_run_guarded(repo, _deps(tmp_path, gh), capsys) == "posted"

    assert _description(gh.posts()[0]) == f"full run run-3 head {head} lanes 3 reused 2 proved 2 unjudged 1"

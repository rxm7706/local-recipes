"""Rule-engine and remote-sweep tests for scripts/worktree_sweep.py."""
from __future__ import annotations

import itertools
import json
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from pyforge.core.preserve_refs import PreserveTrailers, render_preserve_ref, tag_preserve
from pyforge.testing_kit.flags import flag_states

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import worktree_sweep as ws  # noqa: E402

SCRIPT = REPO_ROOT / "scripts" / "worktree_sweep.py"
PRESERVE_CORE = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"

_AGENT_LOCK = "claude agent agent-abc (pid 4242 start 100000)"


def _lookup(table: dict[int, int | None]):
    def fn(pid: int) -> int | None:
        return table.get(pid)

    return fn


def _wt(**kw) -> ws.Worktree:
    base = dict(path="/tmp/x", branch="marshal/3-1-thing", category="dispatch", exists=True, merged=True)
    base.update(kw)
    return ws.Worktree(**base)


def test_primary_and_loop_homes_are_never_swept():
    assert ws.verdict_for(_wt(category="primary"))[0] == "KEEP"
    assert ws.verdict_for(_wt(category="loop-home", dirty_files=["?? x"]))[0] == "KEEP"


def test_live_process_blocks_everything():
    assert ws.verdict_for(_wt(live_cwd=True))[0] == "KEEP"


def test_clean_ancestor_is_deletable():
    assert ws.verdict_for(_wt())[0] == "DELETE"


def test_missing_path_is_pruned():
    assert ws.verdict_for(_wt(exists=False))[0] == "PRUNE"


def test_done_story_with_pushed_branch_is_deletable_even_when_unmerged():
    wt = _wt(merged=False, unmerged_commits=2, ledger_status="done", branch_on_origin=True)
    assert ws.verdict_for(wt)[0] == "DELETE"


def test_done_story_not_on_origin_is_preserved_first():
    wt = _wt(merged=False, unmerged_commits=2, ledger_status="done", branch_on_origin=False)
    assert ws.verdict_for(wt)[0] == "PRESERVE-THEN-DELETE"


def test_live_story_is_kept():
    wt = _wt(merged=False, unmerged_commits=1, ledger_status="backlog", branch_on_origin=True)
    assert ws.verdict_for(wt)[0] == "KEEP"


def test_no_ledger_key_is_inspect():
    assert ws.verdict_for(_wt(merged=False, unmerged_commits=1, ledger_status="n/a"))[0] == "INSPECT"


def test_untracked_scratch_and_lock_churn_are_deletable():
    assert ws.verdict_for(_wt(dirty_files=["?? scratch/"]))[0] == "DELETE"
    assert ws.verdict_for(_wt(dirty_files=[" M pixi.lock"]))[0] == "DELETE"


def test_tracked_edits_on_done_story_are_preserved_first():
    wt = _wt(dirty_files=[" M src/a.py"], ledger_status="done")
    assert ws.verdict_for(wt)[0] == "PRESERVE-THEN-DELETE"
    assert ws.verdict_for(_wt(dirty_files=[" M src/a.py"], ledger_status="n/a"))[0] == "INSPECT"


def test_attempt_preserve_branch_keeps_branch_drops_worktree_only_when_pushed():
    assert ws.verdict_for(_wt(branch="attempt-preserve/2026-x", branch_on_origin=True))[0] == "DELETE-WORKTREE-KEEP-BRANCH"
    assert ws.verdict_for(_wt(branch="attempt-preserve/2026-x", branch_on_origin=False))[0] == "KEEP"


def test_station_and_story_key_mapping():
    assert ws.station_of("/x", "dispatch/pyforge-mason/13.1") == "mason"
    assert ws.story_key_of("dispatch/pyforge-mason/13.1") == "13-1"
    assert ws.story_key_of("bmad-loop/20260815-115702-0501/11-3-mechanically-checkable") == "11-3"
    assert ws.story_key_of("attempt-preserve/20260821-082415-mason-6-3-github") == "6-3"
    assert ws.story_key_of("marshal/story-10-7-seed-init") == "10-7"
    assert ws.story_key_of("worktree-agent-a66f8ac40fb74af2c") is None


def test_live_agent_lock_is_keep():
    lookup = _lookup({4242: 100000})
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=True)
    assert ws.verdict_for(wt, lookup=lookup)[0] == "KEEP"


def test_stale_lock_dead_pid_is_stale_lock():
    lookup = _lookup({4242: None})
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=True)
    v, reason = ws.verdict_for(wt, lookup=lookup)
    assert v == "STALE-LOCK"
    assert "not running" in reason
    assert "merged" in reason


def test_stale_lock_pid_reuse_is_stale_lock():
    lookup = _lookup({4242: 999999})
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=False, unmerged_commits=1)
    v, reason = ws.verdict_for(wt, lookup=lookup)
    assert v == "STALE-LOCK"
    assert "start time" in reason
    assert "unmerged" in reason


def test_merged_stale_lock_is_executable_as_delete():
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=True, verdict="STALE-LOCK")
    assert ws.effective_execute_verdict(wt) == "DELETE"


def test_unmerged_stale_lock_is_not_executable():
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=False, verdict="STALE-LOCK")
    assert ws.effective_execute_verdict(wt) == "STALE-LOCK"


def test_non_agent_lock_stays_keep():
    lookup = _lookup({})
    wt = _wt(locked=True, lock_reason="manual lock", merged=True)
    assert ws.verdict_for(wt, lookup=lookup)[0] == "KEEP"


def test_orphan_empty_dir_verdict():
    od = ws.OrphanDir(path="/tmp/orphan", empty=True)
    assert ws.verdict_for_orphan(od) == ("ORPHAN-DIR", "empty unregistered worktree directory")


def test_orphan_nonempty_dir_is_inspect():
    od = ws.OrphanDir(path="/tmp/orphan", empty=False)
    assert ws.verdict_for_orphan(od)[0] == "INSPECT"


def test_orphan_scan_skips_registered(tmp_path, monkeypatch):
    root = tmp_path / "claude" / "worktrees"
    root.mkdir(parents=True)
    registered = {str((root / "agent-1").resolve())}
    (root / "agent-1").mkdir()
    (root / "agent-orphan").mkdir()
    monkeypatch.setattr(ws, "orphan_scan_roots", lambda: [root])
    orphans = ws.list_orphan_dirs(registered)
    assert len(orphans) == 1
    assert orphans[0].path.endswith("agent-orphan")


def test_bmad_loops_not_in_orphan_roots():
    roots = [str(p) for p in ws.orphan_scan_roots()]
    assert not any(str(ws.LOOP_HOMES_ROOT) in r for r in roots)


def test_list_worktrees_parses_agent_lock_reason(monkeypatch):
    porcelain = "\n".join(
        [
            "worktree /tmp/agent-wt",
            "HEAD deadbeef",
            "branch refs/heads/worktree-agent-abc",
            "locked claude agent agent-abc (pid 4242 start 100000)",
            "",
        ]
    )

    def fake_git(*args, cwd=None):
        if args[:2] == ("worktree", "list"):
            return porcelain, 0
        return "", 1

    monkeypatch.setattr(ws, "_git", fake_git)
    items = ws.list_worktrees()
    assert len(items) == 1
    assert items[0].locked
    assert items[0].lock_reason == "claude agent agent-abc (pid 4242 start 100000)"


def test_delete_merged_local_branches_dry_run_does_not_delete(monkeypatch):
    calls: list[list[str]] = []

    def fake_git(*args, cwd=None):
        calls.append(list(args))
        if args[:2] == ("branch", "--merged"):
            return "feature-x \n", 0
        if args[:2] == ("merge-base", "--is-ancestor"):
            return "", 0
        if args[:2] == ("branch", "-D"):
            raise AssertionError("dry report must not delete branches")
        return "", 0

    monkeypatch.setattr(ws, "_git", fake_git)
    deleted, _, _ = ws.delete_merged_local_branches(apply=False)
    assert deleted == 0
    assert not any(c[:2] == ["branch", "-D"] for c in calls)


def test_remove_orphan_dir_empty(tmp_path):
    d = tmp_path / "empty-orphan"
    d.mkdir()
    od = ws.OrphanDir(path=str(d), empty=True, verdict="ORPHAN-DIR")
    assert ws.remove_orphan_dir(od)
    assert not d.exists()


def test_locked_worktree_mutation():
    """Removing the stale-lock branch must change verdict (mutation guard)."""
    lookup = _lookup({4242: 100000})
    wt = _wt(locked=True, lock_reason=_AGENT_LOCK, merged=True)
    assert ws.verdict_for(wt, lookup=lookup)[0] == "KEEP"
    lookup_stale = _lookup({4242: None})
    assert ws.verdict_for(wt, lookup=lookup_stale)[0] == "STALE-LOCK"


def _closed_pr_verdict(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    branch: str,
    statuses: dict[str, str],
    unreadable: tuple[str, ...] = (),
):
    """The verdict on a closed-PR ``branch`` over ticket trees where each station of ``statuses`` holds Story 24.2, the
    tree of each station in ``unreadable`` fails to read and every other station holds no Story, through the script's own
    ``load_ledgers``; the ancestor test reads false."""
    for station in ws.STATIONS:
        ticket_list = tmp_path / station / "tickets" / "tickets.toml"
        ticket_list.parent.mkdir(parents=True, exist_ok=True)
        ticket_list.write_text("", encoding="utf-8")
    monkeypatch.setattr(ws.planning_store, "initiative_dir", lambda _root, station: tmp_path / station)

    def read_statuses(_root, station):
        if station in unreadable:
            raise ws.ticket_tree.TicketTreeError("made failure")
        return [SimpleNamespace(ref="24.2", status=statuses[station])] if station in statuses else []

    monkeypatch.setattr(ws.ticket_tree, "read_statuses", read_statuses)
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    return ws.verdict_for_remote_branch(
        branch,
        "0" * 40,
        pr_reader=lambda _branch: {"state": "closed"},
        checked_out=set(),
        dispatch_live=set(),
        ledgers=ws.load_ledgers(),
        protected_prefixes=frozenset(),
    )


_DONE_VERDICT = ("DELETE", "pull request closed and ledger story is done")


def test_a_branch_that_names_no_station_reads_done_only_when_every_holder_is_done(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    """Doctor bug 89.4: two stations can hold one Story key, and a branch that names neither used to take the first
    station's status. Each pair of stations, with the unfinished one first and second by name."""
    branch = "feature/24-2-some-story"
    for first, second in itertools.combinations(sorted(ws.STATIONS), 2):
        for held_first, held_second in (("done", "blocked"), ("blocked", "done"), ("done", "dropped")):
            got = _closed_pr_verdict(monkeypatch, tmp_path, branch, {first: held_first, second: held_second})
            expected = f"pull request closed but story is {held_first} at {first}, {held_second} at {second}"
            assert got == ("INSPECT", expected), (first, second, held_first, held_second)
        got = _closed_pr_verdict(monkeypatch, tmp_path, branch, {first: "done", second: "done"})
        assert got == _DONE_VERDICT, (first, second)


def test_a_branch_that_names_no_station_reads_every_holder_not_the_first_two(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    got = _closed_pr_verdict(
        monkeypatch, tmp_path, "feature/24-2-some-story", {"atlas": "done", "doctor": "done", "warden": "in-review"}
    )
    assert got == (
        "INSPECT",
        "pull request closed but story is done at atlas, done at doctor, in-review at warden",
    )


@pytest.mark.parametrize(
    ("branch", "statuses", "expected"),
    [
        ("dispatch/pyforge-mason/24.2", {"atlas": "done", "mason": "blocked"},
         ("INSPECT", "pull request closed but story is blocked")),
        ("dispatch/pyforge-mason/24.2", {"atlas": "blocked", "mason": "done"}, _DONE_VERDICT),
        ("dispatch/pyforge-mason/24.2", {"atlas": "done"},
         ("INSPECT", "pull request closed but story is not-in-ledger")),
        ("feature/24-2-some-story", {"mason": "blocked"}, ("INSPECT", "pull request closed but story is blocked")),
        ("feature/24-2-some-story", {"mason": "done"}, _DONE_VERDICT),
        ("feature/24-2-some-story", {}, ("INSPECT", "pull request closed but story is not-in-ledger")),
        ("feature/99-9-some-story", {"atlas": "done", "mason": "done"},
         ("INSPECT", "pull request closed but story is not-in-ledger")),
    ],
    ids=[
        "named-station-open",
        "named-station-done",
        "named-station-lacks-the-key",
        "one-holder-open",
        "one-holder-done",
        "no-station-holds-24-2",
        "no-holder-of-the-key",
    ],
)
def test_a_named_station_and_a_single_or_absent_holder_read_as_before(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, branch: str, statuses: dict[str, str], expected: tuple[str, str]
):
    assert _closed_pr_verdict(monkeypatch, tmp_path, branch, statuses) == expected


@pytest.mark.parametrize(
    ("branch", "statuses", "expected"),
    [
        ("feature/24-2-some-story", {"atlas": "done"},
         ("INSPECT", "pull request closed but story is done at atlas, unreadable at steward")),
        ("feature/24-2-some-story", {"atlas": "done", "mason": "done"},
         ("INSPECT", "pull request closed but story is done at atlas, done at mason, unreadable at steward")),
        ("feature/24-2-some-story", {"atlas": "blocked"}, ("INSPECT", "pull request closed but story is blocked")),
        ("feature/24-2-some-story", {},
         ("INSPECT", "pull request closed but story is not-in-ledger, unreadable at steward")),
        ("dispatch/pyforge-atlas/24.2", {"atlas": "done"}, _DONE_VERDICT),
    ],
    ids=["one-done-holder", "two-done-holders", "one-open-holder", "no-readable-holder", "named-station"],
)
def test_a_station_whose_tree_cannot_be_read_may_hold_any_key(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, branch: str, statuses: dict[str, str], expected: tuple[str, str]
):
    """Doctor bug 89.4: a branch that names no station does not read done while one station's tree cannot be read."""
    assert _closed_pr_verdict(monkeypatch, tmp_path, branch, statuses, unreadable=("steward",)) == expected


def _pr(number: int, state: str, head: str = "feature-x") -> dict[str, object]:
    return {"headRefName": head, "state": state, "number": number, "isCrossRepository": False}


def _gh_reader(monkeypatch: pytest.MonkeyPatch, pull_requests: list[dict[str, object]]):
    """``github_pr_reader`` over a made ``gh pr list``, which answers with ``pull_requests`` in the order given, each
    cut to the fields ``--json`` asks for; also returns the command lines it was sent."""
    asked: list[list[str]] = []

    def run(command, **_kwargs):
        asked.append(command)
        fields = command[command.index("--json") + 1].split(",")
        rows = [{key: value for key, value in entry.items() if key in fields} for entry in pull_requests]
        return SimpleNamespace(stdout=json.dumps(rows))

    monkeypatch.setattr(ws, "subprocess", SimpleNamespace(run=run, SubprocessError=subprocess.SubprocessError))
    return ws.github_pr_reader(), asked


def _made_pr_verdict(reader, branch: str = "feature-x") -> tuple[str, str]:
    return ws.verdict_for_remote_branch(
        branch,
        "0" * 40,
        pr_reader=reader,
        checked_out=set(),
        dispatch_live=set(),
        ledgers={},
        protected_prefixes=frozenset(),
    )


@pytest.mark.parametrize("others", [("MERGED",), ("CLOSED",), ("MERGED", "CLOSED")])
def test_a_branch_with_an_open_pull_request_reads_keep(monkeypatch: pytest.MonkeyPatch, others: tuple[str, ...]):
    """Doctor bug 89.6: the reader kept the last pull request listed for a branch name. Each order of the list, with
    the open one older and newer than the rest."""
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    for open_number in (1, 9):
        pull_requests = [_pr(open_number, "OPEN"), *(_pr(5 + i, state) for i, state in enumerate(others))]
        for order in itertools.permutations(pull_requests):
            reader, _ = _gh_reader(monkeypatch, list(order))
            assert _made_pr_verdict(reader) == ("KEEP", "open pull request head"), order


@pytest.mark.parametrize(
    ("older", "newest", "expected"),
    [
        ("MERGED", "CLOSED", ("INSPECT", "pull request closed but story is not-in-ledger")),
        ("CLOSED", "MERGED", ("DELETE", "pull request merged")),
    ],
)
def test_with_no_open_pull_request_the_newest_one_decides(
    monkeypatch: pytest.MonkeyPatch, older: str, newest: str, expected: tuple[str, str]
):
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    pair = [_pr(3, older), _pr(12, newest)]
    for order in (pair, pair[::-1]):
        reader, _ = _gh_reader(monkeypatch, order)
        assert _made_pr_verdict(reader) == expected, order


@pytest.mark.parametrize("state", ["OPEN", "MERGED", "CLOSED"])
def test_a_branch_with_one_pull_request_reads_as_before(monkeypatch: pytest.MonkeyPatch, state: str):
    reader, _ = _gh_reader(monkeypatch, [_pr(4, state)])
    assert reader("feature-x") == {"state": state.lower(), "head": "feature-x"}
    assert reader("other") is None


@pytest.mark.parametrize("ancestor", [False, True])
def test_a_list_that_reaches_its_limit_deletes_no_branch(monkeypatch: pytest.MonkeyPatch, ancestor: bool):
    """A list that reaches its limit may be cut, and a pull request outside it may be an open one."""
    monkeypatch.setattr(ws, "PR_LIST_LIMIT", 2, raising=False)
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: ancestor)
    reader, asked = _gh_reader(monkeypatch, [_pr(2, "MERGED", "merged-branch"), _pr(1, "OPEN", "open-branch")])
    cut = ("INSPECT", "the pull request list reached its limit of 2, so an open pull request may be missing from it")
    assert _made_pr_verdict(reader, "merged-branch") == cut
    assert _made_pr_verdict(reader, "branch-with-no-listed-pull-request") == cut
    assert _made_pr_verdict(reader, "open-branch") == ("KEEP", "open pull request head")
    assert asked[0][asked[0].index("--limit") + 1] == "2"


def test_a_list_below_its_limit_is_read_as_whole(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "PR_LIST_LIMIT", 3, raising=False)
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    reader, _ = _gh_reader(monkeypatch, [_pr(2, "MERGED", "merged-branch"), _pr(1, "OPEN", "open-branch")])
    assert _made_pr_verdict(reader, "merged-branch") == ("DELETE", "pull request merged")
    assert reader("branch-with-no-listed-pull-request") is None


def _gh_on_path(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, body: str | None) -> None:
    """PATH holds one ``gh``, a shell script that runs ``body``; for ``None`` it holds no ``gh``."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    if body is not None:
        gh = bin_dir / "gh"
        gh.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
        gh.chmod(0o755)
    monkeypatch.setenv("PATH", str(bin_dir))


def _assert_no_delete_for_an_unread_list(monkeypatch: pytest.MonkeyPatch, how: str) -> None:
    reader = ws.github_pr_reader()
    reason = (
        f"the pull request list could not be read from gh ({how}), so an open pull request may be missing from it: "
        "check gh"
    )
    for ancestor in (True, False):
        monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha, value=ancestor: value)
        assert _made_pr_verdict(reader) == ("INSPECT", reason), ancestor
    assert _made_pr_verdict(reader, "main")[0] == "KEEP"


@pytest.mark.parametrize(
    ("body", "how"),
    [(None, "FileNotFoundError"), ("printf 'HTTP 502'", "JSONDecodeError"), ("exit 0", "JSONDecodeError")],
    ids=["no-gh", "not-json", "no-output"],
)
def test_a_list_whose_read_raises_deletes_no_branch(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, body: str | None, how: str
):
    """Doctor bug 89.6: a failed read returned an empty list, so a tip on origin/main read DELETE."""
    _gh_on_path(monkeypatch, tmp_path, body)
    _assert_no_delete_for_an_unread_list(monkeypatch, how)


def test_an_answer_that_is_not_a_list_deletes_no_branch(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    _gh_on_path(monkeypatch, tmp_path, """printf '{"message": "rate limited"}'""")
    _assert_no_delete_for_an_unread_list(monkeypatch, "the answer is not a list")


@pytest.mark.parametrize(
    "body",
    ["exit 1", """printf '[{"headRefName": "feature-x", "state": "MER'; exit 1""", "printf '[]'; exit 1"],
    ids=["no-output", "part-of-a-list", "an-empty-list"],
)
def test_a_gh_that_exits_non_zero_deletes_no_branch(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, body: str):
    _gh_on_path(monkeypatch, tmp_path, body)
    _assert_no_delete_for_an_unread_list(monkeypatch, "CalledProcessError")


def test_a_caller_s_own_facts_read_as_before(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """A caller that passes its own ``states`` or ``pr_reader`` needs no ``gh``."""
    _gh_on_path(monkeypatch, tmp_path, None)
    reader = ws.github_pr_reader({"feature-x": {"state": "merged", "head": "feature-x"}})
    assert reader("other") is None
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    assert _made_pr_verdict(reader) == ("DELETE", "pull request merged")
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: True)
    assert _made_pr_verdict(ws.github_pr_reader({}))[0] == "DELETE"
    assert _made_pr_verdict(lambda _branch: None)[0] == "DELETE"


def test_a_merged_or_closed_pull_request_from_a_fork_does_not_decide_a_branch_here(monkeypatch: pytest.MonkeyPatch):
    """A fork's branch may carry the name of one on origin; its pull request says nothing of the commits here. An open
    one still reads KEEP."""
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    fork_merged = {**_pr(9, "MERGED"), "isCrossRepository": True}
    reader, _ = _gh_reader(monkeypatch, [fork_merged, _pr(3, "CLOSED")])
    assert _made_pr_verdict(reader) == ("INSPECT", "pull request closed but story is not-in-ledger")
    reader, _ = _gh_reader(monkeypatch, [fork_merged, {**_pr(10, "CLOSED"), "isCrossRepository": True}])
    assert _made_pr_verdict(reader) == ("INSPECT", "unmerged with no open PR and no ledger decision")
    reader, _ = _gh_reader(monkeypatch, [{**_pr(9, "OPEN"), "isCrossRepository": True}, _pr(3, "MERGED")])
    assert _made_pr_verdict(reader) == ("KEEP", "open pull request head")


def _every_station_holds_one_key(root: Path) -> None:
    """A real store: each station holds Story 24.2, steward's blocked and the others done."""
    from pyforge.testing_kit import ticket_store as kit

    kit.build_store(
        root,
        [
            kit.Initiative(
                station,
                [
                    kit.Epic(
                        24,
                        "Shared",
                        [
                            kit.Entry(
                                2, "Same key", story={}, plan=kit.Plan(status="blocked" if station == "steward" else "done")
                            )
                        ],
                    )
                ],
            )
            for station in ws.STATIONS
        ],
    )


@pytest.mark.parametrize("lacks", ["nothing", "the initiative folder", "the ticket list"])
def test_a_station_whose_initiative_or_ticket_list_is_missing_counts_as_unreadable(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys, lacks: str
):
    """Doctor bug 89.6: such a station held no key and was not counted, so a Story open there held no branch."""
    _every_station_holds_one_key(tmp_path)
    initiative = ws.planning_store.initiative_dir(tmp_path, "steward")
    if lacks == "the initiative folder":
        shutil.rmtree(initiative)
    elif lacks == "the ticket list":
        (initiative / "tickets" / "tickets.toml").unlink()
    monkeypatch.setattr(ws, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(ws, "tip_is_ancestor_of_origin_main", lambda _sha: False)
    ledgers = ws.load_ledgers()

    def verdict(branch: str) -> tuple[str, str]:
        return ws.verdict_for_remote_branch(
            branch,
            "0" * 40,
            pr_reader=lambda _branch: {"state": "closed"},
            checked_out=set(),
            dispatch_live=set(),
            ledgers=ledgers,
            protected_prefixes=frozenset(),
        )

    others = ", ".join(f"done at {station}" for station in sorted(ws.STATIONS) if station != "steward")
    if lacks == "nothing":
        holders = ", ".join(
            f"{'blocked' if station == 'steward' else 'done'} at {station}" for station in sorted(ws.STATIONS)
        )
        absent_key = "not-in-ledger"
    else:
        holders = f"{others}, unreadable at steward"
        absent_key = "not-in-ledger, unreadable at steward"
    assert verdict("feature/24-2-x") == ("INSPECT", f"pull request closed but story is {holders}")
    assert verdict("feature/99-9-x") == ("INSPECT", f"pull request closed but story is {absent_key}")
    assert verdict("dispatch/pyforge-atlas/24.2") == _DONE_VERDICT
    assert ("steward: could not read its ticket tree" in capsys.readouterr().err) == (lacks != "nothing")


# --- git + bare-remote fixtures (Story 87.1) ---------------------------------


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


@pytest.fixture
def bare_origin(tmp_path: Path) -> Path:
    remote = tmp_path / "remote.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
    return remote


@pytest.fixture
def clone(bare_origin: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    repo = tmp_path / "repo"
    subprocess.run(["git", "clone", "-q", str(bare_origin), str(repo)], check=True, capture_output=True)
    _git(repo, "config", "user.email", "t@example.com")
    _git(repo, "config", "user.name", "T")
    (repo / "README.md").write_text("base\n", encoding="utf-8")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-qm", "base")
    _git(repo, "push", "-q", "origin", "main")
    (repo / "docs" / "governance").mkdir(parents=True)
    shutil.copy2(REPO_ROOT / "docs/governance/guild-roster.json", repo / "docs/governance/guild-roster.json")
    shutil.copy2(REPO_ROOT / "docs/governance/preserve-purge-list.json", repo / "docs/governance/preserve-purge-list.json")
    monkeypatch.setattr(ws, "REPO_ROOT", repo)
    monkeypatch.setattr(ws, "ROSTER_PATH", repo / "docs/governance/guild-roster.json")
    return repo


def _push_branch(repo: Path, name: str, *, merged: bool = False) -> str:
    _git(repo, "checkout", "-q", "main")
    _git(repo, "checkout", "-q", "-b", name)
    fname = name.replace("/", "-") + ".txt"
    (repo / fname).write_text(f"content for {name}\n", encoding="utf-8")
    _git(repo, "add", fname)
    _git(repo, "commit", "-qm", f"commit on {name}")
    sha = _git(repo, "rev-parse", "HEAD")
    _git(repo, "push", "-q", "origin", name)
    if merged:
        _git(repo, "checkout", "-q", "main")
        _git(repo, "merge", "-q", "--no-ff", name, "-m", f"merge {name}")
        _git(repo, "push", "-q", "origin", "main")
    else:
        _git(repo, "checkout", "-q", "main")
    return sha


def test_effective_protected_prefixes_unions_floor_with_roster():
    floor = ws.PROTECTED_CODE_FLOOR
    merged = ws.effective_protected_prefixes()
    assert floor <= merged
    assert "refs/heads/attempt-preserve/" in merged
    assert ws.is_protected_branch_name("loop/pyforge-marshal", protected_prefixes=merged)


def test_roster_omit_loop_still_protects_loop_branch():
    roster = {"protected_refs": [{"refname": "refs/heads/attempt-preserve/", "rules": ["deletion"]}]}
    prefixes = ws.effective_protected_prefixes(roster)
    assert ws.is_protected_branch_name("loop/x", protected_prefixes=prefixes)


def test_ruleset_refusal_names_loop_and_attempt_preserve():
    refusal = ws.ruleset_deletion_refusal("loop/pyforge-marshal")
    assert refusal is not None
    assert refusal[0] == "protected-refs-loop-branches"
    refusal2 = ws.ruleset_deletion_refusal("attempt-preserve/foo")
    assert refusal2 is not None
    assert refusal2[0] == "protected-refs-attempt-preserve-branches"


def test_remote_verdict_merged_ancestor_delete(clone: Path):
    sha = _push_branch(clone, "merged-feature", merged=True)
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    by_name = {r.branch: r for r in rows}
    assert by_name["merged-feature"].verdict == "DELETE"
    assert "ancestor" in by_name["merged-feature"].reason
    assert sha


def test_remote_verdict_protected_prefix_keep(clone: Path):
    _push_branch(clone, "loop/pyforge-marshal")
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    assert {r.branch: r.verdict for r in rows}["loop/pyforge-marshal"] == "KEEP"


def test_remote_verdict_open_pr_keep(clone: Path):
    _push_branch(clone, "feature-open-pr")

    def pr_reader(branch: str):
        if branch == "feature-open-pr":
            return {"state": "open", "head": branch}
        return None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    assert {r.branch: r.verdict for r in rows}["feature-open-pr"] == "KEEP"


def test_remote_verdict_closed_pr_done_deletes(clone: Path):
    _push_branch(clone, "dispatch/pyforge-marshal/13-1-done")

    def pr_reader(branch: str):
        if branch == "dispatch/pyforge-marshal/13-1-done":
            return {"state": "closed", "head": branch}
        return None

    orig = ws.load_ledgers
    ws.load_ledgers = lambda: {"marshal": {"13-1": "done"}}  # type: ignore[method-assign, assignment]
    try:
        rows = ws.classify_remote_branches(pr_reader=pr_reader)
    finally:
        ws.load_ledgers = orig  # type: ignore[method-assign]
    assert {r.branch: r.verdict for r in rows}["dispatch/pyforge-marshal/13-1-done"] == "DELETE"


def test_remote_verdict_closed_pr_not_done_inspect(clone: Path):
    _push_branch(clone, "dispatch/pyforge-marshal/13-1-open")

    def pr_reader(branch: str):
        if branch == "dispatch/pyforge-marshal/13-1-open":
            return {"state": "closed", "head": branch}
        return None

    orig = ws.load_ledgers
    ws.load_ledgers = lambda: {"marshal": {"13-1": "backlog"}}  # type: ignore[method-assign, assignment]
    try:
        rows = ws.classify_remote_branches(pr_reader=pr_reader)
    finally:
        ws.load_ledgers = orig  # type: ignore[method-assign]
    row = {r.branch: r for r in rows}["dispatch/pyforge-marshal/13-1-open"]
    assert row.verdict == "INSPECT"
    assert "backlog" in row.reason


def test_remote_legacy_recover_prefix_keep_even_when_merged(clone: Path):
    _push_branch(clone, "recover/merged-branch", merged=True)
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    assert {r.branch: r.verdict for r in rows}["recover/merged-branch"] == "KEEP"


def test_github_pr_reader_uses_preloaded_states():
    reader = ws.github_pr_reader({"feature-x": {"state": "open", "head": "feature-x"}})
    assert reader("feature-x") == {"state": "open", "head": "feature-x"}
    assert reader("other") is None


def test_remote_execute_archive_twin_refusal_keeps_branch(clone: Path, tmp_path: Path, monkeypatch):
    _push_branch(clone, "orphan-delete-me", merged=False)

    def pr_reader(branch: str):
        if branch == "orphan-delete-me":
            return {"state": "merged", "head": branch}
        return None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)

    def refuse_push(*_a, **_k):
        return ws.preserve_refs.PushPreserveResult(
            "refs/tags/archive/heads/orphan-delete-me",
            False,
            (ws.preserve_refs.ContentGateFinding(ws.preserve_refs.ContentGateReason.SIZE_CAP, "too big"),),
        )

    monkeypatch.setattr(ws.preserve_refs, "push_preserve_ref", refuse_push)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/orphan-delete-me" in _git(clone, "ls-remote", "--heads", "origin")
    assert any(f.code == "archive-twin-refused" for f in findings)


def test_remote_dry_run_does_not_delete(clone: Path):
    _push_branch(clone, "merged-x", merged=True)
    before = _git(clone, "ls-remote", "--heads", "origin")
    ws.execute_remote_deletes(ws.classify_remote_branches(pr_reader=lambda _b: None), apply=False, preserve_dir=clone / "preserve")
    after = _git(clone, "ls-remote", "--heads", "origin")
    assert before == after


def test_remote_execute_deletes_only_delete_verdicts(clone: Path, tmp_path: Path):
    _push_branch(clone, "to-delete", merged=True)
    _push_branch(clone, "to-keep-open")

    def pr_reader(branch: str):
        if branch == "to-keep-open":
            return {"state": "open", "head": branch}
        return None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    preserve = tmp_path / "manifests"
    ws.execute_remote_deletes(rows, apply=True, preserve_dir=preserve)
    heads = _git(clone, "ls-remote", "--heads", "origin")
    assert "refs/heads/to-delete" not in heads
    assert "refs/heads/to-keep-open" in heads
    manifests = list(preserve.glob("remote-sweep-manifest-*.json"))
    assert manifests
    data = json.loads(manifests[0].read_text(encoding="utf-8"))
    assert any(r["branch"] == "to-delete" for r in data["rows"])


def test_remote_execute_writes_archive_twin_before_orphan_delete(clone: Path, tmp_path: Path):
    sha = _push_branch(clone, "orphan-delete-me", merged=False)

    def pr_reader(branch: str):
        if branch == "orphan-delete-me":
            return {"state": "merged", "head": branch}
        return None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    preserve = tmp_path / "manifests"
    ws.execute_remote_deletes(rows, apply=True, preserve_dir=preserve)
    assert "refs/heads/orphan-delete-me" not in _git(clone, "ls-remote", "--heads", "origin")
    tags = _git(clone, "ls-remote", "--tags", "origin")
    assert "refs/tags/archive/heads/orphan-delete-me" in tags
    assert sha[:8] in tags


def test_retire_ruleset_protected_refused(clone: Path, tmp_path: Path):
    _push_branch(clone, "loop/station-a")
    _push_branch(clone, "attempt-preserve/keep-me")
    rows, findings = ws.run_retire_branches(
        ["loop/station-a", "attempt-preserve/keep-me"],
        apply=False,
        preserve_dir=tmp_path / "m",
    )
    codes = {f.code for f in findings}
    assert "protected-refs-loop-branches" in codes
    assert "protected-refs-attempt-preserve-branches" in codes
    assert all(r.verdict == "REFUSE" for r in rows)


def test_retire_recovers_branch_with_archive_twin(clone: Path, tmp_path: Path):
    _push_branch(clone, "recover/wip-branch")
    rows, findings = ws.run_retire_branches(["recover/wip-branch"], apply=True, preserve_dir=tmp_path / "m")
    assert not findings
    assert rows[0].verdict == "RETIRE"
    assert "refs/heads/recover/wip-branch" not in _git(clone, "ls-remote", "--heads", "origin")
    tags = _git(clone, "ls-remote", "--tags", "origin")
    assert "refs/tags/archive/heads/recover/wip-branch" in tags


def test_retire_rejects_pattern_and_missing(clone: Path, tmp_path: Path):
    _, findings = ws.run_retire_branches(["loop/*"], apply=False, preserve_dir=tmp_path / "m")
    assert any(f.code == "invalid-name" for f in findings)
    _, findings2 = ws.run_retire_branches(["no-such-branch"], apply=False, preserve_dir=tmp_path / "m")
    assert any(f.code == "missing-branch" for f in findings2)


def test_remote_never_lists_tags_as_candidates(clone: Path):
    _git(clone, "tag", "-a", "v-test", "-m", "t", "main")
    _git(clone, "push", "-q", "origin", "v-test")
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    assert all(not r.branch.startswith("refs/tags/") for r in rows)


def test_mutation_remote_ancestor_rule():
    branch, sha = "b", "deadbeef"
    base = dict(
        pr_reader=lambda _b: None,
        checked_out=set(),
        dispatch_live=set(),
        ledgers={},
        protected_prefixes=ws.effective_protected_prefixes(),
    )

    def run():
        return ws.verdict_for_remote_branch(branch, sha, **base)[0]

    assert run() == "INSPECT"
    orig = ws.tip_is_ancestor_of_origin_main

    def always_yes(_tip):
        return True

    ws.tip_is_ancestor_of_origin_main = always_yes  # type: ignore[assignment]
    try:
        assert run() == "DELETE"
    finally:
        ws.tip_is_ancestor_of_origin_main = orig  # type: ignore[assignment]


def test_mutation_remote_open_pr_rule():
    branch, sha = "feature", "abc12345"

    def pr_open(b: str):
        return {"state": "open", "head": b} if b == branch else None

    v, _ = ws.verdict_for_remote_branch(
        branch,
        sha,
        pr_reader=pr_open,
        checked_out=set(),
        dispatch_live=set(),
        ledgers={},
        protected_prefixes=ws.effective_protected_prefixes(),
    )
    assert v == "KEEP"
    v2, _ = ws.verdict_for_remote_branch(
        branch,
        sha,
        pr_reader=lambda _b: None,
        checked_out=set(),
        dispatch_live=set(),
        ledgers={},
        protected_prefixes=ws.effective_protected_prefixes(),
    )
    assert v2 == "INSPECT"


def test_mutation_protected_floor():
    roster_empty = {"protected_refs": []}
    assert ws.is_protected_branch_name("loop/x", protected_prefixes=ws.effective_protected_prefixes(roster_empty))
    assert not ws.is_protected_branch_name("random/feature", protected_prefixes=frozenset())


# --- Story 87.8: preserve tags + engine scratch (flag on/off) -----------------

_PRESERVE_FLAG = "pyforge.marshal.preserve_refs"


def _add_worktree(repo: Path, branch: str, base: str = "main") -> Path:
    wt = repo.parent / f"wt-{branch.replace('/', '-')}"
    _git(repo, "worktree", "add", "-q", "-b", branch, str(wt), base)
    return wt


@pytest.mark.parametrize("flag_on", [True, False], ids=["on", "off"])
def test_preserve_then_delete_flag_states(
    clone: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    flag_on: bool,
):
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: flag_on)
    preserve_dir = tmp_path / "legacy-preserve"
    monkeypatch.setattr(ws, "DEFAULT_PRESERVE_DIR", preserve_dir)
    branch = "dispatch/pyforge-marshal/87-8-wt"
    wt_path = _add_worktree(clone, branch)
    (wt_path / "tracked.txt").write_text("commit me\n", encoding="utf-8")
    _git(wt_path, "add", "tracked.txt")
    _git(wt_path, "commit", "-qm", "unmerged done story work")
    (wt_path / "orphan-only.txt").write_text("keep me\n", encoding="utf-8")
    wt = ws.Worktree(
        path=str(wt_path),
        branch=branch,
        category="dispatch",
        exists=True,
        merged=False,
        unmerged_commits=1,
        ledger_status="done",
        branch_on_origin=False,
        station="marshal",
        story_key="87-8",
        reason="test preserve",
    )
    if flag_on:
        outcome = ws.preserve_worktree_as_tag(wt)
        assert outcome.refname.startswith("refs/tags/preserve/")
        assert _git(clone, "cat-file", "-e", f"{outcome.refname}^{{tree}}") == ""
        assert not list(preserve_dir.glob("*"))
        tree = _git(clone, "rev-parse", f"{outcome.refname}^{{tree}}")
        names = _git(clone, "ls-tree", "-r", "--name-only", tree)
        assert "orphan-only.txt" in names.splitlines()
    else:
        dest = ws.preserve(wt, preserve_dir)
        assert dest.is_dir()
        assert list(dest.glob("*.patch")) or (dest / "uncommitted.diff").exists()


def test_engine_scratch_unpromoted_then_promoted(clone: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    dirty = "refs/attempt-preserve-dirty/run1-deadbeef"
    _git(clone, "update-ref", dirty, _git(clone, "rev-parse", "main"))
    rows = ws.classify_engine_scratch_refs()
    by_ref = {r.refname: r for r in rows}
    assert by_ref[dirty].verdict == "KEEP"
    assert "unpromoted" in by_ref[dirty].reason
    commit = _git(clone, "rev-parse", dirty)
    refname = render_preserve_ref(commit_sha=commit, producer="bmad-loop")
    trailers = PreserveTrailers(
        producer="bmad-loop",
        provenance="machine",
        reason="test",
        source=dirty,
        run="run1",
        journal="",
        commit=commit,
    )
    tag_preserve(clone, refname=refname, commit=commit, trailers=trailers)
    assert ws.verdict_for_engine_scratch(dirty, commit)[0] == "DELETE"
    _, retired = ws.retire_promoted_engine_scratch(apply=True)
    assert dirty in retired
    proc = subprocess.run(
        ["git", "-C", str(clone), "show-ref", "--verify", dirty],
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0


@pytest.mark.parametrize("flag_on", [True, False], ids=["on", "off"])
def test_mutation_preserve_refs_flag_switches_preserve_path(
    clone: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    flag_on: bool,
):
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: flag_on)
    wt = ws.Worktree(
        path=str(clone),
        branch="feat/x",
        category="dispatch",
        exists=True,
        merged=False,
        unmerged_commits=1,
        ledger_status="done",
        station="marshal",
        story_key="1-1",
    )
    preserve_dir = tmp_path / "p"
    if flag_on:
        tag = ws.preserve_worktree_as_tag(wt)
        assert tag.refname
        assert not preserve_dir.exists()
    else:
        ws.preserve(wt, preserve_dir)
        assert preserve_dir.is_dir()


def test_mutation_engine_scratch_promotion_rule(clone: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    dirty = "refs/attempt-preserve-dirty/x"
    _git(clone, "update-ref", dirty, _git(clone, "rev-parse", "main"))
    commit = _git(clone, "rev-parse", dirty)
    assert ws.verdict_for_engine_scratch(dirty, commit)[0] == "KEEP"
    refname = render_preserve_ref(commit_sha=commit, producer="bmad-loop")
    trailers = PreserveTrailers(
        producer="bmad-loop",
        provenance="machine",
        reason="test",
        source="refs/heads/wrong-source",
        run="",
        journal="",
        commit=commit,
    )
    tag_preserve(clone, refname=refname, commit=commit, trailers=trailers)
    assert ws.verdict_for_engine_scratch(dirty, commit)[0] == "KEEP"


@flag_states(_PRESERVE_FLAG)
def test_preserve_refs_flag_states_decorator_contract(flag_provider: dict[str, bool]):
    """CAP-4 two-state hook for ``flag-gate-check`` (OpenFeature path)."""
    pytest.importorskip("openfeature")
    assert flag_provider[_PRESERVE_FLAG] in (True, False)


def test_local_branch_delete_skips_tag_names(clone: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    _git(clone, "tag", "-a", "not-a-branch", "-m", "t", "main")
    calls: list[tuple[str, ...]] = []

    def fake_git(*args, cwd=None):
        calls.append(tuple(args))
        if args[:2] == ("branch", "--merged"):
            return "not-a-branch \nmain \n", 0
        if args[:2] == ("merge-base", "--is-ancestor"):
            return "", 0
        if args[0] == "rev-parse" and "--verify" in args:
            ref = args[-1]
            if ref.startswith("refs/tags/not-a-branch"):
                return "", 0
            return "", 1
        if args[:2] == ("branch", "-D"):
            raise AssertionError("must not delete tag-shaped names")
        return "", 0

    monkeypatch.setattr(ws, "_git", fake_git)
    deleted, _, _ = ws.delete_merged_local_branches(apply=True)
    assert deleted == 0


def _squash_merge_a_branch(clone: Path, name: str) -> None:
    """Put `name` on main by a squash merge: its tip is not an ancestor of main, only patch-equivalent."""
    _git(clone, "checkout", "-q", "-b", name)
    (clone / f"{name}.txt").write_text("squashed\n", encoding="utf-8")
    _git(clone, "add", f"{name}.txt")
    _git(clone, "commit", "-qm", f"add {name}")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "merge", "--squash", name)
    _git(clone, "commit", "-qm", f"squash {name}")


def test_a_squash_merged_branch_is_patch_equivalent_by_patch_id(clone: Path, monkeypatch: pytest.MonkeyPatch):
    """`branch_merged_by_patch_id` on a real squash merge (its tip is no ancestor of main) and on a branch whose
    change main does not carry."""
    monkeypatch.chdir(clone)
    _squash_merge_a_branch(clone, "squash-me")
    _git(clone, "checkout", "-q", "-b", "unmerged")
    (clone / "unmerged.txt").write_text("not on main\n", encoding="utf-8")
    _git(clone, "add", "unmerged.txt")
    _git(clone, "commit", "-qm", "add unmerged")
    _git(clone, "checkout", "-q", "main")
    ancestry = subprocess.run(
        ["git", "-C", str(clone), "merge-base", "--is-ancestor", "refs/heads/squash-me", "refs/heads/main"],
        capture_output=True,
    )
    assert ancestry.returncode == 1  # the premise: squash-me is NOT an ancestor of main
    assert ws.branch_merged_by_patch_id("squash-me") is True
    assert ws.branch_merged_by_patch_id("unmerged") is False


def test_apply_never_deletes_a_squash_merged_branch(clone: Path, monkeypatch: pytest.MonkeyPatch):
    """A squash-merged branch is patch-equivalent, not an ancestor: the sweep must not `git branch -D` it, dry run
    or apply (the script reports patch-equivalent branches and never deletes them)."""
    monkeypatch.chdir(clone)
    _squash_merge_a_branch(clone, "squash-me")
    for apply in (False, True):
        deleted, _kept, _patch = ws.delete_merged_local_branches(apply=apply)
        assert deleted == 0
        assert _git(clone, "rev-parse", "--verify", "refs/heads/squash-me")


def test_a_patch_equivalent_branch_is_reported_and_never_deleted(monkeypatch: pytest.MonkeyPatch):
    """The reporting arm itself: a listed branch that is not an ancestor but is patch-equivalent lands in the
    third return value and `git branch -D` is never run, even under apply."""
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    monkeypatch.setattr(ws, "branch_merged_by_patch_id", lambda name: name == "squashed")

    def fake_git(*args, cwd=None):
        if args[:2] == ("branch", "--merged"):
            return "squashed \nmain \n", 0
        if args[:2] == ("merge-base", "--is-ancestor"):
            return "", 1
        if args[0] == "rev-parse" and "--verify" in args:
            return "", 1
        if args[:2] == ("branch", "-D"):
            raise AssertionError("must not delete a patch-equivalent branch")
        return "", 0

    monkeypatch.setattr(ws, "_git", fake_git)
    deleted, kept, patch = ws.delete_merged_local_branches(apply=True)
    assert (deleted, kept, patch) == (0, [], ["squashed"])


def test_a_merged_stale_lock_is_unlocked_and_removed(clone, monkeypatch):
    monkeypatch.chdir(clone)
    wt = clone.parent / "wt-locked"
    _git(clone, "worktree", "add", "-q", "-b", "locked-feature", str(wt), "main")
    _git(clone, "worktree", "lock", "--reason", _AGENT_LOCK, str(wt))
    item = _wt(
        path=str(wt),
        branch="locked-feature",
        locked=True,
        lock_reason=_AGENT_LOCK,
        merged=True,
        verdict="STALE-LOCK",
        dirty_files=[],
    )
    assert ws.effective_execute_verdict(item) == "DELETE"
    assert ws.remove_worktree(item, unlock_first=True) is True
    assert not wt.exists()


# --- Story 87.20: a twin name the grammar refuses, a twin name another commit holds, and `main` ---


def _manifest_rows(preserve_dir: Path) -> dict[str, dict]:
    manifests = sorted(preserve_dir.glob("remote-sweep-manifest-*.json"))
    assert len(manifests) == 1
    data = json.loads(manifests[0].read_text(encoding="utf-8"))
    return {row["branch"]: row for row in data["rows"]}


def test_remote_execute_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses(clone: Path, tmp_path: Path):
    """A dated name is a finding: the branch stays, the rows after it still run, the manifest is rewritten."""
    _push_branch(clone, "a-merged", merged=True)
    _push_branch(clone, "durations-probe-2026-11-27")
    _push_branch(clone, "z-merged", merged=True)

    def pr_reader(branch: str):
        if branch == "durations-probe-2026-11-27":
            return {"state": "merged", "head": branch}
        return None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    assert {r.branch: r.verdict for r in rows}["durations-probe-2026-11-27"] == "DELETE"
    preserve = tmp_path / "manifests"
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=preserve)

    heads = _git(clone, "ls-remote", "--heads", "origin")
    assert "refs/heads/durations-probe-2026-11-27" in heads
    assert "refs/heads/a-merged" not in heads
    assert "refs/heads/z-merged" not in heads
    refused = [f for f in findings if f.branch == "durations-probe-2026-11-27"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert "date" in refused[0].message
    assert "send that tag to origin" in refused[0].message
    assert _git(clone, "tag", "--list", "archive/*") == ""
    row = _manifest_rows(preserve)["durations-probe-2026-11-27"]
    assert "archive twin refused" in row["reason"]
    assert row["archive_tag"] == ""


def test_retire_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses(clone: Path, tmp_path: Path):
    _push_branch(clone, "recover/probe-2026-11-27")
    preserve = tmp_path / "m"
    rows, findings = ws.run_retire_branches(["recover/probe-2026-11-27"], apply=True, preserve_dir=preserve)
    assert [r.verdict for r in rows] == ["REFUSE"]
    assert [f.code for f in findings] == ["archive-twin-refused"]
    assert "refs/heads/recover/probe-2026-11-27" in _git(clone, "ls-remote", "--heads", "origin")
    assert _manifest_rows(preserve)["recover/probe-2026-11-27"]["verdict"] == "REFUSE"


def test_local_branch_delete_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses(
    clone: Path, monkeypatch: pytest.MonkeyPatch
):
    """Merged into an unpushed local main, so its tip would orphan: the twin is refused and the branch kept."""
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    _git(clone, "checkout", "-q", "-b", "probe-2026-11-27")
    (clone / "probe.txt").write_text("probe\n", encoding="utf-8")
    _git(clone, "add", "probe.txt")
    _git(clone, "commit", "-qm", "probe")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "merge", "-q", "--no-ff", "probe-2026-11-27", "-m", "merge probe")
    deleted, kept, _ = ws.delete_merged_local_branches(apply=True)
    assert deleted == 0
    assert kept == ["probe-2026-11-27"]
    assert _git(clone, "branch", "--list", "probe-2026-11-27")
    assert _git(clone, "tag", "--list", "archive/*") == ""


def test_an_archive_twin_name_another_commit_holds_keeps_the_branch(clone: Path, tmp_path: Path):
    """A reused name: archive/heads/<name> already holds an older, unrelated tip, so it does not hold this one."""
    _git(clone, "checkout", "-q", "-b", "older-use")
    (clone / "older.txt").write_text("older\n", encoding="utf-8")
    _git(clone, "add", "older.txt")
    _git(clone, "commit", "-qm", "older use of the name")
    older = _git(clone, "rev-parse", "HEAD")
    _git(clone, "tag", "-a", "archive/heads/reused-name", "-m", "older twin", older)
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-D", "older-use")
    tip = _push_branch(clone, "reused-name")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "reused-name" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/reused-name" in _git(clone, "ls-remote", "--heads", "origin")
    refused = [f for f in findings if f.branch == "reused-name"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert older[:8] in refused[0].message
    assert _git(clone, "rev-parse", "archive/heads/reused-name^{commit}") == older
    assert "refs/tags/archive/heads/reused-name" not in _git(clone, "ls-remote", "--tags", "origin")
    assert tip != older


@pytest.mark.parametrize("name", ["main", "refs/heads/main"])
def test_retire_refuses_main(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str):
    """No roster entry covers refs/heads/main and the code floor marks it protected, so only GitHub stood in the way."""
    main_sha = _git(clone, "rev-parse", "refs/remotes/origin/main")
    attempted: list[str] = []
    real_delete = ws.delete_remote_branch

    def spy_delete(branch: str) -> tuple[bool, str]:
        attempted.append(branch)
        return real_delete(branch)

    monkeypatch.setattr(ws, "delete_remote_branch", spy_delete)
    rows, findings = ws.run_retire_branches([name], apply=True, preserve_dir=tmp_path / "m")
    assert attempted == []
    assert [r.verdict for r in rows] == ["REFUSE"]
    assert [f.code for f in findings] == ["main-refused"]
    assert f"{main_sha}\trefs/heads/main" in _git(clone, "ls-remote", "--heads", "origin")


def test_execute_reports_a_local_branch_its_refused_twin_kept(
    clone: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    """`main()` used to discard the local path's `kept` list, so a refused twin kept its branch in silence."""
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    monkeypatch.setattr(ws, "list_worktrees", lambda: [])
    monkeypatch.setattr(ws, "list_orphan_dirs", lambda _registered: [])
    monkeypatch.setattr(ws, "live_cwds", lambda: [])
    monkeypatch.setattr(ws, "load_ledgers", lambda: {})
    monkeypatch.setattr(ws, "origin_heads", lambda: set())
    _git(clone, "checkout", "-q", "-b", "probe-2026-11-27")
    (clone / "probe.txt").write_text("probe\n", encoding="utf-8")
    _git(clone, "add", "probe.txt")
    _git(clone, "commit", "-qm", "probe")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "merge", "-q", "--no-ff", "probe-2026-11-27", "-m", "merge probe")
    assert ws.main(["--execute", "--delete-merged-local-branches", "--format", "json"]) == 0
    results = json.loads(capsys.readouterr().out)["results"]
    assert results["branches_deleted"] == 0
    assert results["branches_kept"] == ["probe-2026-11-27"]
    assert ws.main(["--execute", "--delete-merged-local-branches"]) == 0
    assert "local branches kept, not deleted: probe-2026-11-27" in capsys.readouterr().out


# --- Story 87.20, review B1: an origin delete needs the tip held on origin, not by a local tag only ---


def _refuse_every_push(monkeypatch: pytest.MonkeyPatch, detail: str = "purge-listed") -> None:
    def refuse_push(_repo, refname, **_k):
        return ws.preserve_refs.PushPreserveResult(
            refname,
            False,
            (ws.preserve_refs.ContentGateFinding(ws.preserve_refs.ContentGateReason.PURGE_SHA, detail),),
        )

    monkeypatch.setattr(ws.preserve_refs, "push_preserve_ref", refuse_push)


def test_a_twin_the_gate_kept_local_still_keeps_its_branch_on_the_next_run(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """Run 1 leaves a local twin the gate refused to push; run 2 must not read that local tag as a hold on origin."""
    tip = _push_branch(clone, "gated")
    _refuse_every_push(monkeypatch)

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "gated" else None

    for run in (1, 2):
        rows = ws.classify_remote_branches(pr_reader=pr_reader)
        findings, rows = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / f"m{run}")
        assert "refs/heads/gated" in _git(clone, "ls-remote", "--heads", "origin"), f"deleted on run {run}"
        assert [f.code for f in findings if f.branch == "gated"] == ["archive-twin-refused"], f"run {run}"
        assert {r.branch: r.verdict for r in rows}["gated"] == "REFUSE"
    assert _git(clone, "rev-parse", "archive/heads/gated^{commit}") == tip
    assert _git(clone, "ls-remote", "--tags", "origin") == ""


def test_a_retire_whose_twin_the_gate_kept_local_keeps_its_branch_on_the_next_run(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    _push_branch(clone, "recover/gated")
    _refuse_every_push(monkeypatch)
    for run in (1, 2):
        rows, findings = ws.run_retire_branches(["recover/gated"], apply=True, preserve_dir=tmp_path / f"m{run}")
        assert [r.verdict for r in rows] == ["REFUSE"], f"run {run}"
        assert [f.code for f in findings] == ["archive-twin-refused"], f"run {run}"
        assert "refs/heads/recover/gated" in _git(clone, "ls-remote", "--heads", "origin"), f"deleted on run {run}"


def test_a_twin_name_origin_holds_for_another_commit_keeps_the_branch_on_every_run(clone: Path, tmp_path: Path):
    """Origin serves archive/heads/clash at an older tip this clone never fetched: the new clash stays, run after run."""
    _git(clone, "checkout", "-q", "-b", "clash-older")
    (clone / "older.txt").write_text("older\n", encoding="utf-8")
    _git(clone, "add", "older.txt")
    _git(clone, "commit", "-qm", "older clash")
    older = _git(clone, "rev-parse", "HEAD")
    _git(clone, "tag", "-a", "archive/heads/clash", "-m", "older twin", older)
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/clash")
    _git(clone, "tag", "-d", "archive/heads/clash")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-D", "clash-older")
    _push_branch(clone, "clash")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "clash" else None

    for run in (1, 2):
        rows = ws.classify_remote_branches(pr_reader=pr_reader)
        findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / f"m{run}")
        assert "refs/heads/clash" in _git(clone, "ls-remote", "--heads", "origin"), f"deleted on run {run}"
        refused = [f for f in findings if f.branch == "clash"]
        assert [f.code for f in refused] == ["archive-twin-refused"], f"run {run}"
        assert older[:8] in refused[0].message
    assert _git(clone, "tag", "--list", "archive/*") == ""


def test_a_twin_origin_already_serves_at_the_tip_lets_the_delete_go_without_a_push(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """Another machine already pushed archive/heads/done-elsewhere at this tip: origin holds it, so no push is needed."""
    tip = _push_branch(clone, "done-elsewhere")
    _git(clone, "tag", "-a", "archive/heads/done-elsewhere", "-m", "twin", tip)
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/done-elsewhere")
    _git(clone, "tag", "-d", "archive/heads/done-elsewhere")
    _refuse_every_push(monkeypatch)

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "done-elsewhere" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert not findings
    assert "refs/heads/done-elsewhere" not in _git(clone, "ls-remote", "--heads", "origin")


def test_the_manifest_keeps_each_rows_outcome_when_a_later_row_raises(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """Review N2: the rewrite runs in a finally, so a row that raises cannot leave earlier deletes unrecorded."""
    _push_branch(clone, "a-orphan")
    _push_branch(clone, "b-orphan")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch}

    real_delete = ws.delete_remote_branch

    def delete_then_crash(branch: str) -> tuple[bool, str]:
        if branch == "b-orphan":
            raise RuntimeError("simulated crash on the second row")
        return real_delete(branch)

    monkeypatch.setattr(ws, "delete_remote_branch", delete_then_crash)
    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    preserve = tmp_path / "m"
    with pytest.raises(RuntimeError):
        ws.execute_remote_deletes(rows, apply=True, preserve_dir=preserve)
    assert _manifest_rows(preserve)["a-orphan"]["archive_tag"] == "refs/tags/archive/heads/a-orphan"


def test_an_unreadable_preserve_tag_keeps_engine_scratch_instead_of_raising(
    clone: Path, monkeypatch: pytest.MonkeyPatch
):
    """Review N3: a preserve tag with no trailers (a lightweight tag) made list_preserves raise out of main()."""
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    _git(clone, "checkout", "-q", "-b", "attempt-preserve/scratch")
    (clone / "scratch.txt").write_text("scratch\n", encoding="utf-8")
    _git(clone, "add", "scratch.txt")
    _git(clone, "commit", "-qm", "scratch")
    commit = _git(clone, "rev-parse", "HEAD")
    _git(clone, "checkout", "-q", "main")
    lightweight = render_preserve_ref(commit_sha=commit, producer="hand")
    _git(clone, "update-ref", lightweight, commit)
    rows = ws.classify_engine_scratch_refs()
    scratch = [r for r in rows if r.refname == "refs/heads/attempt-preserve/scratch"]
    assert [r.verdict for r in scratch] == ["KEEP"]
    assert "cannot read the preserve tags" in scratch[0].reason


# --- Story 87.20, review round 2: never publish a local twin's commits; read origin's own twin by ancestry ---


def test_a_local_twin_at_a_never_pushed_descendant_keeps_the_branch_and_publishes_nothing(
    clone: Path, bare_origin: Path, tmp_path: Path
):
    """R2-B1: reusing a local twin that only contains the tip pushed commits that never left this machine."""
    tip = _push_branch(clone, "feat")
    _git(clone, "checkout", "-q", "feat")
    (clone / "local-only.txt").write_text("never pushed\n", encoding="utf-8")
    _git(clone, "add", "local-only.txt")
    _git(clone, "commit", "-qm", "never pushed")
    child = _git(clone, "rev-parse", "HEAD")
    _git(clone, "tag", "-a", "archive/heads/feat", "-m", "local twin", child)
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-f", "feat", tip)

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "feat" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, rows = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/feat" in _git(clone, "ls-remote", "--heads", "origin")
    refused = [f for f in findings if f.branch == "feat"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert child[:8] in refused[0].message
    assert {r.branch: r.verdict for r in rows}["feat"] == "REFUSE"
    assert _git(clone, "ls-remote", "--tags", "origin") == ""
    probe = subprocess.run(["git", "-C", str(bare_origin), "cat-file", "-e", f"{child}^{{commit}}"], capture_output=True)
    assert probe.returncode != 0, "the never-pushed commit reached origin"


def test_origins_own_twin_at_a_descendant_this_clone_holds_lets_the_delete_go(clone: Path, tmp_path: Path):
    """R2-N1: origin's archive/heads/<branch> at a commit that contains the tip already holds it on origin."""
    tip = _push_branch(clone, "later")
    _git(clone, "checkout", "-q", "-b", "later-next", tip)
    (clone / "next.txt").write_text("next\n", encoding="utf-8")
    _git(clone, "add", "next.txt")
    _git(clone, "commit", "-qm", "next")
    descendant = _git(clone, "rev-parse", "HEAD")
    _git(clone, "tag", "-a", "archive/heads/later", "-m", "twin", descendant)
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/later")
    _git(clone, "tag", "-d", "archive/heads/later")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-D", "later-next")
    before = _git(clone, "ls-remote", "--tags", "origin")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "later" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert not findings
    assert "refs/heads/later" not in _git(clone, "ls-remote", "--heads", "origin")
    assert _git(clone, "ls-remote", "--tags", "origin") == before


def test_origins_own_twin_at_a_commit_this_clone_lacks_says_to_fetch_it(
    clone: Path, bare_origin: Path, tmp_path: Path
):
    """R2-N1: when the clone cannot tell whether origin's twin holds the tip, the finding says how to let it tell."""
    tip = _push_branch(clone, "elsewhere")
    other = tmp_path / "other"
    subprocess.run(["git", "clone", "-q", str(bare_origin), str(other)], check=True, capture_output=True)
    _git(other, "config", "user.email", "t@example.com")
    _git(other, "config", "user.name", "T")
    _git(other, "checkout", "-q", "-b", "elsewhere-next", tip)
    (other / "next.txt").write_text("next\n", encoding="utf-8")
    _git(other, "add", "next.txt")
    _git(other, "commit", "-qm", "next elsewhere")
    descendant = _git(other, "rev-parse", "HEAD")
    _git(other, "tag", "-a", "archive/heads/elsewhere", "-m", "twin", descendant)
    _git(other, "push", "-q", "origin", "refs/tags/archive/heads/elsewhere")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "elsewhere" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/elsewhere" in _git(clone, "ls-remote", "--heads", "origin")
    refused = [f for f in findings if f.branch == "elsewhere"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert descendant[:8] in refused[0].message
    assert "fetch" in refused[0].message


# --- Story 87.21, review round 3 nits: a way out, a true message, and the holding tag in the manifest ---


def test_a_twin_name_origin_holds_for_an_older_tip_names_the_hand_route(clone: Path, tmp_path: Path):
    """R3-N1: origin's archive/heads/<branch> holds the branch's older tip and the ruleset forbids moving it."""
    older = _push_branch(clone, "again")
    _git(clone, "tag", "-a", "archive/heads/again", "-m", "older twin", older)
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/again")
    _git(clone, "tag", "-d", "archive/heads/again")
    _git(clone, "checkout", "-q", "-b", "again-next", "main")
    (clone / "again-next.txt").write_text("next\n", encoding="utf-8")
    _git(clone, "add", "again-next.txt")
    _git(clone, "commit", "-qm", "again, unrelated to the older tip")
    _git(clone, "push", "-q", "-f", "origin", "again-next:refs/heads/again")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "fetch", "-q", "origin")

    def pr_reader(branch: str):
        return {"state": "merged", "head": branch} if branch == "again" else None

    rows = ws.classify_remote_branches(pr_reader=pr_reader)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/again" in _git(clone, "ls-remote", "--heads", "origin")
    refused = [f for f in findings if f.branch == "again"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert older[:8] in refused[0].message
    assert "send that tag to origin" in refused[0].message


def test_a_local_twin_name_held_by_another_commit_names_the_hand_route(clone: Path, tmp_path: Path):
    _git(clone, "checkout", "-q", "-b", "older-use")
    (clone / "older.txt").write_text("older\n", encoding="utf-8")
    _git(clone, "add", "older.txt")
    _git(clone, "commit", "-qm", "older use of the name")
    _git(clone, "tag", "-a", "archive/heads/reused", "-m", "older twin", "HEAD")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-D", "older-use")
    _push_branch(clone, "reused")
    rows = ws.classify_remote_branches(pr_reader=lambda b: {"state": "merged", "head": b} if b == "reused" else None)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    refused = [f for f in findings if f.branch == "reused"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert "send that tag to origin" in refused[0].message


def test_a_tip_this_clone_never_fetched_says_to_fetch_the_branch(clone: Path, bare_origin: Path, tmp_path: Path):
    """R3-N2: the tip exists only on origin, so no local tag can be written; the finding says why."""
    other = tmp_path / "other"
    subprocess.run(["git", "clone", "-q", str(bare_origin), str(other)], check=True, capture_output=True)
    _git(other, "config", "user.email", "t@example.com")
    _git(other, "config", "user.name", "T")
    _git(other, "checkout", "-q", "-b", "unfetched")
    (other / "u.txt").write_text("u\n", encoding="utf-8")
    _git(other, "add", "u.txt")
    _git(other, "commit", "-qm", "unfetched")
    tip = _git(other, "rev-parse", "HEAD")
    _git(other, "push", "-q", "origin", "unfetched")
    rows = ws.classify_remote_branches(
        pr_reader=lambda b: {"state": "merged", "head": b} if b == "unfetched" else None
    )
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert "refs/heads/unfetched" in _git(clone, "ls-remote", "--heads", "origin")
    refused = [f for f in findings if f.branch == "unfetched"]
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert tip[:8] in refused[0].message
    assert "does not have" in refused[0].message
    assert "fetch" in refused[0].message


def test_the_manifest_names_origins_own_twin_that_holds_the_tip(clone: Path, tmp_path: Path):
    """R3-N3: origin's archive/heads/<branch> at a descendant holds the deleted tip; the manifest says which tag."""
    tip = _push_branch(clone, "later")
    _git(clone, "checkout", "-q", "-b", "later-next", tip)
    (clone / "next.txt").write_text("next\n", encoding="utf-8")
    _git(clone, "add", "next.txt")
    _git(clone, "commit", "-qm", "next")
    _git(clone, "tag", "-a", "archive/heads/later", "-m", "twin", "HEAD")
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/later")
    _git(clone, "tag", "-d", "archive/heads/later")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "branch", "-D", "later-next")
    rows = ws.classify_remote_branches(pr_reader=lambda b: {"state": "merged", "head": b} if b == "later" else None)
    preserve = tmp_path / "m"
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=preserve)
    assert not findings
    assert _manifest_rows(preserve)["later"]["archive_tag"] == "refs/tags/archive/heads/later"


def test_the_hand_route_for_a_dated_branch_lets_the_next_sweep_delete_it(clone: Path, tmp_path: Path):
    """The route the finding names: a date-free archive tag at the tip, sent to origin, holds it; the sweep deletes it."""
    tip = _push_branch(clone, "durations-probe-2026-11-27")
    pr_reader = lambda b: {"state": "merged", "head": b} if b == "durations-probe-2026-11-27" else None  # noqa: E731
    findings, _ = ws.execute_remote_deletes(
        ws.classify_remote_branches(pr_reader=pr_reader), apply=True, preserve_dir=tmp_path / "m1"
    )
    assert [f.code for f in findings] == ["archive-twin-refused"]
    _git(clone, "tag", "-a", "archive/heads/durations-probe", "-m", f"durations-probe-2026-11-27 at {tip}", tip)
    _git(clone, "push", "-q", "origin", "refs/tags/archive/heads/durations-probe")
    preserve = tmp_path / "m2"
    findings, _ = ws.execute_remote_deletes(
        ws.classify_remote_branches(pr_reader=pr_reader), apply=True, preserve_dir=preserve
    )
    assert not findings
    assert "refs/heads/durations-probe-2026-11-27" not in _git(clone, "ls-remote", "--heads", "origin")
    assert _manifest_rows(preserve)["durations-probe-2026-11-27"]["archive_tag"] == "refs/tags/archive/heads/durations-probe"


# --- Story 87.22: every refusal names its next step, and the local path says why it kept a branch ---


def _sweep_one_merged_branch(clone: Path, tmp_path: Path, name: str) -> list:
    _push_branch(clone, name)
    rows = ws.classify_remote_branches(pr_reader=lambda b: {"state": "merged", "head": b} if b == name else None)
    findings, _ = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    assert f"refs/heads/{name}" in _git(clone, "ls-remote", "--heads", "origin")
    return [f for f in findings if f.branch == name]


def test_a_content_gate_refusal_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    _refuse_every_push(monkeypatch, detail="probe-gate-detail")
    refused = _sweep_one_merged_branch(clone, tmp_path, "gated")
    assert [f.code for f in refused] == ["archive-twin-refused"]
    assert "probe-gate-detail" in refused[0].message
    assert "content gate" in refused[0].message and "re-run" in refused[0].message


def test_a_push_error_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    def push_error(*_a, **_k):
        raise ws.preserve_refs.PreserveGitError("remote hung up")

    monkeypatch.setattr(ws.preserve_refs, "push_preserve_ref", push_error)
    refused = _sweep_one_merged_branch(clone, tmp_path, "push-error")
    assert "remote hung up" in refused[0].message
    assert "re-run" in refused[0].message


def test_an_unreadable_origin_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "origin_preserve_and_archive_tags", lambda: None)
    refused = _sweep_one_merged_branch(clone, tmp_path, "blind")
    assert "cannot read origin" in refused[0].message
    assert "re-run" in refused[0].message


def test_a_failed_local_tag_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    real_git = ws._git

    def tag_fails(*args: str, cwd=None):
        if args and args[0] == "tag":
            return "", 1
        return real_git(*args, cwd=cwd)

    monkeypatch.setattr(ws, "_git", tag_fails)
    refused = _sweep_one_merged_branch(clone, tmp_path, "no-tag")
    assert "failed to create local archive tag" in refused[0].message
    assert "re-run" in refused[0].message


def test_a_refused_remote_delete_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "delete_remote_branch", lambda _b: (False, ws.DELETE_REFUSED))
    _push_branch(clone, "stuck", merged=True)
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    findings, rows = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    stuck = [f for f in findings if f.branch == "stuck"]
    assert [f.code for f in stuck] == ["github-delete-refused"]
    assert "hand the operator" in stuck[0].message
    assert stuck[0].message.count("still on origin") + stuck[0].message.count("stays on origin") <= 1
    assert {r.branch: r.verdict for r in rows}["stuck"] == "REFUSE"


def test_a_delete_that_merely_failed_says_to_re_run_and_blames_no_ruleset(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """Review F1 of PR #2483: an unconfirmed failure (network, origin down) is not a ruleset refusal."""
    monkeypatch.setattr(ws, "delete_remote_branch", lambda _b: (False, ws.DELETE_FAILED))
    _push_branch(clone, "flaky", merged=True)
    _push_branch(clone, "recover/flaky")
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    findings, rows = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    _, retire_findings = ws.run_retire_branches(["recover/flaky"], apply=True, preserve_dir=tmp_path / "r")
    for found in ([f for f in findings if f.branch == "flaky"], retire_findings):
        assert [f.code for f in found] == ["github-delete-refused"]
        message = found[0].message
        assert "could not confirm" in message and "re-run" in message
        assert "ruleset" not in message and "hand the operator" not in message


def test_a_refused_retire_delete_names_its_next_step(clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(ws, "delete_remote_branch", lambda _b: (False, ws.DELETE_REFUSED))
    _push_branch(clone, "recover/stuck", merged=True)
    rows, findings = ws.run_retire_branches(["recover/stuck"], apply=True, preserve_dir=tmp_path / "r")
    assert [r.verdict for r in rows] == ["REFUSE"]
    assert [f.code for f in findings] == ["github-delete-refused"]
    # Review N3 of PR #2483: --retire is already the operator's act, so the way out is on GitHub, not back to them.
    assert "hand the operator" not in findings[0].message
    assert "ruleset" in findings[0].message and "--retire" in findings[0].message


def test_the_local_path_reports_why_it_kept_each_branch(
    clone: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    """Review N2 of PR #2482: delete_merged_local_branches threw the refusal reason away."""
    monkeypatch.setattr(ws, "preserve_refs_flag_on", lambda: True)
    monkeypatch.setattr(ws, "list_worktrees", lambda: [])
    monkeypatch.setattr(ws, "list_orphan_dirs", lambda _registered: [])
    monkeypatch.setattr(ws, "live_cwds", lambda: [])
    monkeypatch.setattr(ws, "load_ledgers", lambda: {})
    monkeypatch.setattr(ws, "origin_heads", lambda: set())
    _git(clone, "checkout", "-q", "-b", "probe-2026-11-27")
    (clone / "probe.txt").write_text("probe\n", encoding="utf-8")
    _git(clone, "add", "probe.txt")
    _git(clone, "commit", "-qm", "probe")
    _git(clone, "checkout", "-q", "main")
    _git(clone, "merge", "-q", "--no-ff", "probe-2026-11-27", "-m", "merge probe")
    reasons: dict[str, str] = {}
    _, kept, _ = ws.delete_merged_local_branches(apply=True, reasons=reasons)
    assert kept == ["probe-2026-11-27"]
    assert "date" in reasons["probe-2026-11-27"] and "send that tag to origin" in reasons["probe-2026-11-27"]
    assert ws.main(["--execute", "--delete-merged-local-branches", "--format", "json"]) == 0
    results = json.loads(capsys.readouterr().out)["results"]
    assert results["branches_kept"] == ["probe-2026-11-27"]
    assert "date" in results["branches_kept_reasons"]["probe-2026-11-27"]
    assert ws.main(["--execute", "--delete-merged-local-branches"]) == 0
    out = capsys.readouterr().out
    assert "local branches kept, not deleted: probe-2026-11-27" in out
    kept_lines = [ln for ln in out.splitlines() if ln.startswith("  kept probe-2026-11-27: ")]
    assert len(kept_lines) == 1 and "date" in kept_lines[0]


# --- Story 87.23: delete_remote_branch tells a refused delete from a failed one, against real git ---


def _refuse_deletes_on(bare: Path) -> None:
    """A pre-receive hook on the bare origin that refuses every ref delete (branch or tag), as a ruleset would.

    The repo-local core.hooksPath outranks a global one, and the hooks directory is made when a template left it out
    (review N1 of PR #2484), so the machine's own git config cannot disarm the hook.
    """
    hook = bare / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    _git(bare, "config", "core.hooksPath", str(hook.parent))
    hook.write_text(
        "#!/bin/sh\n"
        "while read old new ref; do\n"
        '  case "$new" in *[!0]*) ;; *) echo "deletion of $ref refused" >&2; exit 1 ;; esac\n'
        "done\n"
        "exit 0\n",
        encoding="utf-8",
    )
    hook.chmod(0o755)


def test_delete_remote_branch_reports_a_refusal_when_origin_keeps_the_branch(clone: Path, bare_origin: Path):
    """Review R2-N1 of PR #2483: origin refuses the delete and still lists the branch."""
    _push_branch(clone, "kept-by-origin", merged=True)
    _refuse_deletes_on(bare_origin)
    assert ws.delete_remote_branch("kept-by-origin") == (False, ws.DELETE_REFUSED)
    assert "refs/heads/kept-by-origin" in _git(clone, "ls-remote", "--heads", "origin")


def test_delete_remote_branch_reports_a_failure_when_origin_cannot_be_reached(
    clone: Path, bare_origin: Path, tmp_path: Path
):
    """Review R2-N1 of PR #2483: the push fails and the sweep cannot read origin to confirm the branch's state."""
    _push_branch(clone, "unconfirmed", merged=True)
    _git(clone, "remote", "set-url", "origin", str(tmp_path / "gone.git"))
    assert ws.delete_remote_branch("unconfirmed") == (False, ws.DELETE_FAILED)
    assert "refs/heads/unconfirmed" in _git(bare_origin, "for-each-ref", "refs/heads/")


def test_a_real_refused_delete_reaches_both_paths_as_a_confirmed_refusal(
    clone: Path, bare_origin: Path, tmp_path: Path
):
    """No stand-in for delete_remote_branch: the hook's refusal is blamed on a rule on --remote and on --retire."""
    _push_branch(clone, "stuck", merged=True)
    _push_branch(clone, "recover/stuck", merged=True)
    _refuse_deletes_on(bare_origin)
    rows = ws.classify_remote_branches(pr_reader=lambda _b: None)
    findings, rows = ws.execute_remote_deletes(rows, apply=True, preserve_dir=tmp_path / "m")
    remote = [f for f in findings if f.branch == "stuck"]
    assert [f.code for f in remote] == ["github-delete-refused"]
    assert "still lists the branch" in remote[0].message and "hand the operator" in remote[0].message
    assert {r.branch: r.verdict for r in rows}["stuck"] == "REFUSE"
    retire_rows, retired = ws.run_retire_branches(["recover/stuck"], apply=True, preserve_dir=tmp_path / "r")
    assert [r.verdict for r in retire_rows] == ["REFUSE"]
    assert [f.code for f in retired] == ["github-delete-refused"]
    assert "still lists the branch" in retired[0].message and "re-run --retire" in retired[0].message
    heads = _git(clone, "ls-remote", "--heads", "origin")
    assert "refs/heads/stuck" in heads and "refs/heads/recover/stuck" in heads


# --- Story 87.24: the delete-refusing test hook ignores the machine's own git config ---


@pytest.mark.parametrize("hostile", ["core.hooksPath", "init.templateDir"])
def test_the_refusing_hook_holds_under_a_hostile_global_git_config(
    clone: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, hostile: str
):
    """Review N1 of PR #2484: a global core.hooksPath, or a template with no hooks/, must not disarm the hook."""
    config = tmp_path / "hostile.gitconfig"
    if hostile == "core.hooksPath":
        config.write_text(f"[core]\n\thooksPath = {tmp_path / 'elsewhere'}\n", encoding="utf-8")
    else:
        (tmp_path / "empty-template").mkdir()
        config.write_text(f"[init]\n\ttemplateDir = {tmp_path / 'empty-template'}\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    bare = tmp_path / "hostile-origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(bare)], check=True)
    _git(clone, "remote", "set-url", "origin", str(bare))
    _git(clone, "push", "-q", "origin", "main")
    _push_branch(clone, "kept-anyway", merged=True)
    _refuse_deletes_on(bare)
    assert ws.delete_remote_branch("kept-anyway") == (False, ws.DELETE_REFUSED)
    assert "refs/heads/kept-anyway" in _git(bare, "for-each-ref", "refs/heads/")


# Marshal Story 139.18 (MARSHL-CAP-60, MARSHL-CAP-312): the sweep reads each station's story statuses from its
# initiative in the ticket tree and judges them through marshal's status table; it finds the dispatch runs through
# pyforge.core.planning_store.execution_dir. Never a non-dry run on a real repository: these drive the functions.


def _sweep_store(root: Path) -> None:
    from pyforge.testing_kit import ticket_store as kit

    kit.build_store(
        root,
        [
            kit.Initiative(
                "marshal",
                [
                    kit.Epic(
                        139,
                        "Ticket tree",
                        [
                            kit.Entry(1, "Landed", story={}, plan=kit.Plan(status="done")),
                            kit.Entry(2, "Built", story={}, plan=kit.Plan(status="built")),
                            kit.Entry(3, "Waits", story={}),
                        ],
                    )
                ],
            ),
            kit.Initiative("doctor", [kit.Epic(83, "Trace", [kit.Entry(1, "Review", story={}, plan=kit.Plan(status="in-review"))])]),
        ],
    )


def test_load_ledgers_reads_each_station_s_ticket_tree(tmp_path: Path, monkeypatch):
    _sweep_store(tmp_path)
    monkeypatch.setattr(ws, "REPO_ROOT", tmp_path)
    assert ws.load_ledgers() == {
        "doctor": {"83-1": "in-review"},
        "marshal": {"139-1": "done", "139-2": "built", "139-3": "backlog"},
    }


def test_a_station_whose_ticket_tree_cannot_be_read_has_no_statuses(tmp_path: Path, monkeypatch, capsys):
    _sweep_store(tmp_path)
    monkeypatch.setattr(ws, "REPO_ROOT", tmp_path)

    def read_statuses(repo_root, station):
        raise ws.ticket_tree.TicketTreeError("status 'shipped' is not a ticket status")

    monkeypatch.setattr(ws.ticket_tree, "read_statuses", read_statuses)
    assert ws.load_ledgers() == {}
    assert "marshal: could not read its ticket tree" in capsys.readouterr().err


@pytest.mark.parametrize("status", ["built", "in-review", "in-progress", "ready-for-dev", "backlog", "blocked"])
def test_an_unmerged_worktree_of_a_story_not_landed_is_kept(status):
    assert ws.verdict_for(_wt(merged=False, unmerged_commits=1, ledger_status=status))[0] == "KEEP"


def test_a_built_story_is_not_done_and_a_dropped_one_is_not_live():
    built = ws.verdict_for(_wt(dirty_files=[" M src/a.py"], ledger_status="built"))
    assert built[0] == "INSPECT"
    assert ws.verdict_for(_wt(merged=False, unmerged_commits=1, ledger_status="dropped"))[0] == "INSPECT"


def test_live_dispatch_branches_reads_each_station_s_execution_dir(tmp_path: Path, monkeypatch):
    moved = tmp_path / "elsewhere"
    run = moved / "pyforge-marshal" / "dispatch-runs" / "run-1"
    run.mkdir(parents=True)
    launch = {"kind": "dispatch-launch", "payload": {"worktree_branch": "refs/heads/dispatch/pyforge-marshal/139-2"}}
    (run / "journal.jsonl").write_text(json.dumps(launch) + "\n", encoding="utf-8")
    monkeypatch.setattr(ws, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(
        ws.planning_store, "execution_dir", lambda root, station: moved / f"pyforge-{station.removeprefix('pyforge-')}"
    )
    assert ws.live_dispatch_branches() == {"dispatch/pyforge-marshal/139-2"}

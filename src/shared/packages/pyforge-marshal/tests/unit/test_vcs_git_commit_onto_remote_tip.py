"""``GitVcs.commit_onto_remote_tip`` (marshal Story 139.6, MARSHL-CAP-229 and MARSHL-CAP-233).

The landing's one status write is the ticket tree's own ``mark``, which marshal does not compute: the adapter hands
the write a throwaway detached worktree of the remote tip, commits what the write changed there and fast-forward-pushes
it, never touching the operator's checkout. Real git against a bare remote, as the rest of ``test_vcs_git.py``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from pyforge.core import planning_store

from pyforge.marshal.adapters import vcs_git as vcs_git_module
from pyforge.marshal.adapters.vcs_git import GitVcs, VcsCommandError
from pyforge.marshal.core.egress import to_redacted_text
from pyforge.marshal.ports.commit import VcsRef

_PLAN = f"{planning_store.initiative_dir(Path('.'), 'marshal').as_posix()}/tickets/epic-e/tickets/story-a-plan.md"


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return result.stdout


@pytest.fixture(autouse=True)
def _no_ambient_preflight_opt_out(monkeypatch):
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP_REASON", raising=False)


@pytest.fixture
def published(tmp_path: Path) -> tuple[Path, Path]:
    """A bare remote and an operator clone whose ``main`` holds a plan reading ``built``, pushed."""
    remote, clone = tmp_path / "remote.git", tmp_path / "clone"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
    subprocess.run(["git", "clone", "-q", str(remote), str(clone)], check=True, capture_output=True)
    _git(clone, "config", "user.email", "t@example.com")
    _git(clone, "config", "user.name", "T")
    (clone / _PLAN).parent.mkdir(parents=True)
    (clone / _PLAN).write_text("---\nticket: 1\nstatus: built\n---\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-qm", "base")
    _git(clone, "push", "-q", "origin", "main")
    return remote, clone


def _tip(remote: Path) -> str:
    return _git(remote, "rev-parse", "refs/heads/main").strip()


def _publish(vcs: GitVcs, clone: Path, write, *, reason: str | None = None) -> str:
    return vcs.commit_onto_remote_tip(
        clone,
        remote=VcsRef("origin"),
        ref=VcsRef("main"),
        write=write,
        message=to_redacted_text("marshal: mark ticket 1.1 done"),
        preflight_skip_reason=None if reason is None else to_redacted_text(reason),
    )


def _mark_done(tree: Path) -> None:
    path = tree / _PLAN
    path.write_text(path.read_text(encoding="utf-8").replace("status: built", "status: done"), encoding="utf-8")


def _worktrees(clone: Path) -> list[str]:
    return [
        line for line in _git(clone, "worktree", "list", "--porcelain").splitlines() if line.startswith("worktree ")
    ]


def test_the_write_is_committed_on_the_remote_tip_and_the_operator_checkout_is_untouched(published):
    remote, clone = published
    dirty = clone / "scratch.txt"
    dirty.write_text("uncommitted\n", encoding="utf-8")
    head = _git(clone, "rev-parse", "HEAD").strip()
    seen: list[Path] = []

    def write(tree: Path) -> None:
        seen.append(tree)
        _mark_done(tree)

    sha = _publish(GitVcs(), clone, write)

    assert _tip(remote) == sha
    assert "status: done" in _git(remote, "show", f"{sha}:{_PLAN}")
    assert _git(clone, "rev-parse", "HEAD").strip() == head
    assert "status: built" in (clone / _PLAN).read_text(encoding="utf-8")
    assert dirty.read_text(encoding="utf-8") == "uncommitted\n"
    [tree] = seen
    assert tree != clone and not tree.exists()
    assert len(_worktrees(clone)) == 1
    assert _git(remote, "diff", "--name-only", f"{sha}^", sha).split() == [_PLAN]


def test_a_write_that_raises_pushes_nothing_and_reaches_the_caller_unchanged(published):
    remote, clone = published
    before = _tip(remote)

    class Refused(Exception):
        pass

    def write(tree: Path) -> None:
        _mark_done(tree)
        raise Refused("the store refused the mark")

    with pytest.raises(Refused, match="the store refused the mark"):
        _publish(GitVcs(), clone, write)

    assert _tip(remote) == before
    assert len(_worktrees(clone)) == 1


def test_a_write_that_changes_nothing_is_refused_and_pushes_nothing(published):
    remote, clone = published
    before = _tip(remote)

    with pytest.raises(VcsCommandError, match="changed nothing"):
        _publish(GitVcs(), clone, lambda tree: None)

    assert _tip(remote) == before


def test_without_a_reason_the_changed_paths_are_not_judged(published):
    remote, clone = published

    def write(tree: Path) -> None:
        _mark_done(tree)
        (tree / "extra.txt").write_text("x\n", encoding="utf-8")

    sha = _publish(GitVcs(), clone, write)

    assert _tip(remote) == sha
    assert sorted(_git(remote, "diff", "--name-only", f"{sha}^", sha).split()) == sorted([_PLAN, "extra.txt"])


@pytest.mark.parametrize(
    "stray",
    [
        "extra.txt",
        "_bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml",
        f"{planning_store.initiative_dir(Path('.'), 'guild').as_posix()}/note.md",
    ],
)
def test_with_a_reason_a_changed_path_outside_a_stations_initiative_folder_is_refused_before_any_push(published, stray):
    """The mark route's fence: the write marks the plan and also touches ``stray``; the opt-out is refused, and the
    remote's tip is as it was."""
    remote, clone = published
    before = _tip(remote)

    def write(tree: Path) -> None:
        _mark_done(tree)
        target = tree / stray
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("x\n", encoding="utf-8")

    with pytest.raises(VcsCommandError, match="initiative folder") as excinfo:
        _publish(GitVcs(), clone, write, reason="marshal landing bookkeeping: its plan marked done")

    assert stray in str(excinfo.value)
    assert _tip(remote) == before
    assert len(_worktrees(clone)) == 1


def test_a_push_lost_to_a_concurrent_publish_writes_again_on_the_new_tip(published, monkeypatch):
    remote, clone = published
    real_run = vcs_git_module._run
    pushes = {"n": 0}
    writes = {"n": 0}

    def run_rejecting_the_first_push(cmd, timeout_s=None, **kwargs):
        if "push" in cmd:
            pushes["n"] += 1
            if pushes["n"] == 1:
                return subprocess.CompletedProcess(cmd, 1, "", " ! [rejected] (non-fast-forward)")
        return real_run(cmd, timeout_s=timeout_s, **kwargs)

    monkeypatch.setattr(vcs_git_module, "_run", run_rejecting_the_first_push)

    def write(tree: Path) -> None:
        writes["n"] += 1
        _mark_done(tree)

    sha = _publish(GitVcs(), clone, write)

    assert (pushes["n"], writes["n"]) == (2, 2)
    assert _tip(remote) == sha

"""Unit tests for ``pyforge.doctor.sources.id_mint_collision`` (Story 86.1, DOCTOR-CAP-110): a capability or requirement
id, an Epic id or a Story id that this branch adds and another branch's tip holds with different text is a named FAIL.

Every case drives a REAL git repository built under ``tmp_path`` (``test_sources_writer_lock.py``'s convention: never a
mocked subprocess call, and no live branch of this repository is read). ``refs/remotes/origin/main`` is a real
remote-tracking ref set with ``git update-ref``; each branch is a real branch whose one commit writes the ticket files
the source reads, at the paths the planning store's adapter gives (``store.initiative_ticket_rel`` and its two
siblings): this module spells no tracked path of its own.
"""

from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Finding, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import id_mint_collision, scope_for, store

# `cli_bridge.run_git` reads os.environ at call time, so an inherited GIT_DIR must not decide what a gather sees
# (test_sources_writer_lock.py's own autouse fixture).
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_COMMITTER_DATE",
    "GIT_AUTHOR_DATE",
)


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True, env={**os.environ, **(env or {})}
    ).stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _commit_all(repo: Path, message: str, *, days_ago: int = 0) -> str:
    when = (datetime.now(UTC) - timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    _git(repo, "add", "-A")
    _git(
        repo, "commit", "-q", "--allow-empty", "-m", message, env={"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when}
    )
    return _git(repo, "rev-parse", "HEAD").strip()


# -- the ticket files a branch writes ----------------------------------------------------------------------------


_STATION = "doctor"
_PREFIX = "DOCTOR"
_TICKET = store.initiative_ticket_rel(_STATION)
_EPICS = store.breakdown_rel(_STATION)
_SLUG_ONE = "epic-the-first"
_SLUG_EIGHTY_SEVEN = "epic-the-second-way"
_SLUG_EIGHTY_SEVEN_OTHER = "epic-the-other-way"


@dataclass(frozen=True)
class _Tree:
    """What one commit of the fixture holds: the initiative ticket's requirement lines (id -> clause), the
    initiative's Epics ((id, slug, title)) and, for each epic folder, its entries ((id, title))."""

    requirements: dict[str, str] = field(default_factory=dict)
    epics: tuple[tuple[int, str, str], ...] = ()
    entries: dict[str, tuple[tuple[int, str], ...]] = field(default_factory=dict)


def _ticket_text(requirements: dict[str, str]) -> str:
    lines = ["---", "title: the doctor initiative", "---", "", "# The doctor initiative", "", "## Requirements", ""]
    lines += [f"- {id_}: {clause}" for id_, clause in requirements.items()]
    return "\n".join(lines) + "\n"


def _epics_text(epics: tuple[tuple[int, str, str], ...]) -> str:
    return "\n".join(
        f"[[epic]]\nid = {number}\nslug = {json.dumps(slug)}\ntitle = {json.dumps(title)}\ncovers = []\n"
        for number, slug, title in epics
    )


def _entries_text(entries: tuple[tuple[int, str], ...]) -> str:
    return "\n".join(
        f'[[entry]]\nid = {number}\ntype = "story"\ntitle = {json.dumps(title)}\ncovers = []\nafter = []\n'
        for number, title in entries
    )


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _write_tree(repo: Path, tree: _Tree) -> None:
    _write(repo, _TICKET, _ticket_text(tree.requirements))
    _write(repo, _EPICS, _epics_text(tree.epics))
    for slug, entries in tree.entries.items():
        _write(repo, store.epic_breakdown_rel(_STATION, slug), _entries_text(entries))


_BASE = _Tree(
    requirements={f"{_PREFIX}-CAP-1": "Doctor shall read the first thing."},
    epics=((1, _SLUG_ONE, "The first epic"),),
    entries={_SLUG_ONE: ((1, "The first story"),)},
)


def _world(tmp_path: Path) -> tuple[Repo, str]:
    """A repository whose ``origin/main`` holds ``_BASE``, and the commit it is at."""
    repo = Repo(tmp_path / "repo")
    _init_repo(repo.path)
    _write_tree(repo.path, _BASE)
    base = _commit_all(repo.path, "seed the planning store")
    _git(repo.path, "update-ref", "refs/remotes/origin/main", base)
    repo.base = base
    return repo, base


@dataclass
class Repo:
    path: Path
    base: str = ""

    def branch(self, name: str, tree: _Tree, *, days_ago: int = 0, remote: bool = False) -> str:
        """A branch ``name`` of one commit on ``_BASE`` whose tree is ``tree``; a remote-tracking ref of that name under
        ``origin`` when ``remote`` (no local branch). Leaves the repository on the branch."""
        _git(self.path, "checkout", "-q", "-B", name, self.base)
        _write_tree(self.path, tree)
        sha = _commit_all(self.path, f"mint on {name}", days_ago=days_ago)
        if remote:
            _git(self.path, "update-ref", f"refs/remotes/origin/{name}", sha)
            _git(self.path, "checkout", "-q", "--detach", self.base)
            _git(self.path, "branch", "-q", "-D", name)
        return sha

    def stack(self, name: str, parent: str, tree: _Tree) -> str:
        """A branch ``name`` of one commit on the branch ``parent``, whose tree is ``tree`` (a stacked branch). Leaves the
        repository on it."""
        _git(self.path, "checkout", "-q", "-B", name, parent)
        _write_tree(self.path, tree)
        return _commit_all(self.path, f"stack on {name}")

    def checkout(self, name: str) -> None:
        _git(self.path, "checkout", "-q", name)


def _with_requirement(clause: str, id_: str = f"{_PREFIX}-CAP-9") -> _Tree:
    return replace(_BASE, requirements={**_BASE.requirements, id_: clause})


def _with_epic(slug: str, title: str, number: int = 87) -> _Tree:
    return replace(_BASE, epics=(*_BASE.epics, (number, slug, title)))


def _with_story(title: str, number: int = 2) -> _Tree:
    return replace(_BASE, entries={_SLUG_ONE: (*_BASE.entries[_SLUG_ONE], (number, title))})


def _only(findings: tuple[Finding, ...]) -> Finding:
    assert len(findings) == 1, [f.to_json_dict() for f in findings]
    finding = findings[0]
    assert finding.source is Source.ID_MINT_COLLISION
    return finding


def _run_cli(
    repo: Repo, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], *flags: str
) -> tuple[int, str]:
    """``python -m pyforge.doctor.sources id-mint-collision`` as a pixi task runs it: from the repository's root."""
    monkeypatch.chdir(repo.path)
    code = dispatch.main(["id-mint-collision", *flags])
    return code, capsys.readouterr().out


# -- AC 1: the same id with different text is a FAIL, for each of the three kinds of id --------------------------


def test_a_capability_id_two_branches_mint_with_different_text_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.check == "id-mint-collision"
    for named in (
        f"{_PREFIX}-CAP-9",
        "side-a",
        "side-b",
        "Doctor shall read the other thing.",
        "Doctor shall read the second thing.",
    ):
        assert named in finding.message
    assert finding.evidence["id"] == f"{_PREFIX}-CAP-9"
    assert finding.evidence["kind"] == "requirement"
    assert finding.evidence["branch"] == "side-a"
    assert finding.evidence["other_branches"] == ["side-b"]
    assert finding.evidence["text"] == "Doctor shall read the other thing."
    assert finding.evidence["other_text"] == "Doctor shall read the second thing."
    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 2
    assert f"{_PREFIX}-CAP-9" in out
    assert "side-b" in out


def test_a_requirement_id_is_judged_like_a_capability_id(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall do the second.", f"{_PREFIX}-REQ-4"))
    repo.branch("side-a", _with_requirement("Doctor shall do the first.", f"{_PREFIX}-REQ-4"))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"] == f"{_PREFIX}-REQ-4"


def test_an_epic_id_two_branches_mint_with_different_text_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # Two branches mint Epic 87 under two folders: the id is what collides, not the path.
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_epic(_SLUG_EIGHTY_SEVEN_OTHER, "The other way"))
    repo.branch("side-a", _with_epic(_SLUG_EIGHTY_SEVEN, "The second way"))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.check == "id-mint-collision"
    for named in ("Epic 87", "pyforge-doctor", "side-a", "side-b", "The second way", "The other way"):
        assert named in finding.message
    assert finding.evidence["kind"] == "epic"
    assert finding.evidence["id"] == "87"
    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 2
    assert "Epic 87" in out


def test_a_story_id_two_branches_mint_with_different_text_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_story("The story of the second branch"))
    repo.branch("side-a", _with_story("The story of the first branch"))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    for named in (
        "Story 1.2",
        "pyforge-doctor",
        "side-a",
        "side-b",
        "The story of the first branch",
        "The story of the second branch",
    ):
        assert named in finding.message
    assert finding.evidence["kind"] == "story"
    assert finding.evidence["id"] == "1.2"
    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 2
    assert "Story 1.2" in out


def test_a_collision_is_one_fail_for_each_id_and_other_branch(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall do the second."))
    repo.branch("side-c", _with_requirement("Doctor shall do the third."))
    repo.branch("side-a", _with_requirement("Doctor shall do the first."))

    findings = id_mint_collision.gather(repo.path)

    assert [f.status for f in findings] == [DoctorStatus.FAIL, DoctorStatus.FAIL]
    assert sorted(f.evidence["other_branches"][0] for f in findings) == ["side-b", "side-c"]


# -- AC 2: the same text, and different ids, pass ------------------------------------------------------------------


def test_the_same_text_is_ok(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    tree = replace(
        _with_requirement("Doctor shall read the second thing."),
        epics=(*_BASE.epics, (87, _SLUG_EIGHTY_SEVEN, "The second way")),
        entries={_SLUG_ONE: (*_BASE.entries[_SLUG_ONE], (2, "The second story"))},
    )
    repo.branch("side-b", tree)
    repo.branch("side-a", tree)

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.check == "id-mint-collision"
    assert finding.evidence["branches_read"] == 1
    assert finding.evidence["minted"] == 3
    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 0
    assert "id-mint-collision" in out


def test_the_same_text_with_other_spacing_is_the_same_text(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall   read the second\tthing. "))
    repo.branch("side-a", _with_requirement("Doctor shall read the second thing."))

    assert _only(id_mint_collision.gather(repo.path)).status is DoctorStatus.OK


def test_different_ids_are_ok(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing.", f"{_PREFIX}-CAP-8"))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing.", f"{_PREFIX}-CAP-9"))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.evidence["branches_read"] == 1
    code, _out = _run_cli(repo, monkeypatch, capsys)
    assert code == 0


def test_a_branch_that_adds_no_id_is_ok_whatever_the_others_hold(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    # A commit that touches no id: a change to an existing clause is no mint.
    repo.branch(
        "side-a", replace(_BASE, requirements={f"{_PREFIX}-CAP-1": "Doctor shall read the first thing, again."})
    )

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.evidence["minted"] == 0
    assert finding.evidence["branches_read"] == 0


# -- AC 3: no other branch is unevaluable --------------------------------------------------------------------------


def test_no_other_branch_is_unevaluable_and_a_fail_with_the_flag(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.WARN
    assert finding.check == "id-mint-collision-unevaluable"
    assert finding.evidence["unevaluable"] is True
    assert finding.evidence["branches_read"] == 0
    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 0
    assert "id-mint-collision-unevaluable" in out

    failed = _only(id_mint_collision.gather(repo.path, unevaluable_fails=True))
    assert failed.status is DoctorStatus.FAIL
    assert failed.check == "id-mint-collision-unevaluable"
    assert failed.evidence["unevaluable"] is True
    code, out = _run_cli(repo, monkeypatch, capsys, "--fail-unevaluable")
    assert code == 2
    assert "id-mint-collision-unevaluable" in out


def test_a_fetched_origin_that_holds_no_other_branch_is_ok(tmp_path: Path) -> None:
    # A repository whose remote holds only main and this branch (a new repository's first pull request): the remote's
    # heads were fetched (this branch's own remote-tracking ref proves it), every one is contained in origin/main or in
    # this branch, so no other branch exists that could hold the id with other text.
    repo, _base = _world(tmp_path)
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    _git(repo.path, "update-ref", "refs/remotes/origin/side-a", _git(repo.path, "rev-parse", "HEAD").strip())

    finding = _only(id_mint_collision.gather(repo.path, unevaluable_fails=True))

    assert finding.status is DoctorStatus.OK
    assert finding.check == "id-mint-collision"
    assert finding.evidence["branches_read"] == 0


def test_an_unresolvable_origin_main_is_unevaluable(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    _git(repo.path, "update-ref", "-d", "refs/remotes/origin/main")

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.WARN
    assert finding.check == "id-mint-collision-unevaluable"
    assert "origin/main" in finding.message
    assert _only(id_mint_collision.gather(repo.path, unevaluable_fails=True)).status is DoctorStatus.FAIL


def test_a_tip_with_no_common_history_with_main_is_not_read(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    _git(repo.path, "checkout", "-q", "--orphan", "island")
    _write_tree(repo.path, _with_requirement("Doctor shall read an island's thing."))
    _commit_all(repo.path, "an island")
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    findings = id_mint_collision.gather(repo.path)

    # The orphan tip shares no merge base with origin/main and cannot be read; side-b still collides.
    assert [f.status for f in findings] == [DoctorStatus.FAIL]
    assert findings[0].evidence["other_branches"] == ["side-b"]


# -- AC 4: a tip main contains, and a tip older than the window, are not read -------------------------------------


def test_the_only_other_tip_being_unreadable_is_unevaluable_not_ok(tmp_path: Path) -> None:
    # An unreadable tip is not a branch that was read: with nothing else to compare against the source cannot say.
    repo, _base = _world(tmp_path)
    _git(repo.path, "checkout", "-q", "--orphan", "island")
    _write_tree(repo.path, _with_requirement("Doctor shall read an island's thing."))
    _commit_all(repo.path, "an island")
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.WARN
    assert finding.check == "id-mint-collision-unevaluable"
    assert finding.evidence["branches_read"] == 0
    assert finding.evidence["branches_unreadable"] == 1
    assert finding.evidence["unevaluable"] is True
    assert _only(id_mint_collision.gather(repo.path, unevaluable_fails=True)).status is DoctorStatus.FAIL


def test_a_tip_main_contains_is_not_read(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    merged = repo.branch("side-merged", _with_requirement("Doctor shall read the merged thing."))
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing.", f"{_PREFIX}-CAP-8"))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    # Control: the tip collides while main does not contain it.
    assert [f.status for f in id_mint_collision.gather(repo.path)] == [DoctorStatus.FAIL]

    _git(repo.path, "update-ref", "refs/remotes/origin/main", merged)
    findings = id_mint_collision.gather(repo.path)

    # With the tip merged into main it is not another branch: side-b mints another id and is the one tip read.
    finding = _only(findings)
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["branches_read"] == 1


def test_a_tip_older_than_the_window_is_not_read(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-old", _with_requirement("Doctor shall read the stale thing."), days_ago=90)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing.", f"{_PREFIX}-CAP-8"))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["branches_read"] == 1
    assert finding.evidence["window_days"] == 30

    # The window is the source's flag: widened past the tip's age the tip is read, and collides.
    wide = id_mint_collision.gather(repo.path, window_days=120)
    assert [f.status for f in wide] == [DoctorStatus.FAIL]
    assert wide[0].evidence["other_branches"] == ["side-old"]


def test_the_window_flag_reaches_the_source(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-old", _with_requirement("Doctor shall read the stale thing."), days_ago=90)
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    code, out = _run_cli(repo, monkeypatch, capsys)
    assert code == 0
    assert "id-mint-collision-unevaluable" in out  # the one other tip is outside the 30 days

    code, out = _run_cli(repo, monkeypatch, capsys, "--window-days", "120")
    assert code == 2
    assert "side-old" in out


def test_window_days_is_only_the_collision_sources_flag(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _base = _world(tmp_path)
    monkeypatch.chdir(repo.path)

    with pytest.raises(SystemExit) as caught:
        dispatch.main(["writer-lock", "--window-days", "5"])

    assert caught.value.code == 2
    assert "--window-days" in capsys.readouterr().err
    with pytest.raises(SystemExit) as zero:
        dispatch.main(["id-mint-collision", "--window-days", "0"])
    assert zero.value.code == 2


# -- an id two branches inherited is not a second mint -----------------------------------------------------------------


@pytest.mark.parametrize("head", ["lane", "parent"])
def test_an_id_inherited_from_a_shared_unmerged_ancestor_and_then_edited_is_not_a_collision(
    tmp_path: Path, head: str
) -> None:
    # `parent` mints the id; `child` and `lane` are stacked on it. `child` revises the clause. Nobody minted the id
    # twice: whichever of `lane` and `parent` is HEAD, it and `child` inherited it from `parent`.
    repo, _base = _world(tmp_path)
    repo.branch("parent", _with_requirement("Doctor shall read the first wording."))
    repo.stack("child", "parent", _with_requirement("Doctor shall read the revised wording."))
    repo.stack("lane", "parent", _with_requirement("Doctor shall read the first wording."))
    repo.checkout(head)

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    # From `lane` the other branch is `child`; from `parent` both stacked branches are other branches.
    assert finding.evidence["branches_read"] == {"lane": 1, "parent": 2}[head]
    assert finding.evidence["minted"] == 1


def test_two_branches_stacked_on_one_unmerged_ancestor_that_each_mint_an_id_still_fail(tmp_path: Path) -> None:
    # The shared ancestor holds another id, not this one: the two branches minted `CAP-9` independently.
    repo, _base = _world(tmp_path)
    repo.branch("parent", _with_requirement("Doctor shall read the other thing.", f"{_PREFIX}-CAP-8"))
    both = _with_requirement("Doctor shall read the other thing.", f"{_PREFIX}-CAP-8")
    repo.stack(
        "side-b", "parent", replace(both, requirements={**both.requirements, f"{_PREFIX}-CAP-9": "Doctor shall do b."})
    )
    repo.stack(
        "side-a", "parent", replace(both, requirements={**both.requirements, f"{_PREFIX}-CAP-9": "Doctor shall do a."})
    )

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"] == f"{_PREFIX}-CAP-9"
    assert finding.evidence["other_branches"] == ["side-b"]


def test_an_id_inherited_by_a_tip_stacked_below_this_branch_and_edited_there_is_not_a_collision(
    tmp_path: Path,
) -> None:
    # The ancestor is a tip itself and HEAD is stacked on it: the id came from it. A later wording of that tip is not a
    # second mint of the id.
    repo, _base = _world(tmp_path)
    repo.branch("parent", _with_requirement("Doctor shall read the first wording."))
    repo.stack("lane", "parent", _with_requirement("Doctor shall read the first wording."))
    repo.checkout("parent")
    _write_tree(repo.path, _with_requirement("Doctor shall read the parent's later wording."))
    _commit_all(repo.path, "reword on parent")
    repo.checkout("lane")

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK


# -- which tips are another branch's ---------------------------------------------------------------------------------


def test_tips_are_de_duplicated_by_commit_and_the_finding_names_every_ref_of_one(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    sha = repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    _git(repo.path, "branch", "-q", "side-b-twin", sha)
    _git(repo.path, "update-ref", "refs/remotes/origin/side-b", sha)
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["branches_read"] == 1
    assert finding.evidence["other_branches"] == ["origin/side-b", "side-b", "side-b-twin"]
    for named in ("origin/side-b", "side-b", "side-b-twin"):
        assert named in finding.message


@pytest.mark.parametrize(
    ("ref", "configured"),
    [
        ("side-a", "side-a"),  # tracked, same name
        ("renamed-upstream", "renamed-upstream"),  # tracked, another name
        ("side-a", None),  # its own name under the remote, with no tracking configured
    ],
)
def test_this_branchs_own_upstream_left_behind_by_a_rewrite_is_not_another_branch(
    tmp_path: Path, ref: str, configured: str | None
) -> None:
    # `side-a` was pushed, then its commit rewritten (amended): the remote-tracking ref still names the old commit, which
    # the rewritten HEAD does not contain. It is this branch's own earlier wording, whatever the upstream's name.
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing.", f"{_PREFIX}-CAP-8"))
    old = repo.branch("side-a", _with_requirement("Doctor shall read the first wording."))
    _git(repo.path, "update-ref", f"refs/remotes/origin/{ref}", old)
    _git(repo.path, "config", "remote.origin.url", str(tmp_path / "remote.git"))
    _git(repo.path, "config", "remote.origin.fetch", "+refs/heads/*:refs/remotes/origin/*")
    if configured is not None:
        _git(repo.path, "config", "branch.side-a.remote", "origin")
        _git(repo.path, "config", "branch.side-a.merge", f"refs/heads/{configured}")
    _write_tree(repo.path, _with_requirement("Doctor shall read the amended wording."))
    _git(repo.path, "add", "-A")
    _git(repo.path, "commit", "-q", "--amend", "-m", "mint on side-a, amended")

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.evidence["branches_read"] == 1


def test_a_remote_tracking_branch_is_read(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."), remote=True)
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["other_branches"] == ["origin/side-b"]
    assert "origin/side-b" in finding.message


def test_a_tip_this_branch_contains_is_this_branchs_own(tmp_path: Path) -> None:
    # A tip behind HEAD, on this branch's own history, holds an earlier wording of this branch's own mint: it is no
    # other branch's. The remote holds this branch (its remote-tracking ref), so the heads were fetched and no other
    # branch exists: OK, with no branch read.
    repo, _base = _world(tmp_path)
    repo.branch("side-a", _with_requirement("Doctor shall read the first wording."))
    _git(repo.path, "branch", "-q", "side-a-behind", "HEAD")
    _write_tree(repo.path, _with_requirement("Doctor shall read the second wording."))
    _commit_all(repo.path, "reword on side-a")
    _git(repo.path, "update-ref", "refs/remotes/origin/side-a", _git(repo.path, "rev-parse", "HEAD").strip())

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.check == "id-mint-collision"
    assert finding.evidence["branches_read"] == 0


def test_a_detached_head_is_named_by_its_commit(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    sha = repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    _git(repo.path, "checkout", "-q", "--detach", "HEAD")
    _git(repo.path, "branch", "-q", "-D", "side-a")

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["branch"] == f"HEAD ({sha[:12]})"
    assert f"HEAD ({sha[:12]})" in finding.message


def test_a_pull_request_merge_commit_is_judged_by_what_it_adds_over_main(tmp_path: Path) -> None:
    # CI checks out a synthetic merge of the pull request into main: its ids over origin/main are the pull request's,
    # and the pull request's own head, contained in the merge, is no other branch.
    repo, base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    head = repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    _git(repo.path, "update-ref", "refs/remotes/origin/side-a", head)
    _git(repo.path, "checkout", "-q", "--detach", base)
    _git(repo.path, "merge", "-q", "--no-ff", "-m", "merge side-a into main", head)

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["other_branches"] == ["side-b"]
    assert finding.evidence["branch"].startswith("HEAD (")


def test_the_branch_is_read_from_its_commit_never_its_working_tree(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    # This branch commits no mint; its working tree carries one, uncommitted.
    repo.branch("side-a", _BASE)
    _write_tree(repo.path, _with_requirement("Doctor shall read the other thing."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.evidence["minted"] == 0


def test_another_branch_is_read_from_its_tip_never_its_checkout(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    repo.branch("side-a", _with_requirement("Doctor shall read the second thing."))
    # side-b is checked out in a linked worktree whose file is edited and left uncommitted.
    linked = tmp_path / "linked"
    _git(repo.path, "worktree", "add", "-q", str(linked), "side-b")
    _write_tree(linked, _with_requirement("A clause only the linked worktree holds."))

    finding = _only(id_mint_collision.gather(repo.path))

    assert finding.status is DoctorStatus.OK
    assert finding.evidence["branches_read"] == 1


def test_the_source_writes_nothing(tmp_path: Path) -> None:
    repo, _base = _world(tmp_path)
    repo.branch("side-b", _with_requirement("Doctor shall read the second thing."))
    repo.branch("side-a", _with_requirement("Doctor shall read the other thing."))
    refs_before = _git(repo.path, "for-each-ref")
    status_before = _git(repo.path, "status", "--porcelain")

    id_mint_collision.gather(repo.path)

    assert _git(repo.path, "for-each-ref") == refs_before
    assert _git(repo.path, "status", "--porcelain") == status_before


# -- registration ---------------------------------------------------------------------------------------------------


def test_the_source_is_registered_at_repo_scope() -> None:
    assert Source.ID_MINT_COLLISION.value == "id-mint-collision"
    assert scope_for(Source.ID_MINT_COLLISION) == "repo"
    assert dispatch.DISPATCH["id-mint-collision"] is id_mint_collision.gather

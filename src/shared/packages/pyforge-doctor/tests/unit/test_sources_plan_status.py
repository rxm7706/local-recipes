"""Doctor Story 83.5 (DOCTOR-CAP-9, DOCTOR-CAP-73, DOCTOR-CAP-75, DOCTOR-CAP-78 and DOCTOR-CAP-79): the ledger and status detectors
read a plan's status.

Each case is a tiny repository whose planning store the testing kit writes (marshal Story 139.3): a plan's status is
its frontmatter, ``built`` comes before ``done`` and is never ``done`` (operator ruling 2026-12-07 (aw)), ``dropped``
is terminal and asks no landing evidence (ruling (af)), and a merge that names a story's key from before the move
resolves through the entry's ``v6_key``. Each test fails against the sources as they stood, which read the v6 sprint
ledger, its Tier-3 feed and the story specs.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import ledger, marshal, status_body_consistency, store

_LEAKY_GIT_VARS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR")


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (
        ("user.email", "doctor-test@example.com"),
        ("user.name", "Doctor Test"),
        ("commit.gpgsign", "false"),
        ("core.hooksPath", "/dev/null"),
    ):
        _git(repo, "config", key, value)
    _git(repo, "commit", "-q", "--allow-empty", "-m", "chore: initialize fixture")
    return repo


def _commit(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


def _store(
    repo: Path, statuses: dict[str, str], *, epic: int = 5, v6_keys: dict[str, str] | None = None
) -> kit.BuiltStore:
    """Doctor's initiative with one epic whose entries are ``statuses`` (an entry id to its plan's status), each
    entry's ``v6_key`` ``<epic>-<id>-story-<id>`` unless ``v6_keys`` names another; and the guild's, empty."""
    v6_keys = v6_keys or {}
    entries = tuple(
        kit.Entry(
            id=int(number),
            title=f"Story {number}",
            v6_key=v6_keys.get(number, f"{epic}-{number}-story-{number}"),
            plan=kit.Plan(status=status, frontmatter={"story": v6_keys.get(number, f"{epic}-{number}-story-{number}")}),
        )
        for number, status in statuses.items()
    )
    return kit.build_store(
        repo,
        (
            kit.Initiative(name="doctor", epics=(kit.Epic(id=epic, title=f"Epic {epic}", entries=entries),)),
            kit.Initiative(name="guild"),
        ),
    )


def _set_plan(built: kit.BuiltStore, ref: str, status: str) -> None:
    _set_status(built.plans[f"doctor:{ref}"], status)


def _set_status(path: Path, status: str) -> None:
    text = path.read_text(encoding="utf-8")
    lines = [f"status: {status}" if line.startswith("status:") else line for line in text.split("\n")]
    path.write_text("\n".join(lines), encoding="utf-8")


# -- ledger-regression ----------------------------------------------------------------------------------------------


def _regression(tmp_path: Path, before: str, after: str) -> tuple[ledger.Finding, ...]:
    repo = _repo(tmp_path)
    built = _store(repo, {"1": before})
    base = _commit(repo, "a plan at its first status")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)
    _set_plan(built, "5.1", after)
    _commit(repo, "the plan moves")
    return ledger.gather(repo)


def test_a_commit_that_moves_a_plan_from_done_to_in_review_fails_done_key_regressed(tmp_path: Path) -> None:
    findings = _regression(tmp_path, "done", "in-review")
    failed = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert [f.check for f in failed] == ["done-key-regressed"]
    assert failed[0].evidence["project"] == "pyforge-doctor"
    assert failed[0].evidence["transitions"] == [{"key": "5-1-story-1", "from": "done", "to": "in-review"}]


def test_a_commit_that_moves_a_plan_from_built_to_done_passes(tmp_path: Path) -> None:
    findings = _regression(tmp_path, "built", "done")
    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]
    assert findings[0].evidence["ledgers_compared"] == 1


def test_a_plan_moved_from_in_review_to_dropped_is_no_regression(tmp_path: Path) -> None:
    findings = _regression(tmp_path, "in-review", "dropped")
    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]


def test_a_plan_moved_from_done_to_dropped_is_no_regression(tmp_path: Path) -> None:
    """``dropped`` is terminal (ruling (af)): a finished story the operator drops stays settled."""
    findings = _regression(tmp_path, "done", "dropped")
    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]


def _unkeyed_plan_regression(tmp_path: Path) -> tuple[ledger.Finding, ...]:
    """One plan with no ``story`` key (a Story minted on the v7 tree has no v6 ledger key) that leaves ``done``."""
    repo = _repo(tmp_path)
    entry = kit.Entry(id=1, title="Story 1", plan=kit.Plan(status="done"))
    initiatives = (
        kit.Initiative(name="doctor", epics=(kit.Epic(id=5, title="Epic 5", entries=(entry,)),)),
        kit.Initiative(name="guild"),
    )
    built = kit.build_store(repo, initiatives)
    base = _commit(repo, "a plan at done")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)
    _set_plan(built, "5.1", "in-review")
    _commit(repo, "the plan moves")
    return ledger.gather(repo)


def test_a_plan_with_no_story_key_is_judged_under_its_epic_and_ticket(tmp_path: Path) -> None:
    """The key a plan is judged under is its `story`, else `<epic id>-<ticket>`: a plan with no `story` was
    judged under its path before, a key no merge subject, harness record or re-key map ever names."""
    failed = [f for f in _unkeyed_plan_regression(tmp_path) if f.status is DoctorStatus.FAIL]

    assert [f.check for f in failed] == ["done-key-regressed"]
    assert failed[0].evidence["transitions"] == [{"key": "5-1", "from": "done", "to": "in-review"}]


def _plan_at(**changes: str | None) -> store.PlanAtRevision:
    fields: dict[str, str | None] = {
        "initiative": "doctor",
        "path": "p/epic-a/tickets/story-x-plan.md",
        "epic_slug": "epic-a",
        "status": "done",
        "story": None,
        "ticket": "3",
    }
    return store.PlanAtRevision(**{**fields, **changes})  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("plan", "expected"),
    [
        (_plan_at(story="5-3-a-story"), "5-3-a-story"),  # the v6 key wins over the epic and ticket
        (_plan_at(), "5-3"),  # no story: the epic's id and the ticket
        (_plan_at(epic_slug="epic-unknown"), "p/epic-a/tickets/story-x-plan.md"),  # no such epic: the path
        (_plan_at(ticket=None), "p/epic-a/tickets/story-x-plan.md"),  # no ticket: the path
    ],
)
def test_a_plan_key_is_its_story_else_its_epic_and_ticket_else_its_path(
    plan: store.PlanAtRevision, expected: str
) -> None:
    assert ledger.plan_key(plan, {"epic-a": "5"}) == expected


def _epic_row_plans(tmp_path: Path) -> tuple[Path, kit.BuiltStore]:
    """Two plans, one keyed `epic-9` (a v6 roll-up key; no plan of the v7 store carries one) and one story, both done."""
    repo = _repo(tmp_path)
    built = _store(repo, {"1": "done", "2": "done"}, epic=9, v6_keys={"1": "epic-9", "2": "9-1-first"})
    return repo, built


def _add_a_new_story_of_epic_nine(built: kit.BuiltStore) -> None:
    sibling = built.plans["doctor:9.1"].with_name("story-new-plan.md")
    sibling.write_text("---\nstatus: backlog\nstory: 9-3-new\nticket: 3\n---\n", encoding="utf-8")


def test_a_plan_keyed_epic_n_leaving_done_beside_a_new_story_is_still_a_regression(tmp_path: Path) -> None:
    """The sprint ledger's roll-up reopened `epic-N` when a story joined its epic, and doctor excused that one move.
    A plan carries no roll-up, so no plan's key is excused: one that leaves `done` is a regression whatever joins."""
    repo, built = _epic_row_plans(tmp_path)
    _git(repo, "update-ref", "refs/remotes/origin/main", _commit(repo, "two plans at done"))
    _set_plan(built, "9.1", "in-progress")
    _add_a_new_story_of_epic_nine(built)
    _commit(repo, "the plan reopens and a story joins")
    failed = [f for f in ledger.gather(repo) if f.status is DoctorStatus.FAIL]
    assert [f.check for f in failed] == ["done-key-regressed"]
    assert failed[0].evidence["keys"] == ["epic-9"]


def test_marshal_durability_fails_a_plan_keyed_epic_n_that_left_done_beside_a_new_story(tmp_path: Path) -> None:
    repo, built = _epic_row_plans(tmp_path)
    _commit(repo, "two plans at done")
    _set_plan(built, "9.1", "in-progress")
    _add_a_new_story_of_epic_nine(built)
    failed = [f for f in marshal.gather(repo) if f.check == "marshal-durability-regression"]
    assert [f.status for f in failed] == [DoctorStatus.FAIL]
    assert failed[0].evidence["keys"] == ["epic-9"]


# -- ledger-direction -----------------------------------------------------------------------------------------------


def test_a_merge_naming_a_story_whose_plan_reads_built_is_landed_but_unpromoted(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    _store(repo, {"1": "built"})
    _commit(repo, "the plan")
    _commit(repo, "Merge pyforge-doctor/5-1-story-1 into main")
    findings = ledger.gather_direction(repo)
    failed = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert len(failed) == 1
    assert failed[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert failed[0].evidence["plan_status"] == "built"
    assert "MRS-DISP-071" in failed[0].message and "MRS-DEPLOY-021" in failed[0].message


def test_a_merge_naming_a_story_whose_plan_reads_dropped_is_not_landed_but_unpromoted(tmp_path: Path) -> None:
    """`dropped` is terminal (ruling (af)): a story dropped and merged is settled, and asks no promotion."""
    repo = _repo(tmp_path)
    _store(repo, {"1": "dropped"})
    _commit(repo, "the plan")
    _commit(repo, "Merge pyforge-doctor/5-1-story-1 into main")
    findings = ledger.gather_direction(repo)
    assert [(f.check, f.status) for f in findings] == [("ledger-direction", DoctorStatus.OK)]


def test_a_merge_naming_a_pre_migration_key_resolves_through_v6_key(tmp_path: Path) -> None:
    """The entry is ticket 9.1 now; its story was 5-3 before the move, and the merge names the old key."""
    repo = _repo(tmp_path)
    _store(repo, {"1": "done"}, epic=9, v6_keys={"1": "5-3-an-old-title"})
    _commit(repo, "the plan")
    _commit(repo, "Merge pyforge-doctor/5-3-an-old-title into main")
    findings = ledger.gather_direction(repo)
    assert [(f.check, f.status) for f in findings] == [("ledger-direction", DoctorStatus.OK)]
    assert findings[0].evidence["audited"] == 1


def test_a_re_key_map_the_head_holds_and_main_does_not_translates_an_old_merge(tmp_path: Path) -> None:
    """The entries are read from the working tree, so the re-key map beside them counts while ``main`` predates the
    planning store: a merge naming the fold's old number resolves to the entry the map renamed it to."""
    repo = _repo(tmp_path)
    _git(repo, "commit", "-q", "--allow-empty", "-m", "Merge pyforge-doctor/46-1-story-1 into main")
    _git(repo, "checkout", "-q", "-b", "work")
    built = _store(repo, {"1": "done"})
    (built.initiatives["doctor"] / "rekey-2026-09-20.md").write_text("46-1-story-1 -> 5-1-story-1\n", encoding="utf-8")
    _git(repo, "add", "-A")
    later = {**os.environ, "GIT_COMMITTER_DATE": "2099-01-01T00:00:00+00:00"}
    subprocess.run(["git", "commit", "-q", "-m", "the store and its fold map"], cwd=repo, check=True, env=later)
    findings = ledger.gather_direction(repo)
    assert not [f for f in findings if f.status is DoctorStatus.FAIL]


# -- story-status ---------------------------------------------------------------------------------------------------


def _loop_root(tmp_path: Path, tasks: dict) -> Path:
    root = tmp_path / "loop_root"
    state = root / "pyforge-doctor" / ".bmad-loop" / "runs" / "run1" / "state.json"
    state.parent.mkdir(parents=True)
    state.write_text(json.dumps({"tasks": tasks}), encoding="utf-8")
    return root


def test_a_plan_at_done_with_no_landing_evidence_is_the_story_status_finding(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    _store(repo, {"1": "done"})
    _commit(repo, "the plan")
    loop_root = _loop_root(tmp_path, {"5-1-story-1": {"phase": "escalated", "commit_sha": None}})
    findings = marshal.gather_story_status(repo, loop_root=loop_root)
    failed = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert [(f.check, f.evidence["key"], f.evidence["slug"]) for f in failed] == [
        ("story-status", "5-1-story-1", "doctor")
    ]


def test_a_plan_moved_from_in_review_to_dropped_is_no_story_status_finding(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    built = _store(repo, {"1": "in-review", "2": "done"})
    _commit(repo, "the plans")
    _set_plan(built, "5.1", "dropped")
    _commit(repo, "drop the first")
    loop_root = _loop_root(tmp_path, {"5-1-story-1": {"phase": "abandoned", "commit_sha": None}})
    findings = marshal.gather_story_status(repo, loop_root=loop_root)
    assert [(f.check, f.status) for f in findings] == [("story-status", DoctorStatus.OK)]
    assert findings[0].evidence["audited"] == 1


# -- marshal-durability ---------------------------------------------------------------------------------------------


def test_marshal_durability_counts_a_built_plan_under_built_and_never_among_completions(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    _store(repo, {"1": "done", "2": "built", "3": "in-review"})
    _commit(repo, "the plans")
    findings = marshal.gather(repo)
    assert [(f.check, f.status) for f in findings] == [("marshal-durability-regression", DoctorStatus.OK)]
    assert findings[0].evidence["completions"] == 1
    assert findings[0].evidence["built"] == 1


def test_marshal_durability_fails_a_plan_that_left_done_in_the_working_tree(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    built = _store(repo, {"1": "done"})
    _commit(repo, "the plan")
    _set_plan(built, "5.1", "built")
    findings = marshal.gather(repo)
    assert {f.check for f in findings if f.status is DoctorStatus.FAIL} == {
        "marshal-durability-regression",
        "marshal-durability-total",
    }


# -- status-body-consistency ----------------------------------------------------------------------------------------


def test_a_status_comment_that_names_a_done_epic_as_backlog_is_the_warn(tmp_path: Path) -> None:
    built = kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="doctor",
                frontmatter={"status": "in-progress"},
                epics=(
                    kit.Epic(
                        id=5,
                        title="Epic 5",
                        entries=(
                            kit.Entry(id=1, title="Story 1", v6_key="5-1-story-1", plan=kit.Plan(status="done")),
                            kit.Entry(id=2, title="Story 2", v6_key="5-2-story-2", plan=kit.Plan(status="done")),
                        ),
                    ),
                ),
            ),
        ),
    )
    _set_plan(built, "5.2", "done  # epic 5 done")
    _set_plan(built, "5.1", "done  # epic 5 backlog")
    findings = status_body_consistency.gather_status_comment_reconcile(tmp_path)
    warned = [f for f in findings if f.check == "status-body-status-comment" and f.status is DoctorStatus.WARN]
    assert len(warned) == 1
    assert warned[0].evidence["claimed_status"] == "backlog"
    assert warned[0].evidence["ledger_status"] == "done"
    assert warned[0].evidence["ledger_key"] == "epic-5"
    assert warned[0].evidence["ledger_project"] == "pyforge-doctor"
    assert warned[0].source is Source.STATUS_BODY_CONSISTENCY


# -- a Story whose status sits in a result file (doctor Story 88.1, DOCTOR-REQ-44) ----------------------------------


def _result_only(tmp_path: Path, status: str) -> tuple[Path, Path]:
    """A repository whose one Story has a story file and ``story-<slug>-result.md``, the file a build of BMAD v7.3.0
    writes, and no plan: ``(repository, result file)``. The kit writes the same frontmatter under a plan's name."""
    repo = _repo(tmp_path)
    entry = kit.Entry(id=1, title="Story 1", story={}, plan=kit.Plan(status=status))
    built = kit.build_store(
        repo,
        (
            kit.Initiative(name="doctor", epics=(kit.Epic(id=5, title="Epic 5", entries=(entry,)),)),
            kit.Initiative(name="guild"),
        ),
    )
    plan = built.plans["doctor:5.1"]
    result = plan.rename(plan.with_name(plan.name.removesuffix("-plan.md") + "-result.md"))
    return repo, result


def test_a_story_with_a_result_file_and_no_plan_is_returned_as_one_with_a_plan_is(tmp_path: Path) -> None:
    repo, result = _result_only(tmp_path, "done")
    _commit(repo, "a result file at done")
    row = {"doctor": {"5-1": ("done", result.relative_to(repo).as_posix())}}

    assert ledger.plan_statuses_at(repo, "HEAD") == row
    assert ledger.plan_statuses_at(repo, None) == row


def test_ledger_regression_fails_a_result_file_that_left_done(tmp_path: Path) -> None:
    repo, result = _result_only(tmp_path, "done")
    base = _commit(repo, "a result file at done")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)
    _set_status(result, "in-progress")
    _commit(repo, "the result file moves")

    failed = [f for f in ledger.gather(repo) if f.status is DoctorStatus.FAIL]

    rel = result.relative_to(repo).as_posix()
    assert [f.check for f in failed] == ["done-key-regressed"]
    assert failed[0].evidence["transitions"] == [{"key": "5-1", "from": "done", "to": "in-progress"}]
    assert failed[0].evidence["remedy"].endswith(f" -- {rel}")


def test_ledger_direction_takes_a_result_file_at_done_as_landing_evidence(tmp_path: Path) -> None:
    """A done Story that no merge subject names is landed when its result file at the base ref reads ``done``."""
    repo, _ = _result_only(tmp_path, "done")
    base = _commit(repo, "a result file at done")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)

    findings = ledger.gather_direction(repo)

    assert [(f.check, f.status) for f in findings] == [("ledger-direction", DoctorStatus.OK)], findings
    assert findings[0].evidence["audited"] == 1


def test_marshal_durability_fails_a_result_file_that_left_done_in_the_working_tree(tmp_path: Path) -> None:
    repo, result = _result_only(tmp_path, "done")
    _commit(repo, "a result file at done")
    _set_status(result, "in-progress")

    failed = [f for f in marshal.gather(repo) if f.check == "marshal-durability-regression"]

    assert [f.status for f in failed] == [DoctorStatus.FAIL]
    assert failed[0].evidence["keys"] == ["5-1"]
    assert failed[0].evidence["remedy"] == f"git checkout HEAD -- {result.relative_to(repo).as_posix()}"

"""Marshal Story 139.2 (MARSHL-CAP-159): the readers a dispatch on v7's build contract uses.

Package half: kit-built stores (``pyforge.testing_kit.ticket_store``) read with ``pyforge.core.ticket_tree``'s stdlib
reader; no process starts. The launch itself, with the tree's own script, is ``test_dispatch_runs_one_ticket.py``.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import FakeFs, FakeProcess, FakeVcs, _seed_live_dispatch_journal
from test_harness_bmadbuild import (  # noqa: F401 -- two of these are fixtures
    _every_profile_live_verified,
    _launch_ready_resolution,
    bare_path,
)

from pyforge.marshal.adapters.harness_bmadbuild import BmadBuildHarness
from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core import dispatch_reverify, dispatch_stale
from pyforge.marshal.core.dispatch_completion import DispatchGitFacts
from pyforge.marshal.core.dispatch_harness_done import (
    blocks_harness_relaunch,
    parse_blocking_condition,
    plan_followup_review_requested,
    should_take_harness_done_land_only,
)
from pyforge.marshal.core.identity import StoryKey
from pyforge.marshal.core.spec_binding import parse_success_signal
from pyforge.marshal.dispatch_supervisor.__main__ import _spec_land_block_reason
from pyforge.marshal.dispatch_verify import compose_dispatch_policy, resolve_spec_text_for_story

_STEWARD = "pyforge-steward"
_SURFACE = {"surface": ["src/steward/**"], "difficulty": "low"}


def _rel(path: Path) -> str:
    return path.as_posix()


# -- is_planning_path answers from the store -----------------------------------------------------------------------


def _initiative_rel(station: str) -> Path:
    return planning_store.initiative_dir(Path(), station)


@pytest.mark.parametrize("station", ["steward", "guild"])
@pytest.mark.parametrize(
    "name",
    [
        "tickets/epic-one/tickets/story-one-plan.md",
        "tickets/epic-one/tickets/story-one.md",
        "spec-pyforge-steward/.memlog.md",
        ".memlog.md",
    ],
)
def test_a_plan_a_story_file_and_a_memlog_of_an_initiative_are_planning(station: str, name: str) -> None:
    assert dispatch_reverify.is_planning_path(_rel(_initiative_rel(station) / name))


@pytest.mark.parametrize(
    "path",
    [
        "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py",
        "src/shared/packages/pyforge-steward/README.md",
        "src/app/notes.md",
    ],
)
def test_a_file_under_src_is_not_planning(path: str) -> None:
    assert not dispatch_reverify.is_planning_path(path)


def test_the_ticket_s_own_plan_binds_its_verdict_and_is_not_planning() -> None:
    plan = _rel(_initiative_rel("steward") / "tickets/epic-one/tickets/story-one-plan.md")
    assert not dispatch_reverify.is_planning_path(plan, story_spec_rel=plan)


def test_the_planning_rule_holds_no_pattern_of_the_v6_store_or_the_governance_folder() -> None:
    source = Path(dispatch_reverify.__file__).read_text(encoding="utf-8")
    for pattern in ("planning-artifacts", '"projects"', "_bmad-output/projects", "governance"):
        assert pattern not in source, pattern


# -- the Tier-3 folder -------------------------------------------------------------------------------------------


@pytest.mark.parametrize("slug", [_STEWARD, "steward"])
def test_dispatch_runs_live_under_the_station_s_execution_dir(tmp_path: Path, slug: str) -> None:
    """The station's Tier-3 folder is the one ``execution_dir`` names, in either form of the station's name."""
    runs = dispatch_core.dispatch_runs_dir(tmp_path, slug)
    assert runs == planning_store.execution_dir(tmp_path.resolve(), slug) / "dispatch-runs"
    assert not planning_store.execution_dir(tmp_path, slug).exists()


def test_the_stale_run_remedy_names_the_quarantine_folder_under_the_execution_dir() -> None:
    remedy = dispatch_stale._dispatch_stale_quarantine_remedy(_STEWARD)
    quarantine = (planning_store.execution_dir(Path(), _STEWARD) / "dispatch-runs-quarantine").as_posix()
    assert f"move the run dir to {quarantine}/ " in remedy
    assert f"{quarantine}/README.md" in remedy


# -- the plan's frontmatter --------------------------------------------------------------------------------------


def _plan(status: str, *, followup: str = "false", reason: str | None = None) -> str:
    lines = ["---", "title: 'One'", "type: chore", "ticket: 1", f"status: {status}"]
    lines.append(f"followup_review_recommended: {followup}")
    if reason is not None:
        lines.append(f'blocked_reason: "{reason}"')
    lines += ["---", "", "## Verification", "", "**Commands:**", "", "- `pixi run --frozen lint-types`", ""]
    return "\n".join(lines)


def test_a_plan_s_blocked_reason_is_its_blocking_condition() -> None:
    assert parse_blocking_condition(_plan("blocked", reason="ticket not resolved: no such ref")) == (
        "ticket not resolved: no such ref"
    )


@pytest.mark.parametrize(("flag", "requested"), [("true", True), ("false", False), ("yes", False), ("1", False)])
def test_a_plan_asks_for_one_more_review_only_when_its_flag_is_literally_true(flag: str, requested: bool) -> None:
    assert plan_followup_review_requested(_plan("built", followup=flag), followup_pass_ran=False) is requested
    assert plan_followup_review_requested("---\nstatus: built\n---\n", followup_pass_ran=False) is False


def test_a_built_plan_is_a_finished_build_handed_to_the_landing() -> None:
    assert blocks_harness_relaunch("built", False)
    assert not blocks_harness_relaunch("built", True)
    assert should_take_harness_done_land_only("built", False, latest_landing_verdict=None)
    assert not should_take_harness_done_land_only("in-progress", False, latest_landing_verdict=None)


# -- the supervisor reads the worktree's plan -----------------------------------------------------------------------


def _checkout_and_worktree(tmp_path: Path) -> tuple[Path, Path, kit.BuiltStore]:
    checkout = tmp_path / "checkout"
    built = kit.build_store(
        checkout,
        [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward builds", [kit.Entry(1, "One", story=_SURFACE)])])],
    )
    worktree = checkout / ".worktrees" / "dispatch-pyforge-steward-7.1"
    shutil.copytree(planning_store.store_root(checkout), planning_store.store_root(worktree))
    return checkout, worktree, built


def _worktree_plan(checkout: Path, worktree: Path, built: kit.BuiltStore) -> Path:
    story_file = built.story_files["steward:7.1"]
    return worktree / story_file.relative_to(checkout).with_name(f"{story_file.stem}-plan.md")


def _facts(*changed: str) -> DispatchGitFacts:
    return DispatchGitFacts(
        baseline_head_sha="a" * 40,
        current_head_sha="b" * 40,
        changed_paths=changed,
        branch_merged=False,
        story_merged_on_main=False,
    )


def test_a_commit_that_changes_only_the_plan_is_a_completed_session_not_a_hollow_one(tmp_path: Path) -> None:
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    plan = _worktree_plan(checkout, worktree, built)
    plan.write_text(_plan("built"), encoding="utf-8")
    reason = _spec_land_block_reason(
        fs=_Fs(),
        repo_root=checkout,
        slug=_STEWARD,
        story_key="7.1",
        worktree=worktree,
        git_facts=_facts(plan.relative_to(worktree).as_posix()),
    )
    assert reason is None


def test_a_plan_left_blocked_reports_its_blocked_reason_and_is_not_landed(tmp_path: Path) -> None:
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    plan = _worktree_plan(checkout, worktree, built)
    plan.write_text(_plan("blocked", reason="the fixture blocks it"), encoding="utf-8")
    reason = _spec_land_block_reason(
        fs=_Fs(),
        repo_root=checkout,
        slug=_STEWARD,
        story_key="7.1",
        worktree=worktree,
        git_facts=_facts("src/steward/x.py", plan.relative_to(worktree).as_posix()),
    )
    assert reason == "the fixture blocks it"


def test_the_verification_binds_to_the_verification_section_of_the_worktree_plan(tmp_path: Path) -> None:
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    assert resolve_spec_text_for_story(checkout, _STEWARD, StoryKey(7, 1), worktree=worktree) is None
    _worktree_plan(checkout, worktree, built).write_text(_plan("built"), encoding="utf-8")
    text = resolve_spec_text_for_story(checkout, _STEWARD, StoryKey(7, 1), worktree=worktree)
    assert text is not None
    assert parse_success_signal(text) == ("pixi run --frozen lint-types",)


class _Fs:
    def read_text(self, path: Path) -> str | None:
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None


# -- the prompt ----------------------------------------------------------------------------------------------------


def _ticket_prompt(tmp_path: Path, bare_path: Path, *, plan_exists: bool) -> tuple[str, Path]:  # noqa: F811
    resolution = _launch_ready_resolution(tmp_path, bare_path)
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    plan = _worktree_plan(checkout, worktree, built)
    if plan_exists:
        plan.write_text(_plan("built", followup="true"), encoding="utf-8")
    result = BmadBuildHarness().dispatch(
        worktree,
        resolution=resolution,
        project_slug=_STEWARD,
        story_key="7.1",
        spec_path=plan,
        model="opus",
        budget_env={},
        log_path=tmp_path / "session.log",
        ticket="7.1",
    )
    return result.command[5], worktree


@pytest.mark.parametrize("plan_exists", [False, True])
def test_the_prompt_names_the_initiative_folder_and_the_reference_and_no_v6_path(
    tmp_path: Path,
    bare_path: Path,  # noqa: F811
    plan_exists: bool,
) -> None:
    prompt, worktree = _ticket_prompt(tmp_path, bare_path, plan_exists=plan_exists)
    folder = planning_store.initiative_dir(worktree, _STEWARD)
    assert "ticket 7.1" in prompt
    assert f"tickets.py find {folder} 7.1" in prompt
    assert f"Initiative (physical path): {folder}\n" in prompt
    assert "planning-artifacts" not in prompt
    assert "_bmad-output/projects" not in prompt
    assert ("Plan (physical path): " in prompt) is plan_exists


@pytest.mark.parametrize("plan_exists", [False, True])
def test_the_prompt_launches_bmad_agent_dev_in_auto_mode(
    tmp_path: Path,
    bare_path: Path,  # noqa: F811
    plan_exists: bool,
) -> None:
    """Marshal Story 141.1 (MARSHL-CAP-313): the ticket form names the skill BMAD v7.3.0 builds with and the setting
    its ``SKILL.md`` gives for an unattended run, and never the deprecated alias."""
    prompt, _ = _ticket_prompt(tmp_path, bare_path, plan_exists=plan_exists)
    assert prompt.startswith(
        "Run bmad-agent-dev in auto mode (--set workflow.interactive=false) for this single ticket only: ticket 7.1.\n"
    )
    assert "bmad-build-auto" not in prompt


# -- a status in a result file ------------------------------------------------------------------------------------


def _result(status: str) -> str:
    """A result file as ``bmad-agent-dev``'s finalize step writes one (BMAD v7.3.0): no ``type`` key."""
    lines = ["---", 'title: "One"', 'ticket: "1"', f"status: {status}", "interactive: false", 'review: "medium"']
    lines += [f'baseline_revision: "{"a" * 40}"', "---", "", "## Verification & AC Proof", ""]
    return "\n".join(lines)


def _worktree_result(checkout: Path, worktree: Path, built: kit.BuiltStore) -> Path:
    story_file = built.story_files["steward:7.1"]
    return worktree / story_file.relative_to(checkout).with_name(f"{story_file.stem}-result.md")


def test_a_status_in_a_result_file_reads_as_a_plan_s(tmp_path: Path) -> None:
    """Marshal Story 141.1 (MARSHL-CAP-313): a v7.3.0 build of a ticket with no plan writes ``<stem>-result.md``
    beside the story file. The tree's reader joins it to the ticket by its ``ticket`` key, so marshal reads ``built``
    from it, the supervisor finds it where it finds a plan, and a commit that changes only it is a completed session."""
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    result = _worktree_result(checkout, worktree, built)
    result.write_text(_result("built"), encoding="utf-8")
    assert dispatch_core.ticket_plan_path(worktree, _STEWARD, "7.1") == result
    rows = {row.ref: row.status for row in ticket_tree.read_statuses(worktree, _STEWARD)}
    assert rows["7.1"] == "built"
    assert resolve_spec_text_for_story(checkout, _STEWARD, StoryKey(7, 1), worktree=worktree) == _result("built")
    reason = _spec_land_block_reason(
        fs=_Fs(),
        repo_root=checkout,
        slug=_STEWARD,
        story_key="7.1",
        worktree=worktree,
        git_facts=_facts(result.relative_to(worktree).as_posix()),
    )
    assert reason is None


def test_a_session_may_write_its_result_file_under_the_default_surface() -> None:
    """Marshal Story 141.1 (MARSHL-CAP-313): the derived policy surface admits a ticket's result file as it admits
    its plan, and still leaves the story file and the breakdown outside."""
    import fnmatch

    from pyforge.marshal.core.gate import default_epic_surface

    surface = default_epic_surface(_STEWARD)
    tickets = (_initiative_rel("steward") / "tickets" / "epic-one" / "tickets").as_posix()
    for name in ("story-one-result.md", "story-one-plan.md"):
        assert any(fnmatch.fnmatch(f"{tickets}/{name}", glob) for glob in surface), name
    for name in ("story-one.md", "tickets.toml"):
        assert not any(fnmatch.fnmatch(f"{tickets}/{name}", glob) for glob in surface), name


# -- the policy the supervisor and the landing compose ------------------------------------------------------------


def test_the_dispatch_policy_is_the_one_in_the_station_s_initiative_folder(tmp_path: Path) -> None:
    built = kit.build_store(tmp_path, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward", [kit.Entry(1, "One")])])])
    (built.initiatives["steward"] / "marshal-policy.toml").write_text(
        'verify_commands = ["pixi run --frozen -e pyforge-steward pyforge-steward-test"]\n', encoding="utf-8"
    )
    effective = compose_dispatch_policy(_STEWARD, tmp_path)
    assert effective.verify_commands.value == ("pixi run --frozen -e pyforge-steward pyforge-steward-test",)
    assert effective.verify_commands.layer.value == "project"


# -- which checkout dispatches tickets ------------------------------------------------------------------------------


def test_an_initiative_dispatches_tickets_once_it_holds_a_breakdown(tmp_path: Path) -> None:
    """The tree decides: a kit-built initiative holds a breakdown and dispatches tickets; an initiative folder holding
    only a plan, with no breakdown for ``tickets.py find`` to resolve a reference through, keeps the v6 path."""
    bare = planning_store.initiative_dir(tmp_path / "bare", _STEWARD)
    (bare / "tickets").mkdir(parents=True)
    (bare / "tickets" / "story-one-plan.md").write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    assert dispatch_core.ticket_initiative(tmp_path / "bare", _STEWARD) is None

    checkout, _worktree, built = _checkout_and_worktree(tmp_path)
    assert dispatch_core.ticket_initiative(checkout, _STEWARD) == built.initiatives["steward"]


# -- marshal Story 139.28: the drain's block facts read the ticket's plan in the worktree ---------------------------


def test_a_ticket_whose_worktree_plan_reads_blocked_blocks_its_station_naming_the_condition(tmp_path: Path) -> None:
    """Marshal Story 139.28: ``station_story_block_facts`` reads the in-flight ticket's plan where the build writes
    it, the dispatch worktree, as the supervisor does; the v6 story-spec glob found nothing for a ticket, so a plan
    left ``status: blocked`` never named its condition."""
    built = kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                _STEWARD,
                [kit.Epic(7, "Steward builds", [kit.Entry(1, "One", story=_SURFACE, plan=kit.Plan("in-progress"))])],
            )
        ],
    )
    _seed_live_dispatch_journal(
        tmp_path, slug=_STEWARD, run_id="run-7-1", story_key="7.1", baseline_head_sha="baseline1234"
    )
    worktree = tmp_path / ".worktrees" / f"dispatch-{_STEWARD}"
    shutil.copytree(planning_store.store_root(tmp_path), planning_store.store_root(worktree))
    plan = worktree / built.plans["steward:7.1"].relative_to(tmp_path)
    text = plan.read_text(encoding="utf-8")
    assert 'status: "in-progress"' in text
    plan.write_text(
        text.replace(
            'status: "in-progress"', 'status: blocked\nblocking_condition: "an intent gap; reverted to baseline"'
        ),
        encoding="utf-8",
    )

    facts = dispatch_cli.station_story_block_facts(
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=_STEWARD,
        story_key="7.1",
        effective_policy=dispatch_cli._compose_policy(_STEWARD),
    )

    assert facts is not None
    assert "status: blocked" in facts.reason
    assert "an intent gap; reverted to baseline" in facts.reason


# -- marshal Story 139.28, review round 1: `ticket_row` resolves a story as the launch does ---------------------------


def _carried_key_store(tmp_path: Path) -> None:
    """One steward ticket, 7.1, whose carried ``v6_key`` names another number (22.11)."""
    entry = kit.Entry(1, "One", v6_key="22-11-carried-key", story=_SURFACE)
    kit.build_store(tmp_path, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward builds", [entry])])])


def test_ticket_row_resolves_a_carried_v6_key_to_its_reference(tmp_path: Path) -> None:
    """Review round 1 (D4): a key written before the move resolves through the initiative's ``v6_key``, never by the
    number it would normalize to (``22.11`` names no ticket here)."""
    _carried_key_store(tmp_path)
    row = dispatch_core.ticket_row(tmp_path, _STEWARD, "22-11-carried-key")
    assert row is not None and row.ref == "7.1"
    assert dispatch_core.ticket_row(tmp_path, _STEWARD, "22.11") is None


def test_ticket_row_reads_a_malformed_story_key_as_no_ticket(tmp_path: Path) -> None:
    """Review round 1 (D5): a story that is no story key and no ``v6_key`` is no ticket, never an error."""
    _carried_key_store(tmp_path)
    assert dispatch_core.ticket_row(tmp_path, _STEWARD, "not-a-story-key") is None


class TestTicketDeclaringFile:
    """DW-marshal-139-2-6: the declaring-file rule (operator ruling 2026-12-07 (ag)) -- the story file, and the plan
    only where the story file declares no ``surface`` -- read on both files at once, each case alone."""

    _DECLARES = '---\nsurface: ["src/a/**"]\n---\n'
    _BLOCK = "---\nsurface:\n  - src/a/**\n---\n"
    _BARE = "---\ndifficulty: low\n---\n"

    def _files(self, tmp_path: Path, story: str | None, plan: str | None) -> tuple[Path, Path]:
        story_file, plan_file = tmp_path / "story-x.md", tmp_path / "story-x-plan.md"
        for path, text in ((story_file, story), (plan_file, plan)):
            if text is not None:
                path.write_text(text, encoding="utf-8")
        return story_file, plan_file

    def test_a_story_file_that_declares_a_surface_is_the_declaration_over_the_plan(self, tmp_path: Path) -> None:
        story, plan = self._files(tmp_path, self._DECLARES, '---\nsurface: ["src/b/**"]\n---\n')
        assert dispatch_cli.ticket_declaring_file(story, plan) == (story, self._DECLARES)

    def test_the_plan_declares_where_the_story_file_declares_no_surface(self, tmp_path: Path) -> None:
        story, plan = self._files(tmp_path, self._BARE, self._DECLARES)
        assert dispatch_cli.ticket_declaring_file(story, plan) == (plan, self._DECLARES)

    def test_a_surface_the_parser_cannot_read_stays_the_story_file_s_and_never_widens_to_the_plan(
        self, tmp_path: Path
    ) -> None:
        story, plan = self._files(tmp_path, self._BLOCK, self._DECLARES)
        assert dispatch_cli.ticket_declaring_file(story, plan) == (story, self._BLOCK)

    def test_with_no_surface_in_either_file_the_story_file_is_read(self, tmp_path: Path) -> None:
        story, plan = self._files(tmp_path, self._BARE, "---\nstatus: draft\n---\n")
        assert dispatch_cli.ticket_declaring_file(story, plan) == (story, self._BARE)

    def test_a_ticket_with_no_story_file_reads_its_plan(self, tmp_path: Path) -> None:
        story, plan = self._files(tmp_path, None, self._BARE)
        assert dispatch_cli.ticket_declaring_file(None, plan) == (plan, self._BARE)
        assert dispatch_cli.ticket_declaring_file(story, plan) == (plan, self._BARE)

    def test_nothing_to_read_is_none(self, tmp_path: Path) -> None:
        story, plan = self._files(tmp_path, None, None)
        assert dispatch_cli.ticket_declaring_file(story, plan) is None
        assert dispatch_cli.ticket_declaring_file(None, None) is None


class _VerificationReached(Exception):
    """Stops the supervisor's verification at the gate, once the bound text is seen."""


def test_the_supervisor_binds_its_verification_to_the_plan_in_the_dispatch_worktree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DW-marshal-139-2-7: the supervisor reads the spec text in the dispatch worktree, where the build wrote the plan;
    read from the checkout alone, the ticket's verification would bind to nothing."""
    from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    _worktree_plan(checkout, worktree, built).write_text(_plan("built"), encoding="utf-8")
    seen: list[str | None] = []

    def _gate(**kwargs: object) -> None:
        seen.append(kwargs["spec_text"])  # type: ignore[arg-type]
        raise _VerificationReached

    monkeypatch.setattr(supervisor_main, "evaluate_dispatch_verification", _gate)
    with pytest.raises(_VerificationReached):
        supervisor_main._run_and_journal_verification(
            fs=_Fs(),
            vcs=object(),  # type: ignore[arg-type] -- no commit port: the pre-verify fixers do not run
            process=FakeProcess(),
            run_dir=tmp_path / "run",
            run_id="run-1",
            writer_id="dispatch-supervisor-1",
            counter=0,
            repo_root=checkout,
            slug=_STEWARD,
            story_key="7.1",
            worktree=worktree,
        )
    assert len(seen) == 1 and seen[0] is not None, seen
    assert parse_success_signal(seen[0]) == ("pixi run --frozen lint-types",)


def test_ticket_notes_leaves_out_a_ticket_with_no_notes(tmp_path: Path) -> None:
    """DW-marshal-139-27-4: ``ticket_notes`` keys only the tickets whose entry writes notes, as its docstring says."""
    kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                _STEWARD,
                [
                    kit.Epic(
                        7, "Steward builds", [kit.Entry(1, "One", notes=("needs: marshal:1.1",)), kit.Entry(2, "Two")]
                    )
                ],
            )
        ],
    )
    assert dispatch_cli.ticket_notes(tmp_path, _STEWARD) == {"7.1": ("needs: marshal:1.1",)}

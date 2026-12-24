"""Doctor Stories 83.11 and 84.4 (DOCTOR-CAP-106, DOCTOR-CAP-107): ``spec-lint`` relays v7's specification linter for
each initiative as one finding with every finding counted, and fails a pull request on any (Story 84.4 made the source
a gate).

Two halves in one module. The unmarked cases build a store with the testing kit under ``tmp_path`` and put a fake in
place of ``cli_bridge.run_argv`` that records the command and answers with a report shaped as the linter writes it, so
they read nothing outside the package. The cases marked ``live_tree`` run Doctor's packaged linter (doctor Story 87.1,
DOCTOR-CAP-114) over kit-built stores, so the linter itself reads each file (the Story's Then).
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor import cli_bridge
from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from pyforge.doctor.sources import spec_lint, store
from pyforge.doctor.sources.__main__ import main as sources_main

_OK = "spec-lint"
_FINDINGS = "spec-lint-findings"
_UNAVAILABLE = "spec-lint-unavailable"
_UNEVALUABLE = "spec-lint-unevaluable"
_CLEAN_TICKET = "## Requirements\n\n- ATLAS-CAP-1: The store shall list each ticket.\n"
_VAGUE = "The store answers fast."


def _atlas(*, body: str = _CLEAN_TICKET, done_story_body: str = "", files: Mapping[str, str] | None = None):
    """Atlas with one epic of two entries: one whose plan reads done, one in progress, each with a story file."""
    return kit.Initiative(
        "atlas",
        body=body,
        epics=(
            kit.Epic(
                1,
                "First epic",
                entries=(
                    kit.Entry(1, "A done story", story={}, body=done_story_body, plan=kit.Plan(status="done")),
                    kit.Entry(2, "A story in progress", story={}, plan=kit.Plan(status="in-progress")),
                ),
            ),
        ),
        deferred_work="# Deferred work\n\nThe ledger answers fast.\n",
        memlog="- 2026-12-16 (decision) The memlog answers fast.\n",
        files=dict(files or {}),
    )


def _with_result(
    status: str, *, title: str = "One story", story_body: str = "", result_body: str = ""
) -> kit.Initiative:
    """Atlas with one epic of one entry: a story file, no plan, and its status in ``<stem>-result.md``, the file a
    build of BMAD v7.3.0 writes (doctor Story 88.2)."""
    stem = f"story-{title.lower().replace(' ', '-')}"
    result = f"---\ntitle: {title}\nticket: 1\nstatus: {status}\n---\n\n{result_body}\n"
    entry = kit.Entry(1, title, story={}, body=story_body)
    epic = kit.Epic(1, "First epic", entries=(entry,), files={f"tickets/{stem}-result.md": result})
    return kit.Initiative("atlas", body=_CLEAN_TICKET, epics=(epic,))


def _build(root: Path, atlas: kit.Initiative) -> Path:
    kit.build_store(root, (atlas, kit.Initiative("guild")))
    return root


def _by(findings: tuple[Finding, ...], initiative: str) -> list[Finding]:
    return [finding for finding in findings if finding.evidence.get("initiative") == initiative]


# -- the package half: a fake linter --------------------------------------------------------------------------------


def _report(*findings: dict[str, object], skipped: tuple[str, ...] = ()) -> str:
    return json.dumps(
        {"files_checked": 3, "files_skipped": list(skipped), "findings": list(findings), "summary": {"total": 0}}
    )


class _Linter:
    """In place of ``cli_bridge.run_argv``: one answer, ``(exit, stdout, stderr)``, for each run; every call recorded."""

    def __init__(self, answer: tuple[int, str, str]) -> None:
        self.answer = answer
        self.calls: list[tuple[list[str], Path]] = []

    def __call__(self, argv: list[str], *, cwd: Path, timeout: float = 120.0) -> tuple[int, str, str]:
        self.calls.append((list(argv), cwd))
        return self.answer


@pytest.fixture
def linter_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path = tmp_path / "checkout" / "spec_lint.py"
    monkeypatch.setattr(store, "packaged_spec_lint_script", lambda: path)
    return path


def _install(monkeypatch: pytest.MonkeyPatch, answer: tuple[int, str, str]) -> _Linter:
    linter = _Linter(answer)
    monkeypatch.setattr(cli_bridge, "run_argv", linter)
    return linter


def test_the_argv_names_every_ticket_file_and_no_archive_ledger_research_or_companion(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    files = {
        "archive-v6/archived.md": f"# An archived copy\n\n{_VAGUE}\n",
        "research/notes.md": f"# Research\n\n{_VAGUE}\n",
        "prd-atlas/prd-atlas.md": f"# PRD\n\n{_VAGUE}\n",
        "architecture-atlas/architecture-atlas.md": f"# Architecture\n\n{_VAGUE}\n",
    }
    root = _build(tmp_path, _atlas(files=files))
    linter = _install(monkeypatch, (0, _report(), ""))

    spec_lint.gather(root)

    (atlas_argv, cwd), (guild_argv, _cwd) = linter.calls
    folder = store.initiative_folder(root, "atlas")
    epic = folder / "tickets" / "epic-first-epic"
    assert atlas_argv == [
        sys.executable,
        str(linter_path),
        str(folder / f"{folder.name}.md"),
        str(epic / "epic-first-epic.md"),
        str(epic / "tickets" / "story-a-done-story.md"),
        str(epic / "tickets" / "story-a-story-in-progress.md"),
    ]
    assert "--fail-on-findings" not in atlas_argv
    assert not [arg for arg in atlas_argv if "archive-v6" in arg or "research" in arg or "-plan.md" in arg]
    assert not [arg for arg in atlas_argv if "deferred-work" in arg or "memlog" in arg]
    assert not [arg for arg in atlas_argv if "/prd-" in arg or "/architecture-" in arg]
    guild = store.initiative_folder(root, "guild")
    assert guild_argv == [sys.executable, str(linter_path), str(guild / f"{guild.name}.md")]
    assert cwd == linter_path.parent


@pytest.mark.parametrize("status", ["done", "dropped"])
def test_a_finished_result_only_story_is_not_handed_to_the_linter_and_is_listed_as_skipped(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch, status: str
) -> None:
    """Doctor Story 88.2 (DOCTOR-CAP-115): the linter takes a ticket's status from the ticket file or its plan and
    never from a result file, so the source leaves out a Story whose result file reads ``done`` or ``dropped``. A
    Story whose plan reads ``done`` is handed as before, for the linter to skip. The second entry's title makes its
    story file's name end in ``-result.md``: it is handed, and neither result file is."""
    stems = ("story-one-story", "story-read-a-result")
    results = {
        f"tickets/{stem}-result.md": f"---\ntitle: T\nticket: {number}\nstatus: {value}\n---\n"
        for number, (stem, value) in enumerate(zip(stems, (status, "built"), strict=True), start=1)
    }
    entries = (
        kit.Entry(1, "One story", story={}),
        kit.Entry(2, "Read a result", story={}),
        kit.Entry(3, "A planned story", story={}, plan=kit.Plan(status="done")),
    )
    atlas = kit.Initiative("atlas", epics=(kit.Epic(1, "First epic", entries=entries, files=results),))
    root = _build(tmp_path, atlas)
    folder = store.initiative_folder(root, "atlas")
    epic = folder / "tickets" / "epic-first-epic"
    planned = epic / "tickets" / "story-a-planned-story.md"
    linter = _install(monkeypatch, (0, _report(skipped=(str(planned),)), ""))

    findings = spec_lint.gather(root)

    atlas_argv, _cwd = linter.calls[0]
    assert atlas_argv[2:] == [
        str(folder / f"{folder.name}.md"),
        str(epic / "epic-first-epic.md"),
        str(planned),
        str(epic / "tickets" / "story-read-a-result.md"),
    ]
    (row,) = _by(findings, "pyforge-atlas")
    assert sorted(row.evidence["files_skipped"]) == [
        (epic / "tickets" / name).relative_to(root).as_posix()
        for name in ("story-a-planned-story.md", "story-one-story.md")
    ]


def test_a_report_with_findings_is_one_fail_led_by_the_initiative_the_total_and_the_count_by_rule(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, _atlas())
    ticket = store.initiative_folder(root, "atlas") / "initiative-pyforge-atlas.md"
    found = [
        {"file": str(ticket), "line": 3, "rule": "ears-missing-pattern", "severity": "warning", "message": "m"},
        {"file": str(ticket), "line": 5, "rule": "ste-vague-qualifier", "severity": "warning", "message": "m"},
        {"file": str(ticket), "line": 6, "rule": "ste-vague-qualifier", "severity": "warning", "message": "m"},
    ]
    _install(monkeypatch, (0, _report(*found), ""))

    (atlas,) = _by(spec_lint.gather(root), "pyforge-atlas")

    assert (atlas.check, atlas.status) == (_FINDINGS, DoctorStatus.FAIL)
    assert atlas.message.startswith("pyforge-atlas: 3 lint findings (ste-vague-qualifier 2, ears-missing-pattern 1)")
    rel = ticket.relative_to(root).as_posix()
    assert (atlas.evidence["total"], atlas.evidence["by_file"]) == (3, {rel: 3})
    assert atlas.evidence["by_rule"] == {"ears-missing-pattern": 1, "ste-vague-qualifier": 2}
    assert [item["file"] for item in atlas.evidence["findings"]] == [rel, rel, rel]


def test_a_report_with_no_finding_is_the_ok_row(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, _atlas())
    _install(monkeypatch, (0, _report(), ""))

    findings = spec_lint.gather(root)

    assert [(f.check, f.status, f.evidence["initiative"]) for f in findings] == [
        (_OK, DoctorStatus.OK, "pyforge-atlas"),
        (_OK, DoctorStatus.OK, "guild"),
    ]


@pytest.mark.parametrize(
    "answer",
    [
        (1, "", '{"error": "path does not exist: x.md"}'),
        # Doctor Story 83.12 (the review of Story 83.11): a run that exits 1 is no report even when it printed one.
        (1, _report(), ""),
        (0, "this is not JSON", ""),
        (0, "[]", ""),
        (0, json.dumps({"files_checked": 1}), ""),
    ],
    ids=["exit-1", "exit-1-with-a-report", "not-json", "not-an-object", "no-findings-list"],
)
def test_a_run_that_gives_no_report_is_unavailable_with_no_ok_row(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch, answer: tuple[int, str, str]
) -> None:
    root = _build(tmp_path, _atlas())
    _install(monkeypatch, answer)

    findings = spec_lint.gather(root)

    assert [f.check for f in findings] == [_UNAVAILABLE, _UNAVAILABLE]
    assert all(f.status is DoctorStatus.WARN and f.evidence[UNEVALUABLE_EVIDENCE_KEY] for f in findings)


_NO_REPORT = [
    (1, "", '{"error": "path does not exist: x.md"}'),
    (0, "this is not JSON", ""),
    (0, "[]", ""),
    (0, json.dumps({"files_checked": 1}), ""),
]


@pytest.mark.parametrize("answer", _NO_REPORT, ids=["exit-1", "not-json", "not-an-object", "no-findings-list"])
def test_a_run_that_gives_no_report_is_a_fail_under_fail_unevaluable_and_keeps_its_check(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch, answer: tuple[int, str, str]
) -> None:
    """Story 84.4 (DOCTOR-CAP-107): the blocking step's option turns the cannot-read WARN into a FAIL, so a linter that
    gives no report cannot pass the step on a WARN."""
    root = _build(tmp_path, _atlas())
    _install(monkeypatch, answer)

    findings = spec_lint.gather(root, unevaluable_fails=True)

    assert [f.check for f in findings] == [_UNAVAILABLE, _UNAVAILABLE]
    assert all(f.status is DoctorStatus.FAIL and f.evidence[UNEVALUABLE_EVIDENCE_KEY] for f in findings)


def test_a_linter_absent_from_doctors_package_is_one_fail_under_fail_unevaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, _atlas())

    def absent() -> Path:
        raise FileNotFoundError("no spec_lint.py in Doctor's package")

    monkeypatch.setattr(store, "packaged_spec_lint_script", absent)

    (finding,) = spec_lint.gather(root, unevaluable_fails=True)

    assert (finding.check, finding.status, finding.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (
        _UNAVAILABLE,
        DoctorStatus.FAIL,
        True,
    )


def test_a_tree_with_no_store_and_an_unexpected_error_are_each_one_fail_under_fail_unevaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (no_store,) = spec_lint.gather(tmp_path, unevaluable_fails=True)

    def broken(target: Path) -> tuple[Finding, ...]:
        raise RuntimeError("a bug")

    monkeypatch.setattr(spec_lint, "_gather", broken)
    (raised,) = spec_lint.gather(tmp_path, unevaluable_fails=True)

    assert (no_store.check, no_store.status) == (_UNEVALUABLE, DoctorStatus.FAIL)
    assert (raised.check, raised.status, raised.evidence["exception"]) == (
        _UNAVAILABLE,
        DoctorStatus.FAIL,
        "RuntimeError",
    )


def test_the_dispatcher_exits_2_on_a_finding_and_0_on_a_clean_tree_with_one_ok_row_for_each_initiative(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Story 84.4 (DOCTOR-REQ-40): the exit code of ``spec-lint --json`` follows the findings, over a fake linter. The
    linter's own exit code is not the gate: the fake exits 0 with a finding in its report and the source exits 2."""
    root = _build(tmp_path, _atlas())
    monkeypatch.chdir(root)
    ticket = store.initiative_folder(root, "atlas") / "initiative-pyforge-atlas.md"
    found = {"file": str(ticket), "line": 5, "rule": "ste-vague-qualifier", "severity": "warning", "message": "m"}
    _install(monkeypatch, (0, _report(found), ""))

    assert sources_main(["spec-lint", "--json"]) == 2
    failed = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"]) for row in failed if row["evidence"]["initiative"] == "pyforge-atlas"] == [
        (_FINDINGS, "fail")
    ]

    _install(monkeypatch, (0, _report(), ""))

    assert sources_main(["spec-lint", "--json"]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"], row["evidence"]["initiative"]) for row in rows] == [
        (_OK, "ok", "pyforge-atlas"),
        (_OK, "ok", "guild"),
    ]


def test_a_report_that_is_not_json_exits_2_under_fail_unevaluable_and_stays_the_unavailable_warn_without_it(
    tmp_path: Path, linter_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build(tmp_path, _atlas())
    monkeypatch.chdir(root)
    _install(monkeypatch, (0, "this is not JSON", ""))

    assert sources_main(["spec-lint", "--json", "--fail-unevaluable"]) == 2
    flagged = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"]) for row in flagged] == [(_UNAVAILABLE, "fail")] * 2

    assert sources_main(["spec-lint", "--json"]) == 0
    bare = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"]) for row in bare] == [(_UNAVAILABLE, "warn")] * 2


def test_a_linter_absent_from_doctors_package_is_one_unavailable_warn(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, _atlas())

    def absent() -> Path:
        raise FileNotFoundError("no spec_lint.py in Doctor's package")

    monkeypatch.setattr(store, "packaged_spec_lint_script", absent)

    (finding,) = spec_lint.gather(root)

    assert (finding.check, finding.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (_UNAVAILABLE, True)


def test_a_tree_with_no_store_is_one_unevaluable_warn(tmp_path: Path) -> None:
    (finding,) = spec_lint.gather(tmp_path)

    assert (finding.source, finding.check, finding.status) == (Source.SPEC_LINT, _UNEVALUABLE, DoctorStatus.WARN)


# -- the live-tree half: Doctor's packaged linter reads kit-built trees ---------------------------------------------


@pytest.mark.live_tree
def test_a_checkout_with_no_linter_under_bmad_still_measures_each_initiative(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Doctor Story 87.1 (DOCTOR-CAP-114): BMAD v7.3.0 ships no linter and its install deletes the one under
    ``_bmad/``. Doctor reads its own, so a checkout with no BMAD script at all still gets one row for each initiative."""

    def no_bmad_script(start: Path | None = None) -> Path:
        raise FileNotFoundError("no ticket tree script in a checkout above here")

    monkeypatch.setattr(store, "checkout_tickets_script", no_bmad_script)
    root = _build(tmp_path, _atlas(body=f"{_CLEAN_TICKET}\n## Notes\n\n{_VAGUE}\n"))

    findings = spec_lint.gather(root, unevaluable_fails=True)

    assert [(f.check, f.evidence["initiative"]) for f in findings] == [(_FINDINGS, "pyforge-atlas"), (_OK, "guild")]


@pytest.mark.live_tree
def test_one_vague_qualifier_on_the_initiative_ticket_is_one_fail_naming_the_initiative(tmp_path: Path) -> None:
    root = _build(tmp_path, _atlas(body=f"{_CLEAN_TICKET}\n## Notes\n\n{_VAGUE}\n"))

    findings = spec_lint.gather(root)

    (atlas,) = _by(findings, "pyforge-atlas")
    assert (atlas.check, atlas.status, atlas.evidence["total"]) == (_FINDINGS, DoctorStatus.FAIL, 1)
    assert atlas.evidence["by_rule"] == {"ste-vague-qualifier": 1}
    assert atlas.message.startswith("pyforge-atlas: 1 lint findings (ste-vague-qualifier 1)")
    assert [f.check for f in _by(findings, "guild")] == [_OK]


@pytest.mark.live_tree
def test_the_same_line_in_a_done_storys_ticket_is_skipped_by_the_linter_not_reported(tmp_path: Path) -> None:
    root = _build(tmp_path, _atlas(done_story_body=_VAGUE))
    done = store.initiative_folder(root, "atlas") / "tickets" / "epic-first-epic" / "tickets" / "story-a-done-story.md"

    (atlas,) = _by(spec_lint.gather(root), "pyforge-atlas")

    assert (atlas.check, atlas.status) == (_OK, DoctorStatus.OK)
    assert atlas.evidence["files_skipped"] == [done.relative_to(root).as_posix()]


@pytest.mark.live_tree
@pytest.mark.parametrize("status", ["done", "dropped"])
def test_a_finished_result_only_storys_ticket_is_skipped_as_a_finished_plans_is(tmp_path: Path, status: str) -> None:
    """Doctor Story 88.2: the same line in the same file is a finding until the result file beside it is finished."""
    root = _build(tmp_path, _with_result(status, story_body=_VAGUE))
    story = store.initiative_folder(root, "atlas") / "tickets" / "epic-first-epic" / "tickets" / "story-one-story.md"

    (atlas,) = _by(spec_lint.gather(root), "pyforge-atlas")

    assert (atlas.check, atlas.status) == (_OK, DoctorStatus.OK), atlas.message
    assert atlas.evidence["files_skipped"] == [story.relative_to(root).as_posix()]
    assert atlas.evidence["files_checked"] == 2  # the initiative ticket and the epic's


@pytest.mark.live_tree
@pytest.mark.parametrize("status", ["in-review", "built", "blocked"])
def test_an_unfinished_result_only_storys_ticket_is_still_linted(tmp_path: Path, status: str) -> None:
    root = _build(tmp_path, _with_result(status, story_body=_VAGUE))

    (atlas,) = _by(spec_lint.gather(root), "pyforge-atlas")

    assert (atlas.check, atlas.evidence["total"]) == (_FINDINGS, 1)
    assert [Path(path).name for path in atlas.evidence["by_file"]] == ["story-one-story.md"]


@pytest.mark.live_tree
@pytest.mark.parametrize("status", ["built", "blocked"])
def test_a_result_file_is_not_linted_as_a_spec(tmp_path: Path, status: str) -> None:
    """Doctor Story 88.2: a result file records a build. The line that is a finding in a ticket is none in it."""
    root = _build(tmp_path, _with_result(status, result_body=_VAGUE))

    (atlas,) = _by(spec_lint.gather(root), "pyforge-atlas")

    assert (atlas.check, atlas.status) == (_OK, DoctorStatus.OK), atlas.message
    assert atlas.evidence["files_checked"] == 3  # the initiative ticket, the epic's and the story's
    assert atlas.evidence["files_skipped"] == []


@pytest.mark.live_tree
def test_a_fixture_with_no_finding_is_one_ok_row_for_each_initiative(tmp_path: Path) -> None:
    root = _build(tmp_path, _atlas())

    findings = spec_lint.gather(root)

    assert [(f.check, f.evidence["initiative"]) for f in findings] == [(_OK, "pyforge-atlas"), (_OK, "guild")]


@pytest.mark.live_tree
def test_the_dispatcher_exits_2_on_a_fixture_with_a_finding_and_0_on_a_clean_one(tmp_path: Path) -> None:
    root = _build(tmp_path, _atlas(body=f"{_CLEAN_TICKET}\n## Notes\n\n{_VAGUE}\n"))

    result = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "spec-lint", "--json"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    assert result.returncode == 2, result.stderr
    rows = json.loads(result.stdout)
    assert [(row["check"], row["status"]) for row in rows] == [(_FINDINGS, "fail"), (_OK, "ok")]

    clean = _build(tmp_path / "clean", _atlas())

    result = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "spec-lint", "--json"],
        cwd=clean,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert [(row["check"], row["evidence"]["initiative"]) for row in json.loads(result.stdout)] == [
        (_OK, "pyforge-atlas"),
        (_OK, "guild"),
    ]

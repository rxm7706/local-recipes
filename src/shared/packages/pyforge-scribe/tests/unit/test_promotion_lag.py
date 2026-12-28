"""Unit tests for pyforge.scribe.promotion_lag and `scribe promotion-lag` (Story 46.2, SCRIBE-CAP-40, AC6).

The lag check is advisory (operator ruling 2026-12-19 (em)): it lists each private note a promotion would propose, with
its age in days, and exits 0 however long the notes have waited. Every test builds its own private folder under
`tmp_path`; none reads the operator's.
"""

from __future__ import annotations

import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from typer.testing import CliRunner

from pyforge.scribe.cli import app
from pyforge.scribe.promotion_lag import age_days, measure, render

runner = CliRunner()

_NOW = datetime(2031, 6, 1, 12, 0, tzinfo=timezone.utc)


def _output(result) -> str:
    text = result.output
    try:
        text += result.stderr
    except ValueError, AttributeError:
        pass
    return text


def _note(
    folder: Path,
    name: str,
    *,
    description: str = "A reusable rule.",
    body: str = "Run the tests first.\n",
    capture_type: str = "feedback",
    extra: str = "",
    age: float | None = None,
    now: datetime = _NOW,
) -> Path:
    path = folder / name
    path.write_text(
        f'---\nname: {name[:-3]}\ndescription: "{description}"\nmetadata:\n  type: {capture_type}\n{extra}---\n{body}',
        encoding="utf-8",
    )
    if age is not None:
        stamp = (now - timedelta(days=age)).timestamp()
        os.utime(path, (stamp, stamp))
    return path


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / "repo" / ".agents" / "memory"
    (root / "hubs").mkdir(parents=True)
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


@pytest.fixture()
def folder(tmp_path: Path) -> Path:
    root = tmp_path / "private"
    root.mkdir()
    return root


def test_measure_lists_each_unpromoted_note_with_its_age_oldest_first(folder: Path, memory_root: Path) -> None:
    _note(folder, "feedback_young.md", age=3)
    _note(folder, "feedback_old.md", age=400)
    _note(folder, "feedback_middle.md", age=40)
    _note(
        folder,
        "project_receipt.md",
        description="PR #4242 merged (merge `0ab12cd34e`)",
        capture_type="project",
        age=500,
    )
    _note(folder, "project_spent.md", description="DONE: finished", capture_type="project", age=500)
    _note(folder, "feedback_tone.md", description="Keep responses terse.", age=500)
    _note(folder, "feedback_stub.md", extra="promoted: true\n", age=500)
    _note(folder, "feedback_stale.md", body="See `src/never/existed.py`.\n", age=500)

    report = measure(folder, memory_root, memory_root.parent.parent, now=_NOW)

    assert [(entry.path.name, entry.age_days) for entry in report.entries] == [
        ("feedback_old.md", 400),
        ("feedback_middle.md", 40),
        ("feedback_young.md", 3),
    ]
    assert report.scanned == 8
    assert report.median_age_days == 40
    assert {entry.capture_type for entry in report.entries} == {"feedback"}


def test_a_modified_stamp_in_the_frontmatter_wins_over_the_file_time(folder: Path, memory_root: Path) -> None:
    stamp = (_NOW - timedelta(days=104, hours=2)).isoformat()
    note = _note(folder, "feedback_stamped.md", extra=f"modified: {stamp}\n", age=1)

    assert age_days(note, _NOW) == 104


def test_a_note_dated_in_the_future_is_zero_days_old(folder: Path) -> None:
    note = _note(folder, "feedback_future.md", age=-5)

    assert age_days(note, _NOW) == 0


def test_an_unreadable_modified_stamp_falls_back_to_the_file_time(folder: Path) -> None:
    note = _note(folder, "feedback_bad_stamp.md", extra="modified: not-a-date\n", age=9)

    assert age_days(note, _NOW) == 9


def test_measure_writes_nothing(folder: Path, memory_root: Path) -> None:
    note = _note(folder, "feedback_young.md", age=3)
    source_before = note.read_bytes()
    tree_before = sorted(p.relative_to(memory_root) for p in memory_root.rglob("*"))
    mtime_before = note.stat().st_mtime

    measure(folder, memory_root, memory_root.parent.parent, now=_NOW)

    assert note.read_bytes() == source_before
    assert note.stat().st_mtime == mtime_before
    assert sorted(p.relative_to(memory_root) for p in memory_root.rglob("*")) == tree_before


def test_the_report_renders_a_summary_the_oldest_notes_and_names_the_rest(folder: Path, memory_root: Path) -> None:
    for number, days in enumerate((5, 50, 500)):
        _note(folder, f"feedback_n{number}.md", age=days)

    report = measure(folder, memory_root, memory_root.parent.parent, now=_NOW)
    text = render(report, limit=2)

    assert "3 private note(s) await promotion; median age 50 days, oldest 500 days" in text
    assert re.search(r"\b500d\s+feedback\s+feedback\s+feedback_n2\.md", text)
    assert re.search(r"\b50d\s+feedback\s+feedback\s+feedback_n1\.md", text)
    assert "feedback_n0.md" not in text
    assert "... and 1 more (--limit 0 lists every note)" in text
    assert "advisory only, never blocking" in text
    assert "feedback_n0.md" in render(report, limit=0)


def test_an_empty_report_says_so(folder: Path, memory_root: Path) -> None:
    _note(folder, "feedback_stub.md", extra="promoted: true\n")

    text = render(measure(folder, memory_root, memory_root.parent.parent, now=_NOW))

    assert text.startswith("promotion lag: no private note awaits promotion (1 scanned in ")


def test_measure_of_a_missing_folder_raises_value_error(tmp_path: Path, memory_root: Path) -> None:
    with pytest.raises(ValueError, match="does not exist"):
        measure(tmp_path / "absent", memory_root, memory_root.parent.parent, now=_NOW)


# --- the verb --------------------------------------------------------------------------------------------------------


def test_promotion_lag_lists_the_notes_with_their_ages_and_exits_0(
    tmp_path: Path, folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(memory_root.parent.parent)
    now = datetime.now(timezone.utc)
    _note(folder, "feedback_old.md", age=400, now=now)
    _note(folder, "feedback_young.md", age=3, now=now)

    result = runner.invoke(app, ["promotion-lag", "--source", str(folder)])

    assert result.exit_code == 0
    output = _output(result)
    assert "2 private note(s) await promotion" in output
    assert re.search(r"\b400d\s+feedback\s+feedback\s+feedback_old\.md", output)
    assert re.search(r"\b3d\s+feedback\s+feedback\s+feedback_young\.md", output)


def test_promotion_lag_exits_0_however_long_the_notes_have_waited(
    folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(memory_root.parent.parent)
    _note(folder, "feedback_ancient.md", age=3650, now=datetime.now(timezone.utc))

    result = runner.invoke(app, ["promotion-lag", "--source", str(folder)])

    assert result.exit_code == 0
    assert "oldest 3650 days" in _output(result)


def test_promotion_lag_limit_caps_the_listing(folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(memory_root.parent.parent)
    for number in range(4):
        _note(folder, f"feedback_n{number}.md", age=10 + number, now=datetime.now(timezone.utc))

    result = runner.invoke(app, ["promotion-lag", "--source", str(folder), "--limit", "1"])

    assert result.exit_code == 0
    assert "... and 3 more" in _output(result)


def test_promotion_lag_with_a_named_folder_that_does_not_exist_exits_2(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(memory_root.parent.parent)

    result = runner.invoke(app, ["promotion-lag", "--source", str(tmp_path / "absent")])

    assert result.exit_code == 2
    assert "does not exist" in _output(result)


def test_promotion_lag_reads_the_primary_checkouts_folder_by_default(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_home = tmp_path / "fakehome"
    repo = memory_root.parent.parent.resolve()
    folder = fake_home / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(repo)) / "memory"
    folder.mkdir(parents=True)
    _note(folder, "feedback_default.md", age=7, now=datetime.now(timezone.utc))
    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.chdir(repo)

    result = runner.invoke(app, ["promotion-lag"])

    assert result.exit_code == 0
    assert "feedback_default.md" in _output(result)


def test_promotion_lag_with_no_default_folder_reports_nothing_and_exits_0(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A clone that never ran Claude Code has no private memory: there is nothing to report, and no failure."""
    monkeypatch.setattr(Path, "home", lambda: tmp_path / "emptyhome")
    monkeypatch.chdir(memory_root.parent.parent)

    result = runner.invoke(app, ["promotion-lag"])

    assert result.exit_code == 0
    assert "nothing to report" in _output(result)


def test_the_report_counts_the_receipt_and_spent_notes_it_leaves_out(folder: Path, memory_root: Path) -> None:
    _note(folder, "feedback_young.md", age=3)
    _note(folder, "project_receipt.md", description="PR #4242 merged (merge `0ab12cd34e`)", capture_type="project")
    _note(folder, "project_receipt_2.md", description="PR #4243 merged (merge `1bc23de45f`)", capture_type="project")
    _note(folder, "project_spent.md", description="DONE: finished", capture_type="project")

    report = measure(folder, memory_root, memory_root.parent.parent, now=_NOW)
    text = render(report)

    assert (report.receipts, report.spent) == (2, 1)
    assert "left out: 2 receipt, 1 spent" in text
    assert "`hub:` or `promote: true`" in text


def test_an_empty_report_still_counts_what_it_left_out(folder: Path, memory_root: Path) -> None:
    _note(folder, "project_spent.md", description="DONE: finished", capture_type="project")

    text = render(measure(folder, memory_root, memory_root.parent.parent, now=_NOW))

    assert text.startswith("promotion lag: no private note awaits promotion")
    assert "left out: 0 receipt, 1 spent" in text


def test_promotion_lag_prints_the_left_out_counts(
    folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(memory_root.parent.parent)
    _note(folder, "feedback_young.md", age=3, now=datetime.now(timezone.utc))
    _note(folder, "project_spent.md", description="DONE: finished", capture_type="project")

    result = runner.invoke(app, ["promotion-lag", "--source", str(folder)])

    assert result.exit_code == 0
    assert "left out: 0 receipt, 1 spent" in _output(result)


def test_the_report_names_each_unreadable_note_and_lists_the_rest(folder: Path, memory_root: Path) -> None:
    _note(folder, "feedback_young.md", age=3)
    (folder / "feedback_binary.md").write_bytes(b"\xff\xfe not utf-8")

    report = measure(folder, memory_root, memory_root.parent.parent, now=_NOW)
    text = render(report)

    assert [entry.path.name for entry in report.entries] == ["feedback_young.md"]
    assert report.unreadable == ("feedback_binary.md",)
    assert "unreadable, skipped: feedback_binary.md" in text


def test_promotion_lag_with_an_unreadable_note_still_exits_0_and_names_it(
    folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(memory_root.parent.parent)
    _note(folder, "feedback_young.md", age=3, now=datetime.now(timezone.utc))
    (folder / "feedback_binary.md").write_bytes(b"\xff\xfe not utf-8")

    result = runner.invoke(app, ["promotion-lag", "--source", str(folder)])

    assert result.exit_code == 0
    assert "unreadable, skipped: feedback_binary.md" in _output(result)
    assert "feedback_young.md" in _output(result)


@pytest.mark.parametrize("spelling", [["--format", "json"], ["--json"]])
def test_promotion_lag_in_json_names_each_note_and_the_counts(
    folder: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    """steward Story 22.7: the JSON is the report the text renders; `--limit` caps the notes as it caps the lines."""
    monkeypatch.chdir(memory_root.parent.parent)
    now = datetime.now(timezone.utc)
    _note(folder, "feedback_old.md", age=400, now=now)
    _note(folder, "feedback_young.md", age=3, now=now)

    text = runner.invoke(app, ["promotion-lag", "--source", str(folder), "--limit", "1"])
    result = runner.invoke(app, ["promotion-lag", "--source", str(folder), "--limit", "1", *spelling])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    assert payload == {
        "source": str(folder),
        "folder_exists": True,
        "scanned": 2,
        "awaiting_count": 2,
        "median_age_days": payload["median_age_days"],
        "notes": [
            {
                "name": "feedback_old.md",
                "path": str(folder / "feedback_old.md"),
                "age_days": 400,
                "capture_type": "feedback",
                "hub": "feedback",
            }
        ],
        "receipts": 0,
        "spent": 0,
        "unreadable": [],
    }
    expected = render(measure(folder, memory_root, memory_root.parent.parent), limit=1)
    assert text.stdout == expected + "\n"


def test_promotion_lag_in_json_with_no_private_folder_says_so(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    absent = tmp_path / "no-folder"
    monkeypatch.setattr("pyforge.scribe.cli.default_user_local_root", lambda: absent)

    result = runner.invoke(app, ["promotion-lag", "--json"])

    assert result.exit_code == 0
    assert json.loads(result.stdout) == {
        "source": str(absent),
        "folder_exists": False,
        "scanned": 0,
        "awaiting_count": 0,
        "median_age_days": None,
        "notes": [],
        "receipts": 0,
        "spent": 0,
        "unreadable": [],
    }
